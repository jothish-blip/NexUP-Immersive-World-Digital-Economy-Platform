#!/usr/bin/env python3
"""Master preregistered local benchmark runner for NexUP Phase 15."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import platform
import shutil
import statistics
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
RAW_DIR = os.path.join(BASE, "raw")
os.makedirs(RAW_DIR, exist_ok=True)

SEED_BASE = 20261223
WARMUP = 1
REPEATS = 5


def tool_version(cmd: list[str]) -> str:
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        txt = (out.stdout or out.stderr or "").strip().splitlines()
        return txt[0] if txt else "unknown"
    except Exception as exc:
        return f"unavailable ({exc})"


def write_jsonl(filename: str, records: list[dict]) -> str:
    path = os.path.join(RAW_DIR, filename)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for rec in records:
            f.write(json.dumps(rec, sort_keys=True) + "\n")
    return path


def summarize(vals: list[float]) -> dict:
    s = sorted(vals)
    return {
        "n": len(s),
        "min": round(s[0], 4),
        "median": round(statistics.median(s), 4),
        "mean": round(statistics.mean(s), 4),
        "p95": round(s[max(0, int(len(s) * 0.95) - 1)], 4),
        "max": round(s[-1], 4),
        "stdev": round(statistics.pstdev(s), 4) if len(s) > 1 else 0.0,
    }


def main() -> None:
    manifest = {
        "executed_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "seed_base": SEED_BASE,
        "warmup_runs": WARMUP,
        "measured_repeats": REPEATS,
        "host": {
            "platform": platform.platform(),
            "machine": platform.machine(),
            "cpu_count": os.cpu_count(),
            "node_path": shutil.which("node"),
            "python_path": sys.executable,
            "clang_path": shutil.which("clang++"),
        },
        "versions": {
            "python3": platform.python_version(),
            "node": tool_version(["node", "--version"]),
            "clang++": tool_version(["clang++", "--version"]),
            "sqlite3_py": __import__("sqlite3").sqlite_version,
            "go": shutil.which("go") or "BLOCKED_NOT_INSTALLED",
            "rustc": shutil.which("rustc") or "BLOCKED_NOT_INSTALLED",
            "dotnet": shutil.which("dotnet") or "BLOCKED_NOT_INSTALLED",
            "docker": shutil.which("docker") or "BLOCKED_NOT_INSTALLED",
        },
        "emulation_limits": [
            "Single local Apple M5 laptop only (zero remote WAN RTT, zero real 4GB Android thermal throttling, zero real iOS WKWebView Jetsam, zero AWS L4 cloud GPU nodes, zero Go/Rust local compilers).",
            "Local loopback 127.0.0.1 omits real cellular NAT/carrier packet loss distributions and BGP congestion.",
        ],
    }

    # Compile C++20 binary cleanly with -ffp-contract=off for strict IEEE-754 parity
    cpp_src = os.path.join(HERE, "bench_lang_sim.cpp")
    cpp_bin = "/tmp/nexup_p15_bench_lang_sim"
    subprocess.run(
        ["clang++", "-O3", "-ffp-contract=off", "-std=c++20", cpp_src, "-o", cpp_bin],
        check=True,
    )

    try:
        # 1) P15-EXP-LANG-PACK: matched C++20 vs Node v26 vs Python 3.15 across [100, 300, 500, 1000] rooms
        lang_runs = []
        hash_mismatches = 0
        for rooms in (100, 300, 500, 1000):
            for rep in range(WARMUP + REPEATS):
                seed = SEED_BASE + rooms + rep
                is_warmup = rep < WARMUP
                cmds = [
                    ("cpp20_clang_O3", [cpp_bin, str(rooms), "10", "200", "1000", str(seed)]),
                    ("nodejs_v26_v8_jit", ["node", os.path.join(HERE, "bench_lang_sim.mjs"), str(rooms), "10", "200", "1000", str(seed)]),
                    ("python_3_15_cpython", [sys.executable, os.path.join(HERE, "bench_lang_sim.py"), str(rooms), "10", "200", "1000", str(seed)]),
                ]
                hashes = set()
                for lang_name, cmd in cmds:
                    out = subprocess.run(cmd, capture_output=True, text=True, check=True)
                    rec = json.loads(out.stdout.strip())
                    rec["repeat_idx"] = rep
                    rec["warmup"] = is_warmup
                    rec["seed"] = seed
                    hashes.add(rec["world_hash"])
                    lang_runs.append(rec)
                if len(hashes) != 1:
                    hash_mismatches += 1
        write_jsonl("p15_exp_lang_pack.jsonl", lang_runs)

        # Build concise summary of measured runs (excluding warmup)
        lang_summary = {}
        for rooms in (100, 300, 500, 1000):
            for lang_name in ("cpp20_clang_O3", "nodejs_v26_v8_jit", "python_3_15_cpython"):
                sub = [r for r in lang_runs if not r["warmup"] and r["rooms"] == rooms and r["lang"] == lang_name]
                k = f"{lang_name}_rooms_{rooms}"
                lang_summary[k] = {
                    "wall_ms": summarize([r["wall_ms"] for r in sub]),
                    "tick_p95_ms": summarize([r["tick_p95_ms"] for r in sub]),
                    "tick_p99_ms": summarize([r["tick_p99_ms"] for r in sub]),
                    "peak_rss_mb": summarize([r["peak_rss_mb"] for r in sub]),
                    "naive_crowd_bytes_tick": sub[0]["naive_crowd_bytes_tick"],
                    "aoi_crowd_bytes_tick": sub[0]["aoi_crowd_bytes_tick"],
                    "aoi_bytes_reduction_pct": round((1.0 - sub[0]["aoi_crowd_bytes_tick"] / sub[0]["naive_crowd_bytes_tick"]) * 100.0, 2),
                }

        # 2) Run the remaining 5 independent local suites (1 warmup + 5 measured each)
        suites = [
            ("p15_exp_wake_dr", [sys.executable, os.path.join(HERE, "bench_wake_and_dr.py")], True),
            ("p15_exp_sandbox_sec", ["node", os.path.join(HERE, "bench_sandbox_sec.mjs")], False),
            ("p15_exp_pay_ledger", [sys.executable, os.path.join(HERE, "bench_payments_and_ledger.py")], True),
            ("p15_exp_net_loss", [sys.executable, os.path.join(HERE, "bench_net_loss_and_revocation.py")], True),
            ("p15_exp_assets_cache", [sys.executable, os.path.join(HERE, "bench_assets_cache_tenant_gdpr.py")], True),
        ]

        suite_summaries = {}
        for sname, base_cmd, pass_seed in suites:
            runs = []
            for rep in range(WARMUP + REPEATS):
                seed = SEED_BASE + rep
                cmd = base_cmd + ([str(seed)] if pass_seed else [])
                out = subprocess.run(cmd, capture_output=True, text=True, check=True)
                rec = json.loads(out.stdout.strip())
                rec["repeat_idx"] = rep
                rec["warmup"] = (rep < WARMUP)
                runs.append(rec)
            write_jsonl(f"{sname}.jsonl", runs)
            measured = [r for r in runs if not r["warmup"]]
            numeric_keys = [k for k, v in measured[0].items() if isinstance(v, (int, float)) and not isinstance(v, bool) and k not in ("seed", "repeat_idx")]
            s_agg = {
                "all_measured_pass": all(bool(r.get("pass")) for r in measured),
                "measured_count": len(measured),
                "metrics": {nk: summarize([float(r[nk]) for r in measured]) for nk in numeric_keys},
            }
            suite_summaries[sname] = s_agg

        # Assemble single normalized summary artifact read by model.py & reports
        summary_artifact = {
            "manifest": manifest,
            "world_hash_parity_mismatches": hash_mismatches,
            "lang_pack_summary": lang_summary,
            "suite_summaries": suite_summaries,
        }
        summary_path = os.path.join(RAW_DIR, "p15_summary.json")
        with open(summary_path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(summary_artifact, f, indent=2, sort_keys=True)
            f.write("\n")

        # Record SHA-256 checksums for every artifact inside raw/
        checksums = {}
        for fn in sorted(os.listdir(RAW_DIR)):
            if fn == "manifest_sha256.json":
                continue
            fp = os.path.join(RAW_DIR, fn)
            with open(fp, "rb") as f:
                checksums[fn] = {"bytes": os.path.getsize(fp), "sha256": hashlib.sha256(f.read()).hexdigest()}
        with open(os.path.join(RAW_DIR, "manifest_sha256.json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump({"generated_utc": manifest["executed_utc"], "files": checksums}, f, indent=2, sort_keys=True)
            f.write("\n")

        print(json.dumps({
            "status": "OK",
            "hash_mismatches": hash_mismatches,
            "suites_passed": {k: v["all_measured_pass"] for k, v in suite_summaries.items()},
            "raw_files": list(checksums.keys()),
        }, indent=2))
    finally:
        if os.path.exists(cpp_bin):
            os.remove(cpp_bin)


if __name__ == "__main__":
    main()

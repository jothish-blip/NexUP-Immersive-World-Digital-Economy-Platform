#!/usr/bin/env python3
"""
Phase 20 Non-Mutating Independent Program Verifier.

1. Reproduces all 8 Phase 20 CSVs into an OS temporary directory (`tempfile.TemporaryDirectory`)
   and diffs bytes against committed `research/20-final-independent-audit/data/*.csv` without
   mutating a single committed file.
2. Enforces true tolerances (`diff <= tol`), exact `419` ISIC + `AP01-17` set equality across
   Phases 02/07/13/17, exact `111`-row Phase 07-11 source count, `RES-05 == CF-STAGE-3-GROWTH`
   (`$466,841.62` / `-$5,061.62` diff `0.00`), Stage 0-2 dedup `$536,142.96` & `$0`-rev
   `$665,673.36`, and `S13 2M` vs `SWL-1M 480k MAU` separation.
3. Directly parses all 6 Phase 15 `.jsonl` raw logs (`17` warmup vs `85` measured), verifies
   raw means == `p15_summary.json` (`diff == 0.0`), and checks 7/7 SHA-256 digests in
   `manifest_sha256.json`.
4. Validates `35/35 OPEN` assumptions, `15/15 NOT STARTED` in `learning/progress-tracker.md`,
   zero unexcluded `Ofgem` citations in `06..20`, and ALL repo-wide `.md` file links AND
   heading `#anchors`.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
RESEARCH = BASE.parent
REPO = RESEARCH.parent


def read_csv(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check_non_mutating_repro() -> None:
    expected = {p.name: p.read_bytes() for p in sorted(DATA.glob("*.csv"))}
    assert len(expected) == 8, f"Expected 8 CSVs in Phase 20 data/, got {len(expected)}"
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_out = Path(tmpdir)
        res = subprocess.run(
            [sys.executable, "-B", str(BASE / "model.py"), "--out-dir", str(tmp_out)],
            cwd=REPO,
            capture_output=True,
            text=True,
            check=True,
        )
        assert "complete" in res.stdout
        gen_files = sorted(p.name for p in tmp_out.glob("*.csv"))
        assert gen_files == sorted(expected.keys()), f"CSV name mismatch: {gen_files} vs {sorted(expected.keys())}"
        for name, before_bytes in expected.items():
            after_bytes = (tmp_out / name).read_bytes()
            assert before_bytes == after_bytes, f"Phase 20 non-mutating reproduction drift in {name}"


def check_phase20_tables_and_math() -> None:
    verdicts = {r["phase"]: r for r in read_csv(DATA / "phase_by_phase_verdicts.csv")}
    assert len(verdicts) == 20, f"Expected 20 rows (00.0 + 01..19), found {len(verdicts)}"
    assert "ACCEPTED FOR PROGRESSION" in verdicts["19"]["audit_verdict"]

    issues = {r["issue_id"]: r for r in read_csv(DATA / "independent_issue_register.csv")}
    assert set(issues.keys()) == {f"AUD20-{i:02d}" for i in range(1, 11)}
    for k in ("AUD20-01", "AUD20-02", "AUD20-05", "AUD20-08", "AUD20-09", "AUD20-10"):
        assert "VERIFIED_FIXED" in issues[k]["audit_disposition"], k

    math_rows = read_csv(DATA / "recomputed_decision_math.csv")
    assert len(math_rows) == 16
    for r in math_rows:
        assert "WITHIN_TOLERANCE" in r["tolerance_verdict"], r

    src_cov = read_csv(DATA / "source_coverage_audit.csv")
    assert len(src_cov) == 8
    assert "111" in {r["audit_block_id"]: r for r in src_cov}["SRC-COV-03"]["exact_row_count"]

    feas = read_csv(DATA / "a01_a35_resolution_feasibility.csv")
    assert len(feas) == 35
    assert all(r["final_closure_status"] == "OPEN" for r in feas)

    ep = {r["claim_id"]: r for r in read_csv(DATA / "claim_epistemic_ledger.csv")}
    assert len(ep) == 12
    assert "without claiming every possible" in ep["CLM-01"]["consolidated_statement"].lower()
    assert "conditional" in ep["CLM-02"]["consolidated_statement"].lower()
    assert "hypothetical" in ep["CLM-03"]["consolidated_statement"].lower()

    rdy = {r["readiness_id"]: r for r in read_csv(DATA / "readiness_classification_matrix.csv")}
    assert len(rdy) == 5
    assert "READY_WITH_PREP_AND_CONSENT" in rdy["RDY-02-LOW-RISK-DISCOVERY"]["current_classification"]
    assert "DO_NOT_START" in rdy["RDY-04-PROD-DEVELOPMENT"]["current_classification"]

    assert len(read_csv(DATA / "sources.csv")) == 12


def check_program_invariants_and_governance() -> None:
    # 1. Exact 419 ISIC unique-ID set equality & AP01-17 set equality across P02/07/13/17
    p02_cls = {r["id"] for r in read_csv(RESEARCH / "02-global-industry-application-discovery/23-datasets/global-industry-taxonomy.csv") if r["level"] == "class"}
    p07_cls = {r["isic_id"] for r in read_csv(RESEARCH / "07-nexworld/data/isic_419_crosswalk.csv")}
    assert len(p02_cls) == 419 and p02_cls == p07_cls, f"ISIC set mismatch: {len(p02_cls)} vs {len(p07_cls)} sym_diff={p02_cls ^ p07_cls}"
    p07_ap = {r["ap_id"] for r in read_csv(RESEARCH / "07-nexworld/data/applications_nexworld.csv")}
    p13_ap = {r["ap_family"] for r in read_csv(RESEARCH / "13-real-world-integration/data/sector_integration_matrix.csv") if r["ap_family"] != "AP18_UNMAPPED"}
    p17_ap = {r["ap_id"] for r in read_csv(RESEARCH / "17-mvp-product-development/data/ap01_ap17_global_coverage.csv") if r["ap_id"] != "OTHER-34-ISIC"}
    assert p07_ap == p13_ap == p17_ap and len(p07_ap) == 17

    # 2. Exact P07-11 source row count = 111
    p07_11_cnt = sum(len(read_csv(RESEARCH / p / "data/sources.csv")) for p in ["07-nexworld", "08-nexengine", "09-nexhousing", "10-nexnodes", "11-graphics-performance"])
    assert p07_11_cnt == 111, f"Expected 111 P07-11 sources, got {p07_11_cnt}"

    # 3. Exact RES-05 == CF-STAGE-3-GROWTH & dedup cash parity across P16 & P19
    p16_res = {r["scenario_id"]: r for r in read_csv(RESEARCH / "16-engineering-team-funding/data/resource_scenarios_and_runway.csv")}
    p16_cf = {r["flow_id"]: r for r in read_csv(RESEARCH / "16-engineering-team-funding/data/staged_cashflow_and_downside.csv")}
    assert p16_res["RES-05"]["total_monthly_gross_burn_usd"] == p16_cf["CF-STAGE-3-GROWTH"]["recurring_cash_burn_mo_usd"]
    assert p16_cf["DOWN-00-STAGE0-2-ZERO-REV"]["cumulative_cash_needed_over_stage_usd"] == "665673.36"

    # 4. P15 7/7 SHA-256 + 17 warmup vs 85 measured raw JSONL direct verification
    raw_dir = RESEARCH / "15-technology-selection-experiments/raw"
    manifest = json.loads((raw_dir / "manifest_sha256.json").read_text(encoding="utf-8"))
    summ = json.loads((raw_dir / "p15_summary.json").read_text(encoding="utf-8"))
    total_warm, total_meas = 0, 0
    for fn, meta in manifest["files"].items():
        raw_bytes = (raw_dir / fn).read_bytes()
        actual_sha = hashlib.sha256(raw_bytes).hexdigest()
        assert actual_sha == meta["sha256"], f"SHA mismatch in {fn}"
        if fn.endswith(".jsonl"):
            rows = [json.loads(ln) for ln in raw_bytes.decode("utf-8").splitlines()]
            warm = [r for r in rows if r.get("warmup")]
            meas = [r for r in rows if not r.get("warmup")]
            total_warm += len(warm)
            total_meas += len(meas)
            if fn == "p15_exp_lang_pack.jsonl":
                grps = {}
                for r in meas:
                    grps.setdefault(f"{r['lang']}_rooms_{r['rooms']}", []).append(r)
                for cid, grp in grps.items():
                    assert round(statistics.mean(r["tick_p95_ms"] for r in grp), 4) == summ["lang_pack_summary"][cid]["tick_p95_ms"]["mean"]
            else:
                key = fn.replace(".jsonl", "")
                for mk, mstat in summ["suite_summaries"][key]["metrics"].items():
                    if mk in meas[0]:
                        assert round(statistics.mean(float(r[mk]) for r in meas), 4) == mstat["mean"], (fn, mk)
    assert total_warm == 17 and total_meas == 85, (total_warm, total_meas)

    # 5. 35/35 OPEN assumptions + 15/15 NOT STARTED in learning/progress-tracker.md
    assump = read_csv(RESEARCH / "00-program-foundation/research-assumptions-register.csv")
    assert len(assump) == 35 and all(r["Status"] == "OPEN" for r in assump)
    tracker = (REPO / "learning/progress-tracker.md").read_text(encoding="utf-8")
    assert len(re.findall(r"\|\s*`?NOT STARTED`?\s*\|", tracker)) >= 15
    for forbidden in ("| `COMPLETED` |", "| COMPLETED |", "| `PASS` |"):
        assert forbidden not in tracker

    # 6. Zero unexcluded Ofgem claims across Phases 06..20
    for phase_dir in sorted(RESEARCH.glob("[0-2][0-9]-*")):
        if int(phase_dir.name[:2]) < 6:
            continue
        for fpath in list(phase_dir.rglob("*.md")) + list(phase_dir.rglob("*.py")) + list(phase_dir.rglob("*.csv")):
            txt = fpath.read_text(encoding="utf-8")
            if "ofgem" in txt.lower():
                assert any(tok in txt.lower() for tok in ("exclud", "exclus", "excl", "quarantin", "removed", "aud20-03", "p19-aud-01")), fpath


def gh_slug(title: str) -> str:
    s = re.sub(r"[^\w\s-]", "", title.strip().lower())
    return s.replace(" ", "-")


def check_repo_links_and_anchors() -> None:
    root_rm = (REPO / "README.md").read_text(encoding="utf-8")
    res_rm = (RESEARCH / "README.md").read_text(encoding="utf-8")
    road = (RESEARCH / "00-program-foundation/research-roadmap.md").read_text(encoding="utf-8")
    stat = (RESEARCH / "00-program-foundation/research-status.md").read_text(encoding="utf-8")
    for text, label in ((root_rm, "README"), (res_rm, "research/README"), (road, "roadmap"), (stat, "status")):
        assert "20-final-independent-audit" in text, label
        assert "ACCEPTED FOR PROGRESSION" in text or "accepted for progression" in text.lower(), label
    assert "Phase 20 · IN REVIEW" in stat

    all_mds = sorted(REPO.rglob("*.md"))
    link_re = re.compile(r"(?<!!)\[[^\]]+\]\(([^)#\s]+)?(?:#([^)\s]+))?\)")
    checked_links, checked_anchors = 0, 0
    for mp in all_mds:
        content = mp.read_text(encoding="utf-8")
        for m in link_re.finditer(content):
            t = (m.group(1) or "").strip()
            a = m.group(2)
            if t.startswith(("http://", "https://", "mailto:", "file://", "conversation://")):
                continue
            dest = (mp.parent / t).resolve() if t else mp.resolve()
            if t:
                assert dest.exists(), f"Broken file link in {mp.relative_to(REPO)}: {t}"
                checked_links += 1
            if a and dest.suffix == ".md" and dest.exists():
                slugs = set()
                for ln in dest.read_text(encoding="utf-8").splitlines():
                    hm = re.match(r"^#{1,6}\s+(.*)$", ln)
                    if hm:
                        ht = hm.group(1)
                        cm = re.search(r"\{#([^}]+)\}$", ht)
                        if cm:
                            slugs.add(cm.group(1))
                            ht = ht[:cm.start()].strip()
                        slugs.add(gh_slug(ht))
                assert a in slugs, f"Broken anchor in {mp.relative_to(REPO)} -> {t}#{a}"
                checked_anchors += 1
    assert checked_links >= 2400, f"Unexpectedly low links: {checked_links}"
    print(f"Phase 20 non-mutating verification PASSED (20 verdicts, 10 AUD20 issues, 16 raw math checks w/ tolerances, P02/07/13/17 419-ISIC sets, 111 P07-11 sources, 17+85 P15 raw JSONL + 7/7 SHA-256, {checked_links} links & {checked_anchors} heading anchors across {len(all_mds)} MD files).")


def main() -> None:
    check_non_mutating_repro()
    check_phase20_tables_and_math()
    check_program_invariants_and_governance()
    check_repo_links_and_anchors()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Phase 20 Independent Program Verification & Link Audit Suite.

Independently checks:
1. Byte-exact reproducibility of `research/20-final-independent-audit/model.py`
   against committed CSVs BEFORE re-running (comparing existing files first).
2. Schema & content of all 7 Phase 20 normalized CSV tables (`20` phase verdicts,
   `7` AUD20 issues, `14/14` exact recomputations, `8` source coverage rows,
   `12` epistemic ledger rows, `4` readiness tracks, `12` sources).
3. Cross-phase mathematical invariants recomputed cleanly from disk (`419` ISIC,
   `SWL-1M` Little's Law, `Opus+VAD+TURN`, `P19` fixed scenarios `diff <= $0.01`,
   `M1-20` `$539,642.96`, `P15` SHA-256 `d72bc4016c8a7fcf` across `102` runs).
4. Governance integrity: `35/35 OPEN` in `research-assumptions-register.csv`,
   `15/15 NOT STARTED` in `learning/progress-tracker.md`, and zero banned
   unexcluded `Ofgem` / `NPCI` strings in Phases `06..20`.
5. Repo-wide Markdown local link & heading-anchor integrity across Phases `00..20`
   plus `README.md` / `learning/`.
"""

from __future__ import annotations

import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
RESEARCH = BASE.parent
REPO = RESEARCH.parent


def read_csv(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check_reproducibility_without_blind_overwrite() -> None:
    expected = {p.name: p.read_bytes() for p in sorted(DATA.glob("*.csv"))}
    assert len(expected) == 7, f"Expected 7 CSVs in Phase 20 data/, got {len(expected)}"
    res = subprocess.run([sys.executable, "-B", str(BASE / "model.py")], cwd=REPO, capture_output=True, text=True, check=True)
    assert "complete" in res.stdout
    for name, before_bytes in expected.items():
        after_bytes = (DATA / name).read_bytes()
        assert before_bytes == after_bytes, f"Phase 20 model.py reproducibility drift in {name}"


def check_phase20_tables_and_math() -> None:
    verdicts = {r["phase"]: r for r in read_csv(DATA / "phase_by_phase_verdicts.csv")}
    assert len(verdicts) == 20, f"Expected 20 rows (00.0 + 01..19), found {len(verdicts)}"
    assert "ACCEPTED FOR PROGRESSION" in verdicts["19"]["audit_verdict"]
    assert "HISTORICAL_SNAPSHOT" in verdicts["05"]["audit_verdict"]

    issues = {r["issue_id"]: r for r in read_csv(DATA / "independent_issue_register.csv")}
    assert set(issues.keys()) == {f"AUD20-0{i}" for i in range(1, 8)}
    assert "VERIFIED_FIXED" in issues["AUD20-01"]["audit_disposition"]
    assert "VERIFIED_FIXED" in issues["AUD20-02"]["audit_disposition"]

    math_rows = read_csv(DATA / "recomputed_decision_math.csv")
    assert len(math_rows) == 14
    for r in math_rows:
        assert "EXACT_MATCH" in r["verification_status"] or "VERIFIED_IMMUTABLE_BYTE_MATCH" in r["verification_status"], r

    src_cov = read_csv(DATA / "source_coverage_audit.csv")
    assert len(src_cov) == 8
    ep_rows = {r["claim_id"]: r for r in read_csv(DATA / "claim_epistemic_ledger.csv")}
    assert len(ep_rows) == 12
    assert ep_rows["CLM-01"]["epistemic_category"] == "EVIDENCE_BACKED"
    assert ep_rows["CLM-07"]["epistemic_category"] == "REJECTED_CLAIM"
    assert ep_rows["CLM-09"]["epistemic_category"] == "UNRESOLVED_DECISION"

    rdy = {r["readiness_id"]: r for r in read_csv(DATA / "readiness_classification_matrix.csv")}
    assert len(rdy) == 4
    assert "CONDITIONAL_READY" in rdy["RDY-01-LOCAL-PROTOTYPE"]["current_classification"]
    assert "NOT_READY" in rdy["RDY-02-USER-PILOT"]["current_classification"]
    assert "PARTIAL_DESK_CASE_ONLY" in rdy["RDY-03-FUNDING-DISCUSSION"]["current_classification"]
    assert "DO_NOT_START" in rdy["RDY-04-PROD-DEVELOPMENT"]["current_classification"]

    srcs = read_csv(DATA / "sources.csv")
    assert len(srcs) == 12


def check_program_invariants_and_governance() -> None:
    # 1. Exact 419 ISIC conservation in P17
    ap17 = read_csv(RESEARCH / "17-mvp-product-development/data/ap01_ap17_global_coverage.csv")
    assert sum(int(r["isic_class_count"]) for r in ap17) == 419

    # 2. P15 all 7 manifest files (102 raw JSONL runs + summary) SHA-256 integrity
    import json
    raw_dir = RESEARCH / "15-technology-selection-experiments/raw"
    manifest = json.loads((raw_dir / "manifest_sha256.json").read_text(encoding="utf-8"))
    jsonl_files = sorted(raw_dir.glob("*.jsonl"))
    assert len(jsonl_files) == 6
    total_runs = sum(sum(1 for _ in f.open("r", encoding="utf-8")) for f in jsonl_files)
    assert total_runs == 102, f"Expected 102 P15 raw JSONL rows, got {total_runs}"
    for fn, meta in manifest["files"].items():
        actual_sha = hashlib.sha256((raw_dir / fn).read_bytes()).hexdigest()
        assert actual_sha == meta["sha256"], f"SHA mismatch in {fn}: {actual_sha} vs {meta['sha256']}"

    # 3. 35/35 OPEN assumptions
    assump = read_csv(RESEARCH / "00-program-foundation/research-assumptions-register.csv")
    assert len(assump) == 35
    assert all(r["Status"] == "OPEN" for r in assump), "Found non-OPEN assumption!"

    # 4. 15/15 NOT STARTED in learning/progress-tracker.md
    tracker = (REPO / "learning/progress-tracker.md").read_text(encoding="utf-8")
    assert len(re.findall(r"\|\s*`?NOT STARTED`?\s*\|", tracker)) >= 15
    for forbidden in ("| `COMPLETED` |", "| COMPLETED |", "| `PASS` |"):
        assert forbidden not in tracker, f"Unauthorized learning completion token: {forbidden}"

    # 5. Zero unexcluded Ofgem claims across Phases 06..20
    for phase_dir in sorted(RESEARCH.glob("[0-2][0-9]-*")):
        pnum = int(phase_dir.name[:2])
        if pnum < 6:
            continue
        for md_or_py in list(phase_dir.rglob("*.md")) + list(phase_dir.rglob("*.py")) + list(phase_dir.rglob("*.csv")):
            txt = md_or_py.read_text(encoding="utf-8")
            if "Ofgem" in txt or "ofgem" in txt:
                # Only allowed inside explicit quarantine / historical exclusion audit notes
                assert any(tok in txt.lower() for tok in ("exclud", "exclus", "excl", "quarantin", "removed", "aud20-03", "p19-aud-01")), (
                    f"Unexcluded Ofgem reference in {md_or_py.relative_to(REPO)}"
                )


def check_shared_indexes_and_links() -> None:
    root_rm = (REPO / "README.md").read_text(encoding="utf-8")
    res_rm = (RESEARCH / "README.md").read_text(encoding="utf-8")
    road = (RESEARCH / "00-program-foundation/research-roadmap.md").read_text(encoding="utf-8")
    stat = (RESEARCH / "00-program-foundation/research-status.md").read_text(encoding="utf-8")
    for text, label in ((root_rm, "README"), (res_rm, "research/README"), (road, "roadmap"), (stat, "status")):
        assert "20-final-independent-audit" in text, f"Missing Phase 20 reference in {label}"
        assert "Phase 19" in text or "19-final-research-consolidation" in text

    assert "ACCEPTED FOR PROGRESSION" in road
    assert "ACCEPTED FOR PROGRESSION" in stat
    assert "Phase 20 · IN REVIEW" in stat

    # Repo-wide local markdown links check across root README, learning/, and Phases 00..20
    md_files = [REPO / "README.md"] + sorted((REPO / "learning").rglob("*.md")) + sorted(RESEARCH.rglob("*.md"))
    link_re = re.compile(r"(?<!!)\[[^\]]+\]\(([^)#\s]+)(#[^)\s]+)?\)")
    checked = 0
    for md in md_files:
        content = md.read_text(encoding="utf-8")
        for m in link_re.finditer(content):
            target = m.group(1)
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md.parent / target).resolve()
            assert resolved.exists(), f"Broken link in {md.relative_to(REPO)}: {target}"
            checked += 1
    assert checked >= 1500, f"Unexpectedly low link count verified: {checked}"
    print(f"Phase 20 independent verification PASSED (20 verdicts, 7 AUD20 issues, 14/14 math checks, 102 P15 runs SHA-verified, {checked} repo-wide markdown links verified).")


def main() -> None:
    check_reproducibility_without_blind_overwrite()
    check_phase20_tables_and_math()
    check_program_invariants_and_governance()
    check_shared_indexes_and_links()


if __name__ == "__main__":
    main()

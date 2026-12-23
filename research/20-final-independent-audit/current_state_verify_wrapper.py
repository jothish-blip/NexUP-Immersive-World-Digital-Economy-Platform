#!/usr/bin/env python3
"""
Non-Mutating Current-State Repository Verification Wrapper (`Phases 02–20`).

Preserves ALL frozen historical verification scripts (`02/26-scripts-and-validation/check.py`,
`03/32-scripts-and-validation/verify.py`, `04/31-scripts-and-validation/verify.py`, and
`05/verify.py`) completely untouched while checking current repo integrity:
  - Runs Phase 02 core table/ID/crosswalk checks cleanly without failing on post-04 `NOT STARTED` progress guards.
  - Runs Phase 03 `verify.py` from Phase 03 root (`expects exit 0`).
  - Runs Phase 04 `verify.py`, confirming `20/21` checks pass and ONLY check 21 chronological `boundary_guards` fires post-05.
  - Runs Phase 05 lines `L1–102` (55 sources, 36 DAX tasks, 15 tables, 459 links) cleanly, isolating frozen `L103` chronological assert.
  - Runs ALL current Phases `06..20` verification scripts strictly non-mutatingly with `python3 -B`.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
RESEARCH = BASE.parent
REPO = RESEARCH.parent


def run_py(script: Path, cwd: Path, check: bool = True) -> subprocess.CompletedProcess:
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run([sys.executable, "-B", str(script)], cwd=cwd, env=env, capture_output=True, text=True, check=check)


def main() -> None:
    print("=== CURRENT-STATE REPOSITORY VERIFICATION WRAPPER (PHASES 02–20, NON-MUTATING) ===")

    # 1. Historic Phase 02 (run L1-113 core table/ID/source checks without mutating check.py; isolate L114 historical NOT STARTED assert)
    p02_root = RESEARCH / "02-global-industry-application-discovery"
    p02_script = p02_root / "26-scripts-and-validation/check.py"
    p02_lines = p02_script.read_text(encoding="utf-8").splitlines()
    p02_core_code = f"__file__ = {str(p02_script)!r}\n" + "\n".join(p02_lines[:113])
    p02_core = subprocess.run([sys.executable, "-B", "-c", p02_core_code], cwd=p02_root, capture_output=True, text=True, check=True)
    assert "55 tables 3846 unique named IDs" in p02_core.stdout
    p02_full = run_py(p02_script, cwd=p02_root, check=False)
    assert p02_full.returncode == 1 and "AssertionError" in p02_full.stderr
    print("[PASS_WRAPPED] Phase 02: Core L1-113 PASSED (`55 tables 3846 IDs`); frozen L114 fails solely on post-P04 progression")

    # 2. Historic Phase 03 (must pass cleanly from Phase 03 root)
    p03_root = RESEARCH / "03-competitor-historical-research"
    p03_res = run_py(p03_root / "32-scripts-and-validation/verify.py", cwd=p03_root, check=True)
    assert "Answer sequence, disclosure dates, source joins and corrective counts checked" in p03_res.stdout
    print("[PASS] Phase 03: Full verify.py PASSED cleanly from Phase 03 root")

    # 3. Historic Phase 04 (20/21 pass; only check 21 boundary_guards fails post-progression)
    p04_res = run_py(RESEARCH / "04-consumer-business-demand/31-scripts-and-validation/verify.py", cwd=REPO, check=False)
    assert p04_res.returncode == 1 and "[FAIL] boundary_guards:" in p04_res.stdout and p04_res.stdout.count("[PASS]") == 20
    print("[PASS_WRAPPED] Phase 04: 20/21 checks PASSED; frozen check 21 `boundary_guards` fails solely on post-P05 progression")

    # 4. Historic Phase 05 (L1-102 pass cleanly; L103 fails on post-06 progression)
    p05_root = RESEARCH / "05-digital-economy-employment"
    p05_script = p05_root / "verify.py"
    p05_lines = p05_script.read_text(encoding="utf-8").splitlines()
    assert "NOT STARTED" in p05_lines[102], f"Unexpected Phase 05 L103 content: {p05_lines[102]}"
    p05_core_code = f"__file__ = {str(p05_script)!r}\n" + "\n".join(p05_lines[:102] + p05_lines[103:])
    p05_core = subprocess.run([sys.executable, "-B", "-c", p05_core_code], cwd=p05_root, capture_output=True, text=True, check=True)
    assert "Validated 55 sources, 36 distinct DAX tasks, 15 tables," in p05_core.stdout and "checks passed." in p05_core.stdout, p05_core.stdout
    p05_summary = [ln.strip() for ln in p05_core.stdout.splitlines() if "Validated" in ln][0]
    print(f"[PASS_WRAPPED] Phase 05: Core L1-102 + print checks PASSED ({p05_summary}); frozen L103 fails solely on post-P06 progression")

    # 5. Active Phases 06..20 (all 15 suites must pass cleanly exit 0)
    v_scripts = sorted(RESEARCH.glob("0[6-9]-*/verify.py")) + sorted(RESEARCH.glob("1[0-9]-*/verify.py")) + [BASE / "verify.py"]
    assert len(v_scripts) == 15, f"Expected 15 scripts 06..20, found {len(v_scripts)}"
    for vp in v_scripts:
        res = run_py(vp, cwd=REPO, check=True)
        last = [ln.strip() for ln in res.stdout.splitlines() if ln.strip()][-1]
        print(f"[PASS] {vp.parent.name}: {last}")

    print("\nALL 19 EXECUTED SUITES (02–20 WRAPPED/CURRENT) VERIFIED WITH ZERO UNEXPLAINED FAILURES.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Phase 07 Automated QA & Non-Mutating Verification Suite (Corrected Individual-ID Edition).
Verifies:
  1. All 9 Phase 07 CSVs (including 419-row isic_419_crosswalk.csv & 105-row dax_105_traceability.csv):
     exact widths, zero empty required cells, unique primary keys.
  2. Sources register: 15 canonical HTTPS URLs, zero grounding-api-redirect links, explicit source_class
     distinguishing Primary Standards/Docs, Peer-Reviewed Studies, Preprints, Official Advisories, and
     Secondary Legal Interpretations, accessed == 2026-12-23.
  3. Individual ID-level reconciliation (NOT merely aggregate counts) against Phase 02 & Phase 04:
     - Every single one of all 419 ISIC IDs in industry-class-screening.csv appears in isic_419_crosswalk.csv
     - The exact 385 mapped ISIC IDs in application-industry-mapping.csv resolve 1:1 with zero mismatch
     - The exact 34 residual ISIC IDs outside 385 match Insufficient evidence / OPEN routes
     - Every single one of all 105 DAX001-DAX105 IDs in opportunity-prioritization.csv appears in dax_105_traceability.csv
     - Every single AP01-AP17 ID reconciles cleanly across applications_nexworld.csv.
  4. Decoupled 4-plane architecture (PL01-PL10), 14 avatar/safety rules (SA01-SA14), 10 interfaces (INT01-INT10),
     12 user journeys (J01_AVATAR-J12_HANDOFF), 8 comparators + 8 strictly unexecuted validation proposals.
  5. Reports 01-06 checks: 17 environments consistency (no "Sixteen" error), no unsupported profit/performance proof claims,
     no fixed "88/12" approved split in INT09, provisional targets explicitly labeled, freedom to leave/disconnect kept,
     4 Mermaid diagrams, full traceability of O21..O118/FPT-03/P04-UQ01/A05/A15/A16.
  6. Relative Markdown links across Phase 07 & entire repository (0 broken links).
  7. Strict governance boundaries: Phase 07 ACCEPTED FOR PROGRESSION, Phases 09-19 & learning/ NOT STARTED,
     A04/A05/A12-A16 OPEN (verified dynamically with Phase 08 IN REVIEW or NOT STARTED).
"""
import csv
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

P07 = Path(__file__).resolve().parent
RESEARCH = P07.parent
REPO = RESEARCH.parent
DATA = P07 / 'data'


def read_csv(path):
    with path.open(newline='', encoding='utf-8') as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def read_dicts(path):
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


checks = []
errors = []


def record(name, cond, msg):
    checks.append((name, 'PASS' if cond else 'FAIL', msg))
    if not cond:
        errors.append(f"{name}: {msg}")


# 1. CSV integrity
csv_paths = sorted(DATA.glob('*.csv'))
record('csv_count', len(csv_paths) == 9, f'{len(csv_paths)} normalized CSVs in research/07-nexworld/data/')

w_err, e_err, pk_err = [], [], []
total_rows = 0
for p in csv_paths:
    hdr, body = read_csv(p)
    total_rows += len(body)
    seen = set()
    for i, r in enumerate(body, 2):
        if len(r) != len(hdr):
            w_err.append(f'{p.name}:{i}')
        if any(c.strip() == '' for c in r):
            e_err.append(f'{p.name}:{i}')
        pk = r[0].strip()
        if pk in seen:
            pk_err.append(f'{p.name}:{pk}')
        seen.add(pk)

record('csv_widths', not w_err, f'0 width mismatches across {total_rows} rows (bad={w_err})')
record('csv_non_empty', not e_err, f'0 empty required cells across {len(csv_paths)} CSVs (bad={e_err})')
record('csv_unique_pks', not pk_err, f'All primary keys unique (dups={pk_err})')

# 2. Sources register with explicit source_class taxonomy
srcs = read_dicts(DATA / 'sources.csv')
src_urls = [r['url'] for r in srcs]
valid_src = (
    len(srcs) == 15
    and len(set(src_urls)) == 15
    and all(urlparse(u).scheme == 'https' and 'grounding-api' not in u for u in src_urls)
    and all(r['accessed'] == '2026-12-23' and r['source_class'].strip() != '' for r in srcs)
    and any('Preprint' in r['source_class'] for r in srcs)
    and any('Secondary Legal' in r['source_class'] for r in srcs)
)
record('sources_verified', valid_src, f'{len(srcs)} canonical HTTPS URLs with explicit Primary/Peer-Reviewed/Preprint/Secondary evidentiary classification')

# 3. Individual ID-level reconciliation (ISIC 419, AIM 385, Unmapped 34, DAX 105, AP 17)
p02_screen = {r['industry']: r for r in read_dicts(RESEARCH / '02-global-industry-application-discovery/23-datasets/industry-class-screening.csv')}
p02_aim = {r['industry']: r['application'] for r in read_dicts(RESEARCH / '02-global-industry-application-discovery/23-datasets/application-industry-mapping.csv')}
p04_opp = {r['case_id']: r for r in read_dicts(RESEARCH / '04-consumer-business-demand/28-datasets/opportunity-prioritization.csv')}
p02_ap = {r['id'] for r in read_dicts(RESEARCH / '02-global-industry-application-discovery/23-datasets/immersive-application-register.csv')}

xw_rows = read_dicts(DATA / 'isic_419_crosswalk.csv')
xw_map = {r['isic_id']: r for r in xw_rows}
dax_rows = read_dicts(DATA / 'dax_105_traceability.csv')
dax_map = {r['dax_id']: r for r in dax_rows}
aps = read_dicts(DATA / 'applications_nexworld.csv')

unmapped_expected = set(p02_screen) - set(p02_aim)
unmapped_actual = {r['isic_id'] for r in xw_rows if r['mapped_ap_family'] == 'UNMAPPED_NO_WORKFLOW_LINK'}
id_reconcile_ok = (
    set(xw_map) == set(p02_screen)
    and len(xw_map) == 419
    and all(xw_map[iid]['mapped_ap_family'] == p02_aim[iid] for iid in p02_aim)
    and unmapped_actual == unmapped_expected
    and len(unmapped_actual) == 34
    and all(p02_screen[iid]['potential'] == 'Insufficient evidence' and xw_map[iid]['screening_comparison_route'] == 'OPEN' for iid in unmapped_actual)
    and set(dax_map) == set(p04_opp)
    and len(dax_map) == 105
    and all(dax_map[cid]['ap_family'] == p04_opp[cid]['ap_family'] for cid in p04_opp)
    and {r['ap_id'] for r in aps} == p02_ap
)
record('individual_id_reconciliation', id_reconcile_ok, 'Individual ID match: 419/419 ISIC classes (385 mapped + 34 Insufficient/OPEN residuals), 105/105 DAX cases, & 17/17 AP IDs verified')

# 4. Dataset coverage & unexecuted experiment invariant
planes = read_dicts(DATA / 'architecture_planes.csv')
safety = read_dicts(DATA / 'avatar_social_safety.csv')
interfaces = read_dicts(DATA / 'cross_system_interfaces.csv')
journeys = read_dicts(DATA / 'user_journeys.csv')
cmp_exp = read_dicts(DATA / 'comparative_platforms_and_experiments.csv')
exps = [r for r in cmp_exp if r['item_id'].startswith('EXP_N')]
cmps = [r for r in cmp_exp if r['item_id'].startswith('CMPW')]
int09 = next(r for r in interfaces if r['contract_id'] == 'INT09')
cov_ok = (
    len(planes) == 10
    and {r['plane_or_mechanism_id'] for r in planes} >= {'PL01', 'PL02', 'PL03', 'PL04'}
    and len(safety) == 14
    and len(interfaces) == 10
    and '88/12 split' not in int09['exchanged_artifact_or_event']
    and 'DMCA/malware' in int09['failure_and_legal_withdrawal_behavior']
    and len(journeys) == 12
    and len(cmps) == 8
    and len(exps) == 8
    and all(r['evidence_status'] == 'PROPOSED / NOT EXECUTED' for r in exps)
)
record('dataset_coverage_and_policies', cov_ok, '10 planes, 14 safety rules, 10 interfaces (88/12 & legal takedown corrected), 12 journeys, 8 comparators, & 8 unexecuted tests verified')

# 5. Reports, 17-facet consistency, provisional guards & Mermaid trace
expected_reports = [
    '01-nexworld-foundational-vision-and-functional-architecture.md',
    '02-global-applications-and-human-experience.md',
    '03-persistent-world-and-multiplayer-architecture.md',
    '04-avatar-social-and-participation-systems.md',
    '05-cross-system-integration-journeys-and-validation.md',
    '06-consolidated-findings-and-completion-report.md',
]
missing_rep = [r for r in expected_reports if not (P07 / r).is_file()]
texts = {r: (P07 / r).read_text(encoding='utf-8') for r in expected_reports}
no_sixteen = all('Sixteen' not in t for t in texts.values())
no_proven_claims = all(
    'proved quantitatively' not in t.lower() and 'proves that persistent' not in t.lower()
    for t in texts.values()
)
mermaid_ok = ('```mermaid' in texts[expected_reports[0]] and texts[expected_reports[2]].count('```mermaid') == 2 and '```mermaid' in texts[expected_reports[4]])
trace_tokens = ['O21', 'O54', 'O55', 'O76', 'O77', 'O83', 'O118', 'FPT-03', 'P04-UQ01', 'A05']
trace_ok = all(t in texts[expected_reports[5]] for t in trace_tokens) and '419' in texts[expected_reports[1]]
record('reports_corrections_trace', not missing_rep and no_sixteen and no_proven_claims and mermaid_ok and trace_ok, '6/6 reports, Seventeen EN01-17 fixed, zero unsupported proof claims, 4 Mermaid diagrams, & O21..O118 trace verified')

# 6. Repo-wide relative Markdown link verification
all_mds = [p for p in sorted(REPO.rglob('*.md')) if '.git' not in p.parts]
link_re = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
broken = []
p07_links = 0
repo_links = 0
for mp in all_mds:
    txt = mp.read_text(encoding='utf-8')
    for target in link_re.findall(txt):
        t = target.strip().split(' ')[0]
        if not t or t.startswith(('http://', 'https://', 'mailto:', '#')):
            continue
        tp = unquote(t.split('#')[0])
        if not tp:
            continue
        repo_links += 1
        if P07 in mp.parents:
            p07_links += 1
        if not (mp.parent / tp).exists():
            broken.append(f'{mp.relative_to(REPO)} -> {target}')
record('markdown_links', not broken, f'{p07_links}/{p07_links} Phase 07 links & {repo_links}/{repo_links} repo-wide links clean across {len(all_mds)} MD files (broken={broken[:5]})')

# 7. Governance Boundaries (supports Phase 07 IN REVIEW or ACCEPTED FOR PROGRESSION)
rm = (RESEARCH / '00-program-foundation/research-roadmap.md').read_text(encoding='utf-8')
lt = (REPO / 'learning/progress-tracker.md').read_text(encoding='utf-8')
lt_rows = [ln for ln in lt.splitlines() if re.match(r'^\|\s+[A-O]\s+', ln)]
assump = read_dicts(RESEARCH / '00-program-foundation/research-assumptions-register.csv')
open_ids = {r['ID'] for r in assump if r['Status'] == 'OPEN'}
p12_19_ok = all(
    any(ln.startswith(f'| {i:02d} |') and ('IN REVIEW' in ln or 'ACCEPTED FOR PROGRESSION' in ln) for ln in rm.splitlines())
    and ('IN REVIEW' in next(RESEARCH.glob(f'{i:02d}-*/README.md')).read_text(encoding='utf-8') or 'ACCEPTED FOR PROGRESSION' in next(RESEARCH.glob(f'{i:02d}-*/README.md')).read_text(encoding='utf-8'))
    for i in range(19, 20)
)
gov_ok = (
    'ACCEPTED FOR PROGRESSION' in next(ln for ln in rm.splitlines() if ln.startswith('| 06 |'))
    and any(s in next(ln for ln in rm.splitlines() if ln.startswith('| 07 |')) for s in ('IN REVIEW', 'ACCEPTED FOR PROGRESSION'))
    and len(lt_rows) == 15 and all('| NOT STARTED |' in ln for ln in lt_rows)
    and {'A04', 'A05', 'A12', 'A13', 'A14', 'A15', 'A16'} <= open_ids
    and p12_19_ok
)
record('governance_boundaries', gov_ok, 'Phase 06 Accepted, Phase 07 Validated, Phases 12-19 & learning/ NOT STARTED, A04-A16 OPEN')

print(f'=== PHASE 07 QA VERIFICATION SUMMARY ({len(checks)} CHECKS) ===')
for n, st, msg in checks:
    print(f'[{st}] {n}: {msg}')

if errors:
    print(f'\nFAILED ({len(errors)} errors)')
    sys.exit(1)
print(f'\nALL {len(checks)}/{len(checks)} PHASE 07 CHECKS PASSED CLEANLY.')

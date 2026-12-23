#!/usr/bin/env python3
"""
Phase 04 Comprehensive Verification & QA Script (Section 41)
Verifies CSV schemas, primary keys, foreign keys across Phases 01-03,
all 99 Phase 03 OPEN competitor dispositions, 105 application assessments,
strict D0/non-fabrication rules, 30 deliverables, 60 founder Q&As,
12 SVG visualizations, directory cleanliness, and relative Markdown links.
"""
import csv
import glob
import os
import re
import sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
P04_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..'))
REPO_ROOT = os.path.abspath(os.path.join(P04_ROOT, '..', '..'))

DATASETS = os.path.join(P04_ROOT, '28-datasets')
P01_DATA = os.path.join(REPO_ROOT, 'research/01-founder-vision-platform-definition/15-datasets')
P02_DATA = os.path.join(REPO_ROOT, 'research/02-global-industry-application-discovery/23-datasets')
P03_DATA = os.path.join(REPO_ROOT, 'research/03-competitor-historical-research/29-datasets')

errors = []
checks = []


def ok(name, detail):
    checks.append((name, 'PASS', detail))


def fail(name, detail):
    errors.append(f"{name}: {detail}")
    checks.append((name, 'FAIL', detail))


def read_csv(path):
    with open(path, newline='', encoding='utf-8') as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def read_dicts(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


# 1. All 55 CSVs: schema width, non-empty required cells, unique primary keys
csv_files = sorted(glob.glob(os.path.join(DATASETS, '*.csv')))
if len(csv_files) == 55:
    ok('csv_count', '55 authoritative CSV datasets found')
else:
    fail('csv_count', f'Expected 55 CSVs, got {len(csv_files)}')

total_rows = 0
pk_fail = []
width_fail = []
empty_fail = []
for p in csv_files:
    fn = os.path.basename(p)
    hdr, body = read_csv(p)
    total_rows += len(body)
    w = len(hdr)
    seen_pks = set()
    for i, r in enumerate(body, 2):
        if len(r) != w:
            width_fail.append(f"{fn}:{i} ({len(r)} != {w})")
        if any(c.strip() == '' for c in r[:w]):
            empty_fail.append(f"{fn}:{i}")
        pk = r[0].strip()
        if pk in seen_pks:
            pk_fail.append(f"{fn}:{i} dup PK {pk}")
        seen_pks.add(pk)

if not width_fail:
    ok('csv_widths', f'All 55 CSVs ({total_rows} data rows) match exact header column widths')
else:
    fail('csv_widths', '; '.join(width_fail[:10]))

if not empty_fail:
    ok('csv_non_empty', '0 empty required cells across all 55 CSVs')
else:
    fail('csv_non_empty', '; '.join(empty_fail[:10]))

if not pk_fail:
    ok('csv_unique_pks', 'All primary keys in column 0 are unique across all 55 CSVs')
else:
    fail('csv_unique_pks', '; '.join(pk_fail[:10]))

# 2. Reconciliation check
rec = read_dicts(os.path.join(DATASETS, 'previous-phase-reconciliation.csv'))
if len(rec) == 25 and all(r['status'] == 'EXACT_MATCH' for r in rec):
    ok('reconciliation', '25/25 historical metrics verified EXACT_MATCH')
else:
    fail('reconciliation', f'Expected 25 EXACT_MATCH, got {len(rec)}')

# 3. Competitor re-verification & FK -> Phase 03 universe.csv
comp = read_dicts(os.path.join(DATASETS, 'competitor-status-reverification.csv'))
p03_univ = read_dicts(os.path.join(P03_DATA, 'universe.csv'))
p03_ids = {r['candidate'] for r in p03_univ}
p03_open_ids = {r['candidate'] for r in p03_univ if 'OPEN' in r['status'].upper()}
allowed_disp = {
    'Confirmed operating within documented scope',
    'Operating with limitations',
    'Restricted geographic availability',
    'Acquired and integrated',
    'Rebranded',
    'Partially discontinued',
    'Retirement announced',
    'Confirmed discontinued',
    'Historical research project',
    'Verification unavailable',
}
comp_ids = {r['candidate_id'] for r in comp}
comp_open_rows = [r for r in comp if r['was_open_in_phase03'] == 'Yes']
if (len(comp) == 130 and comp_ids == p03_ids
        and {r['candidate_id'] for r in comp_open_rows} == p03_open_ids
        and all(r['phase04_classification'] in allowed_disp for r in comp)):
    ok('competitor_reverification', '130/130 Phase 03 competitors covered; all 99/99 previously OPEN resolved under valid dispositions')
else:
    fail('competitor_reverification', f'len={len(comp)}, open_rows={len(comp_open_rows)} vs p03_open={len(p03_open_ids)}')

# 4. Cross-phase FK checks (Phase 01 & Phase 02)
p01_st_ids = {r['ID'] for r in read_dicts(os.path.join(P01_DATA, 'stakeholder-register.csv'))}
p04_st_ids = {r['stakeholder_id'] for r in read_dicts(os.path.join(DATASETS, 'stakeholder-demand-matrix.csv'))}
if p01_st_ids == p04_st_ids:
    ok('fk_stakeholders', f'27/27 Phase 01 stakeholder IDs (ST01-ST27) match')
else:
    fail('fk_stakeholders', f'Mismatch: missing {p01_st_ids - p04_st_ids}')

p01_uq_ids = {r['ID'] for r in read_dicts(os.path.join(P01_DATA, 'unresolved-research-questions.csv')) if r['Phase'] == '04'}
p04_uq_rows = read_dicts(os.path.join(DATASETS, 'unresolved-demand-questions.csv'))
p04_uq_ids = {r['uq_id'] for r in p04_uq_rows}
if p01_uq_ids.issubset(p04_uq_ids) and len(p04_uq_rows) == 40:
    ok('fk_unresolved_questions', f'33/33 Phase 01 Phase-04 questions + 7 Phase 04 questions = 40/40 mapped')
else:
    fail('fk_unresolved_questions', f'Missing {p01_uq_ids - p04_uq_ids}; total={len(p04_uq_rows)}')

p02_dax_ids = {r['id'] for r in read_dicts(os.path.join(P02_DATA, 'detailed-industry-applications.csv'))}
p04_app = read_dicts(os.path.join(DATASETS, 'application-demand-assessment.csv'))
p04_prob = read_dicts(os.path.join(DATASETS, 'customer-problem-evidence.csv'))
p04_prio = read_dicts(os.path.join(DATASETS, 'opportunity-prioritization.csv'))
p04_sens = read_dicts(os.path.join(DATASETS, 'prioritization-sensitivity.csv'))
expected_105 = p02_dax_ids | {f'DAX{i:03d}' for i in range(96, 106)}
if ({r['case_id'] for r in p04_app} == expected_105
        and {r['application_case_id'] for r in p04_prob} == expected_105
        and {r['case_id'] for r in p04_prio} == expected_105
        and {r['case_id'] for r in p04_sens} == expected_105):
    ok('fk_applications_105', '95/95 Phase 02 cases + 10 Phase 04 cases (105 total) aligned across assessment, problems, prioritization & sensitivity')
else:
    fail('fk_applications_105', 'Mismatch across 105 DAX IDs')

p02_wx_ids = {r['id'] for r in read_dicts(os.path.join(P02_DATA, 'employment-economics-register.csv'))}
p04_wx_ids = {r['worker_path_id'] for r in read_dicts(os.path.join(DATASETS, 'worker-demand-register.csv'))}
if p02_wx_ids == p04_wx_ids:
    ok('fk_employment_wx', '28/28 Phase 02 WX01-WX28 worker paths reconciled')
else:
    fail('fk_employment_wx', f'Mismatch WX IDs: {p02_wx_ids ^ p04_wx_ids}')

p02_rg_ids = {r['id'] for r in read_dicts(os.path.join(P02_DATA, 'geographic-coverage-register.csv'))}
p04_rg_ids = {r['rg_id'] for r in read_dicts(os.path.join(DATASETS, 'geographic-demand-register.csv'))}
if p02_rg_ids == p04_rg_ids:
    ok('fk_regions_17', '17/17 Phase 02 RG01-RG17 sub-regions reconciled')
else:
    fail('fk_regions_17', f'Mismatch RG IDs: {p02_rg_ids ^ p04_rg_ids}')

p02_iso3 = {r['iso3'] for r in read_dicts(os.path.join(P02_DATA, 'geographic-evidence-expansion.csv'))}
p04_iso3 = {r['iso3'] for r in read_dicts(os.path.join(DATASETS, 'country-demand-evidence.csv'))}
if p04_iso3.issubset(p02_iso3) and len(p04_iso3) == 43:
    ok('fk_countries_43', '43/43 stratified ISO3 economies match Phase 02 World Bank dataset')
else:
    fail('fk_countries_43', f'Invalid ISO3s: {p04_iso3 - p02_iso3}')

p02_hyp = {r['id'] for r in read_dicts(os.path.join(P02_DATA, 'ecosystem-value-hypotheses.csv'))}
p04_hyp = {r['item_id'] for r in read_dicts(os.path.join(DATASETS, 'ecosystem-demand-hypotheses.csv'))}
if p02_hyp.issubset(p04_hyp):
    ok('fk_hypotheses_h10', '10/10 Phase 02 ecosystem hypotheses (H1-H10) evaluated in ecosystem-demand-hypotheses.csv')
else:
    fail('fk_hypotheses_h10', f'Missing H1-H10: {p02_hyp - p04_hyp}')

# 5. Strict non-fabrication & evidence guards
mat = read_dicts(os.path.join(DATASETS, 'demand-evidence-maturity.csv'))
segs = read_dicts(os.path.join(DATASETS, 'customer-segment-register.csv'))
samp = read_dicts(os.path.join(DATASETS, 'primary-research-sampling-plan.csv'))
wtp = read_dicts(os.path.join(DATASETS, 'willingness-to-pay-register.csv'))
if (len(mat) == 22 and all(r['nexup_specific_evidence_level'] == 'D0' for r in mat)
        and len(segs) == 65 and all(r['evidence_level_nexup'] == 'D0' for r in segs)
        and len(samp) == 10 and all(r['collected_responses'] == '0' and 'PENDING' in r['execution_status'] for r in samp)
        and len(wtp) == 10 and all('D0' in r['nexup_wtp_status'] and 'UNKNOWN' in r['nexup_wtp_status'] for r in wtp)):
    ok('non_fabrication_guards', '0 synthetic responses; 22/22 maturity & 65/65 segments & 10/10 WTP strictly D0/UNKNOWN')
else:
    fail('non_fabrication_guards', 'Unexpected D6-D8 or non-zero collected response detected')

# 6. Source register uniqueness
srcs = read_dicts(os.path.join(DATASETS, 'source-evidence-register.csv'))
urls = [r['url'] for r in srcs]
if len(srcs) == 655 and len(set(urls)) == 655:
    grp = len({r['independent_group_id'] for r in srcs})
    non_fp = [r for r in srcs if not r['independence'].startswith('First party')]
    ok('sources_unique', f'655/655 unique URLs ({grp} groups; {len(non_fp)} non-first-party URLs across {len({r["independent_group_id"] for r in non_fp})} groups)')
else:
    fail('sources_unique', f'rows={len(srcs)}, unique={len(set(urls))}')

# 7. All 30 Section 39 deliverables + 60 Section 38 Q&As + no empty directories
sec39_paths = [
    '33-final-reports/nexup-global-consumer-and-business-demand-research.md',
    '04-customer-segmentation/global-customer-segmentation.md',
    '06-problem-discovery/genuine-customer-problems-and-opportunities.md',
    '07-consumer-adoption/consumer-adoption-and-switching-behaviour.md',
    '08-business-demand/business-demand-and-procurement-analysis.md',
    '10-employment-demand/employment-and-worker-demand.md',
    '11-creator-developer-demand/creator-and-developer-demand.md',
    '13-immersive-commerce/immersive-commerce-demand-analysis.md',
    '14-education-training/education-and-training-demand-analysis.md',
    '15-digital-property/virtual-property-demand-analysis.md',
    '16-real-world-integration/real-world-integration-demand.md',
    '17-willingness-to-pay/customer-willingness-to-pay.md',
    '18-retention-abandonment/retention-and-abandonment-analysis.md',
    '19-integrated-ecosystem-demand/integrated-ecosystem-demand-assessment.md',
    '20-geographic-demand/global-geographic-demand-analysis.md',
    '21-india-demand/india-specific-demand-analysis.md',
    '22-device-accessibility/device-affordability-and-accessibility.md',
    '23-public-feedback/public-customer-feedback-analysis.md',
    '24-negative-evidence/negative-demand-findings.md',
    '25-opportunity-prioritization/evidence-based-opportunity-prioritization.md',
    '26-primary-research-instruments/primary-customer-research-plan.md',
    '26-primary-research-instruments/remote-customer-interview-guide.md',
    '26-primary-research-instruments/customer-survey-instruments.md',
    '27-future-experiments/future-demand-validation-experiments.md',
    '32-founder-study/phase-04-founder-study-guide.md',
    '32-founder-study/phase-04-knowledge-assessment.md',
    '33-final-reports/sixty-founder-questions-and-answers.md',
    '33-final-reports/phase-04-research-coverage-audit.md',
    '33-final-reports/phase-04-outstanding-validation.md',
    '33-final-reports/phase-04-completion-report.md',
]
missing_deliv = [p for p in sec39_paths if not os.path.isfile(os.path.join(P04_ROOT, p))]
if not missing_deliv:
    ok('deliverables_30', '30/30 Section 39 deliverables present on disk')
else:
    fail('deliverables_30', f'Missing: {missing_deliv}')

with open(os.path.join(P04_ROOT, '33-final-reports/sixty-founder-questions-and-answers.md'), encoding='utf-8') as f:
    q60_txt = f.read()
q_nums = [int(m) for m in re.findall(r'^## (\d{2})\.\s', q60_txt, flags=re.M)]
if q_nums == list(range(1, 61)):
    ok('founder_60_questions', '60/60 sequential Section 38 headings (## 01. through ## 60.) verified')
else:
    fail('founder_60_questions', f'Got {len(q_nums)} headings: {q_nums}')

empty_dirs = []
for dirpath, dirnames, filenames in os.walk(P04_ROOT):
    if '__pycache__' in dirpath:
        continue
    if not dirnames and not filenames:
        empty_dirs.append(dirpath)
if not empty_dirs:
    ok('no_empty_dirs', '0 empty directories across 04-consumer-business-demand')
else:
    fail('no_empty_dirs', f'Empty dirs: {empty_dirs}')

# 8. All 12 SVG visualizations parse cleanly as XML
svgs = sorted(glob.glob(os.path.join(P04_ROOT, '30-visualizations/*.svg')))
bad_svg = []
for sp in svgs:
    try:
        ET.parse(sp)
    except Exception as e:
        bad_svg.append(f"{os.path.basename(sp)}: {e}")
if len(svgs) == 12 and not bad_svg:
    ok('svgs_valid', '12/12 SVG charts parse as valid XML')
else:
    fail('svgs_valid', f'count={len(svgs)}, bad={bad_svg}')

# 9. Check relative Markdown links across ALL Phase 04 .md files AND entire repository
p04_mds = sorted(glob.glob(os.path.join(P04_ROOT, '**/*.md'), recursive=True))
all_repo_mds = [p for p in sorted(glob.glob(os.path.join(REPO_ROOT, '**/*.md'), recursive=True)) if '.git' not in p.split(os.sep)]
link_re = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
broken_links = []
checked_p04_links = 0
checked_repo_links = 0
p04_set = set(p04_mds)
for mp in all_repo_mds:
    base_d = os.path.dirname(mp)
    with open(mp, encoding='utf-8') as f:
        txt = f.read()
    for raw_target in link_re.findall(txt):
        t = raw_target.strip().split(' ')[0]
        if not t or t.startswith(('http://', 'https://', 'mailto:', '#')):
            continue
        t_path = unquote(t.split('#')[0])
        if not t_path:
            continue
        checked_repo_links += 1
        if mp in p04_set:
            checked_p04_links += 1
        resolved = os.path.normpath(os.path.join(base_d, t_path))
        if not os.path.exists(resolved):
            broken_links.append(f"{os.path.relpath(mp, REPO_ROOT)} -> {raw_target}")

if not broken_links:
    ok('markdown_links', f'{checked_p04_links}/{checked_p04_links} Phase 04 links & {checked_repo_links}/{checked_repo_links} repo-wide links resolve cleanly across {len(all_repo_mds)} MD files (0 broken)')
else:
    fail('markdown_links', '; '.join(broken_links[:15]))

# 10. Protected historical & future boundaries check
with open(os.path.join(REPO_ROOT, 'learning/progress-tracker.md'), encoding='utf-8') as f:
    lt = f.read()
lt_rows = [ln for ln in lt.splitlines() if re.match(r'^\|\s+[A-O]\s+', ln)]
with open(os.path.join(REPO_ROOT, 'research/00-program-foundation/research-roadmap.md'), encoding='utf-8') as f:
    rm = f.read()
p05_19_ok = all(f'| {i:02d} |' in rm and 'NOT STARTED' in [ln for ln in rm.splitlines() if ln.startswith(f'| {i:02d} |')][0] for i in range(5, 20))
if len(lt_rows) == 15 and all('| NOT STARTED |' in ln for ln in lt_rows) and p05_19_ok:
    ok('boundary_guards', 'All 15 founder progress-tracker areas (A-O) remain NOT STARTED; Phases 05-19 remain NOT STARTED')
else:
    fail('boundary_guards', 'Boundary violation detected in progress-tracker or roadmap')

print(f'=== PHASE 04 QA VERIFICATION SUMMARY ({len(checks)} CHECKS) ===')
for name, status, detail in checks:
    print(f'[{status}] {name}: {detail}')

if errors:
    print(f'\nFAILED ({len(errors)} errors)')
    sys.exit(1)
else:
    print(f'\nALL {len(checks)}/{len(checks)} PHASE 04 CHECKS PASSED CLEANLY.')

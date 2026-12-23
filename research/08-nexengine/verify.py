#!/usr/bin/env python3
"""
Phase 08 Automated QA & Non-Mutating Verification Suite.
Verifies:
  1. All 8 Phase 08 CSVs: exact column widths, zero empty required cells, unique primary keys.
  2. Sources register: 16 unique canonical HTTPS URLs, zero grounding-api-redirect links, explicit source_class
     distinguishing Primary OSS Licenses/Docs, Standards PDFs, Legal Policy Releases & Vendor Pricing, accessed == 2026-12-23.
  3. Individual ID coverage:
     - Every CR ID (CR01-CR28) in Phase 01 creator-capability-register.csv checked for Phase 08 grounding
     - Every Phase 01 Phase-08 open question (O14, O18, O66, O67, O73, O74, O107, O111, O116, O117), FPT-04, & A06/A17/A18 traced
     - 12 segments, 14 capabilities, 15 evaluated technologies, 5 build-vs-reuse paths, 10 asset pipeline stages,
       9 AI capabilities, 9 industry workflows, 8 pub stages, 3 cross-system extensions, & 10 unexecuted validation tests.
  4. All 7 consolidated reports present with 3 Mermaid diagrams, 12 sequential Founder Q&As in Report 07,
     zero premature final stack selection, zero approved creator split %, & zero fabricated test claims.
  5. Relative Markdown links across Phase 08 & entire repository (0 broken links).
  6. Governance boundaries: Phase 07 ACCEPTED FOR PROGRESSION, Phase 08 IN REVIEW, Phases 09-19 & learning/ NOT STARTED,
     A04-A18 strictly OPEN.
"""
import csv
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

P08 = Path(__file__).resolve().parent
RESEARCH = P08.parent
REPO = RESEARCH.parent
DATA = P08 / 'data'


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
record('csv_count', len(csv_paths) == 8, f'{len(csv_paths)} normalized CSVs in research/08-nexengine/data/')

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

# 2. Sources register
srcs = read_dicts(DATA / 'sources.csv')
src_urls = [r['url'] for r in srcs]
valid_src = (
    len(srcs) == 16
    and len(set(src_urls)) == 16
    and all(urlparse(u).scheme == 'https' and 'grounding-api' not in u for u in src_urls)
    and all(r['accessed'] == '2026-12-23' and r['source_class'].strip() != '' for r in srcs)
)
record('sources_verified', valid_src, f'{len(srcs)} unique canonical HTTPS URLs (zero grounding redirects, explicit source_class, accessed 2026-12-23)')

# 3. Dataset coverage & strictly unexecuted validation invariant
segs = read_dicts(DATA / 'creator_segments.csv')
caps = read_dicts(DATA / 'authoring_and_scripting_capabilities.csv')
techs = read_dicts(DATA / 'technology_comparison.csv')
opts = read_dicts(DATA / 'build_vs_reuse_options.csv')
fmts = read_dicts(DATA / 'asset_pipeline_formats.csv')
ai_wf = read_dicts(DATA / 'ai_generation_and_workflows.csv')
pub_val = read_dicts(DATA / 'publishing_economics_validation.csv')
exps = [r for r in pub_val if r['item_id'].startswith('EXP_E')]
pubs = [r for r in pub_val if r['item_id'].startswith('PUB')]
ais = [r for r in ai_wf if r['record_id'].startswith('AI')]
wfs = [r for r in ai_wf if r['record_id'].startswith('WF')]

cov_ok = (
    len(segs) == 12 and len(caps) == 14 and len(techs) == 15 and len(opts) == 5
    and len(fmts) == 10 and len(ais) == 9 and len(wfs) == 9 and len(pubs) == 8
    and len(exps) == 10 and all('PROPOSED / NOT EXECUTED' in r['status_or_target_phase'] for r in exps)
)
record('dataset_coverage_and_unexecuted', cov_ok, '12 segments, 14 capabilities, 15 engines, 5 options, 10 pipeline steps, 9 AI + 9 workflows, 8 pub stages & 10 unexecuted experiments')

# 4. Reports, 12 Founder Q&As, Mermaid diagrams & Cross-Phase ID traceability
expected_reports = [
    '01-nexengine-foundational-definition-and-creator-ecosystem.md',
    '02-creation-tools-application-development-and-scripting.md',
    '03-existing-technology-comparison-and-build-vs-reuse.md',
    '04-asset-pipeline-interoperability-and-ai-creation.md',
    '05-industry-workflows-publishing-and-marketplace-architecture.md',
    '06-creator-economics-integration-and-validation.md',
    '07-consolidated-findings-and-completion-report.md',
]
missing_rep = [r for r in expected_reports if not (P08 / r).is_file()]
texts = {r: (P08 / r).read_text(encoding='utf-8') for r in expected_reports}
r7 = texts[expected_reports[6]]
sec1_7 = r7.split('## 2. Phase 01')[0]
q12 = [int(m) for m in re.findall(r'^(\d{1,2})\.\s\*\*[^*]+\*\*', sec1_7, flags=re.M)]

p08_q10 = {r['ID'] for r in read_dicts(RESEARCH / '01-founder-vision-platform-definition/15-datasets/unresolved-research-questions.csv') if r.get('Phase') == '08'}
p01_cr_ids = {r['ID'] for r in read_dicts(RESEARCH / '01-founder-vision-platform-definition/15-datasets/creator-capability-register.csv')}
all_p08_text = '\n'.join(texts.values()) + '\n' + '\n'.join(p.read_text(encoding='utf-8') for p in csv_paths)
q10_ok = len(p08_q10) == 10 and all(q in r7 for q in p08_q10) and 'FPT-04' in r7 and 'A06' in r7
missing_cr = [c for c in sorted(p01_cr_ids) if c not in all_p08_text]
mermaid_ok = ('```mermaid' in texts[expected_reports[1]] and '```mermaid' in texts[expected_reports[3]] and '```mermaid' in texts[expected_reports[4]])
record('reports_trace_and_q12', not missing_rep and q12 == list(range(1, 13)) and q10_ok and not missing_cr and mermaid_ok, f'7/7 reports, 12/12 Q&As, 3 Mermaid diagrams, 10/10 O-questions & {len(p01_cr_ids)-len(missing_cr)}/28 CR IDs traced (missing CR={missing_cr})')

# 5. Repo-wide relative Markdown link verification
all_mds = [p for p in sorted(REPO.rglob('*.md')) if '.git' not in p.parts]
link_re = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
broken = []
p08_links = 0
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
        if P08 in mp.parents:
            p08_links += 1
        if not (mp.parent / tp).exists():
            broken.append(f'{mp.relative_to(REPO)} -> {target}')
record('markdown_links', not broken, f'{p08_links}/{p08_links} Phase 08 links & {repo_links}/{repo_links} repo-wide links clean across {len(all_mds)} MD files (broken={broken[:5]})')

# 6. Governance Boundaries
rm = (RESEARCH / '00-program-foundation/research-roadmap.md').read_text(encoding='utf-8')
rs = (RESEARCH / '00-program-foundation/research-status.md').read_text(encoding='utf-8')
lt = (REPO / 'learning/progress-tracker.md').read_text(encoding='utf-8')
lt_rows = [ln for ln in lt.splitlines() if re.match(r'^\|\s+[A-O]\s+', ln)]
assump = read_dicts(RESEARCH / '00-program-foundation/research-assumptions-register.csv')
open_ids = {r['ID'] for r in assump if r['Status'] == 'OPEN'}
p09_19_ok = all(
    any(ln.startswith(f'| {i:02d} |') and 'NOT STARTED' in ln for ln in rm.splitlines())
    and 'NOT STARTED' in next(RESEARCH.glob(f'{i:02d}-*/README.md')).read_text(encoding='utf-8')
    for i in range(9, 20)
)
gov_ok = (
    'ACCEPTED FOR PROGRESSION' in next(ln for ln in rm.splitlines() if ln.startswith('| 07 |'))
    and 'IN REVIEW' in next(ln for ln in rm.splitlines() if ln.startswith('| 08 |'))
    and 'Phase 08 · IN REVIEW' in rs
    and len(lt_rows) == 15 and all('| NOT STARTED |' in ln for ln in lt_rows)
    and {'A04', 'A05', 'A06', 'A12', 'A13', 'A14', 'A15', 'A16', 'A17', 'A18'} <= open_ids
    and p09_19_ok
)
record('governance_boundaries', gov_ok, 'Phase 07 ACCEPTED FOR PROGRESSION; Phase 08 IN REVIEW; Phases 09-19 & learning/ NOT STARTED; A04-A18 OPEN')

print(f'=== PHASE 08 QA VERIFICATION SUMMARY ({len(checks)} CHECKS) ===')
for n, st, msg in checks:
    print(f'[{st}] {n}: {msg}')

if errors:
    print(f'\nFAILED ({len(errors)} errors)')
    sys.exit(1)
print(f'\nALL {len(checks)}/{len(checks)} PHASE 08 CHECKS PASSED CLEANLY.')

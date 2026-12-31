"""Check the public registry. Use --calculations to rerun calculations offline."""
from pathlib import Path
import tempfile, argparse, csv, json, shutil, subprocess, sys, re, math, os
from urllib.parse import unquote
from audit.lookup import markdown_records, records
from audit.catalog import collection, external, parameter_files
from audit.direct import check_rates, hand_checks
from audit.counts import coverage
from collections import Counter
root=Path(__file__).resolve().parent
c=root/'audit'
r=c/'results'
def read(p):
    with p.open(encoding='utf-8') as f:return list(csv.DictReader(f,delimiter='\t'))
def check(ok,why):
    if not ok:raise ValueError(why)

def check_documentation(findings):
    """Check the rendered findings and links without rerunning scientific calculations."""
    view = root/'FINDINGS.md'
    check(view.read_text(encoding='utf-8') == markdown_records(findings),
          'FINDINGS.md is out of date. Run python3 audit/lookup.py --index')
    ids = {x['id'].lower() for x in findings}
    summary = (root/'REPORT.md').read_text(encoding='utf-8').partition(
        '## Reproducible discrepancies')[2].partition('**Positive control.**')[0]
    listed = re.findall(r'FINDINGS[.]md#([a-z]+-[0-9]+)', summary)
    discrepancies = [x['id'].lower() for x in findings if x['status'] == 'discrepancy']
    check(sorted(listed) == sorted(discrepancies), 'Discrepancy summary differs from registry')
    check(f'{len(discrepancies)} discrepancies among {len(findings)} findings' in summary,
          'Discrepancy count differs from registry')
    for path in [*root.glob('*.md'), c/'METHODS.md']:
        for link in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
            if link.startswith(('https://','http://')):
                continue
            name, _, anchor = link.partition('#')
            target = (path.parent / unquote(name)).resolve() if name else path
            check(target.is_file(), f'{path.name} → {link}')
            if target == view and anchor:
                check(anchor in ids, f'Unknown finding in {path.name} → {link}')

def external_checks(docs):
    """Check the saved external coordinates and page classifications without the PDFs."""
    sources = read(r/'external_sources.tsv')
    roles = {x['file']: x['role'] for x in sources}
    check(len(sources) == len(roles) == 43, 'External source list')
    check(Counter(roles.values()) == dict(comparison=26, control=3, source=6,
                                          manuscript=6, followup=2), 'External source roles')
    for x in sources:
        check(x['url'].startswith('https://') and re.fullmatch('[a-f0-9]{64}', x['sha256']), x)
    counts, pairs, maxima = Counter(), set(), {}
    runs = read(r/'external_matches.tsv')
    for x in runs:
        file, ident = x['file'], x['id']
        check(roles[file] in ('comparison','control') and ident in docs, x)
        check(0 < int(x['first_local']) <= int(x['last_local']) <= int(docs[ident]['pages']), x)
        check(0 < int(x['first_page']) <= int(x['last_page']), x)
        check(min(int(x['start']),int(x['start_local'])) >= 0 and int(x['tokens']) >= 12, x)
        if roles[file] == 'comparison':
            counts[file, x['first_page']] += 1
            pairs.add((file,ident))
        else:
            maxima[file] = max(maxima.get(file,(0,'')), (int(x['tokens']),ident))
    check((len(runs), sum(counts.values()), len(pairs)) == (1057,402,158), 'External runs')
    check(sorted(maxima.values()) == [(169,'056'),(211,'121'),(430,'088')], 'Positive controls')
    totals = Counter()
    for x in read(r/'external_review.tsv'):
        check(counts.pop((x['file'],x['first_page']),None) == int(x['runs']), x)
        totals[x['category']] += int(x['runs'])
    check(not counts and totals == {'reference pages':352,'article title':8,'affiliation':3,
          'shared HMF authors':25,'later wave paper':11,'later DNA model description':1,
          'SPIN-08':2}, 'External review coverage')
    print('43 external inputs, 402 comparison runs, 158 matched pairs and 3 controls checked.')

def spacing_checks(rows):
    """Check the SPIN-05 grid and uniform-field identities without SciPy."""
    from itertools import product
    G, I = 1/16, 1
    expected = set(product((1.5, 2.5), (1, 2), (1, .5, .25, .125, .0625),
                           ('site', 'page4'), (0, 1)))
    for row in rows:
        a, J, b, eta, p, theta = (float(row[k]) for k in ('alpha','J','b','eta','p','theta'))
        mode = int(p != 0)
        key = (a, J, b, row['field'], mode)
        check(key in expected, key)
        expected.remove(key)
        check(eta == (b if row['field'] == 'page4' else 1), key)
        check(abs(p-mode*math.pi/32) < 1e-12 and abs(theta-b*p) < 1e-12, key)
        exact, printed, corrected, error = (float(row[k]) for k in
            ('lhs12','lhs36','lhs_matched','matched_minus_lattice'))
        check(abs(corrected-exact-error) < 1e-10, key)
        for term in ('C', 'E'):
            measure = float(row[term+'_measure'])
            check(abs(measure*b/J-float(row[term+'_print'])) < 1e-10, key)
            check(abs(measure+float(row['local_shift'])-float(row[term+'_matched'])) < 1e-10, key)
        if mode == 0:
            s0 = float(row['C_lattice'])
            check(abs(s0-float(row['E_lattice'])) < 1e-10 and abs(error) < 1e-10, key)
            check(abs(exact-eta**2*(2*I-2*G*s0)) < 1e-10, key)
            check(abs(printed+5*G*s0+2*I+2*b*(4+G)/(a-1)) < 1e-10, key)
    check(not expected, expected)
    print('80 spin comparisons checked across both field conventions.')

def laplace_checks(rows):
    """Cross-check the residue-class sums using independent Laplace integrals."""
    from audit.spin_modes import symbol
    from scipy.special import zeta
    worst, count = 0, 0
    for row in rows:
        if row['field'] != 'site' or float(row['p']) == 0:
            continue
        count += 1
        a, J, b = (float(row[k]) for k in ('alpha','J','b'))
        s0 = 2*J*zeta(a)
        h1, h2, h3 = (s0-symbol(j*b*math.pi/32, a, J) for j in (1,2,3))
        C, E = (3*h1+h3)/4, (s0+h2)/2
        lhs = (h1-s0)/2+2-(5*h1+C-4*E)/16
        for key, value in [('C_lattice',C), ('E_lattice',E), ('lhs12',lhs)]:
            worst = max(worst, abs(float(row[key])-value))
    check(count == 20 and worst < 1e-10, ('Laplace check', count, worst))
    print(f'Maximum difference from independent Laplace integrals: {worst:.2g}.')

def fpu_checks(rows):
    """Keep the numerical sideband test separate from the figure precision test."""
    check([int(d['N']) for d in rows] == [2, 4, 6, 8, 10, 16, 20, 40], '2D FPU sizes')
    for row in rows:
        n = int(row['N'])
        a = math.sin(math.pi/n)/math.sqrt(3*(3*math.cos(math.pi/n)**2+1))
        energy = 2*n*n*(2*a*a+4*a**4)
        edge = float(row['a_quarter'])
        for key, value in [('a30', a), ('E30', energy), ('E30_over_N', energy/n),
                           ('E30_per_site', energy/n**2), ('relative_gap_pct', 100*(1-a/edge))]:
            check(abs(float(row[key])-value) < 1e-11, (n, key))
        check(-2 < float(row['trace_below']) < 2 and float(row['trace_above']) < -2, n)
        check(0 < edge-a < 0.006*edge, n)
        for k in ('a_trace_1024', 'a_trace_2048'):
            check(abs(edge-float(row[k])) < 2e-9, (n, k))
        if n == 40:
            check(row['diamond_y'] == row['diamond_Na'] == 'NA', n)
            continue
        marker = 1 + (int(row['diamond_y'])-4352)/11776
        check(abs(marker-float(row['diamond_Na'])) < 1e-12, n)
        residual = 11776*(marker-n*edge)
        check(abs(residual) < .5 if n > 2 else 16 < residual < 17, n)
    print('Eight 2D FPU thresholds and seven drawing coordinates checked.')

def version_checks(versions, traces):
    """Check the saved FPU-07 comparisons without access to the private inputs."""
    groups = {}
    for row in versions:
        key = row['item']
        group = groups.setdefault(key, [])
        group.append(row)
        check(re.fullmatch('[a-f0-9]{64}', row['sha256']), row)
        same = row['sha256'] == group[0]['sha256']
        check(row['matches_september'] == str(int(same)), row)
        if same:
            check(row['count'] == group[0]['count'], row)
    check(len(groups) == 35 and len(versions) == 106, 'FPU-07 inventory')
    for key, group in groups.items():
        check(len(group) == (4 if key == 'after_46' else 3), key)
        if group[0]['unit'] == 'tokens':
            check(group[1]['matches_september'] == '1', key)
            check((group[2]['matches_september'] == '0') == (key in {'35', '47_control'}), key)
    for key, counts in [('conservative_body', [998, 1113, 998]), ('after_46', [121, 136, 121, 121])]:
        check([int(x['count']) for x in groups[key]] == counts, key)
        check(all(x['matches_september'] == '1' for x in groups[key][2:]), key)
    check(len(traces) == 4, 'FPU trace strokes')
    for panel, expected in [('c', (793, 697, 96, 6)), ('d', (1462, 722, 740, 1))]:
        strokes = [x for x in traces if x['panel'] == panel]
        check([x['stroke'] for x in strokes] == ['1', '2'], panel)
        keys = ('source_segments', 'journal_segments', 'omitted_vertices', 'off_line')
        check(tuple(sum(int(x[k]) for x in strokes) for k in keys) == expected, panel)
        for x in strokes:
            check(0 <= float(x['max_coordinate_rounding']) < .119 and
                  0 <= float(x['max_join_distance']) < .148, x)
    print('FPU-07 version relationships and two journal traces checked against the saved tables.')

def index():
    m={x['file']:x['sha256'] for x in read(root/'MANIFEST.tsv')}
    docs={d['id']:d for d in read(r/'inventory.tsv')}
    check(len(m)==len(docs)==151 and sum(int(d['pages']) for d in docs.values())==2153,'Corpus')
    check(len(read(root/'MANIFEST.tsv')) == len(read(r/'inventory.tsv')) == 151, 'Duplicate file or ID')
    check({d['file'] for d in docs.values()} == set(m), 'Source list')
    for d in docs.values():
        check(d['verified_sha256']==m[d['file']] and re.fullmatch('[a-f0-9]{64}',d['verified_sha256']),d)
    findings=[json.loads(l) for l in (c/'findings.jsonl').read_text().splitlines()]
    check(findings==list(records()),'TSV and JSONL registries differ')
    check(Counter(x['status'] for x in findings) == {
        'discrepancy':16, 'open question':8, 'attributed reuse':5,
        'consistent':4, 'typesetting error':2, 'published correction':1,
        'document limitation':1}, 'Finding totals differ from v0.1.1')
    check(len({s['id'] for row in findings for s in row['sources']}) == 35, 'Cited files')
    check(len({(s['id'], page) for row in findings for s in row['sources']
               for page in s['p']}) == 119, 'Cited pages')
    check_documentation(findings)
    for name, render in (("PDFS.md", collection), ("EXTERNAL.md", external), ("JPO_INPUTS.md", parameter_files)):
        check((root / name).read_text(encoding="utf-8") == render(), f"{name} is stale. Run python3 audit/catalog.py")
    coverage()
    external_checks(docs)
    spacing_checks(read(r/"spin_spacing.tsv"))
    fpu_checks(read(r/"fpu_thresholds.tsv"))
    version_checks(read(r/'fpu_versions.tsv'), read(r/'fpu_traces.tsv'))
    for k,n in [('floquet',58),('luzon',42),('jsp_basis',5),('fpu_profiles',384),('fpu_check',3),('commutator',2),('spin_modes',12)]:
        check(len(read(r/(k+'.tsv')))==n,k)
    check_rates(read(r/'onuki.tsv'), read(r/'floquet.tsv'))
    hand_checks()
    for row in read(r/'fpu_check.tsv'):
        data=[d for d in read(r/'fpu_profiles.tsv') if d['panel']==row['panel']]
        check({int(d['site']) for d in data}==set(range(1,129)),row)
        energy=sum(float(d['digitized_energy']) for d in data)/128
        a=math.sqrt((math.sqrt(1+4*energy)-1)/4)
        check(abs(a-.15)<.00004 and abs(a-float(row['pure_mode_amplitude']))<1e-10,row)
    print(f'{len(docs)} references, {len(findings)} findings, local links, 384 coordinates and 58 rates checked.')
def numerical(spin, fpu, full):
    files = []
    if full or spin:
        files += ['spin_modes', 'spin_spacing']
    if full or fpu:
        files.append('fpu_thresholds')
    scripts = files.copy()
    if full:
        files += 'jsp_basis jsp_table1 jsp_table2 luzon frequencies waves spin commutator curvature zeta floquet'.split()
        scripts += ['calculations', 'oscillator', 'algebra', 'floquet']
    with tempfile.TemporaryDirectory() as work:
        d=Path(work)/'audit'
        (d/'results').mkdir(parents=True)
        for f in c.glob('*.py'):shutil.copy(f,d)
        for f in ['inventory','onuki']:shutil.copy(r/(f+'.tsv'),d/'results')
        shutil.copy(root/'MANIFEST.tsv',work)
        for name in scripts:
            subprocess.run([sys.executable,name+'.py'],cwd=d,check=True,stdout=subprocess.DEVNULL,env=dict(os.environ,OPENBLAS_NUM_THREADS='2'))
        if full or spin:
            laplace_checks(read(d/'results'/'spin_spacing.tsv'))
        if full or fpu:
            fpu_checks(read(d/'results'/'fpu_thresholds.tsv'))
        if full:
            check_rates(read(r/'onuki.tsv'), read(d/'results'/'floquet.tsv'))
            subprocess.run([sys.executable, str(c/'recheck.py')], check=True)
        for key in files:
            expected=read(r/(key+'.tsv'))
            actual=read(d/'results'/(key+'.tsv'))
            check(len(actual)==len(expected),key)
            for x,y in zip(actual,expected):
                check(x.keys()==y.keys(),key)
                for k,v in x.items():
                    if v==y[k]:continue
                    if key == 'fpu_thresholds':
                        check(abs(float(v)-float(y[k])) < 2e-9, [key,k,v,y[k]])
                    else:
                        check(math.isclose(float(v),float(y[k]),rel_tol=1e-6,abs_tol=1e-8),[key,k,v,y[k]])
        print(len(files), 'table' if len(files) == 1 else 'tables', 'recalculated in a temporary directory and compared.')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--calculations',action='store_true')
    parser.add_argument('--spin', action='store_true', help='Recalculate the two spin tables and cross-check their kernels')
    parser.add_argument('--fpu', action='store_true', help='Recalculate the 2D FPU threshold table')
    args=parser.parse_args()
    if not __debug__:
        parser.error("Use normal Python mode. Optimized mode disables checks in scientific scripts.")
    index()
    if args.calculations or args.spin or args.fpu:
        numerical(args.spin, args.fpu, args.calculations)

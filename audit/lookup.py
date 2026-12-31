"""Search findings and compare a local reference with the corpus. Standard Python and Poppler."""
from pathlib import Path
import sys,argparse,hashlib,subprocess,csv,json,unicodedata,re
from collections import defaultdict
root=Path(__file__).resolve().parent
def read(p):
    with (root/p).open(encoding='utf-8') as f:yield from csv.DictReader(f,delimiter='\t')
docs={r['id']:r for r in read('results/inventory.tsv')}
doi={r['id']:r['candidate_doi'] for r in read('results/doi.tsv')}
titles={r['id']:r['title_or_label'] for r in read('results/source_titles.tsv')}
def records():
    seen=set()
    for r in read('findings.tsv'):
        if r['id'] in seen or len(r) != 9 or not all(v and v.strip() for v in r.values()):
            raise ValueError(f"Incorrect or incomplete record {r['id']}")
        seen.add(r['id'])
        sources=[]
        for s in r.pop('pages').split():
            i,p=s.split(':')
            pp=[int(x) for x in p.split(',')]
            d=docs[i]
            if min(pp) <= 0 or max(pp) > int(d['pages']):
                raise ValueError(f"Page outside {i}")
            links=[d['source']+'#page='+str(j) for j in pp]
            sources.append(dict(id=i,p=pp,links=links,pdf=d['file'],url=d['source'],title=titles[i],candidate_doi=doi[i] or None,sha256=d['verified_sha256']))
        r['sources']=sources
        r['evidence']=r['evidence'].split()
        for p in r['evidence']:
            path = (root / p).resolve()
            if not path.is_relative_to(root.parent) or not path.is_file():
                raise ValueError(f"Missing or invalid evidence {p}")
        yield r

def markdown_records(data):
    """Render the registry. Use stable IDs as headings and link anchors."""
    subjects = {
        '1': 'Fermi–Pasta–Ulam chains',
        '2': 'Energy tables',
        '3': 'Luzon Strait',
        '4': 'Spin chains and a separate corrigendum',
        '5': 'Reuse, attribution and document limitations',
        '6': 'Reproduced results',
    }
    groups = defaultdict(list)
    for row in data:
        if not re.fullmatch(r'[A-Z]+-[0-9]+', row['id']):
            raise ValueError(f"Invalid finding ID {row['id']}")
        groups[row['section']].append(row)

    parts = [
        '# ScienceRecheck · Findings',
        '**Preliminary findings · v0.1.1** · [Request for independent review](REVIEW.md)',
        f'**{len(data)} findings** · [Report](REPORT.md) · [Charter](CHARTER.md) · '
        '[Source guide](SOURCES.md) · [151 PDFs](PDFS.md) · [Methods](audit/METHODS.md) · [Propose a correction](CONTRIBUTING.md)',
        'Numbered links point to the pages of the PDFs examined. Page numbers start at 1. '
        'The status describes the outcome of each check. It conveys neither '
        'severity nor a judgment about the authors.',
        'These entries come from the [TSV registry](audit/findings.tsv). '
        'The [inventory](audit/results/inventory.tsv) identifies the document versions. '
        'When it is the only file listed, check the linked source pages directly.',
    ]
    sections = sorted(groups, key=int)
    names = {k: subjects.get(k, f'Section {k}') for k in sections}
    table = ['| Topic | Jump to finding |', '|---|---|']
    for k in sections:
        links = ' · '.join(f"[{x['id']}](#{x['id'].lower()})" for x in groups[k])
        table.append(f'| {names[k]} | {links} |')
    parts.append('\n'.join(table))

    def literal(value):
        return re.sub(r'([\\*`_\[\]<>])', r'\\\1', value)

    for k in sections:
        parts.append(f'## {k}. {names[k]}')
        for row in groups[k]:
            pdfs = []
            pages = []
            for doc in row['sources']:
                pdfs.append(f"[{doc['id']} · {literal(doc['title'])}]({doc['url']}) "
                            f"([file and hash](PDFS.md#pdf-{doc['id']}))")
                pages.extend(f"[{doc['id']} p. {p}]({url})"
                             for p, url in zip(doc['p'], doc['links']))
            files = [
                f"[{Path(p).name}]({(root / p).resolve().relative_to(root.parent).as_posix()})"
                for p in row['evidence']
            ]
            parts.extend([
                f"### {row['id']}",
                f"**{literal(row['status']).capitalize()}** · {literal(row['location'])}",
                literal(row['finding']),
                f"- **Caveat** — {literal(row['limitation'])}\n"
                f"- **How to check** — {literal(row['test'])}\n"
                f"- **Original PDFs** — {' · '.join(pdfs)}\n"
                f"- **Source pages** — {' · '.join(pages)}\n"
                f"- **Files** — {' · '.join(files)}",
            ])
    return '\n\n'.join(parts) + '\n'

def js(r):return json.dumps(r,ensure_ascii=False,separators=(',',':'))
def fold(v):
    return ''.join(ch for ch in unicodedata.normalize('NFKD',v.casefold()) if not unicodedata.combining(ch))
def show(query,raw):
    query=re.sub('^https?://(?:dx[.])?doi[.]org/','',query.strip(),flags=re.I)
    n=0
    for r in records():
        if query.isdigit():
            if query.zfill(3) not in [s['id'] for s in r['sources']]:continue
        elif fold(query) not in fold(js(r)):continue
        n+=1
        if raw:print(js(r));continue
        print(r['id'],r['status'],'·',r['location'],'·',r['finding'])
        print('  Caveat —',r['limitation'],'Check —',r['test'])
        for d in r['sources']:
            print(' ', d['title'], d['url'])
            print(' ',d['id'],d['pdf'],'p.',','.join(map(str,d['p'])), 'https://doi.org/'+d['candidate_doi'] if d['candidate_doi'] else '')
        print('  Files —',*r['evidence'])
    if not n:
        print('No findings. See results/coverage.tsv and check documents that have no DOI.',file=sys.stderr)
def compare(path,limit):
    path=path.resolve(strict=True)
    sha=hashlib.sha256(path.read_bytes()).hexdigest()
    from texts import pages,tokens
    if path.suffix.lower()=='.pdf':
        raw=subprocess.check_output(['pdftotext',path,'-']).decode()
    elif path.suffix.lower()=='.txt':raw=path.read_text()
    else:raise SystemExit('Supported formats are PDF and UTF-8 TXT.')
    def seq(block):
        a,b=[],[]
        for n,t in enumerate(block,1):
            v=tokens(t);a.extend(v);b.extend([n]*len(v))
        return a,b
    x,p=seq(raw.split('\f'));k=12
    if len(x)<k:raise SystemExit('Missing or insufficient text. Supply OCR output as a TXT file.')
    idx=defaultdict(list)
    for a in range(len(x)-k+1):
        s=tuple(x[a:a+k])
        if len(set(s))>=7 and sum(t.isalpha() and len(t)>=3 for t in s)>=5:idx[s].append(a)
    if not idx:raise SystemExit('No usable 12-token seed.')
    best=[]; skip=[]; checked=0
    for i,d in docs.items():
        if sha==d['verified_sha256']:
            skip.append(i);continue
        cache=root/'work'/i/('ocr' if d['mode']=='ocr' else 'text')
        if cache.exists(): block=pages(int(i))
        else:
            local=root.parent/'pdfs'/d['file']
            if not local.is_file() or d['mode']=='ocr':continue
            if hashlib.sha256(local.read_bytes()).hexdigest()!=d['verified_sha256']:continue
            block=subprocess.check_output(['pdftotext',local,'-']).decode().split('\f')
        checked+=1
        y,q=seq(block)
        longest=(0,0,0)
        ends={}
        for b in range(len(y)-k+1):
            hit=idx.get(tuple(y[b:b+k]),())
            if not hit or len(hit)>40:continue
            for a in hit:
                if ends.get(a-b,0)>b:continue
                t=0
                while a>t and b>t and x[a-1-t]==y[b-1-t]:t+=1
                n=k
                while a+n<len(x) and b+n<len(y) and x[a+n]==y[b+n]:n+=1
                ends[a-b]=b+n
                if n+t>longest[0]:longest=(n+t,a-t,b-t)
        n,a,b=longest
        if n:best.append(dict(id=i,pdf=d['file'],length=n,external_page=p[a],local_page=q[b],start=' '.join(x[a:a+min(12,n)])))
    if not checked:raise SystemExit('No local text to compare. See METHODS.md.')
    print(js(dict(documents_compared=checked,external=path.name,sha256=sha,identical_files_excluded=skip,documents_with_matches=len(best),type='longest normalized sequence per document, candidates for review')))
    for r in sorted(best,key=lambda r:-r['length'])[:limit]:print(js(r))
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('query',nargs='?',default='',help='finding ID, PDF number, DOI, keyword or status')
    ap.add_argument('--json',action='store_true')
    ap.add_argument('--index',action='store_true',help='rebuild findings.jsonl and FINDINGS.md')
    ap.add_argument('--pdf',type=Path,help='compare a local PDF or TXT file without copying it')
    ap.add_argument('--limit',type=int,default=10)
    args=ap.parse_args()
    if args.index:
        data=list(records())
        view = markdown_records(data)
        (root/'findings.jsonl').write_text(''.join(js(r)+'\n' for r in data), encoding='utf-8')
        (root.parent/'FINDINGS.md').write_text(view, encoding='utf-8')
        print(len(data),'findings')
    elif args.pdf:compare(args.pdf,args.limit)
    else:show(args.query,args.json)

"""Optional online check. Only the public DOIs below are sent to Crossref."""
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
import json,time,sys,csv
root=Path(__file__).resolve().parent
notices={'017':'10.1016/j.cnsns.2022.106917','026':'10.1016/j.cnsns.2018.01.006','027':'10.1063/1.1854273','034':'10.1002/2013GL058064','083':'10.1140/epjst/e2007-00200-2','098':'10.1007/s10955-007-9346-5','019':'10.1175/JPO-D-22-0152.1'}
def main():
    if '--network' not in sys.argv and not all((root/f'metadata/notice_{i}.json').exists() for i in notices):
        raise SystemExit("Incomplete cache. See results/notices.tsv or run with --network in a working copy.")
    (root/'metadata').mkdir(exist_ok=True)
    out=[]
    for i,doi in sorted(notices.items()):
        f=root/f'metadata/notice_{i}.json'
        url='https://api.crossref.org/works?'+urlencode({'filter':'updates:'+doi,'rows':20})
        if '--network' in sys.argv and (not f.exists() or '--refresh' in sys.argv):
            try:
                with urlopen(url,timeout=30) as r:b=r.read()
                assert json.loads(b)['status']=='ok'
                f.write_bytes(b)
            except Exception as e:print(i,e,flush=True)
            time.sleep(.65)
        if not f.exists():
            out.append([i,doi,'not queried or unavailable','','',url]);continue
        d=json.loads(f.read_text())['message']
        a=','.join(x['DOI'] for x in d['items'])
        out.append([i,doi,d['total-results'],a,str(f.relative_to(root)),url])
        print(i,doi,d['total-results'],a,flush=True)
    with open(root/'metadata/latest_notices.tsv','w') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(['id','doi','crossref_total','notice_doi','evidence','query'])
        writer.writerows(out)
if __name__=='__main__':main()

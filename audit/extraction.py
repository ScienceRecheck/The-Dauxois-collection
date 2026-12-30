from pathlib import Path
import csv, subprocess as sp, hashlib, os, re, sys, concurrent.futures as cf
R=Path(__file__).resolve().parent
os.chdir(R)
W=R/'work'

M={l['file']:l for l in csv.DictReader(open('../MANIFEST.tsv'),delimiter='\t')}
F=[Path('../pdfs')/name for name in sorted(M)]
assert len(F)==151
env=dict(os.environ,OMP_THREAD_LIMIT='1')
def info(i):
    f=F[i]
    assert hashlib.sha256(f.read_bytes()).hexdigest()==M[f.name]['sha256'] and f.stat().st_size==int(M[f.name]['size'])
    d=W/f'{i:03}'
    d.mkdir(exist_ok=True,parents=True)
    with open(d/'log','wb') as log:
        n=int(re.search(rb'Pages:\s*([0-9]+)',sp.check_output(['pdfinfo',f],stderr=log))[1])
        for option,out in [([], 'text'),(['-layout'],'lines')]:
            text=sp.check_output(['pdftotext',*option,f,'-'],stderr=log).decode()
            (d/out).write_text(text)
        assert len(text.split('\f'))==n+1
        (d/'image_list').write_bytes(sp.check_output(['pdfimages','-list',f],stderr=log))
    return (f'{i:03}',f.name,n,len(text.strip()),'ocr' if len(text.strip())<30 or i in {70,95,106,108,125,150} else 'text',M[f.name]['sha256'])
def ocr(task):
    i,name,j=task
    d=W/i
    out=d/f'ocr{j:03}.txt'
    if out.exists(): return
    lang='fra' if name=='these.pdf' else 'eng'
    with open(d/f'ocr{j:03}.log','wb') as log:
        img=sp.check_output(['pdftoppm','-gray','-r','240','-singlefile','-f',str(j),'-l',str(j),Path('../pdfs')/name],stderr=log)
        text=sp.check_output(['tesseract','stdin','stdout','--dpi','240','-l',lang],env=env,input=img,stderr=log)
        out.write_bytes(text)
def images(i):
    d=W/f'{i:03}'
    if (d/"im.ok").exists():return
    with open(d/'img.log','wb') as log:
        sp.run(['pdfimages','-png','-p',F[i],d/'im'],stderr=log,check=True)
        (d/'im.ok').touch()
if __name__=='__main__':
    if not all(p.is_file() for p in F): raise SystemExit('Incomplete corpus. See METHODS.md.')
    with cf.ThreadPoolExecutor(5) as pool:
        if 'inventory' in sys.argv:
            with open('results/inventory.tsv',encoding='utf-8') as previous:
                urls={d['file']: d['source'] for d in csv.DictReader(previous,delimiter='\t')}
            rows=[(*row,urls[row[1]]) for row in pool.map(info,range(len(F)))]
            with open('results/inventory.tsv','w') as stream:
                writer=csv.writer(stream,delimiter='\t')
                writer.writerow('id file pages raw_characters mode verified_sha256 source'.split())
                writer.writerows(rows)
            print(len(rows),sum(x[2] for x in rows),[x[:5] for x in rows if x[4]=='ocr'],flush=True)
        if 'images' in sys.argv:
            list(pool.map(images,range(len(F))))
        if 'ocr' in sys.argv:
            rows=list(csv.DictReader(open('results/inventory.tsv'),delimiter='\t'))
            tasks=[(r['id'],r['file'],j) for r in rows if r['mode']=='ocr' for j in range(1,int(r['pages'])+1)]
            list(pool.map(ocr,tasks))
            for r in rows:
                if r['mode']=='ocr':
                    d=W/r['id']
                    (d/'ocr').write_text(''.join(f.read_text()+'\f' for f in sorted(d.glob('ocr*.txt'))))

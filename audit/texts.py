from extraction import *
from collections import Counter,defaultdict
import unicodedata as u,itertools
RSL=R/'results'
def write(fname,fields,rows):
    with open(RSL/(fname+'.tsv'),'w') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        keys=fields.split()
        keep=[i for i,k in enumerate(keys) if k not in {'text','normalized_start','context','values'}]
        writer.writerow([keys[i] for i in keep])
        writer.writerows([row[i] for i in keep] for row in rows)
def pages(i,layout=False):
    d=W/f'{i:03}'
    mode=INV[i]['mode']
    data=(d/('ocr' if mode=='ocr' else ('lines' if layout else 'text'))).read_text().split('\f')[:-1]
    assert len(data)==int(INV[i]['pages'])
    return data
INV=list(csv.DictReader(open('results/inventory.tsv'),delimiter='\t'))
groups=[{22,23,51},{28,42},{57,68},{33,79},{109,115},{35,125},{69,76},{77,78}]
def known(i,j):
    return 'internal' if i==j else ('versions' if any({i,j}<=g for g in groups) else 'other')
def norm(page):
    return re.sub(r'(?<=\w)[-‐]\s*\n\s*(?=\w)','',u.normalize('NFKC',page).lower().replace('\xad',''))
def tokens(page):
    return re.findall(r'[^\W\d_]+|\d+(?:\.\d+)?',norm(page))
def sequences(num=False):
    k=5 if num else 12
    seq={}
    coords={}
    ix=defaultdict(list)
    for i in range(len(F)):
        seq[i]=[];coords[i]=[]
        for p,page in enumerate(pages(i,num),1):
            t=tokens(page) if not num else re.findall(r'(?<!\d)[+−-]?(?:\d*\.\d+|\d+)(?!\d)',norm(page).replace('−','-'))
            seq[i]+=t;coords[i]+=[p]*len(t)
        for pos in range(len(seq[i])-k+1):
            s=tuple(seq[i][pos:pos+k])
            if num and (sum('.' in x for x in s)<3 or len(set(s))<3):continue
            if not num and (sum(len(w)>=3 and w.isalpha() for w in s)<5 or len(set(s))<7):continue
            ix[s].append((i,pos))
    matches=[]
    for s,where in ix.items():
        if not 2<=len(where)<=40:continue
        for (i,a),(j,b) in itertools.combinations(where,2):
            x,y=seq[i],seq[j]
            if a and b and x[a-1]==y[b-1] and tuple(x[a-1:a+k-1]) in ix and len(ix[tuple(x[a-1:a+k-1])])<=40:continue
            while a and b and x[a-1]==y[b-1]:a-=1;b-=1
            n=k
            while a+n<len(x) and b+n<len(y) and x[a+n]==y[b+n]:n+=1
            if i==j and b-a<n:continue
            matches.append((n,f'{i:03}',coords[i][a],f'{j:03}',coords[j][b],known(i,j),a,b,' '.join(x[a:a+min(18,n)])))
    matches=sorted(set(matches),reverse=True)
    write('numbers' if num else 'texts','length id1 p1 id2 p2 type position1 position2 normalized_start',matches)
    counts=Counter((i,j,typ) for n,i,p,j,q,typ,*_ in matches)
    print('numbers' if num else 'texts',len(matches),len(counts))
    out=[m for m in matches if m[5]!='versions']
    for row in out[:(18 if num else 45)]:print(*row[:6],row[-1][:80])
def inventory():
    rows=[];tabs=[]
    for i,r in enumerate(INV):
        for j,t in enumerate(pages(i),1):
            d=W/r['id']
            s=norm(t)
            assert len(list(d.glob('p-*.pgm*')))==int(r['pages'])
            rows.append([r['id'],j,r['mode'],len(tokens(t)),len(re.findall(r'[a-z]{4,}',s)),len(re.findall(r'\d+\.\d+',s))])
            for m in re.finditer(r'(?im)^\s*(?:table(?:au)?|tab\.)\s+([0-9]+|[IVX]+)\b[ .:]+(.{1,100})',t):
                tabs.append([r['id'],j,m[1],m[2]])
    write('pages','id page mode tokens words_at_least_4_letters decimals',rows)
    write('tables','id page number context',tabs)
if __name__=='__main__':
    inventory()
    sequences()
    sequences(True)

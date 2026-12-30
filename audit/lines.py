"""Search for lines of numbers while retaining coordinates and signs."""
from texts import *
def search():
    tab=[]
    for i in range(len(F)):
        for p,page in enumerate(pages(i,True),1):
            for l,s in enumerate(page.split('\n'),1):
                line=' '.join(s.split()).replace('−','-')
                vals=tuple(re.findall(r'(?<!\d)[+-]?(?:\d*\.\d+|\d+)(?!\d)',line))
                if len(vals)<3 or len(set(vals))<2 or not any('.' in x for x in vals):continue
                if len(re.findall(r'[A-Za-z]{3,}',line))>5:continue
                tab.append([f'{i:03}',p,l,len(vals),' '.join(vals),line])
    write('numeric_lines','id page row count values text',tab)
    idx=defaultdict(list)
    for i,p,l,n,v,line in tab:
        if n>=4 and len(set(re.findall(r'\.\d{2,}',v)))>=2:idx[v].append((i,p,l))
    matches=[]
    for key,cases in idx.items():
        for (i,p,l),(j,q,m) in itertools.combinations(cases,2):
            matches.append([i,p,l,j,q,m,known(int(i),int(j)),key])
    write('matching_lines','id1 p1 l1 id2 p2 l2 type values',matches)
    print(len(tab),len(matches))
    for r in matches:
        if r[-2]!='versions':print(*r)
if __name__=='__main__':search()

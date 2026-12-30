from texts import *
from pages import cv,np,get,gzip
def segments(path):
    ar=cv.imdecode(np.frombuffer(gzip.decompress(path.read_bytes()),dtype=np.uint8),0) if path.suffix=='.gz' else cv.imread(str(path),0)
    h,w=ar.shape
    m=(ar<226).astype('uint8')
    n,l,stats,_=cv.connectedComponentsWithStats(m)
    valid=(stats[:,2]>=27)|(stats[:,3]>=26)
    valid[0]=False
    m=valid[l].astype('uint8')
    m2=cv.dilate(m,np.ones((14,14),'uint8'))
    n2,l2,s2,_=cv.connectedComponentsWithStats(m2)
    res=[]
    for x,y,a,b,size in s2[1:]:
        if a<86 or b<72 or (a>0.94*w and b>0.90*h):continue
        s=ar[y:y+b,x:x+a]
        if s.std()<10 or m[y:y+b,x:x+a].sum()<310:continue
        small=cv.resize(s,(56,56),interpolation=cv.INTER_AREA).astype('float32')
        res.append((int(path.parent.name),int(path.name.split('.')[0][2:]),int(x),int(y),int(a),int(b),small))
    return res
def search(tiles):
    data=np.array([r[-1] for r in tiles])
    ar=np.array([r[4]/r[5] for r in tiles])
    data-=data.mean(axis=(1,2))[:,None,None]
    data/=np.linalg.norm(data,axis=(1,2))[:,None,None]
    flat=data.reshape(len(data),-1)
    out={}
    for k in range(4):
        for mirror in [0,1]:
            vec=np.rot90(data,k,axes=(1,2))
            if mirror:vec=vec[:,:,::-1]
            score=flat @ np.ascontiguousarray(vec.reshape(len(data),-1)).T
            for i,j in zip(*np.where(np.triu(score,1)>.72)):
                if not .63<ar[i]/(ar[j] if k%2==0 else 1/ar[j])<1.6:continue
                if (i,j) in out and out[i,j][0]>=score[i,j]: continue
                out[i,j]=(round(float(score[i,j]),5),i,j,90*k,mirror,known(tiles[i][0],tiles[j][0]),*tiles[i][:-1],*tiles[j][:-1])
    write('region_matches','correlation region1 region2 rotation2 mirror2 type id1 p1 x1 y1 l1 h1 id2 p2 x2 y2 l2 h2',sorted(out.values(),reverse=True))
    print(len(out),Counter(r[5] for r in out.values()))
if __name__=='__main__':
    paths=sorted(W.glob('???/p-*.pgm*'))
    assert len(paths)==2153
    with cf.ThreadPoolExecutor(5) as pool: tiles=sum(pool.map(segments,paths),[])
    write('regions','region id page x y width height',([j,*t[:-1]] for j,t in enumerate(tiles)))
    print(len(tiles),flush=True)
    search(tiles)

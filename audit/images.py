from texts import *
from pages import cv,np
from hashlib import md5
def analyze(i):
    d=W/f'{i:03}'
    records=[]; arrays=[]
    for l in (d/'image_list').read_text().splitlines()[2:]:
        p,idx,typ,w,h,*tail=l.split()
        name=d/f'im-{int(p):03}-{int(idx):03}.png'
        if typ=='smask' or typ=='mask':why='mask'
        elif min(int(w),int(h))<80:why='small'
        elif i in [131,132,133,134,144]: why='scan'
        else:why='retained'
        sig='';std=''
        if why=='retained':
            im=cv.imread(str(name),0)
            if im is None:why='unreadable'
            else:
                std=round(float(im.std()),3)
                if std<8:why='uniform'
                else:
                    sig=md5(im.tobytes()).hexdigest()
                    small=cv.resize(im,(100,100),interpolation=cv.INTER_AREA)
                    arrays.append((name.relative_to(W).as_posix(),i,int(p),sig,int(w)/int(h),small))
        records.append([f'{i:03}',p,idx,typ,w,h,why,std,sig])
    return records,arrays
def compare(arrays):
    matches=[]; flips=[]
    data=np.array([a[-1] for a in arrays],dtype='float32')
    med=np.median(data,axis=(1,2))[:,None,None]
    fg=np.abs(data-med)>18
    dh=[]
    for a in data:
        a=cv.resize(a,(9,8),interpolation=cv.INTER_AREA)
        dh.append(int.from_bytes(np.packbits(a[:,1:]>a[:,:-1]).tobytes(),'big'))
    for i,(name,doc,p,sig,ar,_) in enumerate(arrays):
        for j in range(i):
            name2,doc2,q,sig2,br,_=arrays[j]
            dist=(dh[i]^dh[j]).bit_count()
            if dist>12 and sig!=sig2:continue
            mask=fg[i]|fg[j]
            diff=np.abs(data[i]-data[j])
            err=round(float(diff[mask].mean()),2) if mask.any() else 255
            if sig==sig2 or err<38 or dist<=3:
                matches.append([int(sig==sig2),err,dist,name,name2,known(doc,doc2),round(float(diff.mean()),2),int(mask.sum())])
    write('similar_images','identical foreground_difference dhash image1 image2 type overall_difference foreground_pixels',sorted(matches,key=lambda x:(-x[0],x[1])))
    print(len(matches),Counter((r[0],r[5]) for r in matches))
if __name__=='__main__':
    with cf.ThreadPoolExecutor(5) as pool:out=list(pool.map(analyze,range(len(F))))
    records=sum([r for r,a in out],[])
    write('images','id page index object width height filter standard_deviation grayscale_md5',records)
    print(Counter(r[6] for r in records))
    arrays=sum([a for r,a in out],[])
    compare(arrays)

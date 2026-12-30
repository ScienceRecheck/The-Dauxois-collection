from extraction import *
import cv2 as cv,numpy as np, gzip,io
cv.setNumThreads(1)
def page(i):
    d=W/f'{i:03}'
    if (d/'pages.ok').exists() and not (i==97 and not (d/'crop.ok').exists()):return
    with open(d/'pages.log','wb') as log:
        sp.run(['pdftoppm','-scale-to','1050','-gray',*(['-cropbox'] if i==97 else []),F[i],d/'p'],stderr=log,check=True)
    if i==97:(d/'crop.ok').touch()
    (d/'pages.ok').touch()
def get(i,p):
    f=next(f for f in (W/f'{int(i):03}').glob('p-*.pgm*') if int(f.name.split('.')[0][2:])==int(p))
    return io.BytesIO(gzip.decompress(f.read_bytes())) if f.suffix=='.gz' else f
if __name__=='__main__':
    with cf.ThreadPoolExecutor(4) as pool:list(pool.map(page,range(len(F))))

"""Digitize the FPU profiles. Compare with the 2005 raster without optimizing alignment."""
from texts import *
from xml.etree import ElementTree as ET
import numpy as np
from pages import cv
for ident,pg in ((27,6),(83,10)):
    f=F[ident]
    if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=M[f.name]['sha256']:
        raise SystemExit(f'Missing or different PDF, see METHODS.md • {f}')
    out=W/f'{ident:03}'
    out.mkdir(exist_ok=True,parents=True)
    sp.run(['pdfimages','-png','-p',f,out/'im'],check=True)
src=W/'083/figure.svg'
sp.run(['pdftocairo','-f','10','-l','10','-svg',F[83],src],check=True)
paths=[p.get('d') for p in ET.parse(src).iter() if p.get('transform') and len(p.get('d',''))>10000]
assert len(paths)==6
raster=cv.imread(str(W/'027/im-006-005.png'),0)
out=[]; stats=[]
for j,(letter,top,y0,y1) in enumerate([('d',.25,331,88),('c',1.5,766,524),('b',.08,1202,959)]):
    curves=paths[2*j:2*j+2]
    items=[list(map(float,re.findall(r'[0-9.]+',s))) for d in curves for s in d.split('M') if s.strip()]
    lo,hi=items[0][1::2]
    lines=np.array([v for v in items if len(v)==4 and .53<v[2]-v[0]<.59])
    print(letter,len(lines),lines[0],lines[-1],len(set(lines.ravel()[::2])))
    assert len(lines)==127
    assert np.max(abs(lines[1:,:2]-lines[:-1,2:]))<.005
    x,y=np.vstack((lines[0,:2],lines[:,2:])).T
    E=top*(y-lo)/(hi-lo)
    xx=np.rint(462+234*(x-x[0])/(x[-1]-x[0])).astype(int)
    yy=np.rint(y0+(y1-y0)*E/top).astype(int)
    # Check ink at one pixel. Use every nonzero circular shift as a control.
    ink=(raster<128).astype("uint8")
    h=[int(ink[np.roll(yy,k),xx].sum()) for k in range(128)]
    for i in range(128):
        out.append([letter,i+1,x[i],y[i],E[i],xx[i],yy[i],ink[yy[i],xx[i]]])
    a=np.sqrt((np.sqrt(1+4*E.mean())-1)/4)
    stats.append([letter,top,E.sum(),E.mean(),a,E.argmax()+1,E.max(),h[0],np.median(h[1:]),max(h[1:])])
    print(stats[-1])
write('fpu_profiles','panel site x_svg y_svg digitized_energy x_027 y_027 ink_1px',out)
write('fpu_check','panel axis_max sum mean pure_mode_amplitude site_max max_energy ink_hits_out_of_128 median_shift_hits max_shift_hits',stats)
# Test the captions and energy definition without simulating the system.
data=[]
for a in [.126,.15,.225,.225496,.425]:
    e=2*a**2+4*a**4
    data.append([a,e,128*e,2*e,e])
write('fpu_amplitudes','a E1_over_N E1_128 E2_over_N_squared E46_at_rest',data)
# Compare space-time images in (a) with vertically flipped controls.
bands=[]
for n,y,w,h in [(0,247,214,986),(1,17,214,191)]:
    b=cv.imread(str(W/f'083/im-010-{n:03}.png'),0)
    a=raster[y:y+h,62:62+w]
    z=cv.resize(b,(w,h),interpolation=cv.INTER_AREA)
    for flip in [False,True]:
        corr=np.corrcoef(a.ravel(),(z[::-1] if flip else z).ravel())[0,1]
        bands.append([n,y,w,h,flip,corr])
write('fpu_bands','image_083 y_027 width height flipped_vertically correlation',bands)

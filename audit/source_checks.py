"""Replay the source comparisons offline. Input file names are in external_sources.tsv."""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile
import xml.etree.ElementTree as ET

import cv2 as cv
import numpy as np
from scipy.special import zeta, gamma
from scipy.spatial import cKDTree
from scipy.optimize import brentq

RESULTS = Path(__file__).resolve().parent / "results"


def read(name):
    with (RESULTS / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def package(path):
    # No extraction, compilation, or PostScript execution.
    with tarfile.open(path, "r:gz") as src:
        return {m.name: src.extractfile(m).read() for m in src if m.isfile() and m.size < 15000000}


def svg(pdf, page, work):
    out = work/"page.svg"
    subprocess.run(["pdftocairo", "-svg", "-f", str(page), "-l", str(page), pdf, out], check=True)
    return [p for p in ET.parse(out).iter() if p.tag.endswith("}path") and "id" not in p.attrib]


def images(pdf, page, work):
    prefix = work/(pdf.name + str(page))
    subprocess.run(["pdfimages", "-png", "-f", str(page), "-l", str(page), pdf, prefix], check=True)
    return [im for p in sorted(work.glob(prefix.name + "-*.png"))
            if (im := cv.imread(str(p), 0)).size > 10000]


def caption(data):
    tex = next(d for k,d in data.items() if k.endswith(".tex"))
    raw = tex.split(b"\\label{greyscales}")[0].rsplit(b"\\caption{", 1)[1]
    return b" ".join(raw.split())


def corr(x, y):
    return np.corrcoef(x.ravel(), y.ravel())[0,1]


def early(pp, older):
    """Read connecting segments in panel order d, c, b with the earlier energies in unit-coupling units."""
    boxes = [(45,187,350,609),(647,789,979,1254),(1278,1420,1710,1969)] if older else [(172,244,403,670),(704,776,982,1268),(1288,1360,1660,1920)]
    result=[]
    for (lo,hi,start,end),top in zip(boxes,[.15,1.2,.05]):
        def line(i):
            return list(map(float,re.findall(r'[-.0-9]+',pp[i].get('d'))))
        left,bot,right,_=line(lo)
        ceiling=line(hi)[1]
        width=(right-left)/(127 if older else 128)
        h={}
        for i in range(start,end):
            d=pp[i].get('d')
            if 'C' in d or 'Z' in d or d.count('L')!=1:continue
            x,y,X,Y=line(i)
            if abs(X-x-width)>.42: continue
            j=round((x-left)/width)
            if abs(x-left-width*j)>.45 or j<0 or j>126:continue
            h[j]=y
            h[j+1]=Y
        if older and lo in (647,1278):
            # The last segment is reversed and appended to the marker at the right edge.
            x,y,X,Y=line(1248 if lo==647 else 1968)[-4:]
            assert x==right and Y==h[126] and abs(x-X-width)<.42
            h[127]=y
        assert set(h)==set(range(128))
        result.append((np.array([h[j] for j in range(128)])-bot)*top/(ceiling-bot))
    return np.array(result)


def fpu(folder, local, work):
    v1, v2, later = [package(folder/k) for k in ("src_nlin_0409049v1", "src_nlin_0409049", "src_1504.01490")]
    assert caption(v1) == caption(later) != caption(v2)
    assert v1["fig5_red.eps"] == v2["fig5_red.eps"]
    assert v1["fig3_red.ps"] == v2["fig3_red.ps"]
    print("Earlier caption", len(caption(v1)), sha(caption(v1)))
    for i in range(1,5):
        old = v2[f"fig{i}.ps"].split(b"\n",2)
        new = later[f"fig{i}.eps"].split(b"\n",2)
        assert old[2] == new[2] and all(x[1].startswith(b"%%BoundingBox:") for x in (old,new))
        if i < 4:
            assert old[0] == new[0]
        print("Shared payload", i, len(old[2]), sha(old[2]))

    pdfs = [folder/k for k in ("pdf_cond-mat_9709204","pdf_nlin_0409049v1",
                              "pdf_nlin_0409049v2","pdf_1504.01490")]
    first, second = early(svg(pdfs[0],29,work),True), early(svg(pdfs[1],9,work),False)
    for label, top, x, y in zip("dcb", [.15,1.2,.05], first, second):
        err = max(abs(x-y))
        shift = max(corr(x,np.roll(y,n)) for n in range(1,128))
        print("Early profiles", label, err, corr(x,y), shift, x.mean(), y.mean())
        assert err/top < .00035 and corr(x,y) > .9999995 and shift < .949

    bands = [images(f,p,work) for f,p in zip(pdfs,[29,9,9,10])]
    for left,right in [(0,1),(2,3)]:
        assert len(bands[left]) == len(bands[right]) == 2
        for a,b in zip(bands[left],bands[right]):
            np.testing.assert_array_equal(a,b)
    raster, = images(local["027"],6,work)
    printed = images(local["083"],10,work)
    for n,y,h in [(0,247,985),(1,17,191)]:
        def score(im):
            x = cv.resize(im, (214,h), interpolation=cv.INTER_AREA)
            return corr(raster[y+4:y+h-4,66:272], x[4:-4,4:-4])

        original, revised = bands[1][n], bands[2][n][::-1]
        control = max(score(np.roll(revised,i,axis=1)) for i in range(1,128))
        print("Strip", n, "journal pair", score(printed[n]), "2005 vs v2", score(revised),
              "2007 vs v2", corr(printed[n],revised), "best shift", control)
        assert score(revised) > control and score(printed[n]) > .52
        for early_strip in (original,original[::-1]):
            scaled = cv.resize(early_strip, (128,len(revised)), interpolation=cv.INTER_AREA)
            assert abs(score(early_strip)) < .017 and abs(corr(printed[n],scaled)) < .017


def coords(p):
    u = np.fromstring(p.get("d").replace("M", " ").replace("L", " "), sep=" ").reshape(-1, 2)
    T = np.fromstring(p.get("transform")[7:-1], sep=",").reshape(3, 2)
    return u @ T[:2] + T[2]


def journal(paths, expected):
    pp = paths(7)
    a, b = coords(pp[144])
    height = a[1] - coords(pp[143])[0, 1]
    fig = (coords(pp[218]) - a) * [200/(b[0]-a[0]), -50/height]
    distances, index = cKDTree(expected).query(fig)
    assert len(index) == 972 and np.all(np.diff(index) > 0) and max(distances) < .006
    # Some intermediate collinear vertices disappear during conversion.
    for i,j in zip(index,index[1:]):
        if j == i+1:
            continue
        assert np.all(expected[i:j+1,0] == expected[i,0]) or np.all(expected[i:j+1,1] == expected[i,1])
    print("Green path", len(fig), np.max(abs(fig-expected[index]),axis=0))
    for page, frame, start, j, amp in [(7,225,255,5,160), (7,268,298,15,160),
                                        (8,173,203,5,60), (8,216,246,5,160)]:
        pp = paths(page)
        left, right = coords(pp[frame])
        height = left[1]-coords(pp[frame+16])[1, 1]
        alpha, value = ((np.vstack([coords(p) for p in pp[start:start+4]])-left)
                        * [2/(right[0]-left[0]), -2/height] + [1, -1]).T
        grid = np.round(alpha, 2)
        pred = threshold(j, amp, grid)
        print(page, j, amp, len(value), max(abs(grid-alpha)), max(abs(pred-abs(value))))
        assert max(abs(grid-alpha)) < .00005 and max(abs(pred-abs(value))) < .0001


def threshold(j, amp, s, q=4):
    d = 2*amp - (q-2)*j*zeta(s)/2
    slope = 1-(q-2)*0.0025
    scale = -2*j*gamma(1-s)*np.sin(np.pi*s/2)
    return (0.02*d/(slope*scale))**(1/(s-1))


def spin(folder, local, work):
    ss = package(folder/"src_2210.13201")

    def points(lines):
        return np.array([list(map(float,t.split()[:2])) for t in lines])

    green = points(ss["AJ2.eps"].splitlines()[1405:13575])
    A,J = np.round((green-[73,365])/[2.17,-6.68], 5).T
    x = .4*np.arange(1,501)
    y = .2+.4*np.arange(125)
    pred = y[None,:] < 2*x[:,None]/zeta(1.05)
    obs = np.zeros_like(pred)
    obs[np.rint(A/.4).astype(int)-1,np.rint((J-.2)/.4).astype(int)] = True
    assert len(green) == obs.sum() == 12170
    np.testing.assert_array_equal(obs,pred)
    ratios = 2*x[:,None]/y[None,:]
    print("Effective alpha bounds", [brentq(lambda t:zeta(t)-k,1.00001,2)
                                     for k in (min(ratios[obs]), max(ratios[~obs]))])
    for j,a in [(5,160),(15,160),(5,60)]:
        lines = ss[f"kcj{j}A{a}.eps"].splitlines()
        for start in [708,914]:
            xp,yp = points(lines[start:start+95]+lines[start+103:start+198]).T
            alpha = np.round(1+(xp-78)/214.5,2)
            np.testing.assert_array_equal(alpha,np.r_[105:200,201:296]/100)
            k = (196.5-yp)/165.5 * (1 if start == 708 else -1)
            errors = [max(abs(k-threshold(j,a,alpha,q))) for q in (4,2)]
            print("J, A, maximum errors with q=4 and q=2", j,a,*errors)
            assert errors[0] < .0000031 and errors[1] > .001
    journal(lambda p: svg(local["017"], p, work), np.column_stack([A,J]))


def passage(path, page):
    import unicodedata
    text = subprocess.check_output(["pdftotext","-f",str(page),"-l",str(page),path,"-"]).decode()
    text = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", unicodedata.normalize("NFKC", text).lower())
    words = re.findall(r"[a-z]+", text)
    start = words.index("remarkable")-1
    end = words.index("infrared", start)+3
    return words[start:end]


def overlap(x, y):
    row = [0]*(len(y)+1)
    run = [0]*(len(y)+1)
    best = 0
    for word in x:
        last, prev = row, run
        row, run = [0], [0]
        for j, other in enumerate(y):
            row.append(last[j]+1 if word == other else max(last[j+1],row[-1]))
            run.append(prev[j]+1 if word == other else 0)
        best = max(best, max(run))
    return len(x), len(y), row[-1], best


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="External files as named in external_sources.tsv")
    parser.add_argument("pdfs", type=Path, help="Inventory copies of 017, 027 and 083")
    args = parser.parse_args()
    local = {}
    for r in read("inventory.tsv"):
        if r["id"] in ("017","027","083"):
            path = args.pdfs/r["file"]
            if sha(path.read_bytes()) != r["verified_sha256"]:
                raise ValueError(path.name)
            local[r["id"]] = path
    for r in read("external_sources.tsv"):
        path = args.folder/r["file"]
        if sha(path.read_bytes()) != r["sha256"]:
            raise ValueError(path.name)
    with tempfile.TemporaryDirectory() as work:
        fpu(args.folder,local,Path(work))
        spin(args.folder,local,Path(work))
    x = passage(local["017"],8)
    for name,p,expected in [("pdf_nlin_0512013",27,(48,48,39,12)),
                            ("Chaos2006.pdf",12,(48,47,36,14)), ("CNSNS2006-1.pdf",12,(48,47,34,12))]:
        result = overlap(x,passage(args.folder/name,p))
        print("Conclusion",name,result)
        assert result == expected


if __name__ == "__main__":
    main()

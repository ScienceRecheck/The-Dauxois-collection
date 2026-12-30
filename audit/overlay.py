"""Standalone interactive overlay. Poppler extracts the original image from the PDF."""
import base64,csv
from pathlib import Path
src=Path('work/027/im-006-005.png')
uri='data:image/png;base64,'+base64.b64encode(src.read_bytes()).decode()
with open('results/fpu_profiles.tsv') as stream:
    data=list(csv.DictReader(stream,delimiter='\t'))
assert len(data)==384
out=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>FPU profile overlay</title>
<style>
body{max-width:1130px;margin:auto;padding:2vw 4vw;font:17px/1.53 system-ui;color:#183544;background:#f5f7f8}
h1{font-size:clamp(23px,3vw,38px);letter-spacing:-.03em;line-height:1.13}
a{color:#006959}header{font-weight:600;letter-spacing:.06em;font-size:13px}
section{position:sticky;top:0;background:#e1eeef;padding:14px;z-index:2;border-bottom:1px solid #a6c5cc}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(290px,100%),1fr));gap:15px;margin-top:1.4em}
article{background:white;border:1px solid #cad7df;padding:14px;border-radius:8px}
svg{display:block;width:100%;margin:12px auto} h2{margin:0;font-size:19px}
input{accent-color:#c63311;vertical-align:middle}circle{fill:#fc4c1a;stroke:#fff;stroke-width:.35}
span{color:#aa3713;font-weight:650}small{font-variant-numeric:tabular-nums}p{max-width:88ch}
body:has(#hide:checked) g{opacity:0!important}label{margin-right:1em}
</style>
<header><a href="../REPORT.md">REPORT</a>　/　1D FPU CHECK</header>
<h1>Three energy profiles, two reported amplitudes</h1>
<p>The black traces come from Figure 3 (2005), labeled <b>a = 0.15</b>. The <span>orange dots</span> mark the 128 vertices per curve extracted from Figure 2 (2007), labeled <b>a = 0.126</b>. The overlay uses the axis limits of each plot. The profiles appear in chronological order.</p>
<section><label><input id="hide" type="checkbox"> Hide the 2007 points</label>
<label>Opacity <input type="range" min="0" max="1" step=".05" value=".95" oninput="document.querySelectorAll('g').forEach(el=>el.style.opacity=this.value)"></label></section><main>''']
for lab,t,y in [('b','500',905),('c','30,000',470),('d','1,000,000',34)]:
    rows=[r for r in data if r['panel']==lab]
    mean=sum(float(r['digitized_energy']) for r in rows)/128
    out.append(f'<article><h2>({lab})　t = {t}</h2><svg xmlns="http://www.w3.org/2000/svg" viewBox="344 {y} 381 354"><image width="725" height="1269" href="{uri}"/><g opacity=".95">')
    for r in rows:
        out.append(f'<circle cx="{float(r["x_027"])+.5}" cy="{float(r["y_027"])+.5}" r="1.45"><title>Site {r["site"]} · E ≈ {float(r["digitized_energy"]):.6f}</title></circle>')
    out.append(f'</g></svg><small>Estimated mean energy ≈ {mean:.7f}</small></article>')
out.append('''</main>
<p>The 2007 paper gives E/N = 2a² + 4a⁴. This predicts <b>0.047025</b> for 0.15 and <b>0.0327602</b> for 0.126. All three profiles are consistent with the first value. The lines and markers are thick, so an individual point landing on a line provides little evidence by itself.</p>
<p><a href="https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=6">2005 · p. 6</a>　<a href="https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=10">2007 · p. 10</a>　<a href="https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=5">Energy relation</a>　<a href="results/fpu_profiles.tsv">384 positions</a></p></html>''')
Path('FPU.html').write_text('\n'.join(out))

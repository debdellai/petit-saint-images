#!/usr/bin/env python3
"""Génère les 5 slides du carrousel "saint du jour" (charte bleu nuit et or).
Usage : python3 generer_carrousel.py jour.json dossier_sortie
Nécessite google-chrome (headless). Voir FICHE-STYLE.md pour le format du JSON.
"""
import json, subprocess, sys, os, tempfile, html

def e(s): return html.escape(s, quote=False)

HEAD = '''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,500&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
html,body{margin:0;width:1080px;height:1080px}
.p{width:1080px;height:1080px;position:relative;overflow:hidden;background:radial-gradient(circle at 50% 30%,#2c4a8c 0,#14234a 70%);color:#f6efe0;text-align:center;font-family:Inter,sans-serif}
.halo{position:absolute;left:50%;top:300px;width:620px;height:620px;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(232,196,110,.45),rgba(232,196,110,0) 70%)}
.frame{position:absolute;inset:44px;border:2px solid rgba(232,196,110,.45);border-radius:28px}
.in{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 130px}
.d{font:italic 500 46px "Cormorant Garamond",serif;color:#e8c46e}
.n{font:600 150px/1 "Cormorant Garamond",serif;margin:14px 0 30px}
.h{font:600 86px/1.05 "Cormorant Garamond",serif;margin:12px 0 36px}
.t{font:400 34px/1.5 Inter,sans-serif;opacity:.92}
.t b{color:#e8c46e;font-weight:600}
.pr{font:600 44px/1.5 Inter,sans-serif;margin-top:28px}
.m{font:400 34px/1.4 Inter,sans-serif;opacity:.9;margin-top:22px}
.m i{font-family:"Cormorant Garamond",serif;font-size:42px}
.sep{width:120px;height:2px;background:#e8c46e;margin:40px auto;opacity:.8}
.x{position:absolute;bottom:84px;left:0;right:0;font:500 26px Inter,sans-serif;color:#e8c46e}
.pg{position:absolute;top:84px;right:96px;font:500 24px Inter,sans-serif;color:#e8c46e;opacity:.8}
.card{width:100%;border:2px solid rgba(232,196,110,.55);border-radius:24px;padding:14px 34px;background:rgba(10,20,45,.35);text-align:left}
.cr{display:grid;grid-template-columns:230px 1fr;gap:18px;padding:16px 0;font:400 29px/1.35 Inter,sans-serif;border-bottom:1px solid rgba(232,196,110,.25)}
.cr:last-child{border-bottom:0}
.cl{font:italic 500 34px/1.2 "Cormorant Garamond",serif;color:#e8c46e}
.cr b{color:#e8c46e;font-weight:600}
.ico{font-size:150px;line-height:1;margin-bottom:10px}
.tr{display:flex;flex-direction:column;gap:26px;margin:20px 0 6px;width:100%}
.tr div{font:400 32px/1.35 Inter,sans-serif}
.tr div b{color:#e8c46e;font-weight:600}
.tr .k{display:block;font:600 52px/1.1 "Cormorant Garamond",serif;color:#e8c46e;margin-bottom:4px}
</style></head><body><div class="p"><div class="halo"></div><div class="frame"></div>'''

def b(s):  # **mot** -> or, __mot__ -> italique
    out, parts = '', e(s).split('**')
    for i, p in enumerate(parts): out += f'<b>{p}</b>' if i % 2 else p
    parts, out2 = out.split('__'), ''
    for i, p in enumerate(parts): out2 += f'<i>{p}</i>' if i % 2 else p
    return out2

def carte(j, lp):
    c = j["carte"]
    rows = [("Origine", c.get("origine")), ("Son voyage", c.get("voyage")), ("Autour du monde", c.get("monde")), ("En France", c.get("france"))]
    rows = "".join(f'<div class="cr"><span class="cl">{e(t)}</span><span>{b(v)}</span></div>' for t, v in rows if v)
    return (f'<div class="in" style="padding:0 110px"><div class="d">Carte d\'identité du prénom</div>'
            f'<div class="h" style="font-size:110px;margin:6px 0 30px">{e(j["prenom_principal"])}</div>'
            f'<div class="card">{rows}</div>'
            f'<div class="t" style="margin-top:30px;font-size:28px;opacity:.88">Fêtés aujourd\'hui : {e(", ".join(j["prenoms"]))}</div></div>')

def main(src, outdir):
    j = json.load(open(src, encoding='utf-8'))
    n = j['nom_saint']; date = j['date_texte']
    prenoms = j['prenoms']
    if len(prenoms) > 3:
        mid = (len(prenoms) + 1) // 2
        lp = ' · '.join(map(e, prenoms[:mid])) + '<br>' + ' · '.join(map(e, prenoms[mid:]))
    else:
        lp = ' · '.join(map(e, prenoms))
    size = 150 if len(n) <= 13 else 110 if len(n) <= 20 else 84
    ico = f'<div class="ico">{e(j["picto"])}</div>' if j.get('picto') else ''
    S = [
      f'<div class="in"><div class="d">{e(date)}</div><div class="n" style="font-size:{size}px">{e(n)}</div><div class="t">Bonne fête à {"toutes" if j.get("accord")=="préférée" else "tous"} les<br><b>{e(", ".join(prenoms[:4]))}{"…" if len(prenoms)>4 else ""}</b></div>' + (f'<div class="sep" style="margin:34px auto"></div><div class="t" style="font-size:28px;opacity:.88">Aussi fêtés ce jour : {e(", ".join(j["aussi_fetes"]))}</div>' if j.get("aussi_fetes") else '') + f'</div><div class="x">Glissez pour découvrir son histoire ➜</div>',
      f'<div class="in"><div class="d">{e(j.get("qui","Qui était-il ?"))}</div><div class="h">{e(j["titre_histoire"])}</div><div class="t">{b(j["histoire"])}</div><div class="sep"></div><div class="t" style="font-style:italic">{e(j["pensee"])}</div></div>',
      f'<div class="in">{ico}<div class="d">Le saviez-vous ?</div><div class="h" style="font-size:78px">{e(j["anecdote_titre"])}</div><div class="t">{b(j["anecdote"])}</div></div>',
      carte(j, lp),
      f'<div class="in"><div class="d">{e(j["caractere_titre"])}</div><div class="tr">' + ''.join(f'<div><span class="k">{e(t)}</span>{b(d)}</div>' for t, d in j["traits"]) + f'</div><div class="sep" style="margin:30px auto"></div><div class="t">Taguez votre <b>{e(j["prenom_principal"])}</b> {e(j.get("accord","préféré"))} 👇</div></div><div class="x">✦ Bonne fête à {e(j["bonne_fete_a"])} ✦</div>',
    ]
    os.makedirs(outdir, exist_ok=True)
    tmp = tempfile.mkdtemp()
    for i, s in enumerate(S, 1):
        f = os.path.join(tmp, f's{i}.html')
        open(f, 'w', encoding='utf-8').write(HEAD + s + f'<div class="pg">{i}/{len(S)}</div></div></body></html>')
        out = os.path.join(outdir, f'slide-{i}.png')
        subprocess.run(['timeout', '60', 'google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu',
                        '--hide-scrollbars', '--window-size=1080,1080', '--virtual-time-budget=8000',
                        f'--screenshot={out}', 'file://' + f], capture_output=True)
        print(out)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

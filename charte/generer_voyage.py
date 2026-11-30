#!/usr/bin/env python3
"""Génère le carrousel hebdomadaire « Le voyage d'un prénom » (charte bleu nuit et or).
Usage : python3 generer_voyage.py voyage.json dossier_sortie
JSON : {"prenom": "...", "accroche": "...", "etapes": [{"etiquette": "...", "titre": "...", "texte": "..."}, ...] (3 à 5),
        "monde": "Andrew (anglais), ...", "question": "Et vous, ... ?"}
Dans les textes : **mot** = en or, __mot__ = italique.
"""
import json, subprocess, sys, os, tempfile
from generer_carrousel import HEAD, e, b

def main(src, outdir):
    j = json.load(open(src, encoding='utf-8'))
    p = j["prenom"]
    size = 170 if len(p) <= 8 else 130 if len(p) <= 12 else 100
    S = [f'<div class="in"><div class="d">Le voyage d\'un prénom</div><div class="n" style="font-size:{size}px">{e(p)}</div><div class="t">{b(j["accroche"])}</div></div><div class="x">Glissez pour le suivre ➜</div>']
    for k, et in enumerate(j["etapes"], 1):
        S.append(f'<div class="in"><div class="d">{e(et["etiquette"])}</div><div class="h" style="font-size:80px">{e(et["titre"])}</div><div class="t">{b(et["texte"])}</div></div>')
    S.append(f'<div class="in"><div class="d">Autour du monde</div><div class="h" style="font-size:80px">{e(p)} se dit aussi…</div><div class="t">{b(j["monde"])}</div><div class="sep"></div><div class="t">{b(j["question"])} 👇</div></div><div class="x">✦ Le Petit Saint du Jour ✦</div>')
    os.makedirs(outdir, exist_ok=True)
    tmp = tempfile.mkdtemp()
    for i, s in enumerate(S, 1):
        f = os.path.join(tmp, f's{i}.html')
        open(f, 'w', encoding='utf-8').write(HEAD + s + f'<div class="pg">{i}/{len(S)}</div></div></body></html>')
        out = os.path.join(outdir, f'slide-{i}.png')
        subprocess.run(['timeout', '60', 'google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                        '--window-size=1080,1080', '--virtual-time-budget=8000', f'--screenshot={out}', 'file://' + f], capture_output=True)
        print(out)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

# Contrôle des renvois : annexes, chapitres, fiches Y, ancres d'images.
import re, os, sys, glob
D = sys.argv[1] if len(sys.argv) > 1 else 'content-emma'
files = {os.path.basename(p)[:-3]: open(p, encoding='utf-8').read() for p in glob.glob(os.path.join(D, '*.md'))}
nY = len(re.findall(r'^## Y\.\d+', files.get('Y', ''), re.M))
bad = 0
for k, s in sorted(files.items()):
    for a in set(re.findall(r'annexe ([A-Z])\b', s)):
        if a not in files: print(f'{k}.md | annexe inconnue {a}'); bad += 1
    for c in set(re.findall(r'chap\. (\d\d)', s)):
        if c not in files: print(f'{k}.md | chapitre inconnu {c}'); bad += 1
    for f in set(re.findall(r'fiche (\d+)', s)):
        if int(f) > nY: print(f'{k}.md | fiche Y inconnue {f}'); bad += 1
pl = open('image-placements-emma.js', encoding='utf-8').read()
for unit, body in re.findall(r"module\.exports\['(\w+)'\]\s*=\s*\[(.*?)\n\];", pl, re.S):
    for pat in re.findall(r"after: '((?:[^'\\]|\\.)*)'", body):
        s = files.get(unit, '')
        rx = pat.replace("\\u2019", "’").replace('\\u00e9', 'é').replace('\\u00e0', 'à')
        if not any(re.search(rx, l.lstrip('# ')) for l in s.split('\n')): print(f'{unit}.md | ancre d’image perdue | {pat}'); bad += 1
print(f'{bad} anomalies ; {nY} fiches Y')

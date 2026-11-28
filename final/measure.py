import re, subprocess, sys
pdf=sys.argv[1]; last=int(sys.argv[2]) if len(sys.argv)>2 else 100
subprocess.run(['pdftotext','-bbox-layout','-f','1','-l',str(last),pdf,'bbox.html'])
html=open('bbox.html',encoding='utf-8').read()
pages=re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', html, flags=re.S)
txt=subprocess.run(['pdftotext','-layout','-f','1','-l',str(last),pdf,'-'],capture_output=True,text=True).stdout.split('\f')
fills={}
for i,(w,h,body) in enumerate(pages, start=1):
    h=float(h); blocks=re.findall(r'<block xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">', body)
    ys=[float(b[3]) for b in blocks if float(b[1])>40 and float(b[3])<h-45]
    fills[i]=round((max(ys,default=40)-40)/(h-85),2)
chap={}
for i,p in enumerate(txt[:last], start=1):
    first=[l.strip() for l in p.split('\n') if l.strip()]; hd=first[0] if first else ''
    m=re.match(r'^(\d\d) [-·] ', hd)
    key=m.group(1) if m else ('GLO' if 'GLOSSAIRE' in hd.upper() else ('BIB' if 'BIBLIO' in hd.upper() else None))
    if key: chap.setdefault(key,[]).append(i)
tot=0
for k in chap:
    pg=chap[k]; tot+=len(pg) if k not in ('GLO','BIB') else 0
    print(f"{k}: pdf {pg[0]}-{pg[-1]} ({len(pg)} p) fin {fills[pg[-1]]:.2f} | fills {[fills[p] for p in pg]}")
print('pages chapitres 00-18 :', tot)

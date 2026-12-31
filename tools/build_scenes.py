import sys, json, os, statistics
sys.path.insert(0,'/workspace/nonogram/tools')
import scene as SC, scenes_all as A, scenes_proof as P
from PIL import Image
CACHE='/workspace/out/scenes50'
PACK='/workspace/nonogram/app/src/main/assets/packs.txt'

# scene objects by name
SCENES={sc['name']:sc for sc in A.SCENES}
for sc,nm in ((P.S1,'قطة ٢'),(P.S2,'بومة'),(P.S5,'فيل'),(P.S3,'صياد'),(P.S4,'كأس شاي')):
    SCENES[nm]=sc

lines=[l.rstrip('\n') for l in open(PACK,encoding='utf-8') if l.strip()]
new3=[l for l in lines if len(l.split('|'))>=9 and l.split('|')[6]=='3']
names=[l.split('|')[1] for l in new3]
missing=[n for n in names if n not in SCENES]
print('level-3 lines', len(names), 'missing scenes', missing)
rows=[]
for nm in names:
    sc=SCENES[nm]; d=json.load(open(os.path.join(CACHE, nm.replace(' ','_')+'.json')))
    b={(y,x) for (y,x) in d['bits']}
    art=SC.load(sc)
    rows.append(dict(name=nm, cat=sc['cat'], scene=sc, bits=b, art=art, tech=d['tech'],
                     line_pct=d['line_pct'], fill=round(len(b)/225,2), colours=len(sc['palette']),
                     unique=SC.measure(b)['unique']))
lp=[r['line_pct'] for r in rows]
print('n',len(rows),'tech',{t:sum(1 for r in rows if r['tech']==t) for t in ('PROBE1','PROBE2','DEEP','LINE')})
print('line_pct med',statistics.median(lp),'min',min(lp),'max',max(lp))
print('fill med',statistics.median(r['fill'] for r in rows),'colours med',statistics.median(r['colours'] for r in rows))
print('all unique', all(r['unique'] is True for r in rows))
# sheet: 10 per row, artwork over board
cell=12; cols=10; w=15*cell
rowsn=(len(rows)+cols-1)//cols
im=Image.new('RGB',(cols*(w+6)+6, rowsn*(2*w+10)+6), '#CFCFCF')
for k,r in enumerate(rows):
    cx=(k%cols)*(w+6)+6; cy=(k//cols)*(2*w+10)+6
    im.paste(SC.art_image(r['scene'],cell),(cx,cy))
    im.paste(SC.board_image(r['bits'],cell),(cx,cy+w+4))
im.save('/workspace/out/sheet_50.png')
print('sheet /workspace/out/sheet_50.png', im.size)
json.dump([{k:v for k,v in r.items() if k not in ('scene','art')} for r in rows],
          open('/workspace/out/scenes50_measure.json','w'), ensure_ascii=False)

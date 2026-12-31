import sys, json, os
sys.path.insert(0,'/workspace/nonogram/tools')
import scene as SC, scenes_all as A, scenes_proof as P
CACHE='/workspace/out/scenes50'
PACK='/workspace/nonogram/app/src/main/assets/packs.txt'
B36='0123456789abcdefghijklmnopqrstuvwxyz'

SCENES={sc['name']:sc for sc in A.SCENES}
for sc,nm in ((P.S1,'قطة ٢'),(P.S2,'بومة'),(P.S5,'فيل'),(P.S3,'صياد'),(P.S4,'كأس شاي')):
    SCENES[nm]=sc

lines=[l.rstrip('\n') for l in open(PACK,encoding='utf-8') if l.strip()]
out=[]; done=0; report=[]
for l in lines:
    f=l.split('|')
    if len(f)>=9 and f[6]=='3':
        nm=f[1]; sc=SCENES[nm]; d=json.load(open(os.path.join(CACHE, nm.replace(' ','_')+'.json')))
        b={(y,x) for (y,x) in d['bits']}
        art=SC.load(sc)
        # palette: fixed order of first appearance
        pal=[]
        for y in range(15):
            for x in range(15):
                c=sc['palette'][art[y][x]]
                if c not in pal: pal.append(c)
        assert len(pal)<=36, (nm, len(pal))
        digits=''.join(B36[pal.index(sc['palette'][art[y][x]])] for y in range(15) for x in range(15))
        bits=''.join('1' if (y,x) in b else '0' for y in range(15) for x in range(15))
        band='p2' if d['tech']=='PROBE2' else 'p1'
        out.append(f"{f[0]}|{nm}|15|{bits}|{','.join(pal)}|{digits}|3|1|logic|{band}")
        done+=1
        report.append(dict(name=nm, tech=d['tech'], line_pct=d['line_pct'], fill=d['fill'], colours=len(pal)))
    else:
        out.append(l)
open(PACK,'w',encoding='utf-8').write('\n'.join(out)+'\n')
print('rewrote', done, 'level-3 lines; total lines', len(out))
json.dump(report, open('/workspace/out/scenes50_measure.json','w'), ensure_ascii=False, indent=0)

import sys,json,random,time;sys.path.insert(0,'.')
from solver import *
from metrics import metr
d=json.load(open('masks.json'));T=int(sys.argv[1]);TARGET=int(sys.argv[2])
G=lambda b:[b[i*15:(i+1)*15] for i in range(15)]
def okshape(b):
    g=G(b)
    if any('1' not in r for r in g) or any(all(g[y][x]=='0' for y in range(15)) for x in range(15)): return False
    return 0.38<=b.count('1')/225<=0.58
t0=time.time();rnd=random.Random(5)
for name,v in d.items():
    if v.get('fail') or v['score']>=0.7 or v.get('tuned'): continue
    if time.time()-t0>T: break
    b=v['mask'];m=metr(G(b));best=abs(m[1]-TARGET)
    for it in range(1200):
        nb=list(b)
        for _ in range(rnd.randint(1,2)):
            i=rnd.randrange(225);nb[i]='1' if nb[i]=='0' else '0'
        nb=''.join(nb)
        if not okshape(nb):continue
        m2=metr(G(nb));e=abs(m2[1]-TARGET)
        if e<=best:b=nb;best=e;m=m2
        if best<=3:break
    u,l,p=solution_info(G(b))
    v['tuned']=1
    if u and p:
        v['mask']=b;print(name,'stuck',m[1],'gpl %.2f'%m[0],'line' if l else 'probe1',flush=True)
    else: print(name,'kept old',(u,l,p),flush=True)
    json.dump(d,open('masks.json','w'),ensure_ascii=False)

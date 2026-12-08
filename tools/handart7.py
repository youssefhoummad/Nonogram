# Mask + full-colour scenes. Usage: python3 handart7.py [seconds_budget]  (resumable, cache masks.json)
import json,os,sys,time,random,itertools
sys.path.insert(0,'.')
import handart3,handart4,handart5,handart6,handart8,handart9,handart10,handart11,handart12,handart13
from solver import difficulty,solution_info,clues
SCENES=[k for k,v in handart3.ART.items() if len(v[1])==15]
SKY1='#9FD3F0';SKY2='#C4E4F3';GRD='#E3EFD6'
def bg(name,x,y):
    if name=='مدينة تحت النجوم': return '#FFF3B0'
    if name in ('غروب على البحر',): return '#FFD9A0'
    if name in ('جبال مثلجة','سلة فواكه'): return '#F2F7FB'
    return SKY1 if y<5 else SKY2 if y<10 else GRD
def colors_of(name):
    cat,rows,cm=handart3.ART[name];fg=[[None]*15 for _ in range(15)];C=[[None]*15 for _ in range(15)]
    for y,r in enumerate(rows):
        for x,ch in enumerate(r):
            if ch!='.': fg[y][x]=cm[ch];C[y][x]=cm[ch]
            else: C[y][x]=bg(name,x,y)
    return cat,C,fg
def gpl(g):
    n=len(g);ls=[clues([int(c) for c in r]) for r in g]+[clues([int(g[y][x]) for y in range(n)]) for x in range(n)]
    return sum(len(c) for c in ls)/len(ls)
def G(bits): return [''.join(bits[y*15:(y+1)*15]) for y in range(15)]
def ok_lines(g): return not(any('1' not in r for r in g) or any('1' not in ''.join(r[x] for r in g) for x in range(15)))
def score(bits):
    g=G(bits)
    if not ok_lines(g): return None
    d=difficulty(g)
    if d is None:
        u=solution_info(g)
        return -1.0 if (u[0] and u[2]) else None
    return d[1]
def solve_scene(name,budget):
    cat,C,fg=colors_of(name);flat=[C[y][x] for y in range(15) for x in range(15)]
    cols=sorted(set(flat));orig=['1' if fg[y][x] else '0' for y in range(15) for x in range(15)]
    cands=[orig]
    cnt={c:flat.count(c) for c in cols}
    if len(cols)<=16:
        sub=[]
        for r in range(1,len(cols)):
            for S in itertools.combinations(cols,r):
                f=sum(cnt[c] for c in S)/225
                if .33<=f<=.6: sub.append(S)
        random.Random(name).shuffle(sub);sub=sub[:300]
        scored=[]
        for S in sub:
            bits=['1' if c in S else '0' for c in flat]
            if ok_lines(G(bits)):
                gg=G(bits);edges=sum(1 for y in range(15) for x in range(14) if gg[y][x]!=gg[y][x+1])+sum(1 for y in range(14) for x in range(15) if gg[y][x]!=gg[y+1][x])
                scored.append((gpl(gg)-edges/60,bits))
        scored.sort(key=lambda t:-t[0]);cands+= [b for _,b in scored[:8]]
    t0=time.time();best=None;bs=None
    for bits in cands:
        if time.time()-t0>budget*0.5: break
        s=score(bits)
        if s is not None and (best is None or s<best): best=s;bs=bits
    rnd=random.Random('f'+name)
    base=bs or orig
    while time.time()-t0<budget:
        b=base[:] if bs else orig[:]
        for _ in range(rnd.randint(1,3)):
            i=rnd.randrange(225);b[i]='0' if b[i]=='1' else '1'
        f=sum(1 for c in b if c=='1')/225
        if not .3<=f<=.65: continue
        s=score(b)
        if s is not None and (best is None or s<best): best=s;bs=b;base=b
        if best is not None and best<0: break
    return None if bs is None else {'cat':cat,'mask':''.join(bs),'colors':flat,'score':best}
if __name__=='__main__':
    budget_total=float(sys.argv[1]) if len(sys.argv)>1 else 100
    cache=json.load(open('masks.json')) if os.path.exists('masks.json') else {}
    t0=time.time()
    for name in SCENES:
        if name in cache: continue
        if time.time()-t0>budget_total-9: break
        r=solve_scene(name,8)
        cache[name]=r if r else {'fail':True}
        print(name,None if not r else (round(r['score'],2),round(sum(c=='1' for c in r['mask'])/225,2)),flush=True)
    json.dump(cache,open('masks.json','w'),ensure_ascii=False)
    print('done',len([k for k in SCENES if k in cache]),'of',len(SCENES))

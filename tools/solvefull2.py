# Size-generic mask search for full-grid scenes. Per-size targets: 5x5 easy (f1>=0.6), 10x10 easy-medium (f1>=0.35), 15x15 deduction (score<0.7).
import sys,json,random,itertools,time
sys.path.insert(0,'.')
import handart3,handart11,handart12,handart13
from solver import difficulty,solution_info,clues
def G(bits,n): return [''.join(bits[y*n:(y+1)*n]) for y in range(n)]
def ok_lines(g):
    n=len(g)
    return not(any('1' not in r for r in g) or any('1' not in ''.join(r[x] for r in g) for x in range(n)))
def gpl(g):
    n=len(g);ls=[clues([int(c) for c in r]) for r in g]+[clues([int(g[y][x]) for y in range(n)]) for x in range(n)]
    return sum(len(c) for c in ls)/len(ls)
def score(g):
    if not ok_lines(g): return None
    d=difficulty(g)
    if d is None:
        u=solution_info(g)
        return -1.0 if (u[0] and u[2]) else None
    return d[1]
def accept(n,s):
    if s is None: return False
    if n==5: return s>=0.6
    if n==10: return 0.35<=s
    return s<0
def solve(name,budget=60):
    cat,rows,cm=handart3.ART[name];n=len(rows)
    assert all(len(r)==n for r in rows)
    flat=[cm[ch] for r in rows for ch in r]
    assert None not in flat
    cols=sorted(set(flat));cnt={c:flat.count(c) for c in cols};N2=n*n
    sub=[]
    for r in range(1,len(cols)+1):
        for S in itertools.combinations(cols,r):
            f=sum(cnt[c] for c in S)/N2
            if .33<=f<=.62: sub.append(S)
    rnd=random.Random(name);rnd.shuffle(sub)
    scored=[]
    for S in sub[:2000]:
        bits=['1' if c in S else '0' for c in flat]
        gg=G(bits,n)
        if ok_lines(gg):
            edges=sum(1 for y in range(n) for x in range(n-1) if gg[y][x]!=gg[y][x+1])+sum(1 for y in range(n-1) for x in range(n) if gg[y][x]!=gg[y+1][x])
            scored.append((gpl(gg)-edges/60,bits))
    scored.sort(key=lambda t:-t[0])
    t0=time.time();best=None;bs=None
    def better(s,b): return b is None or (s<b if n==15 else s>b)
    for _,bits in scored[:12]:
        s=score(G(bits,n))
        if s is not None and better(s,best): best=s;bs=bits
        if accept(n,best): break
    if bs is not None and not accept(n,best):
        rnd2=random.Random('hill'+name);b=bs[:]
        while time.time()-t0<budget:
            nb=b[:]
            for _ in range(rnd2.randint(1,3)):
                i=rnd2.randrange(N2);nb[i]='1' if nb[i]=='0' else '0'
            f=sum(1 for c in nb if c=='1')/N2
            if not .3<=f<=.65: continue
            s=score(G(nb,n))
            if s is not None and better(s,best): best=s;bs=nb;b=nb
            if accept(n,best): break
    return cat,flat,n,best,bs
if __name__=='__main__':
    cache=json.load(open('masks.json'))
    for name in sys.argv[1:]:
        cat,flat,n,best,bs=solve(name)
        ok=accept(n,best)
        if bs is not None and ok:
            cache[name]={'cat':cat,'mask':''.join(bs),'colors':flat,'score':best,'size':n}
            json.dump(cache,open('masks.json','w'),ensure_ascii=False)
        print(name,'n',n,None if bs is None else (round(best,2),round(sum(c=='1' for c in bs)/(n*n),2)),'ACCEPT' if ok else 'REJECT',flush=True)

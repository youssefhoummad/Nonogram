# Multi-seed subset + hill-climb mask search for full-grid scenes that resist the standard search.
import sys,json,random,itertools,time
sys.path.insert(0,'.')
import handart7
from handart7 import colors_of,ok_lines,G,gpl,score
def solve(name,budget=90):
    cat,C,fg=colors_of(name)
    flat=[C[y][x] for y in range(15) for x in range(15)]
    cols=sorted(set(flat));cnt={c:flat.count(c) for c in cols}
    sub=[]
    for r in range(1,len(cols)):
        for S in itertools.combinations(cols,r):
            f=sum(cnt[c] for c in S)/225
            if .33<=f<=.6: sub.append(S)
    t0=time.time();best=None;bs=None
    for seed in range(15):
        rnd=random.Random((name,seed));rnd.shuffle(sub)
        scored=[]
        for S in sub[:400]:
            bits=['1' if c in S else '0' for c in flat]
            if ok_lines(G(bits)):
                gg=G(bits);edges=sum(1 for y in range(15) for x in range(14) if gg[y][x]!=gg[y][x+1])+sum(1 for y in range(14) for x in range(15) if gg[y][x]!=gg[y+1][x])
                scored.append((gpl(gg)-edges/60,bits))
        scored.sort(key=lambda t:-t[0])
        for _,bits in scored[:8]:
            s=score(bits)
            if s is not None and (best is None or s<best): best=s;bs=bits
        if best is not None and best<0: break
        if time.time()-t0>budget*0.5: break
    if bs is not None and best>=0:
        rnd=random.Random('hill'+name);b=bs[:]
        while time.time()-t0<budget and best>=0:
            nb=b[:]
            for _ in range(rnd.randint(1,3)):
                i=rnd.randrange(225);nb[i]='1' if nb[i]=='0' else '0'
            f=sum(1 for c in nb if c=='1')/225
            if not .3<=f<=.65: continue
            s=score(nb)
            if s is not None and s<best: best=s;bs=nb;b=nb
            if best<0: break
    return (cat,flat,best,bs)
if __name__=='__main__':
    names=sys.argv[1:]
    cache=json.load(open('masks.json'))
    for name in names:
        cat,flat,best,bs=solve(name)
        if bs is not None and best is not None and best<0.7:
            cache[name]={'cat':cat,'mask':''.join(bs),'colors':flat,'score':best}
            json.dump(cache,open('masks.json','w'),ensure_ascii=False)
        print(name,None if bs is None else (round(best,2),round(sum(c=='1' for c in bs)/225,2)),flush=True)

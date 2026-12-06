import sys;sys.path.insert(0,'.')
from solver import *
from solver import _prop
from collections import defaultdict
def metr(g):
    h=len(g);w=len(g[0])
    rows=[clues([int(c) for c in r]) for r in g]
    cols=[clues([int(g[y][x]) for y in range(h)]) for x in range(w)]
    gpl=(sum(len(c) for c in rows)+sum(len(c) for c in cols))/(h+w)
    rp=[pats(w,c) for c in rows];cp=[pats(h,c) for c in cols]
    st=[[0]*w for _ in range(h)];_prop(st,rows,cols,rp,cp)
    stuck=sum(1 for r in st for c in r if c==0)
    d=difficulty(g)
    return gpl,stuck,(d[1] if d else None)
if __name__=='__main__':
    L=[l.rstrip('\n').split('|') for l in open('../app/src/main/assets/packs.txt',encoding='utf-8')]
    by=defaultdict(list)
    for l in L:
        if l[2]!='15':continue
        g=[l[3][i*15:(i+1)*15] for i in range(15)]
        m=metr(g);by[l[6]].append((m,l[1]))
    for lv in sorted(by):
        v=by[lv];n=len(v)
        print(lv,n,'gpl %.2f stuck %.1f f1 %s'%(sum(x[0][0] for x in v)/n,sum(x[0][1] for x in v)/n,'%.2f'%(sum(x[0][2] for x in v if x[0][2])/max(1,sum(1 for x in v if x[0][2])))))

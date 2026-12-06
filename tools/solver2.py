# DP line solver, fast for 20-30 sized lines.
from solver import clues
def line_solve(cells,cl):
    """cells: list 0 unk/1 fill/2 empty. Returns new cells or None if contradiction."""
    L=len(cells)
    if cl==[0]: cl=[]
    k=len(cl)
    # can_fill[i][j]: first i cells hold first j blocks exactly, cell i-1 empty or j block just ended handled via DP over positions
    # forward: F[i][j] = prefix of length i is consistent with j blocks placed, and next cell (i) must start free (block ended with separator included)
    INF=False
    F=[[False]*(k+1) for _ in range(L+2)]
    F[0][0]=True
    for i in range(L+1):
        for j in range(k+1):
            if not F[i][j]: continue
            # place empty at i
            if i<L and cells[i]!=1: F[i+1][j]=True
            # place block j at i
            if j<k and i+cl[j]<=L and all(cells[t]!=2 for t in range(i,i+cl[j])) and (i+cl[j]==L or cells[i+cl[j]]!=1):
                ni=i+cl[j]+(1 if i+cl[j]<L else 0)
                F[ni][j+1]=True
    B=[[False]*(k+1) for _ in range(L+2)]
    # backward: B[i][j] = suffix from i can host blocks j..k-1
    for j in range(k+1): B[L+1][j]=(j==k)
    for i in range(L,-1,-1):
        for j in range(k,-1,-1):
            ok=False
            if i==L: ok=(j==k)
            else:
                if cells[i]!=1 and B[i+1][j]: ok=True
                if j<k and i+cl[j]<=L and all(cells[t]!=2 for t in range(i,i+cl[j])) and (i+cl[j]==L or cells[i+cl[j]]!=1):
                    ni=i+cl[j]+(1 if i+cl[j]<L else 0)
                    if B[ni][j+1]: ok=True
            B[i][j]=ok
    if not B[0][0]: return None
    canE=[False]*L;canF=[False]*L
    for i in range(L):
        for j in range(k+1):
            if not F[i][j]: continue
            if cells[i]!=1 and B[i+1][j]: canE[i]=True
            if j<k and i+cl[j]<=L and all(cells[t]!=2 for t in range(i,i+cl[j])) and (i+cl[j]==L or cells[i+cl[j]]!=1):
                ni=i+cl[j]+(1 if i+cl[j]<L else 0)
                if B[ni][j+1]:
                    for t in range(i,i+cl[j]): canF[t]=True
    out=[]
    for i in range(L):
        if canF[i] and not canE[i]: out.append(1)
        elif canE[i] and not canF[i]: out.append(2)
        elif canE[i] and canF[i]: out.append(0)
        else: return None
    return out
def trace(g):
    """Returns (solved, sweeps, f1, f2) using line logic only."""
    h=len(g);w=len(g[0])
    rows=[clues([int(c) for c in r]) for r in g]
    cols=[clues([int(g[y][x]) for y in range(h)]) for x in range(w)]
    st=[[0]*w for _ in range(h)];when=[[0]*w for _ in range(h)]
    sweep=0;ch=True
    while ch:
        ch=False;sweep+=1
        for axis in (0,1):
            for i in range(h if axis==0 else w):
                L=w if axis==0 else h
                cells=[st[i][j] if axis==0 else st[j][i] for j in range(L)]
                new=line_solve(cells,rows[i] if axis==0 else cols[i])
                if new is None: return False,sweep,0,0
                for j in range(L):
                    if new[j] and cells[j]==0:
                        if axis==0: st[i][j]=new[j];when[i][j]=sweep
                        else: st[j][i]=new[j];when[j][i]=sweep
                        ch=True
    tot=w*h
    solved=all(c for r in st for c in r)
    f1=sum(1 for r in when for v in r if v==1)/tot;f2=sum(1 for r in when for v in r if 0<v<=2)/tot
    return solved,sweep,f1,f2

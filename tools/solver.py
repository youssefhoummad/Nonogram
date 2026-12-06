def clues(line):
    r=[];n=0
    for v in list(line)+[0]:
        if v: n+=1
        elif n: r.append(n);n=0
    return r or [0]
def pats(L,cl):
    if cl==[0]: return [0]
    out=[]
    def place(i,start,mask):
        if i==len(cl): out.append(mask);return
        tail=sum(cl[i+1:])+len(cl)-i-1
        for s in range(start,L-cl[i]-tail+1): place(i+1,s+cl[i]+1,mask|(((1<<cl[i])-1)<<s))
    place(0,0,0);return out
def unique_logical(g):
    h=len(g);w=len(g[0])
    rows=[clues([int(c) for c in r]) for r in g]
    cols=[clues([int(g[y][x]) for y in range(h)]) for x in range(w)]
    st=[[0]*w for _ in range(h)]  # 0 unk 1 fill 2 empty
    rp=[pats(w,c) for c in rows];cp=[pats(h,c) for c in cols]
    ch=True
    while ch:
        ch=False
        for axis in (0,1):
            for i in range(h if axis==0 else w):
                L=w if axis==0 else h
                cells=[st[i][j] if axis==0 else st[j][i] for j in range(L)]
                dom=[m for m in (rp[i] if axis==0 else cp[i]) if all(not(cells[j]==1 and not m>>j&1) and not(cells[j]==2 and m>>j&1) for j in range(L))]
                if not dom: return False
                a=0;o=(1<<L)-1
                for m in dom: a|=m;o&=m
                for j in range(L):
                    v=1 if o>>j&1 else 2 if not a>>j&1 else 0
                    if v and cells[j]==0:
                        if axis==0: st[i][j]=v
                        else: st[j][i]=v
                        ch=True
    return all(c!=0 for r in st for c in r)
def ok(g):
    n=sum(c=='1' for r in g for c in r);t=len(g)*len(g[0])
    return 0.28<=n/t<=0.8 and unique_logical(g)


def difficulty(g):
    """Line-solver trace. Returns (sweeps, share of cells fixed in sweep 1, share fixed by sweeps<=2). Lower share = harder."""
    h=len(g);w=len(g[0])
    rows=[clues([int(c) for c in r]) for r in g]
    cols=[clues([int(g[y][x]) for y in range(h)]) for x in range(w)]
    st=[[0]*w for _ in range(h)];when=[[0]*w for _ in range(h)]
    rp=[pats(w,c) for c in rows];cp=[pats(h,c) for c in cols]
    sweep=0;ch=True
    while ch:
        ch=False;sweep+=1
        for axis in (0,1):
            for i in range(h if axis==0 else w):
                L=w if axis==0 else h
                cells=[st[i][j] if axis==0 else st[j][i] for j in range(L)]
                dom=[m for m in (rp[i] if axis==0 else cp[i]) if all(not(cells[j]==1 and not m>>j&1) and not(cells[j]==2 and m>>j&1) for j in range(L))]
                if not dom: return None
                a=0;o=(1<<L)-1
                for m in dom: a|=m;o&=m
                for j in range(L):
                    v=1 if o>>j&1 else 2 if not a>>j&1 else 0
                    if v and cells[j]==0:
                        if axis==0: st[i][j]=v;when[i][j]=sweep
                        else: st[j][i]=v;when[j][i]=sweep
                        ch=True
    tot=w*h
    if any(c==0 for r in st for c in r): return None
    f1=sum(1 for r in when for v in r if v==1)/tot
    f2=sum(1 for r in when for v in r if v<=2)/tot
    return sweep,f1,f2

def _prop(st,rows,cols,rp,cp):
    h=len(st);w=len(st[0]);ch=True
    while ch:
        ch=False
        for axis in (0,1):
            for i in range(h if axis==0 else w):
                L=w if axis==0 else h
                cells=[st[i][j] if axis==0 else st[j][i] for j in range(L)]
                dom=[m for m in (rp[i] if axis==0 else cp[i]) if all(not(cells[j]==1 and not m>>j&1) and not(cells[j]==2 and m>>j&1) for j in range(L))]
                if not dom: return False
                a=0;o=(1<<L)-1
                for m in dom: a|=m;o&=m
                for j in range(L):
                    v=1 if o>>j&1 else 2 if not a>>j&1 else 0
                    if v and cells[j]==0:
                        if axis==0: st[i][j]=v
                        else: st[j][i]=v
                        ch=True
    return True
def solution_info(g,limit_nodes=500):
    """Returns (unique, line_solvable, probe1_solvable). Unique decided by DFS with line propagation."""
    h=len(g);w=len(g[0])
    rows=[clues([int(c) for c in r]) for r in g]
    cols=[clues([int(g[y][x]) for y in range(h)]) for x in range(w)]
    rp=[pats(w,c) for c in rows];cp=[pats(h,c) for c in cols]
    st=[[0]*w for _ in range(h)]
    if not _prop(st,rows,cols,rp,cp): return False,False,False
    line=all(c for r in st for c in r)
    if line: return True,True,True
    # depth-1 probing
    s1=[r[:] for r in st];ch=True
    while ch:
        ch=False
        for y in range(h):
            for x in range(w):
                if s1[y][x]: continue
                res=[]
                for v in (1,2):
                    t=[r[:] for r in s1];t[y][x]=v
                    res.append(_prop(t,rows,cols,rp,cp))
                if res==[False,False]: return False,False,False
                if res[0]!=res[1]:
                    s1[y][x]=2 if res[0]==False else 1
                    if not _prop(s1,rows,cols,rp,cp): return False,False,False
                    ch=True
    probe1=all(c for r in s1 for c in r)
    if probe1: return True,False,True
    # full DFS count
    cnt=[0];nodes=[0]
    def dfs(s):
        if cnt[0]>1 or nodes[0]>limit_nodes: return
        nodes[0]+=1
        if not _prop(s,rows,cols,rp,cp): return
        for y in range(h):
            for x in range(w):
                if s[y][x]==0:
                    for v in (1,2):
                        t=[r[:] for r in s];t[y][x]=v;dfs(t)
                    return
        cnt[0]+=1
    dfs([r[:] for r in st])
    return (cnt[0]==1 and nodes[0]<=limit_nodes),False,False

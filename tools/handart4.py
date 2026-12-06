# Hand-composed 15x15 multi-hue scenes: explicit shapes with explicit coordinates and colors (own art).
import handart3
N=15
def canvas(): return [[None]*N for _ in range(N)]
def R(g,x0,y0,x1,y1,c):
    for y in range(max(0,y0),min(N-1,y1)+1):
        for x in range(max(0,x0),min(N-1,x1)+1): g[y][x]=c
def E(g,cx,cy,rx,ry,c):
    for y in range(N):
        for x in range(N):
            if ((x+.5-cx)/rx)**2+((y+.5-cy)/ry)**2<=1: g[y][x]=c
def T(g,pts,c):
    for y in range(N):
        for x in range(N):
            px,py=x+.5,y+.5;ins=False;j=len(pts)-1
            for i in range(len(pts)):
                xi,yi=pts[i];xj,yj=pts[j]
                if (yi>py)!=(yj>py) and px<(xj-xi)*(py-yi)/(yj-yi)+xi: ins=not ins
                j=i
            if ins: g[y][x]=c
def P(g,x,y,c):
    if 0<=x<N and 0<=y<N: g[y][x]=c
def finish(name,cat,g):
    cs=sorted({c for r in g for c in r if c});L={c:chr(65+i) for i,c in enumerate(cs)}
    rows="\n".join("".join(L[c] if c else '.' for c in r) for r in g)
    handart3.add(name,cat,rows,{v:k for k,v in L.items()})
BR='#8A5A3C';GR='#4FA24A';DG='#2F7D45';YE='#F5C518';RD='#D4453D';BL='#3F7FD6';LB='#8FC6EA';OR='#EE8A36';CR='#F2E2B0';GY='#9AA3AD';DK='#2B2F36';TE='#2F9C95'

g=canvas()
R(g,6,0,6,10,DK);R(g,7,0,9,1,RD)
T(g,[(7,2),(7,10),(14.9,10)],CR);T(g,[(0.5,10),(6,3.5),(6,10)],'#E8A33D')
T(g,[(1,10.5),(15,10.5),(12.5,13),(3.5,13)],BR);R(g,1,10,14,10,RD)
for x in (4,7,10): P(g,x,11,YE)
for x in range(N):
    if x%4<2: P(g,x,13,BL)
    if x%4>=2: P(g,x,14,BL)
finish('سفينة شراعية كبيرة','مناظر',g)

g=canvas()
E(g,12,2,1.7,1.7,YE)
T(g,[(0,7.2),(4.5,2.5),(9,7.2)],RD);R(g,1,7,8,12,'#E8CFA0');R(g,7,3,8,5,'#9A4E3A')
R(g,3,9,4,12,BR);R(g,6,8,7,9,LB);R(g,1,8,2,9,LB)
E(g,12,6.5,2.5,3,GR);R(g,12,9,13,12,BR)
for x in range(N):
    if x%3!=0: P(g,x,13,GR)
    P(g,x,14,GR) if x%5!=2 else None
for x,c in ((2,RD),(6,'#E873A5'),(10,YE)): P(g,x,13,c)
finish('منزل وحديقة','مناظر',g)

g=canvas()
E(g,7,1.2,1.4,1.1,YE)
T(g,[(11,9),(13.3,2.5),(14.9,9.5)],'#8E4B2A')
E(g,8,9,5,3.6,'#C98A4B');E(g,8.5,9.3,3,2,'#A0612E')
R(g,2,6,5,8,'#C98A4B');E(g,3.5,5,2,2,'#C98A4B')
E(g,3.5,3.2,1.3,1,RD);T(g,[(2.5,4.4),(0,5.8),(2.5,7)],OR);P(g,0,6,OR);P(g,2,7,RD);P(g,2,8,RD);P(g,3,5,DK)
R(g,7,12,7,14,'#E8A33D');R(g,10,12,10,14,'#E8A33D');P(g,6,14,'#E8A33D');P(g,11,14,'#E8A33D');R(g,14,12,14,14,GR)
finish('دجاجة','حيوان',g)

g=canvas()
E(g,2,1.5,1.8,1.5,YE)
E(g,7,8,6.5,5.5,DG)
for cx,cy,rx,ry in ((5,8,1.3,1.2),(8,6,1.3,1),(8.5,9.5,1.5,1.2),(5,5.2,1,.8)): E(g,cx,cy,rx,ry,'#6CBF5A')
E(g,13.2,7.5,1.8,1.6,'#9BBF5A');P(g,13,6,DK)
R(g,3,13,4,14,'#9BBF5A');R(g,10,13,11,14,'#9BBF5A');T(g,[(1.5,9),(0,11),(2,11)],'#9BBF5A')
finish('سلحفاة','حيوان',g)

g=canvas()
R(g,5,6,11,11,BL);R(g,6,3,7,6,DK);R(g,11,3,14,11,RD);R(g,10,2,14,2,DK);R(g,12,4,13,5,LB)
T(g,[(5,11),(5,13.5),(2.5,13.5)],'#E8A33D');P(g,5,8,YE)
for cx,cy,rx,ry in ((7,1.2,1.2,1),(4.5,0.8,1.3,.9),(2,1.6,1.3,1)): E(g,cx,cy,rx,ry,GY)
for cx in (6,10,13): E(g,cx,12.5,1.5,1.5,DK)
for x in range(N):
    if x%5!=3: P(g,x,14,BR)
finish('قطار بخاري','أشياء',g)

g=canvas()
R(g,2,7,12,13,'#B8AD98');R(g,0,4,3,13,'#A89684');R(g,11,3,14,13,'#A89684')
T(g,[(10.5,3),(14.9,3),(12.7,0)],RD);T(g,[(-.5,4),(3.5,4),(1.5,1.2)],TE)
for x in range(4,11,2): P(g,x,6,'#B8AD98')
R(g,6,10,8,13,BR);E(g,7,10.5,1.5,1.5,BR);P(g,4,9,LB);P(g,10,9,LB);R(g,12,6,12,7,None);R(g,1,7,1,8,None);R(g,4,9,4,10,None);R(g,9,9,9,10,None);R(g,1,10,1,11,None);R(g,13,9,13,10,None);R(g,12,11,12,11,None)
for x in range(N):
    if x%4!=1: P(g,x,14,GR)
finish('قلعة كبيرة','مناظر',g)

g=canvas()
E(g,2,2,1.7,1.7,YE)
for x in range(N):
    if x%5!=4: P(g,x,14,'#E8CF8A')
T(g,[(12,4),(7.5,3),(9.5,5.2)],GR);T(g,[(12,4),(14.9,2.5),(14.5,5.5)],GR);T(g,[(12,4),(10,0.5),(12.8,1)],GR)
R(g,12,5,12,13,BR);R(g,13,9,13,13,BR)
E(g,5,9.5,4.2,2.2,'#C79A5B');E(g,4,6.8,1.8,1.4,'#C79A5B');T(g,[(7,8),(8.5,5),(10,8.5)],'#C79A5B');E(g,9.8,4.6,1.5,1,'#C79A5B');P(g,10,4,DK)
for x in (2,4,7,9): R(g,x,11,x,13,'#C79A5B');P(g,x,14,'#6B4A2B')
finish('جمل ونخلة','مناظر',g)

g=canvas()
E(g,6,5.5,3.5,3.2,TE);E(g,6,1.2,1,1,YE);E(g,6.6,1,.8,.8,None)
R(g,2,8,10,14,'#E2C894');R(g,13,3,14,14,'#E2C894');T(g,[(12.8,3),(14.9,3),(13.9,0.8)],TE);R(g,10,9,12,14,'#D8BA80');R(g,0,10,2,14,'#D8BA80')
R(g,5,11,7,14,'#7A4A2A');E(g,6,11.5,1.5,1.5,'#7A4A2A');R(g,3,10,3,11,None);R(g,9,10,9,11,None);R(g,13,6,13,7,None);R(g,13,10,13,11,None);P(g,1,12,None);P(g,11,11,None);R(g,13,13,13,13,None)
finish('مسجد ومئذنة','مناظر',g)
handart3.UP_SKIP=True

# Batch 4: mixed sizes. Small-grid scenes (5x5, 10x10) with generic helpers + 15x15 scenes. Full-grid, own art.
import math
import handart3
from handart4 import finish as _finish
SK='#8CCBF0';SK2='#B7E0F6';WH='#FFFFFF';YE='#F5C518';OR='#EE8A36';RD='#D4453D';BR='#8A5A3C';BR2='#5E3A22';DK='#2B2F36'
GY='#9AA3AD';GY2='#6E7780';BL='#3F7FD6';TE='#2F9C95';CR='#F2E2B0';PK='#E87AA5';PU='#8E5BD1';GR='#4FA24A';DG='#2F7D45'
GRS='#5DAE4F';GRS2='#3F8F3F';SND='#E8C98A';LB='#A8D8F0'
def canvas(n): return [[None]*n for _ in range(n)]
def R(g,x0,y0,x1,y1,c):
    n=len(g)
    for y in range(max(0,y0),min(n-1,y1)+1):
        for x in range(max(0,x0),min(n-1,x1)+1): g[y][x]=c
def E(g,cx,cy,rx,ry,c):
    n=len(g)
    for y in range(n):
        for x in range(n):
            if ((x+.5-cx)/rx)**2+((y+.5-cy)/ry)**2<=1: g[y][x]=c
def T(g,pts,c):
    n=len(g)
    for y in range(n):
        for x in range(n):
            px,py=x+.5,y+.5;ins=False;j=len(pts)-1
            for i in range(len(pts)):
                xi,yi=pts[i];xj,yj=pts[j]
                if (yi>py)!=(yj>py) and px<(xj-xi)*(py-yi)/(yj-yi)+xi: ins=not ins
                j=i
            if ins: g[y][x]=c
def P(g,x,y,c):
    if 0<=x<len(g) and 0<=y<len(g): g[y][x]=c
def LN(g,x0,y0,x1,y1,c):
    n=int(max(abs(x1-x0),abs(y1-y0))*2)+1
    for i in range(n+1):
        t=i/n;P(g,int(round(x0+(x1-x0)*t)),int(round(y0+(y1-y0)*t)),c)
def RING(g,cx,cy,r,w,c):
    n=len(g)
    for y in range(n):
        for x in range(n):
            d=math.hypot(x+.5-cx,y+.5-cy)
            if r-w<d<=r: g[y][x]=c
def det(g,c_old,c_new,fn):
    for y in range(len(g)):
        for x in range(len(g)):
            if g[y][x]==c_old and fn(x,y): g[y][x]=c_new
# ---- 5x5 ----
g=canvas(5)
for x,y,c in ((0,0,SK),(1,0,SK),(2,0,RD),(3,0,SK),(4,0,YE),(0,1,SK),(1,1,RD),(2,1,YE),(3,1,RD),(4,1,SK),(0,2,SK),(1,2,DK),(2,2,SK),(3,2,DK),(4,2,WH),(0,3,SK),(1,3,BR),(2,3,BR2),(3,3,BR),(4,3,SK),(0,4,WH),(1,4,WH),(2,4,SK),(3,4,SK),(4,4,WH)): g[y][x]=c
finish5=lambda n,c,gg: _finish(n,c,gg)
finish5('بالون','أشياء',g)
g=canvas(5)
for y in range(5):
    for x in range(5): g[y][x]=WH if (x+y)%2 else '#F6DCE8'
for x,y in ((1,0),(3,0)): P(g,x,y,GR)
P(g,2,0,DG)
for x,y in ((1,1),(2,1),(3,1),(1,2),(2,2),(3,2),(2,3)): P(g,x,y,RD)
for x,y in ((2,1),(1,2),(3,2)): P(g,x,y,YE)
finish5('فراولة','طعام',g)
# ---- 10x10 ----
g=canvas(10);R(g,0,0,9,4,SK);R(g,0,5,9,6,SK2);R(g,0,7,9,9,GRS)
det(g,GRS,GRS2,lambda x,y:(x+y)%3==0)
E(g,8,1,1,1,YE);R(g,1,1,3,1,WH);R(g,2,0,3,0,WH);R(g,6,2,7,2,WH)
T(g,[(5,1),(7,3),(5,5),(3,3)],RD);T(g,[(5,1),(6,2),(5,3),(4,2)],YE);T(g,[(5,3),(6,4),(5,5),(4,4)],OR)
LN(g,5,5,3,8,DK);LN(g,3,8,2,9,DK)
P(g,4,6,PK);P(g,3,7,PK);P(g,4,7,PK)
P(g,0,8,PK);P(g,6,9,RD);P(g,8,8,YE)
finish5('طائرة ورقية','أنشطة',g)
g=canvas(10);R(g,0,0,9,3,SK);R(g,0,4,9,4,SK2);R(g,0,5,9,9,GRS)
det(g,GRS,GRS2,lambda x,y:(x+y)%3==0)
E(g,1,1,1,1,YE);R(g,5,1,8,1,WH);R(g,6,0,7,0,WH)
E(g,4.5,5.5,2.6,2,WH)
for x,y in ((2,5),(4,4),(6,5),(3,6),(5,6)): P(g,x,y,'#E5DDC8')
E(g,7.6,5.3,1,1,DK);R(g,2,7,2,8,DK);R(g,4,7,4,8,DK);R(g,6,7,6,8,DK);R(g,7,6,8,6,DK)
P(g,8,4,WH);P(g,0,7,PK);P(g,3,9,RD);P(g,8,9,PK);P(g,9,7,YE)
finish5('خروف','حيوانات',g)
g=canvas(10);R(g,0,0,9,3,SK);R(g,0,4,9,5,'#3F9BD6');R(g,0,6,9,7,'#2C78B8');R(g,0,8,9,9,'#1F5A94')
E(g,8,1,1,1,YE);R(g,1,1,3,1,WH)
det(g,'#3F9BD6','#8FD3F0',lambda x,y:(x*2+y)%4==0)
det(g,'#2C78B8','#1F5A94',lambda x,y:(x+y)%3==0)
for x,y in ((3,3),(4,3),(5,3),(6,3),(2,4),(3,4),(4,4),(5,4),(6,4),(7,4),(5,2),(1,3),(1,5),(8,4),(0,2),(0,6)): P(g,x,y,'#5B7DA8')
for x,y in ((3,5),(4,5),(5,5),(6,5)): P(g,x,y,'#E6EDF5')
P(g,7,3,DK)
for x,y in ((1,6),(3,6),(5,6),(7,6),(2,7),(6,7),(8,7)): P(g,x,y,WH)
finish5('دولفين','حيوانات',g)
# ---- 15x15 ----
# elephant
g=canvas(15);R(g,0,0,14,4,SK);R(g,0,5,14,8,SK2);R(g,0,9,14,14,GRS)
E(g,12,2,1.6,1.6,YE);R(g,1,2,4,2,WH);R(g,2,1,3,1,WH)
det(g,GRS,GRS2,lambda x,y:(x+y)%3==0)
for x,y in ((1,11),(5,12),(9,11),(13,12),(3,13)): P(g,x,y,YE)
E(g,7,8,4.6,3.6,GY);R(g,3,10,4,13,GY);R(g,6,11,7,13,GY);R(g,9,11,10,13,GY);R(g,12,10,13,13,GY)
E(g,11.5,6,2.4,2.4,GY);E(g,10.5,6.5,1.6,1.8,GY2)
P(g,12,5,DK);P(g,12,7,WH);P(g,13,7,WH)
R(g,13,7,14,8,GY);R(g,14,9,14,10,GY);P(g,14,11,GY2)
R(g,3,6,4,6,GY2);R(g,2,7,2,9,GY)
det(g,GY,'#8B939E',lambda x,y:(x+y)%3==0 and y<10)
for x,y in ((5,6),(7,7),(9,6),(4,8),(8,9),(6,10),(10,9)): P(g,x,y,GY2)
det(g,GRS,YE,lambda x,y:(x*3+y)%11==0)
for x,y in ((5,2),(6,1),(7,2)): P(g,x,y,DK)
for x,y in ((2,10),(7,13),(12,11),(0,12),(14,10),(5,14),(10,13)): P(g,x,y,PK)
for x,y in ((8,12),(3,14),(13,13)): P(g,x,y,RD)
finish5('فيل','حيوانات',g)
# lion
g=canvas(15);R(g,0,0,14,4,'#F4A74F');R(g,0,5,14,8,'#F8CB7A');R(g,0,9,14,14,SND)
E(g,3,4,1.8,1.8,'#FFE9A0')
det(g,SND,'#D4AE6A',lambda x,y:(x+y)%3==0)
det(g,'#F8CB7A','#F4A74F',lambda x,y:(x*2+y)%5==0)
for x,y in ((1,10),(5,11),(9,12),(13,10)): P(g,x,y,'#B8813F')
RING(g,7.5,6.5,3.4,1.6,OR);E(g,7.5,6.5,2.2,2.2,'#E8A93A')
E(g,6.5,6,0.4,0.4,DK);E(g,8.5,6,0.4,0.4,DK);T(g,[(7,7.4),(8,7.4),(7.5,8.2)],BR2)
E(g,5.2,4.2,.8,.8,OR);E(g,9.8,4.2,.8,.8,OR)
R(g,4,10,11,12,'#C98A55');R(g,4,12,4,14,'#C98A55');R(g,6,12,6,14,'#C98A55');R(g,9,12,9,14,'#C98A55');R(g,11,12,11,14,'#C98A55')
R(g,4,12,11,12,'#B8722F');P(g,12,11,BR2);P(g,13,10,BR2)
for x,y in ((5,10),(8,11),(10,10)): P(g,x,y,'#B8722F')
finish5('أسد','حيوانات',g)
# horse
g=canvas(15);R(g,0,0,14,4,SK);R(g,0,5,14,8,SK2);R(g,0,9,14,14,'#C9A55A')
E(g,2,2,1.5,1.5,YE);R(g,10,1,13,1,WH);R(g,11,2,12,2,WH)
det(g,'#C9A55A','#B8933F',lambda x,y:(x+y)%3==0)
for x in (1,5,9,13): R(g,x,9,x,10,GRS2)
R(g,3,7,10,10,BR);R(g,10,5,12,7,BR);R(g,11,3,12,5,BR);R(g,10,3,11,3,BR)
R(g,10,4,10,4,DK);R(g,12,4,12,4,BR2)
R(g,9,4,10,7,BR2);R(g,2,6,3,8,BR2);R(g,1,7,2,9,BR2)
R(g,4,10,5,13,BR);R(g,8,10,9,13,BR);R(g,4,13,5,13,DK);R(g,8,13,9,13,DK)
det(g,BR,'#734824',lambda x,y:(x+y)%4==1 and y<10)
finish5('حصان','حيوانات',g)
# parrot
g=canvas(15);R(g,0,0,14,14,'#2E4A33')
det(g,'#2E4A33','#26402B',lambda x,y:(x+y)%3==0)
E(g,12,2,1.4,1.4,'#F4EBC0')
for x,y in ((1,1),(3,2),(1,4),(13,5),(2,13),(13,12)): P(g,x,y,DG)
for x,y in ((2,2),(12,4),(1,12),(14,13)): P(g,x,y,GR)
R(g,2,11,13,11,BR2);R(g,2,11,13,11,BR2);R(g,4,11,10,11,'#734824')
R(g,6,4,9,9,RD);E(g,7.5,3.5,1.6,1.6,RD);P(g,7,2,RD);P(g,8,2,RD)
E(g,8,3.5,.5,.5,DK);T(g,[(9,3),(10.2,3.6),(9,4.4)],OR)
T(g,[(6,5),(3,7),(6,9)],BL);T(g,[(6,6),(4,7.5),(6,8)],TE)
R(g,7,9,8,12,BL);R(g,7,12,8,13,TE)
P(g,6,10,YE);P(g,5,11,YE)
finish5('ببغاء','حيوانات',g)
# waterfall
g=canvas(15);R(g,0,0,14,3,SK);R(g,0,4,14,14,'#7A8DA3')
E(g,12,1.5,1.4,1.4,YE);R(g,1,1,3,1,WH)
det(g,'#7A8DA3','#6B7C92',lambda x,y:(x+y)%3==0)
R(g,0,4,4,10,'#8A5A3C');R(g,11,4,14,10,'#8A5A3C')
det(g,'#8A5A3C',BR2,lambda x,y:(x*2+y)%4==0)
R(g,0,3,4,4,GRS2);R(g,11,3,14,4,GRS2)
for x in (1,3,12,14): R(g,x,2,x,3,DG)
R(g,5,4,10,8,LB);R(g,6,9,9,11,'#8FD3F0');R(g,5,12,10,14,'#3F9BD6')
det(g,LB,WH,lambda x,y:x in (6,9))
det(g,'#8FD3F0',WH,lambda x,y:x in (7,))
det(g,'#3F9BD6','#2C78B8',lambda x,y:(x+y)%3==0)
for x,y in ((4,11),(11,11),(5,9),(10,9),(3,12),(12,13)): P(g,x,y,WH)
finish5('شلال','مناظر',g)

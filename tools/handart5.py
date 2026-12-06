# Dense line-art and lattice scenes (15x15), multi-hue, own art. Designed to have many small runs per line.
import math,random
import handart3
from handart4 import canvas,R,E,T,P,finish,N,BR,GR,DG,YE,RD,BL,LB,OR,CR,GY,DK,TE
def LN(g,x0,y0,x1,y1,c,thick=False):
    n=int(max(abs(x1-x0),abs(y1-y0))*2)+1
    for i in range(n+1):
        t=i/n;x=int(round(x0+(x1-x0)*t));y=int(round(y0+(y1-y0)*t))
        P(g,x,y,c)
        if thick: P(g,x+1,y,c)
def RING(g,cx,cy,r,w,c,keep=None):
    for y in range(N):
        for x in range(N):
            d=math.hypot(x+.5-cx,y+.5-cy)
            if r-w<d<=r and (keep is None or keep(x+.5-cx,y+.5-cy)): g[y][x]=c
def gaps(g,y,c,m=4,k=3):
    for x in range(N):
        if x%m!=k: P(g,x,y,c)
GOLD='#D9A441';SIL='#B9C2CC';AMB='#E0A526'
# 1 Ferris wheel
g=canvas()
LN(g,7,7,3,14,DK);LN(g,8,7,12,14,DK);LN(g,6,7,2,14,DK)
RING(g,7.5,6.5,6.4,1.2,BL)
cols=[RD,YE,GR,OR,'#8E5BD1',RD,YE,GR]
for k in range(8):
    a=math.radians(k*45+12);ex=7.5+5.3*math.cos(a);ey=6.5+5.3*math.sin(a)
    LN(g,7,6,int(ex),int(ey),GY);P(g,int(ex),int(ey)+1,cols[k])
E(g,7.5,6.5,1,1,YE);gaps(g,14,BR)
finish('عجلة دوارة','أشياء',g)
# 2 Windmill
g=canvas()
T(g,[(4,5.5),(9,5.5),(10.5,14),(2.5,14)],'#D8C3A0');R(g,5,11,6,13,BR);P(g,6,8,LB);E(g,13,1.8,1.5,1.4,YE)
for k in range(4):
    a=math.radians(k*90+20);ex=6.5+6.2*math.cos(a);ey=4.5+6.2*math.sin(a)
    LN(g,6,4,int(ex),int(ey),BR)
    sx=-math.sin(a);sy=math.cos(a)
    for t in (3,4,5,6):
        px=6.5+t*math.cos(a)+sx;py=4.5+t*math.sin(a)+sy;P(g,int(px),int(py),CR)
E(g,6.5,4.5,.9,.9,RD);gaps(g,14,GR,5,2)
for x in (0,13,14): P(g,x,14,GR)
finish('طاحونة هواء','مناظر',g)
# 5 Birdcage
g=canvas()
RING(g,6.5,5.5,6,1,GOLD,keep=lambda dx,dy:dy<0.5)
RING(g,6.5,1.6,1.3,.8,GOLD)
for x in (1,3,5,7,9,11): LN(g,x,6,x,12,GOLD)
R(g,0,13,12,14,GOLD);LN(g,2,11,10,11,BR);E(g,5.5,9.5,1.8,1.5,YE);P(g,4,9,DK);P(g,3,9,OR)
R(g,14,0,14,14,DK);LN(g,14,1,9,1,DK)
finish('قفص عصفور','أشياء',g)
# 7 Skyline
g=canvas()
for x0,x1,top,c in ((0,3,5,'#3B4A7A'),(4,6,1,'#6B4C9A'),(7,10,7,'#2F7D8C'),(11,14,3,'#7A4C6B')): R(g,x0,top,x1,14,c)
for x0,x1,top in ((0,3,5),(4,6,1),(7,10,7),(11,14,3)):
    for y in range(top+1,14,2):
        for x in range(x0+1,x1,2): P(g,x,y,None)
P(g,5,0,'#6B4C9A')
E(g,12.5,1.1,1.2,1.0,YE)
for x in (2,5,8,12): P(g,x,14,None)
finish('أفق المدينة ليلا','مناظر',g)
# 8 Fanous
g=canvas()
RING(g,7.5,1.5,1.4,.7,GOLD);T(g,[(4,4),(11,4),(9.5,2.2),(5.5,2.2)],GOLD)
T(g,[(3.5,4.2),(11.5,4.2),(12.5,9),(10,13),(5,13),(2.5,9)],'#C9304A')
for y in range(5,13):
    for x in range(3,12):
        if (x+2*y)%5==0 and g[y][x]: g[y][x]=None
R(g,4,13,11,14,GOLD);LN(g,0,0,6,2,GOLD);LN(g,14,9,14,14,GOLD)
finish('فانوس رمضان','أشياء',g)
# 9 Scorpion
g=canvas()
E(g,5.5,9,3,2,'#B5532A')
LN(g,2,8,1,5,'#8A3A1C');LN(g,1,5,0,3,'#8A3A1C');LN(g,2,10,0,12,'#8A3A1C');LN(g,0,12,0,13,'#8A3A1C');P(g,2,5,'#8A3A1C')
for a,b,c,d in ((8,9,11,10),(11,10,13,8),(13,8,14,5),(14,5,12,2),(12,2,9,1)): LN(g,a,b,c,d,'#B5532A',True)
T(g,[(9,1),(7,0),(9,3)],RD)
for a,b,c,d in ((3,10,1,14),(4,11,3,14),(6,11,6,14),(7,10,9,14)): LN(g,a,b,c,d,'#8A3A1C')
finish('عقرب','حيوان',g)
# 12 Teapot
g=canvas()
E(g,6,9,4,3.5,SIL);R(g,5,5,7,5,SIL);P(g,6,4,GOLD);LN(g,9,8,14,3,SIL,True)
RING(g,2.8,9,2.6,1,GOLD,keep=lambda dx,dy:dx<0.4)
R(g,3,12,9,13,GOLD);R(g,11,10,13,13,AMB);P(g,12,9,GR);P(g,13,9,GR);P(g,12,8,GR)
P(g,13,0,'#C8CED6');P(g,12,1,'#C8CED6');P(g,13,2,'#C8CED6')
for x in range(N):
    if x%5!=3: P(g,x,14,GOLD)
finish('إبريق شاي','أشياء',g)
# 13 Oasis
g=canvas()
E(g,13,1.5,1.5,1.4,YE)
LN(g,3,14,4,9,BR);LN(g,4,9,5,5,BR)
for ex,ey in ((0,3),(1,7),(8,3),(9,7),(5,0),(3,2)): LN(g,5,5,ex,ey,GR)
LN(g,12,14,11,10,BR)
for ex,ey in ((8,8),(14,8),(10,6),(13,6),(14,11)): LN(g,11,10,ex,ey,DG)
for x in range(N):
    if x%4<2: P(g,x,13,BL)
    else: P(g,x,14,BL)
finish('واحة نخيل','مناظر',g)

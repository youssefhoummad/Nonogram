# Batch 5 (final): mixed sizes, varied themes. Full-grid, own art.
import math
import handart3,handart11
from handart11 import canvas,R,E,T,P,LN,RING,det,finish5
SK='#8CCBF0';SK2='#B7E0F6';WH='#FFFFFF';YE='#F5C518';OR='#EE8A36';RD='#D4453D';BR='#8A5A3C';BR2='#5E3A22';DK='#2B2F36'
GY='#9AA3AD';GY2='#6E7780';BL='#3F7FD6';TE='#2F9C95';CR='#F2E2B0';PK='#E87AA5';PU='#8E5BD1';GR='#4FA24A';DG='#2F7D45'
GRS='#5DAE4F';GRS2='#3F8F3F';SND='#E8C98A';LB='#A8D8F0';WALL='#EFD9A8';BS='#D9A441';OC2='#B8813F';ZW='#F5F2E8'
# ---- 5x5 candle ----
g=canvas(5)
for y in range(5):
    for x in range(5): g[y][x]='#26324A'
for x,y in ((0,0),(4,0),(0,3),(4,2)): P(g,x,y,YE)
P(g,2,0,OR);P(g,2,1,YE);P(g,2,2,WH);P(g,2,3,CR)
P(g,1,4,BS);P(g,2,4,BS);P(g,3,4,BS)
finish5('شمعة','أشياء',g)
# ---- 5x5 ball ----
g=canvas(5)
for y in range(5):
    for x in range(5): g[y][x]=GRS
for x,y in ((0,0),(2,0),(4,0),(1,4),(3,4)): P(g,x,y,GRS2)
P(g,0,3,YE);P(g,4,1,PK)
for x,y in ((1,1),(2,1),(3,1),(1,2),(3,2),(1,3),(2,3),(3,3)): P(g,x,y,WH)
P(g,2,2,DK);P(g,1,1,DK);P(g,3,3,DK)
finish5('كرة','أشياء',g)
# ---- 10x10 peacock ----
g=canvas(10);R(g,0,0,9,3,SK);R(g,0,4,9,5,SK2);R(g,0,6,9,9,GRS)
det(g,GRS,GRS2,lambda x,y:(x+y)%3==0)
E(g,8,1,1,1,YE);R(g,1,1,3,1,WH);R(g,2,0,2,0,WH)
for y in range(10):
    for x in range(10):
        dx,dy=x-5,y-7;d=math.hypot(dx,dy)
        if dy<=0 and 2.8<d<=4.3: g[y][x]=TE
        elif dy<=0 and 1.5<d<=2.8: g[y][x]=DG
for x,y in ((2,4),(4,3),(6,3),(8,4),(5,2),(3,5),(7,5)): P(g,x,y,PU)
for x,y in ((2,4),(6,3),(5,2)): P(g,x,y,YE)
E(g,5,7.5,1.2,1.5,BL);E(g,5,5.8,.8,.8,BL);P(g,6,6,OR);P(g,5,5,DK);P(g,4,4,DK);P(g,6,4,DK)
P(g,4,9,DK);P(g,6,9,DK);P(g,0,8,PK);P(g,8,9,RD)
finish5('طاووس','حيوانات',g)
# ---- 10x10 starfish ----
g=canvas(10);R(g,0,0,9,5,'#3F9BD6');R(g,0,6,9,9,SND)
det(g,'#3F9BD6','#8FD3F0',lambda x,y:(x*2+y)%4==0)
det(g,SND,'#D4AE6A',lambda x,y:(x+y)%3==0)
E(g,8,1,1,1,YE)
for x,y in ((1,1),(3,2),(8,3)): P(g,x,y,WH)
for x,y in ((5,6),(4,6),(6,6),(5,5),(5,7),(5,4),(4,5),(6,5),(3,6),(7,6),(4,7),(6,7),(3,8),(7,8)): P(g,x,y,OR)
for x,y in ((5,6),(4,5),(6,5),(4,7),(6,7)): P(g,x,y,'#C86A1E')
P(g,1,8,PK);P(g,8,8,PK);P(g,2,7,GY);P(g,9,7,GY);P(g,1,9,CR)
finish5('نجمة البحر','حيوانات',g)
# ---- 10x10 chair ----
g=canvas(10);R(g,0,0,9,5,WALL);R(g,0,6,9,9,BR2)
det(g,WALL,OC2,lambda x,y:(x+y)%3==0)
det(g,BR2,BR,lambda x,y:x in (2,5,8))
R(g,1,1,2,2,BS);R(g,1,1,2,1,'#E8C26A')
R(g,7,2,7,6,BR);R(g,6,3,7,5,RD);R(g,3,6,7,7,BR);R(g,3,5,7,6,RD);R(g,3,8,3,9,BR);R(g,7,8,7,9,BR)
P(g,4,8,DK);P(g,5,9,DK);P(g,6,8,DK)
finish5('كرسي','أشياء',g)
# ---- 15x15 bear ----
g=canvas(15);R(g,0,0,14,4,SK);R(g,0,5,14,8,SK2);R(g,0,9,14,14,GRS)
E(g,2,2,1.5,1.5,YE);R(g,9,1,12,1,WH);R(g,10,2,11,2,WH)
det(g,GRS,GRS2,lambda x,y:(x+y)%3==0)
for x,y in ((2,11),(6,13),(10,12),(14,11)): P(g,x,y,PK)
R(g,1,6,1,9,BR2);E(g,1.5,5,1.5,1.5,DG);R(g,13,5,13,8,BR2);E(g,13,4,1.5,1.5,DG)
E(g,7,10,3.5,3.5,'#8A5A3C');E(g,7,5.5,2.2,2.2,'#8A5A3C')
E(g,5.4,3.8,.9,.9,'#8A5A3C');E(g,8.6,3.8,.9,.9,'#8A5A3C');E(g,5.4,3.8,.4,.4,BR2);E(g,8.6,3.8,.4,.4,BR2)
E(g,7,6.6,1.2,.9,CR);P(g,7,6,DK);P(g,6,5,DK);P(g,8,5,DK)
E(g,4.2,13,1,.9,'#5E3A22');E(g,9.8,13,1,.9,'#5E3A22');E(g,3.8,10.5,.9,.9,'#5E3A22');E(g,10.2,10.5,.9,.9,'#5E3A22')
det(g,'#8A5A3C','#734824',lambda x,y:(x+y)%3==0)
R(g,11,11,13,13,BR2);R(g,11,10,13,11,YE);R(g,11,11,13,11,'#5E3A22')
finish5('دب','حيوانات',g)
# ---- 15x15 kangaroo ----
g=canvas(15);R(g,0,0,14,5,SK);R(g,0,6,14,8,SK2);R(g,0,9,14,14,'#D98A4A')
E(g,12,2,1.5,1.5,YE);R(g,1,2,4,2,WH)
det(g,'#D98A4A','#C97B3A',lambda x,y:(x+y)%3==0)
for x,y in ((1,10),(5,12),(11,11),(14,13)): P(g,x,y,GY2)
for x,y in ((3,11),(9,13),(13,10)): P(g,x,y,GRS2)
R(g,5,10,7,12,'#C98A55');R(g,4,13,7,14,'#C98A55');LN(g,8,11,12,13,'#C98A55');LN(g,12,13,13,14,'#C98A55')
R(g,6,7,8,10,'#C98A55');E(g,8,5.5,1.2,1.2,'#C98A55');R(g,7,3,7,4,'#C98A55');R(g,8,3,8,4,'#C98A55');P(g,7,3,BR2);P(g,8,3,BR2)
LN(g,7,8,9,10,'#C98A55');P(g,8,5,DK);R(g,6,9,7,10,'#E8C98A');P(g,9,6,'#E8C98A')
det(g,'#C98A55','#B8722F',lambda x,y:(x+y)%3==0)
finish5('كنغر','حيوانات',g)
# ---- 15x15 octopus ----
g=canvas(15);R(g,0,0,14,2,SK2);R(g,0,3,14,6,'#3F9BD6');R(g,0,7,14,10,'#2C78B8');R(g,0,11,14,14,'#1F5A94')
det(g,'#3F9BD6','#8FD3F0',lambda x,y:(x*2+y)%4==0)
det(g,'#2C78B8','#1F5A94',lambda x,y:(x+y)%4==1)
for x,y in ((11,1),(12,1),(10,2),(13,2),(2,1),(4,2)): P(g,x,y,WH)
R(g,0,14,14,14,'#C9A55A');R(g,2,13,2,14,PK);R(g,12,13,13,14,OR);R(g,7,13,7,14,'#E8A93A')
E(g,7,7,3,3.2,PU);E(g,7,8.5,2,1.8,'#A87BD6')
E(g,5.8,6.3,.8,.8,WH);E(g,5.8,6.3,.4,.4,DK);E(g,8.2,6.3,.8,.8,WH);E(g,8.2,6.3,.4,.4,DK)
LN(g,5,10,2,12,PU);LN(g,6,10,4,13,PU);LN(g,7,10,7,13,PU);LN(g,8,10,10,13,PU);LN(g,9,10,12,12,PU);LN(g,4,9,1,10,PU);LN(g,10,9,13,10,PU)
for x,y in ((3,11),(5,12),(8,12),(11,11),(13,9),(2,10)): P(g,x,y,PK)
det(g,PU,'#7A48C0',lambda x,y:(x+y)%3==0 and y<10)
finish5('أخطبوط','حيوانات',g)
# ---- 15x15 race car ----
g=canvas(15);R(g,0,0,14,5,SK);R(g,0,6,14,8,SK2);R(g,0,9,14,11,GY);R(g,0,12,14,14,GY2)
E(g,12,2,1.5,1.5,YE);R(g,1,2,4,2,WH);R(g,2,1,3,1,WH)
det(g,SK2,'#9BD08A',lambda x,y:(x+y)%3==0)
for x in range(0,15,2): P(g,x,9,ZW)
R(g,2,8,12,10,RD);R(g,2,8,12,8,'#FFE066');E(g,7,7.5,2,1.5,RD);R(g,6,7,8,7,'#A83228')
R(g,1,6,3,7,RD);R(g,1,5,3,6,'#A83228');R(g,0,7,1,8,RD)
E(g,4.5,11,1.7,1.7,DK);E(g,4.5,11,.8,.8,GY);E(g,10.5,11,1.7,1.7,DK);E(g,10.5,11,.8,.8,GY)
E(g,7,9,1,1,ZW);P(g,7,9,DK)
for x,y in ((13,8),(14,9),(13,10)): P(g,x,y,'#FFE066')
for x,y in ((0,10),(1,11)): P(g,x,y,GY2)
finish5('سيارة سباق','مركبات',g)
# ---- 15x15 bookshelf ----
g=canvas(15);R(g,0,0,14,14,WALL)
det(g,WALL,'#E3CD92',lambda x,y:(x+y)%3==0)
R(g,1,2,14,13,BR2);R(g,2,3,13,12,'#A86A45')
for y in (5,8,11): R(g,2,y,13,y,'#5E3A22')
BKS=[RD,BL,GR,YE,PU,TE,OR,CR]
import random as _rnd
rr=_rnd.Random(7)
for y0 in (3,6,9):
    x=2
    while x<=13:
        w=1 if rr.random()<0.8 else 2
        c=rr.choice(BKS)
        for xx in range(x,min(x+w,14)):
            for y in range(y0,y0+2 if xx%3 else y0+1): P(g,xx,y,c)
        x+=w
R(g,3,0,5,1,BR2);E(g,4,0,1.5,1,DG)
R(g,10,0,12,1,BS);P(g,11,0,BS)
finish5('مكتبة','أشياء',g)

# Batch 2: Moroccan-themed hand-drawn full-grid 15x15 illustrations (every cell painted). Own art, no people.
import math
import handart3
from handart4 import canvas,R,E,T,P,finish,N
from handart5 import LN,RING
SK='#8CCBF0';WH='#FFFFFF';YE='#F5C518';OR='#EE8A36';BR='#8A5A3C';BR2='#5E3A22';DK='#2B2F36'
TC='#C96F4A';TC2='#A8542F';OC='#D9A45B';OC2='#B8813F';TE='#2F9C95';DTE='#1F6E69';ZB='#2B5EA7';ZW='#F5F2E8'
BS='#D9A441';SV='#C9D2DB';SV2='#9AA3AD';GR='#4FA24A';DG='#2F7D45';CR='#F2E2B0';WALL='#EFD9A8';LB='#A8D8F0'
def det(g,c_old,c_new,fn):
    for y in range(N):
        for x in range(N):
            if g[y][x]==c_old and fn(x,y): g[y][x]=c_new
def zband(g,y0,y1,c1,c2,step=1):
    for y in range(y0,y1+1):
        for x in range(N):
            if (x//step+y//step)%2==0: P(g,x,y,c1)
            else: P(g,x,y,c2)
# 1 tagine
g=canvas();R(g,0,0,14,5,OC);R(g,0,5,14,5,OC2);zband(g,6,9,TE,ZW,2);R(g,0,10,14,11,BR);R(g,0,12,14,14,BR2);R(g,0,10,14,10,'#A86A45')
for x,y in ((1,1),(3,3),(13,1),(11,3)): P(g,x,y,OC2)
for x,y in ((5,0),(9,1),(2,2),(12,3),(6,4),(10,5)): P(g,x,y,CR)
for x,y in ((1,12),(4,13),(8,12),(12,13),(6,14),(10,14)): P(g,x,y,BR)
for x,y in ((3,12),(7,13),(11,12)): P(g,x,y,'#A86A45')
R(g,4,9,10,10,TC2);R(g,3,10,11,10,TC2)
T(g,[(4,9.5),(11,9.5),(7.5,3)],TC);R(g,5,7,10,8,ZW);R(g,5,7,10,7,DTE);R(g,6,5,9,5,ZW);E(g,7.5,2.5,1,1,BS);P(g,7,1,TC2)
for x,y in ((6,8),(8,8),(7,6),(5,8),(9,8)): P(g,x,y,TE)
for x,y in ((4,2),(10,1),(11,3),(3,1)): P(g,x,y,WH)
det(g,OC,OC2,lambda x,y:(x+y)%3==0)
det(g,TC,TC2,lambda x,y:x in (5,7,9))
det(g,BR2,BR,lambda x,y:x in (2,5,8,11))
finish('طاجين','طعام',g)
# 2 couscous
g=canvas();R(g,0,0,14,6,WALL);zband(g,7,8,ZB,ZW);R(g,0,9,14,11,BR);R(g,0,12,14,14,BR2)
for x,y in ((2,2),(5,4),(12,2),(9,4),(13,5)): P(g,x,y,OC2)
for x,y in ((3,0),(7,1),(11,3),(1,4),(13,6),(5,5)): P(g,x,y,CR)
for x,y in ((2,12),(6,13),(10,12),(13,14),(4,14),(8,13)): P(g,x,y,BR)
E(g,7.5,10.8,5.5,2.2,ZB);E(g,7.5,9.8,4.2,1.9,'#E8C97A')
for x,y in ((4,10),(6,9),(8,9),(10,10),(5,9),(9,9),(7,10),(11,10),(3,10)): P(g,x,y,'#C9A55A')
for x,y in ((5,8),(9,8)): P(g,x,y,OR)
for x,y in ((7,8),(4,9),(10,9)): P(g,x,y,DG)
for x,y in ((6,10),(8,10)): P(g,x,y,CR)
for x in range(2,14,2): P(g,x,11,ZW)
for x,y in ((5,3),(8,2),(10,4)): P(g,x,y,WH)
det(g,WALL,OC2,lambda x,y:(x+y)%3==0)
det(g,ZB,DTE,lambda x,y:x in (3,5,7,9,11))
det(g,BR2,BR,lambda x,y:x in (1,4,7,10,13))
det(g,'#E8C97A','#D4AE6A',lambda x,y:(x+y)%3==1)
finish('كسكس','طعام',g)
# 3 dates
g=canvas();R(g,0,0,14,7,WALL);zband(g,8,9,TE,ZW);R(g,0,10,14,11,BR);R(g,0,12,14,14,BR2)
for x,y in ((1,1),(4,3),(7,1),(2,5)): P(g,x,y,OC2)
for x,y in ((5,0),(9,2),(13,4),(1,6),(6,5),(10,6)): P(g,x,y,CR)
for x,y in ((1,12),(5,13),(9,12),(13,13),(3,14),(7,14),(11,14)): P(g,x,y,BR)
E(g,7,11,4.6,1.7,ZW);E(g,7,10.8,3.8,1.2,'#E5DDC8')
for cx,cy in ((5.5,10),(7,9.3),(8.5,10),(6.2,10.8),(7.8,10.8)): E(g,cx,cy,1.1,1.1,'#6B3A22')
for x,y in ((5,9),(7,8),(9,9),(6,10),(8,10)): P(g,x,y,'#A86A45')
P(g,3,12,'#6B3A22');P(g,3,12,'#6B3A22');P(g,4,13,'#6B3A22');P(g,3,12,'#6B3A22');P(g,11,13,'#6B3A22');P(g,3,13,'#6B3A22');P(g,4,12,'#A86A45');P(g,11,12,'#A86A45');P(g,12,13,'#A86A45');P(g,12,12,'#6B3A22')
LN(g,12,1,12,5,BR2);LN(g,12,2,10,4,BR2);LN(g,12,3,14,4,BR2)
for x,y in ((11,1),(13,1),(10,3),(14,2),(13,3)): P(g,x,y,DG)
E(g,10.5,4.5,.9,.9,'#6B3A22');E(g,13.5,5,.9,.9,'#6B3A22');E(g,12,6,.9,.9,'#6B3A22')
for x,y in ((10,4),(13,4),(12,5)): P(g,x,y,'#A86A45')
det(g,WALL,OC2,lambda x,y:(x+y)%3==0)
det(g,ZW,ZB,lambda x,y:(x+y)%2==0)
det(g,'#6B3A22','#7A4A28',lambda x,y:(x+y)%2==1)
det(g,BR2,BR,lambda x,y:x in (2,5,8,11))
finish('تمر','طعام',g)
# 4 Moroccan gate
g=canvas();R(g,0,0,14,2,SK);R(g,0,3,14,14,OC);zband(g,3,4,TE,ZW)
for x,y in ((1,6),(13,6),(2,9),(12,9),(1,12),(13,12)): P(g,x,y,OC2)
P(g,2,1,WH);P(g,3,1,WH);P(g,11,1,WH);P(g,12,1,WH);P(g,12,0,WH)
E(g,7.5,6.5,3.6,2.6,BR2);R(g,4,6,11,13,BR2)
R(g,5,7,10,13,'#7A4A28');P(g,7,7,BR2);R(g,7,7,7,13,BR2)
for x,y in ((5,8),(9,8),(5,10),(9,10),(5,12),(9,12),(6,9),(8,9),(6,11),(8,11)): P(g,x,y,BS)
P(g,6,10,DK);P(g,8,10,DK)
for i,x in enumerate(range(4,12)): P(g,x,5,ZB if i%2 else ZW)
for y in range(6,14):
    P(g,3,y,ZB if y%2 else ZW);P(g,12,y,ZB if y%2 else ZW)
for x in range(N): P(g,x,14,ZW if x%2 else '#9AA3AD')
finish('باب مغربي','مناظر',g)
# 5 kasbah
g=canvas();R(g,0,0,14,5,SK);R(g,0,6,14,14,'#E8C98A');E(g,12,2,1.5,1.5,YE);P(g,2,1,WH);P(g,3,1,WH);P(g,4,2,WH)
for x,y in ((1,13),(4,14),(7,13),(10,14),(13,13)): P(g,x,y,'#D4AE6A')
R(g,1,4,4,12,TC);R(g,10,4,13,12,TC);R(g,3,6,11,12,TC)
for x in (1,3): P(g,x,3,TC)
for x in (10,12): P(g,x,3,TC)
for x in (4,6,8,10): P(g,x,5,TC)
R(g,13,4,13,12,TC2);R(g,11,6,11,12,TC2);R(g,4,6,4,12,TC2)
for x,y in ((2,6),(3,8),(2,10),(11,6),(12,8),(11,10),(6,7),(8,7),(5,9),(9,9)): P(g,x,y,BR2)
R(g,6,10,8,12,BR2);E(g,7,10,1.5,1,BR2);P(g,6,11,BS);P(g,8,11,BS)
for x,y in ((2,5),(12,5),(5,7),(7,8),(9,7),(6,11)): P(g,x,y,TC2)
finish('قصبة','مناظر',g)
# 6 riad courtyard
g=canvas();R(g,0,0,14,1,SK);R(g,0,2,14,9,CR)
for cx in (2.5,7.5,12.5):
    E(g,cx,4.5,1.6,1.6,'#6B4A2F');R(g,int(cx-1.5),5,int(cx+1.5),8,'#6B4A2F')
for x in (0,4,5,9,10,14): R(g,x,2,x,9,'#E8D9A8')
for x,y in ((2,3),(3,3),(7,3),(8,3),(12,3),(13,3),(1,4),(6,4),(11,4)): P(g,x,y,TE)
for x in range(N):
    for y in range(10,15):
        P(g,x,y,ZW if (x+y)%2 else TE)
E(g,7.5,12,2.6,1.6,ZB);E(g,7.5,12,1.8,1,LB);R(g,7,10,7,11,ZB);P(g,7,9,LB);P(g,6,10,WH);P(g,8,10,WH)
R(g,1,8,2,9,TC);E(g,1.5,7.2,1.2,1.2,DG);R(g,12,8,13,9,TC);E(g,12.5,7.2,1.2,1.2,DG)
P(g,0,1,WH);P(g,13,0,WH);P(g,14,1,WH)
finish('رياض','مناظر',g)
# 7 Moroccan teapot
g=canvas();R(g,0,0,14,6,OC);zband(g,7,8,ZB,ZW);R(g,0,9,14,14,BR2);R(g,0,9,14,9,BR)
for x,y in ((2,2),(5,4),(12,2),(9,5)): P(g,x,y,OC2)
for x,y in ((3,0),(8,1),(13,3),(1,5),(6,6),(10,6)): P(g,x,y,CR)
for x,y in ((2,12),(5,13),(9,12),(13,13),(7,14),(11,14)): P(g,x,y,BR)
for x,y in ((4,12),(8,14),(12,12)): P(g,x,y,'#A86A45')
R(g,2,10,13,11,BS);R(g,2,10,13,10,'#E8C26A');R(g,2,11,13,11,OC2)
E(g,6.5,7.5,2.6,2.6,SV);R(g,4,6,4,7,SV2);R(g,4,8,4,9,SV2)
for x,y in ((5,6),(7,6),(6,7),(8,7),(5,9),(7,9)): P(g,x,y,SV2)
LN(g,4.3,6.5,2,4.5,SV);P(g,2,4,SV2);P(g,1,4,SV2)
RING(g,9.5,7.5,1.6,.8,SV2,keep=lambda dx,dy: dx>0)
R(g,5,4,8,5,SV);P(g,6,3,BS);P(g,7,3,SV2)
R(g,5,5,8,5,SV2)
for x,y in ((5,1),(7,0),(8,2)): P(g,x,y,WH)
R(g,11,8,12,9,'#E8A93A');R(g,11,8,12,8,ZW);P(g,11,10,BS)
det(g,OC,OC2,lambda x,y:(x+y)%3==0)
det(g,SV,SV2,lambda x,y:x in (5,7))
det(g,BR2,BR,lambda x,y:x in (2,5,8,11))
det(g,BS,OC2,lambda x,y:(x+y)%3==0)
finish('براد أتاي','أشياء',g)
# 8 Moroccan carpet
g=canvas();RD2='#B03A3A'
for x in range(N):
    P(g,x,0,CR if x%2 else RD2);P(g,x,14,CR if x%2 else RD2)
zband(g,1,1,DK,CR);zband(g,13,13,DK,CR)
for y in range(N):
    P(g,0,y,RD2);P(g,14,y,RD2);P(g,1,y,DK if y%2 else CR);P(g,13,y,DK if y%2 else CR)
R(g,2,2,12,12,RD2)
for cx,cy in ((7,7),(4.5,4.5),(9.5,4.5),(4.5,9.5),(9.5,9.5)):
    s=2.2 if (cx,cy)==(7,7) else 1.4
    T(g,[(cx,cy-s),(cx+s,cy),(cx,cy+s),(cx-s,cy)],ZW)
    T(g,[(cx,cy-s*.55),(cx+s*.55,cy),(cx,cy+s*.55),(cx-s*.55,cy)],ZB)
    P(g,int(cx),int(cy),BS)
for x,y in ((2,7),(12,7),(7,2),(7,12),(3,3),(11,3),(3,11),(11,11)): P(g,x,y,TE)
for x,y in ((5,7),(9,7),(7,5),(7,9)): P(g,x,y,OR)
for x,y in ((4,7),(10,7),(7,4),(7,10),(6,3),(8,3),(3,6),(3,8),(11,6),(11,8),(6,11),(8,11)): P(g,x,y,CR)
for y in range(2,13,2): P(g,0,y,DK);P(g,14,y,DK)
det(g,RD2,'#8E2E2E',lambda x,y:(x*2+y)%5==0)
finish('سجادة مغربية','أشياء',g)
# 9 pottery jar
g=canvas();R(g,0,0,14,6,WALL);zband(g,7,8,TE,ZW);R(g,0,9,14,14,BR2);R(g,0,9,14,9,BR)
for x,y in ((2,1),(5,3),(11,1),(13,4),(1,5)): P(g,x,y,OC2)
for x,y in ((4,0),(8,2),(12,1),(2,4),(6,5),(10,6)): P(g,x,y,CR)
for x,y in ((2,11),(5,12),(9,12),(13,11),(3,13),(7,14),(11,13)): P(g,x,y,BR)
E(g,7.5,9.5,3.1,3.3,TC);R(g,6,4,8,6,TC);R(g,5,3,9,4,TC2);R(g,5,3,9,3,'#E8A98A')
RING(g,4.2,7.5,1.5,.8,TC2,keep=lambda dx,dy: dx<0)
RING(g,10.8,7.5,1.5,.8,TC2,keep=lambda dx,dy: dx>0)
R(g,4,7,11,7,ZW)
for x in range(4,12): P(g,x,7,TE if x%2 else ZW)
R(g,4,9,11,10,ZB)
for x,y in ((5,9),(7,9),(9,9),(6,10),(8,10),(10,10)): P(g,x,y,ZW)
R(g,4,8,11,8,CR)
for x,y in ((5,11),(6,12)): P(g,x,y,'#E8A98A')
R(g,6,12,8,13,TC2)
det(g,WALL,OC2,lambda x,y:(x+y)%3==0)
det(g,TC,TC2,lambda x,y:x in (5,7,9) and y>6)
det(g,BR2,BR,lambda x,y:x in (1,4,7,10,13))
finish('إناء فخاري','أشياء',g)
# 10 zellige pattern
g=canvas();R(g,0,0,14,14,'#274C77')
def star(g,cx,cy,c):
    for dx,dy in ((0,0),(1,0),(-1,0),(0,1),(0,-1),(2,0),(-2,0),(0,2),(0,-2),(1,1),(1,-1),(-1,1),(-1,-1)): P(g,cx+dx,cy+dy,c)
for cx,cy in ((3,3),(11,3),(3,11),(11,11)): star(g,cx,cy,TE)
star(g,7,7,ZB)
for cx,cy in ((7,3),(3,7),(11,7),(7,11)):
    P(g,cx,cy,ZW);P(g,cx+1,cy,ZW);P(g,cx-1,cy,ZW);P(g,cx,cy+1,ZW);P(g,cx,cy-1,ZW)
for cx,cy in ((7,0),(0,7),(14,7),(7,14)):
    star(g,cx,cy,DTE)
for x,y in ((7,1),(7,13),(1,7),(13,7),(5,5),(9,5),(5,9),(9,9)): P(g,x,y,BS)
for x,y in ((0,0),(14,0),(0,14),(14,14),(2,7),(12,7),(7,2),(7,12)): P(g,x,y,ZW)
for x,y in ((5,1),(9,1),(1,9),(13,9)): P(g,x,y,OR)
for x in range(N):
    if x%4==2:
        for y in range(N):
            if g[y][x]=='#274C77': P(g,x,y,'#1B3A5C')
finish('زخرفة زليج','أشياء',g)

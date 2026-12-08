# User photos batch: 5 scenes from his own photos, prominent element each. Full-grid, own art.
import math
import handart3,handart11
from handart11 import canvas,R,E,T,P,LN,RING,det,finish5
SK='#8CCBF0';SK2='#B7E0F6';WH='#FFFFFF';YE='#F5C518';OR='#EE8A36';RD='#D4453D';BR='#8A5A3C';BR2='#5E3A22';DK='#2B2F36'
GY='#9AA3AD';GY2='#6E7780';BL='#3F7FD6';TE='#2F9C95';CR='#F2E2B0';PK='#E87AA5';PU='#8E5BD1';GR='#4FA24A';DG='#2F7D45'
GRS='#5DAE4F';GRS2='#3F8F3F';SND='#E8C98A';LB='#A8D8F0';BS='#D9A441'
# ---- 10x10 man in fez saluting (faceless) ----
g=canvas(10);R(g,0,0,9,9,'#3A2A22');det(g,'#3A2A22','#4A382E',lambda x,y:(x+y)%3==0)
R(g,3,0,6,0,'#A83230');R(g,2,1,7,2,RD)  # fez
R(g,3,3,6,4,'#E8B98A');R(g,3,5,6,5,'#D9A26E')  # blank face, no features
R(g,2,6,7,9,'#F2E8D5');det(g,'#F2E8D5','#E3D3B8',lambda x,y:(x+y)%3==1)  # jellaba
LN(g,4,6,5,9,'#D9C9A8')  # collar fold
P(g,8,2,'#E8B98A');P(g,8,3,'#E8B98A');P(g,8,4,'#D9A26E');P(g,8,5,'#D9A26E')  # raised hand
P(g,9,3,'#E8B98A')
finish5('رجل بالطربوش','أنشطة',g)
# ---- 15x15 Hassan Tower ----
g=canvas(15);R(g,0,0,14,9,SK);R(g,0,10,14,11,SK2)
E(g,12,1,1,1,YE);R(g,1,2,3,2,WH);R(g,2,1,4,1,WH);R(g,10,4,12,4,WH)
det(g,SK,SK2,lambda x,y:(x*2+y)%7==0)
# tower body x5-9, y0-11
R(g,5,0,9,11,'#C98F5A')
det(g,'#C98F5A','#B8813F',lambda x,y:(x+y)%3==0)
det(g,'#C98F5A','#A86A45',lambda x,y:(x+y)%3==1)  # sebka texture
R(g,5,0,9,2,'#B8813F');det(g,'#B8813F','#8A5A3C',lambda x,y:(x+y)%2==0)  # carved crown
P(g,7,4,'#5E3A22');R(g,6,4,8,5,'#8A5A3C')  # window band
R(g,6,9,8,11,'#5E3A22');P(g,7,8,'#8A5A3C')  # door arch
# ruins columns on plaza
R(g,0,12,14,14,'#E3CD92');det(g,'#E3CD92','#D4BA7E',lambda x,y:(x+y)%3==0)
for cx0 in (1,3,11,13):
    R(g,cx0,11,cx0,13,'#C9B28A');P(g,cx0,10,'#B89E78')
R(g,5,12,9,12,'#D4BA7E')
finish5('صومعة حسان','مناظر',g)
# ---- 15x15 Menara pavilion with pool ----
g=canvas(15);R(g,0,0,14,5,'#F0E4EC')  # dusk sky
det(g,'#F0E4EC','#E3D2E0',lambda x,y:(x+y)%3==0)
T(g,[(0,5),(4,2),(8,5)],'#B9A8C4');T(g,[(7,5),(11,3),(14,5)],'#B9A8C4')  # Atlas
R(g,0,5,14,7,'#C9B28A');det(g,'#C9B28A','#B89E78',lambda x,y:(x+y)%3==0)  # shore
# pavilion x5-9
T(g,[(4,3),(10,3),(7,0)],'#3F8F3F')  # pyramid roof
P(g,7,0,'#2F7D45')
R(g,5,3,9,7,'#D9A26E');det(g,'#D9A26E','#C98F5A',lambda x,y:(x+y)%3==0)
R(g,6,4,8,6,'#8A5A3C');P(g,7,5,'#5E3A22')  # arched opening
R(g,4,7,10,7,'#8A5A3C')
# palms
for px in (1,12):
    R(g,px,3,px,7,'#6B4A2F')
    P(g,px-1,2,DG);P(g,px+1,2,DG);P(g,px,1,DG);P(g,px-1,3,DG);P(g,px+1,3,DG)
# pool with reflection
R(g,0,8,14,14,'#3F9BD6');det(g,'#3F9BD6','#8FD3F0',lambda x,y:(x*2+y)%4==0)
T(g,[(4,9),(10,9),(7,12)],'#2F7D45')  # roof reflection
R(g,5,9,9,11,'#C98F5A')  # wall reflection
R(g,6,10,8,11,'#5E3A22')
P(g,1,12,DG);P(g,12,13,DG)
finish5('المنارة','مناظر',g)
# ---- 15x15 Mohammed V Mausoleum ----
g=canvas(15);R(g,0,0,14,4,SK);det(g,SK,SK2,lambda x,y:(x+y)%3==0)
R(g,1,1,3,1,WH);R(g,2,0,3,0,WH);R(g,11,2,13,2,WH)
# green pyramid roof + finial
P(g,7,0,BS);P(g,7,1,BS)
T(g,[(3,5),(11,5),(7,1)],'#2F7D45');det(g,'#2F7D45','#3F8F3F',lambda x,y:(x+y)%2==0)
# white marble body, full width platform + facade
R(g,0,5,14,11,'#F5F2E8');det(g,'#F5F2E8','#E8E2D2',lambda x,y:(x+y)%3==1)
for x in range(2,13):
    if x%2==0: P(g,x,5,'#D9D2C0')  # crenellation shadow
R(g,2,6,12,6,'#E8E2D2')
for ax in (3,6,9):
    R(g,ax,8,ax+1,11,'#8A8A7A');P(g,ax,7,'#B8B8A8');P(g,ax+1,7,'#B8B8A8')  # arched doorways
R(g,5,7,9,7,'#D9D2C0')
for tx in (0,14):
    R(g,tx,6,tx,11,'#2F7D45');P(g,tx,5,'#3F8F3F')  # cypress sides
# green hedge + path
R(g,0,12,14,14,'#3F8F3F');det(g,'#3F8F3F','#2F7D45',lambda x,y:(x+y)%3==0)
P(g,1,13,PK);P(g,5,14,PK);P(g,10,13,PK);P(g,13,14,RD);P(g,3,12,RD)
finish5('ضريح محمد الخامس','مناظر',g)
# ---- 15x15 Bab Boujloud ----
g=canvas(15)
# sky corners
R(g,0,0,14,1,SK);det(g,SK,SK2,lambda x,y:(x+y)%2==0)
R(g,1,1,3,1,WH)
# gate body full width, y2-14
R(g,0,2,14,14,'#C9A35E')
det(g,'#C9A35E','#A8843E',lambda x,y:(x+y)%3==0 and (x<2 or x>12))
# crenellated top
for x in range(15):
    P(g,x,2,'#E8D9B0' if x%2==0 else '#C9A35E')
R(g,0,3,14,3,'#3F8F3F')  # green tile band
# blue zellige panel
R(g,2,4,12,10,'#2E4E9E');det(g,'#2E4E9E','#3E62B8',lambda x,y:(x+y)%2==0);det(g,'#3E62B8','#243E7E',lambda x,y:(x*y)%5==0)
R(g,2,4,12,4,'#243E7E')
# big horseshoe arch x5-9
R(g,5,7,9,14,'#4A382E')
R(g,6,6,8,7,'#4A382E');P(g,5,6,'#C9A35E');P(g,9,6,'#C9A35E')
R(g,6,12,8,14,'#8CCBF0')  # street glimpse through arch
P(g,7,13,'#D4453D');P(g,6,14,'#F5C518')
# side arches
for ax in (2,11):
    R(g,ax,8,ax+1,12,'#4A382E');P(g,ax,7,'#E8D9B0');P(g,ax+1,7,'#E8D9B0')
# base
R(g,0,13,4,14,'#A8843E');R(g,10,13,14,14,'#A8843E')
det(g,'#A8843E','#8A6A32',lambda x,y:(x+y)%2==0)
finish5('باب بوجلود','مناظر',g)

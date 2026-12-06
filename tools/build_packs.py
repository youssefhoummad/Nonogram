import sys,json,itertools
sys.path.insert(0,'.')
from packs import MOTIFS,raster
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
out=[];rej=0
DROP5=None  # all primitive 5x5 are dropped (they read as noise); 5x5 are hand drawn
DROP10={'شجرة مستديرة','زهرة','طائر','كلب','فراشة','قارب','مظلة','جرس','كتاب','قبعة','مصباح','بالون','ثعبان','مسجد','ضحكة'}
DROP15={'مصباح','ثعبان','كلب','طائر','زهرة'}
CAT={'أشكال':['قلب','نجمة','دائرة','حلقة','معين','مثلث','مربع','إطار','زائد','علامة ضرب','سهم لأعلى','سهم لليمين','هلال','ماسة','قلب مفرغ','نجمة مفرغة','بيضة','سهم'],'طبيعة':['شمس','سحابة','قطرة','ورقة','جبل','شجرة','نخلة','فطر','ثمرة','قمر ونجمة','موجة','عنب','تفاحة','نخلتان','صدفة','جزرة'],'حيوان':['سمكة','قطة','أرنب','بطة','سمكتان'],'أشياء':[]}
cat_of={n:c for c,l in CAT.items() for n in l}
import handart
def add(name,n,g,check=True):
    b="".join(g)
    gg=list(g)
    if unique_logical(gg): out.append({'n':name,'s':n,'b':b,'c':cat_of.get(name) or __import__('packs').CATX.get(name) or 'أشياء'})
    else: print('not unique, dropped:',name,n)
for name,f in MOTIFS.items():
    for n in (10,15):
        if name in (DROP10 if n==10 else DROP15): continue
        g=raster(f,n)
        if ok(g): out.append({'n':name,'s':n,'b':"".join(g),'c':(__import__('packs').CATX.get(name) or cat_of.get(name,'أشياء'))})
for name,v in handart.H5.items():
    if name in ('مظلة','مركب','جرس'): continue
    add(name,5,[r.replace('#','1').replace('.','0') for r in v.split('/')])
for name,v in handart.H10.items(): add(name,10,[r.replace('#','1').replace('.','0') for r in v.strip().split("\n")])
print(len(out),'pictures kept')
from collections import Counter;print(Counter(o['s'] for o in out))
import os;os.makedirs('../app/src/main/assets',exist_ok=True)
open('../app/src/main/assets/packs.txt','w',encoding='utf-8').write(''.join(f"{o['c']}|{o['n']}|{o['s']}|{o['b']}\n" for o in out))
# contact sheet
from PIL import Image,ImageDraw
sel=[o for o in out if o['s']==10][:60]
S=10;sc=6;cols=10;im=Image.new('RGB',(cols*(S*sc+8),((len(sel)+cols-1)//cols)*(S*sc+8)),'white');d=ImageDraw.Draw(im)
for k,o in enumerate(sel):
    ox=(k%cols)*(S*sc+8);oy=(k//cols)*(S*sc+8)
    for i,c in enumerate(o['b']):
        if c=='1':x=i%S;y=i//S;d.rectangle([ox+x*sc,oy+y*sc,ox+x*sc+sc-1,oy+y*sc+sc-1],fill=(21,111,104))
im.save('/downloads/sheet10.png')
sel=[o for o in out if o['s']==15][:60];S=15;sc=4
im=Image.new('RGB',(cols*(S*sc+8),((len(sel)+cols-1)//cols)*(S*sc+8)),'white');d=ImageDraw.Draw(im)
for k,o in enumerate(sel):
    ox=(k%cols)*(S*sc+8);oy=(k//cols)*(S*sc+8)
    for i,c in enumerate(o['b']):
        if c=='1':x=i%S;y=i//S;d.rectangle([ox+x*sc,oy+y*sc,ox+x*sc+sc-1,oy+y*sc+sc-1],fill=(21,111,104))
im.save('/downloads/sheet15.png')

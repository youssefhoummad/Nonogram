import os
import sys,math
sys.path.insert(0,'.')
from solver import unique_logical,solution_info
import packs,packs2,colors,handart2
from packs2 import M,ROT
from collections import Counter
CAT={'أشكال':['قلب','نجمة','مثلث','متوازي أضلاع','إطار','زائد','سهم','هلال','ماسة','بيضة','قمر'],
'طبيعة':['شمس وسحابة','سحابة ماطرة','قطرة','ورقة','جبل','شجرة','شجرة صنوبر','نخلة','فطر','تفاحة','قمر ونجمة','عنب'],
'حيوان':['سمكة','قطة','أرنب','بطة','سمكتان','فراشة'],
'أشياء':[]}
cat_of={n:c for c,l in CAT.items() for n in l}
ALLOW_SYM={'إطار','زائد'}
EXTRA={'قمر':('#9AA3AD',[]),'متوازي أضلاع':(colors.PUR,[]),'سهم':(colors.GREEN,[]),'شجرة صنوبر':colors.COL['شجرة'],'قارب شراعي':colors.COL['زورق'],
 'طائرة':('#5A6B80',[]),'صاروخ':(colors.RED,[]),'دراجة':('#333A44',[]),'طاحونة':(colors.BROWN,[]),'قطة':('#B5835A',[]),
 'شمس وسحابة':('#F5B820',[(packs.R(.5,.55,.9,.9),'#6FAEE6')]),'سحابة ماطرة':('#6FAEE6',[(packs.R(0,.6,1,1),'#3E8EDE')]),'مثلث':(colors.GREEN,[])}
def spec(name): return EXTRA.get(name) or colors.COL.get(name) or ('#3F7FD6',[])
def rot(x,y,deg):
    a=math.radians(-deg);c,s=math.cos(a),math.sin(a);dx,dy=x-.5,y-.5
    return .5+dx*c-dy*s,.5+dx*s+dy*c
BB={}
def raster(name,n,sx=1.0,sy=1.0,ox=0.0,oy=0.0):
    f=M[name];deg=ROT[name]
    bb=BB.get(name)
    if bb is None:
        K=120;xs=[];ys=[]
        for j in range(K):
            for i in range(K):
                X,Y=(i+.5)/K,(j+.5)/K
                u,v=rot(X,Y,deg)
                if f(u,v): xs.append(X);ys.append(Y)
        if not xs: return None
        bb=BB[name]=(min(xs),max(xs),min(ys),max(ys))
    bx0,bx1,by0,by1=bb
    base,regs=spec(name)
    bits=[];cols=[]
    for y in range(n):
        for x in range(n):
            X=(bx0+bx1)/2+((x+.5)/n-.5)*(bx1-bx0)*sx+ox*(bx1-bx0)/n;Y=(by0+by1)/2+((y+.5)/n-.5)*(by1-by0)*sy+oy*(by1-by0)/n
            u,v=rot(X,Y,deg)
            on=f(u,v);bits.append('1' if on else '0')
            c=base
            for rf,rc in regs:
                if rf(u,v): c=rc
            cols.append(c)
    return bits,cols
def grid(bits,n): return ["".join(bits[y*n:(y+1)*n]) for y in range(n)]
def stats(g):
    n=len(g);zero=any('1' not in r for r in g) or any('1' not in "".join(g[y][x] for y in range(n)) for x in range(n))
    sv=all(r==r[::-1] for r in g);sh=g==g[::-1]
    dens=sum(r.count('1') for r in g)/(n*n)
    return zero,(sv or sh),dens
out=[];log=Counter();DED=set()
DROPS={('كتاب',10),('كتاب',15),('ماسة',10),('ماسة',15),('قفل',10),('قفل',15),('مسجد',10),('مسجد',15),('مفتاح',10),('مفتاح',15),('سلم',10),('سلم',15),('صاروخ',10),('صاروخ',15),('طاحونة',10),('طاحونة',15),('زورق',10),('قطة',10),('قلعة',10),('قلعة',15)}
HAND10={'قطة','أرنب','بطة','وجه غامز'}
def put(name,n,g,cols,hand=False):
    if (name,n) in DROPS and not hand: return False
    zero,sym,dens=stats(g)
    if zero: log['zero']+=1;return False
    if sym and name not in ALLOW_SYM: log['sym']+=1;return False
    if not(0.2<=dens<=(0.93 if hand else 0.85)): log['dens']+=1;return False
    if hand and not unique_logical(g):
        ui=solution_info(g)
        if not ui[0]: log['nonunique']+=1;return False
        DED.add((name,n))
    elif not unique_logical(g): log['nonunique']+=1;return False
    pal=sorted(set(cols[i] for i,c in enumerate("".join(g)) if c=='1'));
    idx={c:k for k,c in enumerate(pal)}
    digits="".join(str(idx.get(cols[i],0)) for i in range(n*n))
    out.append({'c':cat_of.get(name) or 'أشياء','n':name,'s':n,'b':"".join(g),'p':",".join(pal),'d':digits});return True
DROP10={'سلم','مظلة'}  # judged unreadable at 10 earlier
rep=Counter()
for name in M:
    for n in (10,15):
        ok=False
        for sx,sy,ox,oy in [(a,b,c,d) for a in (1.0,.97,1.03,.94,1.06) for b in (1.0,.97,1.03,.94,1.06) for c in (0,.3,-.3,.6,-.6) for d in (0,.3,-.3,.6,-.6)]:
            r=raster(name,n,sx,sy,ox,oy)
            if not r: break
            g=grid(r[0],n);zero,sym,dens=stats(g)
            if zero or (sym and name not in ALLOW_SYM) or not(0.2<=dens<=0.85): continue
            if put(name,n,g,r[1]): ok=True;break
        rep[(name,n)]=ok
for name,v in handart2.H5.items():
    g=[r.replace('#','1').replace('.','0') for r in v.split('/')]
    cf=colors.H(name if name!='وجه غامز' else 'وجه مبتسم',5)
    cols=[cf(x,y) for y in range(5) for x in range(5)]
    put(name,5,g,cols,True)
for name,v in handart2.H10.items():
    g=[r.replace('#','1').replace('.','0') for r in v.strip().split("\n")]
    if not unique_logical(g):
        for y in range(8,10):
            for x in range(10):
                h=[list(r) for r in g];h[y][x]='1' if h[y][x]=='0' else '0';h=[''.join(r) for r in h]
                if unique_logical(h): g=h;print('tweaked',name,x,y);break
            else: continue
            break
    cf=colors.H(name if name!='وجه غامز' else 'وجه مبتسم',10)
    cols=[cf(x,y) for y in range(10) for x in range(10)]
    put(name,10,g,cols,True)

import handart3,handart4,handart5,handart6,handart8,handart9,handart10,handart11,handart12,handart13,json
MASKS={k:v for k,v in json.load(open('masks.json')).items() if not v.get('fail') and (v.get('size',15)<15 or v['score']<0.7)}
for name,(cat,rows,cmap) in handart3.ART.items():
    if name in MASKS: continue
    n=len(rows)
    assert all(len(r)==n for r in rows),(name,[len(r) for r in rows])
    g=[''.join('0' if ch=='.' else '1' for ch in r) for r in rows]
    cols=[cmap.get(ch,'#000000') for r in rows for ch in r]
    cat_of[name]=cat
    if not unique_logical(g) and not (n==15 and solution_info(g)[0]):
        done=False
        for y in (range(n-1,-1,-1) if n<15 else []):
            for x in range(n):
                h=[list(r) for r in g];h[y][x]='1' if h[y][x]=='0' else '0';h=[''.join(r) for r in h]
                if any('1' not in r for r in h) or any('1' not in ''.join(h[j][i] for j in range(n)) for i in range(n)): continue
                nb=[(x+dx,y+dy) for dx,dy in((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+dx<n and 0<=y+dy<n]
                if h[y][x]=='1' and not any(g[b][a]=='1' for a,b in nb): continue
                if unique_logical(h):
                    print('tweaked',name,x,y);k=y*n+x
                    if g[y][x]=='0': cols[k]=cols[[i for i,c in enumerate(''.join(g)) if c=='1'][0]]
                    g=h;done=True;break
            if done:break
        if not done and n==15:
            import random as _r;_r.seed(name)
            edge=[(x,y) for y in range(n) for x in range(n) if len({g[yy][xx] for xx,yy in ((x+1,y),(x-1,y),(x,y+1),(x,y-1),(x,y)) if 0<=xx<n and 0<=yy<n})>1]
            import time as _T0;_s=_T0.time()
            for _ in range(400):
                if _T0.time()-_s>12: break
                k=_r.randint(1,4);h=[list(r) for r in g];ch=_r.sample(edge,k)
                for x,y in ch: h[y][x]='1' if h[y][x]=='0' else '0'
                h=[''.join(r) for r in h]
                if any('1' not in r for r in h) or any('1' not in ''.join(h[j][i] for j in range(n)) for i in range(n)): continue
                if solution_info(h)[0]:
                    for x,y in ch:
                        if g[y][x]=='0':
                            nb=[cols[yy*n+xx] for xx,yy in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if 0<=xx<n and 0<=yy<n and g[yy][xx]=='1']
                            cols[y*n+x]=nb[0] if nb else '#000000'
                    g=h;done=True;print('nibbled',name,ch);break
        if not done: print('NONUNIQUE',name);continue
    if not put(name,n,g,cols,True): print('rejected',name,log)

from PIL import Image
for name in handart3.UP:
    cat,rows,cmap=handart3.ART[name]
    if len(rows)!=10: continue
    im=Image.new('L',(10,10));px=im.load();cl={}
    for y,r in enumerate(rows):
        for x,ch in enumerate(r):
            if ch!='.': px[x,y]=255;cl[(x,y)]=cmap[ch]
    big=im.resize((15,15),Image.BICUBIC)
    g=[];cols=[];bp=big.load()
    for y in range(15):
        row=''
        for x in range(15):
            on=bp[x,y]>=128;row+='1' if on else '0'
            sx,sy=min(9,int((x+.5)*10/15)),min(9,int((y+.5)*10/15))
            c=cl.get((sx,sy)) or next((cl[(sx+dx,sy+dy)] for dx in(0,1,-1) for dy in(0,1,-1) if (sx+dx,sy+dy) in cl),'#000000')
            cols.append(c)
        g.append(row)
    cat_of[name]=cat
    if not put(name,15,g,cols,True): print('up-rejected',name)

import random
from solver import difficulty
def hx(h): return [int(h[i:i+2],16) for i in (1,3,5)]
def mix(h,t):
    c=hx(h);return '#%02X%02X%02X'%tuple(int(v+(255-v)*t) if t>0 else int(v*(1+t)) for v in c)
def detail_and_shade(o):
    n=o['s']
    if n==5 or o['n'] in ALLOW_SYM: return o
    random.seed(o['n']+str(n))
    pal=o['p'].split(',');cols=[pal[int(d)] for d in o['d']];bits=list(o['b'])
    def grid(bs): return [''.join(bs[y*n:(y+1)*n]) for y in range(n)]
    def f1(bs):
        d=difficulty(grid(bs));return d[1] if d else None
    best=f1(bits);bestbits=bits[:]
    inter=[i for i in range(n*n) if bits[i]=='1' and 0<i%n<n-1 and 0<i//n<n-1 and all(bits[i+d]=='1' for d in (1,-1,n,-n))]
    tries=0
    for _ in range(tries):
        if len(inter)<3: break
        k=random.randint(2,min(len(inter),10 if n==15 else 6))
        bs=bits[:]
        for i in random.sample(inter,k): bs[i]='0'
        gg=grid(bs)
        if any('1' not in r for r in gg) or any('1' not in ''.join(r[x] for r in gg) for x in range(n)): continue
        if not unique_logical(gg): continue
        v=f1(bs)
        if v is not None and v<best: best=v;bestbits=bs
    bits=bestbits
    out_c=[]
    def on(x,y): return 0<=x<n and 0<=y<n and bits[y*n+x]=='1'
    for i in range(n*n):
        if bits[i]!='1': out_c.append('#000000');continue
        x,y=i%n,i//n;c=cols[i]
        if c=='#000000': c='#888888'
        lit=not on(x,y-1) or not on(x-1,y);shd=not on(x,y+1) or not on(x+1,y)
        out_c.append(mix(c,0.22) if lit and not shd else mix(c,-0.22) if shd and not lit else c)
    pl=sorted(set(out_c[i] for i in range(n*n) if bits[i]=='1'))
    if len(pl)>10: pl=sorted(set(cols[i] for i in range(n*n) if bits[i]=='1'));out_c=[cols[i] for i in range(n*n)]
    idx={c:k for k,c in enumerate(pl)}
    o.update(b=''.join(bits),p=','.join(pl),d=''.join(str(idx.get(out_c[i],0)) for i in range(n*n)),f1=best)
    return o

import random as _R
def score(g):
    d=difficulty(g)
    if d is None: return -1.0 if solution_info(g)[0] else None
    return d[1]
def nibble(o):
    n=o['s']
    if n!=15 or o['n'] in ALLOW_SYM or o['n'] not in handart3.ART: return o
    _R.seed('nib'+o['n'])
    pal=o['p'].split(',');cols=[pal[int(d)] for d in o['d']];bits=list(o['b'])
    def G(bs): return [''.join(bs[y*n:(y+1)*n]) for y in range(n)]
    best=score(G(bits))
    if best is None or best<0: return o
    import time as _T;_t0=_T.time()
    for _ in range(int(os.environ.get('NIB','120'))):
        if _T.time()-_t0>5: break
        g=G(bits)
        edge=[(x,y) for y in range(n) for x in range(n) if len({g[yy][xx] for xx,yy in ((x+1,y),(x-1,y),(x,y+1),(x,y-1),(x,y)) if 0<=xx<n and 0<=yy<n})>1]
        k=_R.randint(1,8 if o['n'] in handart6.SKY else 3);ch=_R.sample(edge,min(k,len(edge)));bs=bits[:];cc=cols[:]
        for x,y in ch:
            i=y*n+x
            if bs[i]=='1': bs[i]='0'
            else:
                nb=[cols[yy*n+xx] for xx,yy in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if 0<=xx<n and 0<=yy<n and bits[yy*n+xx]=='1']
                if not nb: break
                bs[i]='1';cc[i]=nb[0]
        else:
            h=G(bs)
            if any('1' not in r for r in h) or any('1' not in ''.join(r[x] for r in h) for x in range(n)): continue
            if all(r==r[::-1] for r in h) or h==h[::-1]: continue
            sc=score(h)
            if sc is not None and sc<0:
                best=sc;bits=bs;cols=cc;DED.add((o['n'],n));break
    pl=sorted(set(cols[i] for i in range(n*n) if bits[i]=='1'));idx={c:k for k,c in enumerate(pl)}
    o.update(b=''.join(bits),p=','.join(pl),d=''.join(str(idx.get(cols[i],0)) for i in range(n*n)),f1=best if best>=0 else 0.0)
    return o
out=[nibble(o) for o in out]
out=[detail_and_shade(o) for o in out]
print(len(out),Counter(o['s'] for o in out),dict(log))

FULL=[]
for name,v in MASKS.items():
    flat=v['colors'];pal=sorted(set(flat));idx={c:k for k,c in enumerate(pal)}
    assert len(pal)<=36
    dg='0123456789abcdefghijklmnopqrstuvwxyz'
    f1=v['score'] if v['score']>=0 else 0.0
    FULL.append({'c':v['cat'],'n':name,'s':v.get('size',15),'b':v['mask'],'p':','.join(pal),'d':''.join(dg[idx[c]] for c in flat),'f1':f1,'full':1,'ded':v['score']<0})
def lvl(o):
    if o.get('full'):
        if o['s']==5: return 1
        if o['s']==10: return 1 if o['f1']>=0.6 else (2 if o['f1']>=0.35 else 3)
        return 4 if o['ded'] else (1 if o['f1']>=0.6 else 2 if o['f1']>=0.35 else 3)
    if (o['n'],o['s']) in DED: return 4
    if o['s']==5: return 1
    f=o.get('f1',1.0)
    return 1 if f>=0.6 else 2 if f>=0.35 else 3
out+=FULL
out.sort(key=lambda o:(o['s'],lvl(o),o['n']))
open('../app/src/main/assets/packs.txt','w',encoding='utf-8').write(''.join(f"{o['c']}|{o['n']}|{o['s']}|{o['b']}|{o['p']}|{o['d']}|{lvl(o)}|{o.get('full',0)}\n" for o in out))
print('needs deduction:',sorted(DED));print('levels',{s:Counter(lvl(o) for o in out if o['s']==s) for s in (5,10,15)})
print('dropped:',sorted(set((n,s) for (n,s),ok in rep.items() if not ok)))

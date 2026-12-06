from PIL import Image,ImageDraw
import sys,os
L=[l.rstrip('\n').split('|') for l in open('../app/src/main/assets/packs.txt',encoding='utf-8')]
names=sorted(set(l[1] for l in L)); idx={n:i for i,n in enumerate(names)}
os.makedirs('../docs',exist_ok=True)
open('../docs/names.txt','w',encoding='utf-8').write("\n".join(f"{i} {n}" for i,n in enumerate(names)))
def hexc(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
for S,sc in((5,12),(10,7),(15,5)):
    sel=[l for l in L if l[2]==str(S)];cols=8;w=S*sc+14;h=S*sc+16
    im=Image.new('RGB',(cols*w,((len(sel)+cols-1)//cols)*h),'white');d=ImageDraw.Draw(im)
    for k,l in enumerate(sel):
        pal=[hexc(c) for c in l[4].split(',')]
        ox=(k%cols)*w;oy=(k//cols)*h
        d.text((ox+2,oy+S*sc+2),str(idx[l[1]]),fill='red')
        for i,c in enumerate(l[3]):
            if c=='1':x=i%S;y=i//S;d.rectangle([ox+x*sc,oy+y*sc,ox+x*sc+sc-1,oy+y*sc+sc-1],fill=pal[int(l[5][i])])
    im.save(f'../docs/sheet{S}.png');im.save(f'/downloads/sheet{S}-v3.png')
print(len(names),' '.join(f"{i}:{n}" for i,n in enumerate(names)))

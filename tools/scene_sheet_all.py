import sys, json, os, glob
sys.path.insert(0,'/workspace/nonogram/tools')
import scene as SC, scenes_all as A
CACHE='/workspace/out/scenes50'
def load_bits(name):
    p=os.path.join(CACHE, name.replace(' ','_')+'.json')
    if not os.path.exists(p): return None
    return {(y,x) for (y,x) in json.load(open(p))['bits']}
items=[]
for sc in A.SCENES:
    b=load_bits(sc['name'])
    if b is not None: items.append((sc,b))
if not items: raise SystemExit('nothing cached')
cell=int(sys.argv[2]) if len(sys.argv)>2 else 14
out=sys.argv[1] if len(sys.argv)>1 else '/workspace/out/sheet_all.png'
cols=min(len(items), 10)
rows=(len(items)+cols-1)//cols
from PIL import Image
w=15*cell
im=Image.new('RGB',(cols*(w+6)+6, rows*(2*w+10)+6), '#CFCFCF')
for k,(sc,b) in enumerate(items):
    cx=(k%cols)*(w+6)+6; cy=(k//cols)*(2*w+10)+6
    im.paste(SC.art_image(sc,cell),(cx,cy)); im.paste(SC.board_image(b,cell),(cx,cy+w+4))
im.save(out); print(out, len(items))

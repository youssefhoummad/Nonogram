import sys, json, glob
sys.path.insert(0,'/workspace/nonogram/tools')
import scene as SC
import scenes_proof as P
ALL=[P.S1,P.S2,P.S3,P.S4,P.S5]
items=[]
for i,sc in enumerate(ALL):
    d=json.load(open(f'/workspace/out/proof5_{i}.json'))
    items.append((sc, {(y,x) for (y,x) in d['bits']}))
print(SC.sheet(items, '/workspace/out/sheet_proof5.png', cell=22))
# also a bigger single view of two of them
print(SC.sheet(items[:2], '/workspace/out/sheet_proof5_a.png', cell=30))

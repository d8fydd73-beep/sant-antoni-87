exec(open('/home/claude/sa87/osm.py').read())
from PIL import Image, ImageDraw
import sys
TM=10.0
SUB=4                                                  # raster px per tile
import os
X0=float(os.environ.get('X0','1000')); YT=float(os.environ.get('YT','2890')); NS=float(os.environ.get('NS','30'))
def MX(x): return (x-X0)/TM
Y0=float(os.environ.get('Y0','2700'))
def MY(y): return (y-Y0)/TM
TW,TH=int(MX(W))+1,int(MY(H))+1
TH=min(TH,189)
C=dict(sea=0,sand=1,road=2,lane=3,track=4,bldg=5,town=6,field=7,wood=8,rock=9,quay=10,water=11,path=12)
im=Image.new('L',(TW*SUB,TH*SUB),C['field']); d=ImageDraw.Draw(im)
def P(pts): return [(MX(x)*SUB,MY(y)*SUB) for x,y in pts]
def poly(cls, pts):
    if len(pts)>2: d.polygon(P(pts),fill=cls)
for wid,t,pts,_ in WAYS:
    if t.get('landuse') in ('residential','commercial','retail','construction') or t.get('amenity') in ('parking','school','marketplace') or t.get('leisure') in ('park','pitch','playground','sports_centre'): poly(C['town'],pts)
for wid,t,pts,_ in WAYS:
    if t.get('natural') in ('wood','scrub','heath') or t.get('landuse')=='forest': poly(C['wood'],pts)
for wid,t,pts,_ in WAYS:
    if t.get('natural') in ('bare_rock','cliff'): (poly if t.get('natural')=='bare_rock' else (lambda c,p: d.line(P(p),fill=c,width=SUB)))(C['rock'],pts)
for wid,t,pts,_ in WAYS:
    if 'building' in t: poly(C['bldg'],pts)
    if t.get('leisure')=='swimming_pool' or t.get('natural')=='water': poly(C['water'],pts)
# the sea: coastline as a wall, then flood from the open water
for wid,t,pts,_ in WAYS:
    if t.get('natural')=='coastline': d.line(P(pts),fill=250,width=2)
for seed in ((2,TH*SUB//2),(2,TH*SUB-3),(TW*SUB*6//10,TH*SUB-3)):
    if im.getpixel(seed) not in (250,0): ImageDraw.floodfill(im,seed,0,border=250)
im=im.point(lambda v: C['sea'] if v==0 else (C['rock'] if v==250 else v)); d=ImageDraw.Draw(im)
for wid,t,pts,_ in WAYS:
    if t.get('natural')=='beach': poly(C['sand'],pts)
for t,m in RELS:
    if t.get('natural')=='beach':
        for typ,ref,role in m:
            for wid,tt,pts,_ in WAYS:
                if wid==ref and role=='outer': poly(C['sand'],pts)
ROADW={'primary':3,'secondary':3,'tertiary':2.5,'residential':2,'unclassified':2,'living_street':2,'service':1.5,'pedestrian':1.5,'track':1.5}
for wid,t,pts,_ in WAYS:
    h=t.get('highway')
    if h in ROADW and len(pts)>1:
        cls=C['road'] if h in ('primary','secondary','tertiary') else C['lane'] if h in ('residential','unclassified','living_street','service') else C['track'] if h=='track' else C['path']
        if h=='service' and t.get('service') in ('parking_aisle','driveway'): continue
        d.line(P(pts),fill=cls,width=max(2,int(ROADW[h]*SUB)),joint='curve')
    if t.get('man_made') in ('pier','breakwater','groyne'):
        if t.get('area')=='yes' and len(pts)>2: poly(C['quay'],pts)
        else: d.line(P(pts),fill=C['quay'],width=SUB)
# down to tiles: roads win if they cover enough, else the commonest
import collections
T=[[0]*TW for _ in range(TH)]
px=im.load()
PRI=[C['road'],C['lane'],C['track'],C['quay'],C['path']]
for ty in range(TH):
    for tx in range(TW):
        cnt=collections.Counter(px[tx*SUB+i,ty*SUB+j] for i in range(SUB) for j in range(SUB) if tx*SUB+i<im.size[0] and ty*SUB+j<im.size[1])
        best=None
        for c in PRI:
            if cnt[c]>=5: best=c; break
        T[ty][tx]=best if best is not None else cnt.most_common(1)[0][0]
# roads 4-connected: a diagonal step gets a corner filled
DRV=(C['road'],C['lane'],C['track'])
for ty in range(TH-1):
    for tx in range(TW-1):
        a,b2,c2,d2=T[ty][tx],T[ty][tx+1],T[ty+1][tx],T[ty+1][tx+1]
        if a in DRV and d2 in DRV and b2 not in DRV and c2 not in DRV: T[ty][tx+1]=a
        if b2 in DRV and c2 in DRV and a not in DRV and d2 not in DRV: T[ty][tx]=b2
import json; json.dump({'tm':TM,'w':TW,'h':TH,'t':T},open('/home/claude/sa87/tiles_town.json','w'))
COL={0:(28,96,170),1:(240,220,150),2:(40,40,40),3:(80,80,80),4:(150,120,80),5:(235,235,235),6:(200,190,170),7:(170,200,120),8:(70,130,70),9:(120,110,100),10:(0,170,170),11:(90,170,230),12:(190,160,130)}
out=Image.new('RGB',(TW*5,TH*5))
od=ImageDraw.Draw(out)
for ty in range(TH):
    for tx in range(TW):
        od.rectangle([tx*5,ty*5,tx*5+4,ty*5+4],fill=COL[T[ty][tx]])
out.save('/home/claude/sa87/tiles_town.png'); print(TW,TH,TW*TH)

import xml.etree.ElementTree as ET, math
FILES=['/home/claude/sa87/SanAntoni.osm','/home/claude/sa87/north.osm']
ROOTS=[ET.parse(f).getroot() for f in FILES]
BB=[r_.find('bounds') for r_ in ROOTS]
LA0=min(float(b.get('minlat')) for b in BB); LA1=max(float(b.get('maxlat')) for b in BB)
LO0=float(BB[0].get('minlon')); LO1=float(BB[0].get('maxlon'))     # (the first export's width)
import os
LA1-=float(os.environ.get('TOPCROP','0'))/111320                   # (open sea above the coves)
class _R:
    def iter(self, tag):
        seen=set()
        for r_ in ROOTS:
            for e in r_.iter(tag):
                if e.get('id') in seen: continue
                seen.add(e.get('id')); yield e
r=_R()
KX=111320*math.cos(math.radians((LA0+LA1)/2)); KY=111320
W=(LO1-LO0)*KX; H=(LA1-LA0)*KY
N={}
for n in r.iter('node'):
    N[n.get('id')]=((float(n.get('lon'))-LO0)*KX, (LA1-float(n.get('lat')))*KY)
NT={}
for n in r.iter('node'):
    t={x.get('k'):x.get('v') for x in n.findall('tag')}
    if t: NT[n.get('id')]=t
WAYS=[]
for w in r.iter('way'):
    t={x.get('k'):x.get('v') for x in w.findall('tag')}
    pts=[N[x.get('ref')] for x in w.findall('nd') if x.get('ref') in N]
    WAYS.append((w.get('id'),t,pts,[x.get('ref') for x in w.findall('nd')]))
RELS=[]
for rel in r.iter('relation'):
    t={x.get('k'):x.get('v') for x in rel.findall('tag')}
    RELS.append((t,[(m.get('type'),m.get('ref'),m.get('role')) for m in rel.findall('member')]))

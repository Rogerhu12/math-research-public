"""Assemble the eight true interior enclosures from R529 run 47733631772."""
import argparse
import json
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument("unpacked",type=Path)
p.add_argument("output",type=Path)
args=p.parse_args()
ds=Context(prec=60,rounding=ROUND_FLOOR)
us=Context(prec=60,rounding=ROUND_CEILING)
state="27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203"
grid="1d00a75586aacc966e2b68397de7844e396fc2ae42fffde61c4eb0488ab5d57f"
def read(path):
    return json.loads(path.read_text(),parse_float=Decimal)
def upsum(seq):
    result=Decimal(0)
    for x in seq:result=us.add(result,x)
    return result
interval=[Decimal(0),Decimal(0)]
v=[[],[]];prices=[];reads=set();np=0;na=0
cuts=None
for i in range(8):
    files=list(args.unpacked.rglob(f"price-{i}.json"))
    if len(files)!=1:raise ValueError("missing or duplicate physical shard")
    base=files[0].parent
    a=read(files[0]);e=read(base/f"eta-{i}.json")
    assert a['state']==state and e['grid']==grid
    assert a['part']==e['part']==i and a['parts']==e['parts']==8 and a['angles']==512
    assert a['columns']==['fieldL1','timeDerivativeL2Squared','wideForcing','etaForcing','kwForcing']
    if cuts is None:cuts=a['cuts']
    assert a['cuts']==cuts
    np+=a['cells'];na+=e['cells']
    prices.append(a['rows'])
    interval=[ds.add(interval[0],e['range'][0]),us.add(interval[1],e['range'][1])]
    reads.update((base/f'read-{i}.txt').read_text().split())
assert np>=7594 and na>=7594
pi3=Decimal('9.424777960769375')
out=[]
for j,m in enumerate([3,7]):
    sums=[upsum(k[j][l] for k in prices) for l in range(5)]
    s2=us.next_plus(us.sqrt(sums[1]));coef=us.add(sums[0],s2)
    out.append({'m':m,'fieldCoefficient':str(coef),'wideForcing':str(sums[2]),'etaForcing':str(sums[3]),'kwForcing':str(sums[4])})
doc={'sourceRun':47733631772,'state':state,'grid':grid,'basis':'cos(3j theta)','angles':512,'materialGridCells':7594,'fieldCells':np,'etaCells':na,'fixedCutTimes':list(map(str,cuts)),'actualReadCommits':sorted(reads),'directEtaInterior':list(map(str,interval)),'projectedField':out,'normalization':'directEtaInterior contains 1/(3*pi); projectedField requires division by 3*pi'}
args.output.write_text(json.dumps(doc,indent=2)+'\n')

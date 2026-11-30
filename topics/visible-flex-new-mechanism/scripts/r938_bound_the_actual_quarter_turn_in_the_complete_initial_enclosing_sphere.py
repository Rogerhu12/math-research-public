"""An exact polynomial squared-distance bound on each actual initial quarter-turn piece."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import profile,WALLRAD

def square(c):
    n=len(c)-1
    return [sum(Q(comb(n,i)*comb(n,j-i),comb(2*n,j))*c[i]*c[j-i]
                for i in range(max(0,j-n),min(n,j)+1)) for j in range(2*n+1)]

def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);f=p.parse_args()
    ts=time.perf_counter_ns();ell,primitive=profile(WALLRAD,np.pi/2,1.)
    original=hashlib.sha256();data=[]
    for a in primitive:
        original.update(np.asarray(a.x,dtype='<f8').tobytes());original.update(np.asarray(a.c,dtype='<f8').tobytes())
        z=Q.from_float(float(a.c[0,0]))
        data.append([[Q.from_float(float(v))-z for v in a.c[:,i]] for i in range(a.c.shape[1])])
    limit=Q('1.341')**2
    cells=[]
    for i,(horizontal,vertical) in enumerate(zip(*data,strict=True)):
        aa=square([Q('1.005011')+v for v in horizontal]);bb=square([Q('.550')-v for v in vertical])
        z=[x+y for x,y in zip(aa,bb,strict=True)];lo,hi=primitive[0].x[i:i+2]
        cells.append(dict(index=i,endpoints=[str(Q.from_float(float(lo))),str(Q.from_float(float(hi)))],
                     squared_controls=list(map(str,z)),signed_gaps=[str(limit-v) for v in z]))
    gaps=[(Q(v),c['index'],i) for c in cells for i,v in enumerate(c['signed_gaps'])];gap,j,k=min(gaps)
    elapsed=time.perf_counter_ns()-ts
    terminal=dict(complete=len(cells)==48 and len(gaps)==624 and gap>0,
        primitives_sha256=original.hexdigest(),panels=len(cells),controls=len(gaps),minimum_gap=str(gap),
        attaining_indices=[j,k],maximum_squared_control=str(limit-gap),radius_squared_limit=str(limit),
        actual_enclosing_radius='1341/1000',initial_diameter_upper='1341/500',sufficient_reach_radius='1341/5000',
        scientific_exclusive_ns=elapsed)
    f.out.mkdir(parents=True,exist_ok=True);tables=(json.dumps(cells,indent=2)+'\n').encode()
    (f.out/'squared-controls.json').write_bytes(tables);terminal['table_sha256']=hashlib.sha256(tables).hexdigest()
    (f.out/'result.json').write_text(json.dumps(terminal,indent=2)+'\n');print('R938_INITIAL_SPHERE',json.dumps(terminal))
    if not terminal['complete']:raise SystemExit(1)
if __name__=='__main__':main()

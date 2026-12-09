"""A pair of actual clock times at one material point tests every shared positive tensor."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_tighten_the_returned_reflected_lid_secants_by_local_cubic_jets_and_oblique_exact_separations import LocalJets,ExactHeight,BasisEnclosure

def main():
    cfgp,wp,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('world mismatch')
    ctx.prec=112;f=LocalJets(ExactHeight(65536),BasisEnclosure(wp));f.rcenter=f.tcenter=True
    best=arb(0);address=None
    for i in range(2,64):
        jets=[f.boxes(i,64,j,64)[1:3] for j in range(64)]
        for u,v in [(1,0),(0,1),(1,1),(1,-1),(2,1),(2,-1),(1,2),(1,-2)]:
            rows=[sum((u*x+v*y)**2 for x,y in zip(a,b)) for a,b in jets]
            mx=max(range(64),key=lambda k:float(rows[k].lower()))
            mn=min(range(64),key=lambda k:float(rows[k].upper()))
            hi=rows[mx].lower();lo=rows[mn].upper();bound=(hi-lo)/(hi+lo)
            if bound.lower()>best.upper():best=bound.lower();address=(i,u,v,mx,mn,str(hi),str(lo))
    print('STRICT_ANY_SHARED_METRIC_ON_THE_SAME_HALF_TURN',best,address,flush=True)
    (out/'oriented-tangent-full-clock-separation.json').write_text(json.dumps({'lower':str(best),'address':address}))
if __name__=='__main__':
    main()

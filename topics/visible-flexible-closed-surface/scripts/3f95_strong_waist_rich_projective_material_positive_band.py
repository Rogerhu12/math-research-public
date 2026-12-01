"""Certify that both material-coordinate support intervals lie strictly inside positive-K components."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
s=importlib.util.spec_from_file_location('intrinsic',Path(__file__).with_name('3f95_strong_waist_rich_curved_rotational_discriminant.py'))
M=importlib.util.module_from_spec(s);s.loader.exec_module(M)

def certify(metric,ref,lo,hi,cells,depth):
    # Upper uses v=1-x and lower uses v=x. Include both binary endpoint conventions.
    lo=min(Q(lo),1-Q(1.-lo));hi=max(Q(hi),1-Q(1.-hi))
    edges={lo,hi,M.S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4)}
    edges.update(Q(i,cells) for i in range(cells+1))
    edges=sorted(e for e in edges if lo<=e<=hi)
    out=[]
    for upper in (True,False):
        rows=list(zip(edges,edges[1:]));mass=Q(0);minimum=None;history=[]
        for k in range(depth+1):
            missing=[]
            for early in (True,False):
                ss=[r for r in rows if (r[1]<=M.S.d)==early]
                for i in range(0,len(ss),12):
                    sub=ss[i:i+12];_,cur,_,_=metric.evaluate(upper,sub)
                    for a,(l,r) in zip(cur.l[:,0],sub):
                        if a>0:
                            minimum=float(a) if minimum is None else min(minimum,float(a))
                            mass+=r-l
                        else:missing.extend(((l,(l+r)/2),((l+r)/2,r)))
            if mass+sum((r-l for l,r in missing),Q(0))!=hi-lo:raise ValueError('incomplete radial accounting')
            history.append(dict(level=k,rows=len(rows),unresolved=len(missing),paid=str(mass),lower=minimum))
            rows=missing
            if not rows:break
        out.append(dict(upper=upper,all_positive=not rows,history=history,missing=[[str(l),str(r)] for l,r in rows]))
    return dict(reference_archive=hashlib.sha256(Path(ref).read_bytes()).hexdigest(),reference_coefficients=metric.coeff.sha,
        source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),domain=[str(lo),str(hi)],rows=out)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('reference',type=Path);p.add_argument('material',type=Path);p.add_argument('report',type=Path)
    p.add_argument('--cells',type=int,default=512);p.add_argument('--depth',type=int,default=7);p.add_argument('--arc',type=int,default=16384)
    o=p.parse_args()
    with np.load(o.material,allow_pickle=False) as z:lo,hi=map(float,(z['vlo'],z['vhi']))
    result=certify(M.Metric(o.reference,o.arc),o.reference,lo,hi,o.cells,o.depth)
    result['material_archive']=hashlib.sha256(o.material.read_bytes()).hexdigest()
    o.report.write_text(json.dumps(result));print(json.dumps(result),flush=True)

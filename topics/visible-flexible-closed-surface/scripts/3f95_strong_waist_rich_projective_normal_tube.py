"""Use the true complete height/ray jets in the R436 normal-offset forest, at each original cell."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import numpy as np
from fractions import Fraction as Q

def mod(n):
    p=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(p);p.loader.exec_module(m);return m
P=mod('3f95_strong_waist_rich_projective_curvature_cells')
K=mod('3f95_strong_waist_rich_revolution_tube')
# The earlier modules have separate dynamic import roots. Bind every interval operation to K's actual family.
P.F=K.F;P.C=K.C;P.T=K.T;P.S=K.S;P.I=K.I;P.dot=K.S.dot
I=K.I;S=K.S

def configured(spl,ray):
    original_one=K.G.one
    original_rim=K.rim
    def one(ph,sgn,th,point,extra,other,reference=None):
        c,s,ct,st=th
        upper=sgn<0
        # Bound the actual change of the ambient map before any comparison with old base rows.
        X=P.transform(spl,ray,ph,extra,upper,th,correction=True)
        ext=[[a.q[k]+v for a,v in zip(X,extra[k])] for k in range(6)]
        cs=I(.5);ss=I(3).sqrt()/2
        alt=[-c,-s,cs*ct+ss*st,cs*st-ss*ct]
        zero=[I(0)]*3
        O=P.transform(spl,ray,ph,[other]+[zero]*5,upper,alt,correction=True)
        changed=[v.q[0]+q for v,q in zip(O,other)]
        return original_one(ph,sgn,th,point,ext,changed,reference)
    def rim(poly,sub,upper,point_r,vc):
        u=S.rows([K.C.box(a,b) for a,b in sub])
        rho=K.D.value(poly[1],u).sqrt()
        if float(np.max(rho.h))>=spl[0].edges[0] or float(np.max(rho.h))>=ray[3]:raise ArithmeticError('ambient support reaches the inner exact collar')
        return original_rim(poly,sub,upper,point_r,vc)
    return one,rim

def main():
    p=argparse.ArgumentParser()
    for n in ('position','reference','overlay','height','ray','report'):p.add_argument(n,type=Path)
    p.add_argument('--rad',type=int,default=256);p.add_argument('--angles',nargs='+',type=int,default=[192,384,768,1536,3072])
    p.add_argument('--arc',type=int,default=16384);p.add_argument('--checkpoint-directory',type=Path)
    o=p.parse_args()
    f=P.R.load_family(o.position,o.reference,o.overlay,o.height,o.ray)
    with np.load(o.height,allow_pickle=False) as z:spl=[P.Spline(z,j) for j in (0,1)]
    with np.load(o.ray,allow_pickle=False) as z:ray=z['coefficients']
    K.G.one,K.rim=configured(spl,ray)
    b=K.F.sha(Path(__file__))
    identity=dict(physical=f.physical,target=f.original.metric_id,height=K.F.sha(o.height),ray=K.F.sha(o.ray),
        interval_source=K.F.sha(Path(P.__file__)),tube_source=b,native=K.F.sha(o.position),reference=K.F.sha(o.reference),overlay=K.F.sha(o.overlay))
    raw=o.report.with_suffix('.native-forest.json')
    sys.argv=[K.__file__,str(o.position),str(o.reference),str(o.overlay),str(raw),'--rad',str(o.rad),'--angles',*map(str,o.angles),'--arc',str(o.arc)]
    if o.checkpoint_directory:
        o.checkpoint_directory.mkdir(parents=True,exist_ok=True)
        tag=hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()
        sys.argv+=['--checkpoint',str(o.checkpoint_directory/(tag+'.json'))]
    K.main()
    report=dict(identity=identity,forest=json.loads(raw.read_text()))
    o.report.write_text(json.dumps(report));print(json.dumps(dict(identity=identity,whole=report['forest']['whole'])),flush=True)
if __name__=='__main__':main()

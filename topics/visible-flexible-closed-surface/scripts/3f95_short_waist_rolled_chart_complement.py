"""Continuous original metric for the fixed complement of both equatorial material charts."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import numpy as np

def module(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

X=module('3f95_strong_waist_rolled_child_gram');M,B=X.M,X.B
A=module('3f95_short_waist_rolled_exact_arc_cells');A.G,A.S,A.I,A.rat=B,M.S,M.I,M.rat

def main(o):
    cut=Q(o.cut);goal=o.goal
    with np.load(o.field,allow_pickle=False) as f:
        c=f['c'];ks=f['ks'];n=int(f['spans'])
        assert str(f['target'])=='R395-original-angular-mean-and-original-inner-marks' and str(f['physics'])==M.E.expected
        assert np.array_equal(ks,np.arange(1,len(ks)+1)) and c.dtype==np.float64 and np.isfinite(c).all()
        assert int(f['equator_multiplicity'])==3 and str(f['radial'])=='clamped-two-bands'
    identity=dict(field=hashlib.sha256(c.tobytes()).hexdigest(),archive=X.digest(o.field),seed=X.digest(o.seed),cut=str(cut),arc=o.arc,
        sources=[X.digest(m.__file__) for m in (X,M,B,B.T,M.T,M.E,M.B,M.S,A)]+[X.digest(__file__)])
    assert identity['seed']==M.E.expected
    flat0,flat1=M.T.cut,(M.T.rb-1)*Q(25,3)
    width=2+cut-(flat1-flat0)
    if o.prior:
        old=json.loads(o.prior.read_text())
        assert old['identity']==identity and old['threshold']==goal
        paid=old['accepted_upper'];rows=old['unresolved']
        assert Q(old['paid_width'])+sum((Q(b)-Q(a) for k,a,b in rows),Q(0))==width
    else:
        div={Q(i,o.rad) for i in range(o.rad+1)}|{M.S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(21,100),Q(706,1000),Q(906,1000),flat0,flat1,Q(7,120),Q(13,120),cut}
        root=M.S.F.Bound();div.update(a for a,b,*_ in root.pieces);div=sorted(div)
        rows=[(k,str(a),str(b)) for k in ('outer','inner','flat') for a,b in zip(div,div[1:]) if not(k=='outer' and a>=cut or k=='flat' and flat0<=a and b<=flat1)]
        assert sum((Q(b)-Q(a) for k,a,b in rows),Q(0))==width
        paid=0.
    raw=c.reshape(2,n+1,len(ks)*2+1,3)
    fields=[B.Band(z,n,ks,A.Arc(outer,o.arc)) for z,outer in zip(raw,(True,False))]
    co,sn,phi=B.angles(o.angles,ks)
    def vec(q,d,upper):
        x,y,z=B.T.series(q,phi[d])
        return [x*co+y*sn,-x*sn+y*co,z if upper else -z]
    def actual(kind,a,b,native,V,U):
        outer=kind=='outer' or kind=='flat' and a>=flat1
        for upper in (True,False):
            p,d,_=fields[int(not outer)].factors(kind,upper,(a,b),native,outer)
            yield M.T.add(V,vec(d,0,upper)),M.T.add(U,vec(p,1,upper))
    with tempfile.TemporaryDirectory() as td:
        file=Path(td)/'exact-subdomain.json';file.write_text(json.dumps(dict(unresolved=rows,field=identity['seed'],threshold=goal)))
        result=M.base(o.seed,o.rad,o.angles,goal,file,actual)
    remain=sum((Q(b)-Q(a) for k,a,b in result['unresolved']),Q(0))
    result.update(identity=identity,total_width=str(width),paid_width=str(width-remain),accepted_upper=max(paid,result['accepted_upper']),complete=not result['unresolved'])
    o.out.write_text(json.dumps(result)+'\n');print(json.dumps({**result,'unresolved':len(result['unresolved'])}),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('seed','field','out'):p.add_argument(k,type=Path)
    p.add_argument('--cut',type=float,default=.35);p.add_argument('--arc',type=int,default=32768)
    p.add_argument('--rad',type=int,default=128);p.add_argument('--angles',type=int,default=384);p.add_argument('--goal',type=float,default=.003975);p.add_argument('--prior',type=Path)
    main(p.parse_args())

"""Continuous Gram of the complete R395 two-band Cartesian field on the 108-mode shoulder."""
import argparse,hashlib,json
from pathlib import Path
from fractions import Fraction as Q
import importlib.util
import numpy as np

def load(n):
    q=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(q);q.loader.exec_module(m);return m
M=load('3f95_strong_waist_rolled_metric_rows')
B=load('3f95_short_waist_rolled_band_cover')
B.E=M.E;B.U=M.T;B.S=M.S;B.I=M.I;B.rat=M.rat
B.T.S=M.S;B.T.I=M.I;B.T.rat=M.rat;B.T.box=M.S.box
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run(seed,child,rad,angles,arc,threshold,prior=None):
    with np.load(child,allow_pickle=False) as data:
        coeff=data['c'];ks=data['ks'];n=int(data['spans'])
        if str(data['physics'])!=M.E.expected or str(data['target'])!='R395-original-angular-mean-and-original-inner-marks':raise ValueError('target or seed')
        if str(data['radial'])!='clamped-two-bands' or int(data['equator_multiplicity'])!=3:raise ValueError('basis')
    if not np.array_equal(ks,np.arange(1,len(ks)+1)) or coeff.dtype!=np.float64 or not np.isfinite(coeff).all() or n%2:raise ValueError('finite basis')
    raw=coeff.reshape(2,n+1,1+2*len(ks),3)
    identity=dict(seed=digest(seed),archive=digest(child),field=hashlib.sha256(coeff.tobytes()).hexdigest(),arc=arc,
                  sources=[digest(z.__file__) for z in (M,B,B.T,M.T,M.E,M.B,M.S)]+[digest(__file__)])
    old=json.loads(Path(prior).read_text()) if prior else None
    if old and (old['identity']!=identity or angles<old['angular']):raise ValueError('wrong previous receipt')
    sets=[B.Band(z,n,ks,B.NativeArc(o,arc)) for z,o in zip(raw,(True,False))]
    co,sn,phi=B.angles(angles,ks)
    def vec(z,order,upper):
        x,y,h=B.T.series(z,phi[order])
        return [x*co+y*sn,-x*sn+y*co,h if upper else -h]
    def actual(kind,a,b,native,V,U):
        outer=kind=='outer' or (kind=='flat' and a>=(M.T.rb-1)*Q(25,3))
        field=sets[int(not outer)]
        for upper in (True,False):
            p,d,_=field.factors(kind,upper,(a,b),native,outer)
            yield M.T.add(V,vec(d,0,upper)),M.T.add(U,vec(p,1,upper))
    out=M.base(seed,rad,angles,threshold,prior,actual)
    width=Q(3)-(M.T.rb-M.T.r0)*Q(25,3)
    tested=sum((Q(b)-Q(a) for _,a,b in old['unresolved']),Q(0)) if old else width
    paid=Q(old['paid_width']) if old else Q(0)
    if paid+tested!=width:raise ArithmeticError('prior partition')
    todo=sum((Q(b)-Q(a) for _,a,b in out['unresolved']),Q(0))
    out.update(identity=identity,total_width=str(width),paid_width=str(width-todo),
               accepted_upper=max(out['accepted_upper'],old['accepted_upper'] if old else 0),
               complete=not out['unresolved'])
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('seed');p.add_argument('child');p.add_argument('--radial',type=int,default=256)
    p.add_argument('--angles',type=int,default=384);p.add_argument('--arc',type=int,default=65536)
    p.add_argument('--threshold',type=float,default=.03);p.add_argument('--previous');p.add_argument('--out',required=True)
    a=p.parse_args();r=run(a.seed,a.child,a.radial,a.angles,a.arc,a.threshold,a.previous)
    Path(a.out).write_text(json.dumps(r)+'\n')
    print(json.dumps({**r,'unresolved':len(r['unresolved'])}),flush=True)

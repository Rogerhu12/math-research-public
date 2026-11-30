"""Correlated continuous strain of the independently fitted cooriented R395 annulus."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


def mod(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m


B=mod('3f95_short_waist_cooriented_child_cover')
M=mod('3f95_short_waist_correlated_radial')
# All interval objects in B and M must use the same class and directed arithmetic.
M.T=B.T;M.S=B.S;M.I=B.I;M.box=B.box;M.rat=B.rat
S=B.S;I=B.I


def run(path,rad,n,arc):
    with np.load(path,allow_pickle=False) as z:
        assert str(z['physical_parent'])=='13b7ec9a' and str(z['target'])=='R395-original-angular-mean'
    co=B.T.Coeff(path,arc);M.exact_at(co.arc)
    root=S.F.Bound();table=M.table(n,co.ks)
    cn,sn=[M.trig(n,3,k) for k in (True,False)]
    degree=2*max(4,len(co.ks));f=1-(S.D.PI*degree/n).square()/2
    if n<=degree or f.l<=0:raise ValueError('insufficient angular order')
    edges=sorted({Q(i,rad) for i in range(rad+1)}|{S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(21,100),Q(706,1000),Q(906,1000)})
    lower=0.;upper_bound=0.;seen=Q(0);count=0;worst=None
    for up,flat in ((False,False),(True,False),(False,True),(True,True)):
        groups={}
        for l,h in zip(edges,edges[1:]):
            key=(h<=S.d,h<=Q(21,100),l>=Q(706,1000) and h<=Q(906,1000))
            groups.setdefault(key,[]).append((l,h))
        for (early,low,cap),seq in groups.items():
            for j in range(0,len(seq),8):
                sub=seq[j:j+8];seen+=sum(h-l for l,h in sub);count+=n*len(sub)
                mid=[((l+h)/2,(l+h)/2) for l,h in sub]
                vals=[]
                for der,spans in enumerate((mid,sub)):
                    v=S.rows([B.box(l,h) for l,h in spans])
                    ph=M.parts(root,spans,up,flat,early)
                    extra=B.T.jets(co.params(spans,ph,up,flat),table)
                    delta=B.physical(B.extra(ph,v,flat,low,cap),cn,sn)
                    full=[B.H.plus(a,b) for a,b in zip(extra,delta)]
                    vals.append(M.sheet(ph,cn,sn,full,None,der==1))
                (cc,e0,g0),(dv,e,g)=vals
                lower=max(lower,M.raylow(cc[0]/e0,cc[1]/(e0*g0).sqrt(),cc[2]/g0))
                w=S.rows([B.rat((h-l)/2) for l,h in sub]);ds=I(-w.h,w.h)
                a,b,c=[c+ds*d for c,d in zip(cc,dv)]
                a=a/e;b=b/(e*g).sqrt();c=c/g
                ub=float(np.max((((a+c).square().sqrt()+((a-c).square()+4*b.square()).sqrt())/(2*f)).h))
                if not np.isfinite(ub):raise ArithmeticError('nonfinite enclosure')
                if ub>upper_bound:upper_bound=ub;worst=[up,flat,str(sub[0][0]),str(sub[-1][1])]
    assert seen==4
    return dict(field=co.sha,archive=hashlib.sha256(path.read_bytes()).hexdigest(),target='R395-original-angular-mean',
                source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),rad=rad,angles=n,degree=degree,
                total_radial_width=str(seen),evaluations=count,upper=upper_bound,lower=lower,worst=worst)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field',type=Path);p.add_argument('--rad',type=int,default=1024)
    p.add_argument('--angles',type=int,default=384);p.add_argument('--arc',type=int,default=32768);p.add_argument('--receipt',type=Path)
    a=p.parse_args();out=run(a.field,a.rad,a.angles,a.arc);print(json.dumps(out),flush=True)
    if a.receipt:a.receipt.write_text(json.dumps(out))


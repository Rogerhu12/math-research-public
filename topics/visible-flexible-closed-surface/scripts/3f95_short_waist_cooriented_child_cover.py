"""Directed full R395-metric, support and curvature bounds on a literal cooriented Cartesian child."""
from fractions import Fraction as Q
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np

def mod(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m

H=mod('3f95_short_waist_child_full_bounds');T=H.T;S=H.S
I,rat,box=H.I,H.rat,H.box
W=mod('3f95_short_waist_material_rigid_witness')


def times(a,b):
    return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]]


def extra(phys,v,flat,low,cap):
    zero=I(0);one=[I(1),zero,zero];dr=[zero]*3
    if flat:w=[zero]*3
    elif low:
        a=v/rat(Q(21,100));q=1-a
        w=[S.powi(a,3)*(10-15*a+6*a.square()),30*a.square()*q.square()/rat(Q(21,100)),
           60*a*q*(1-2*a)/rat(Q(21,100)**2)]
    else:w=one
    if cap and not flat:
        x=(v-rat(Q(403,500)))/rat(Q(1,10));q=1-x.square()
        dr=[rat(Q(1,2000))*z for z in (S.powi(q,3),-60*x*q.square(),100*(-6+36*x.square()-30*S.powi(x,4)))]
    om=[b-a for a,b in zip(one,w)]
    B=[rat(S.eps*Q(39,40))*a for a in times(phys[6:9],om)]
    C=[rat(S.eps*Q(39,40))*a for a in times(phys[9:12],om)]
    Z=[rat(S.eps*Q(707,1000))*a for a in times(phys[9:12],om)]
    return dr,Z,B,C


def physical(delta,cn,sn):
    r,z,b,c=delta
    def pos(i):return [r[i]-3*b[i]*cn,b[i]*sn,z[i]+c[i]*cn]
    def ang(i):return [8*b[i]*sn,r[i],-3*c[i]*sn]
    return [pos(0),pos(1),ang(0),pos(2),ang(1),[24*b[0]*cn-r[0],8*b[0]*sn,-9*c[0]*cn]]


def main():
    p=argparse.ArgumentParser();p.add_argument('field',type=Path);p.add_argument('--rad',type=int,default=1000)
    p.add_argument('--angles',type=int,default=256);p.add_argument('--arc',type=int,default=128000)
    p.add_argument('--receipt',type=Path,required=True);p.add_argument('--continue-from',type=Path);o=p.parse_args()
    assert o.rad%1000==0 and o.arc%o.rad==0
    with np.load(o.field,allow_pickle=False) as f:
        assert str(f['physical_parent'])=='13b7ec9a' and str(f['target'])=='R395-original-angular-mean'
    root=S.F.Bound();co=T.Coeff(o.field,o.arc)
    mat=W.compute(o.field);assert mat['field']==co.sha and Q(mat['orthogonal_lower'])>Q(185,1000)
    _,av=root.enclose(Q(1),Q(1));base=rat(S.R+S.a)+box(S.F.lo,S.F.hi)
    r0=base+3*rat(S.eps*S.c*S.p*S.fz)*box(*av)
    bc=co.cell(I(.5))[0]
    point=[sum(bc[i,j] for i in range(1+len(co.ks))) for j in range(3)];point[0]+=r0
    static_gap=float((S.norm2(point[:2]).sqrt()-rat(Q(51,50))).l)
    if static_gap<=0:raise ArithmeticError('cannot exclude a static point')
    def blank():return [np.inf,np.inf,0.,0.,np.inf,0.,np.inf,np.inf]
    def merge(a,b):return [(min if i in (0,1,4,6,7) else max)(v,w) for i,(v,w) in enumerate(zip(a,b))]
    total=0;seen=Q(0);paid=blank();whole=blank();unpaid=[];prior=None;old_upper=None
    if o.continue_from:
        prev=json.loads(o.continue_from.read_text())
        assert prev['field']==co.sha and prev['archive']==mat['archive'] and o.rad==prev['rad']*2 and o.angles>=prev['angles']
        assert prev['source']==hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        paid=prev['paid'];prior={tuple(a) for a in prev['unpaid']};old_upper=prev['gram']
    th=[(T.angle_table(o.angles,co.ks,h,0),T.angle_table(o.angles,co.ks,h,1),
         tuple(S.D.trig_table(o.angles,k,z)*((-1)**(h*k)) for k,z in [(3,True),(3,False),(1,True),(1,False)])) for h in (0,1)]
    for chart in range(4):
        upper=chart in (0,2);flat=chart>=2;sgn=-1 if upper else 1
        for half,(t0,t1,angle) in enumerate(th):
            keys={}
            for n in range(o.rad):
                if prior is not None and (chart,half,n//2) not in prior:continue
                hi=Q(n+1,o.rad);lo=Q(n,o.rad)
                key=(hi<=S.d,hi<=Q(21,100),lo>=Q(706,1000) and hi<=Q(906,1000))
                keys.setdefault(key,[]).append(n)
            for (early,low,cap),indices in keys.items():
                for j in range(0,len(indices),8):
                    ids=indices[j:j+8];sub=[(Q(i,o.rad),Q(i+1,o.rad)) for i in ids]
                    seen+=Q(len(ids),o.rad);v=S.rows([box(a,b) for a,b in sub])
                    if flat:phys=list(S.flat(v))
                    else:
                        pva=[root.enclose(a,b) for a,b in sub]
                        p0,pa=[S.rows([box(*z) for z in a]) for a in zip(*pva)]
                        phys=list(S.physical(v,p0,pa,True,early))
                    if not upper:
                        for i in (3,4,5,9,10,11):phys[i]=-phys[i]
                    par=co.params(sub,phys,upper,flat)
                    delta=extra(phys,v,flat,low,cap)
                    nu=physical(delta,*angle[:2])
                    other=physical(delta,-angle[0],-angle[1])[0]
                    add=[H.plus(x,a) for x,a in zip(T.jets(par,t0),nu)]
                    alt=H.plus(T.jets(par,t1,True)[0],other)
                    z=H.one(phys,sgn,angle,point,add,alt)
                    if not np.isfinite(z).all():raise ArithmeticError('nonfinite cell')
                    total+=len(ids)*o.angles;whole=merge(whole,z)
                    if z[0]>0 and z[1]>.37000000001 and z[2]<2 and z[3]<3.422499999 and z[4]>0 and z[6]>.37000000001 and z[7]>.86250000001:
                        paid=merge(paid,z)
                    else:unpaid.extend((chart,half,i) for i in ids)
    if prior is None:assert seen==8
    else:assert seen==Q(2*len(prior),o.rad)
    whole=merge(paid,whole)
    gu=whole[5] if old_upper is None else min(whole[5],old_upper)
    out=dict(field=co.sha,archive=mat['archive'],material_lower=mat['decimal_lower_down'],target='R395-original-angular-mean',
             source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),rad=o.rad,angles=o.angles,
             cells=total,paid=paid,unpaid=unpaid,remaining=len(unpaid),bounds=whole,gram=gu,complete_geometry=not unpaid)
    o.receipt.write_text(json.dumps(out))
    print(json.dumps({k:v for k,v in out.items() if k!='unpaid'}),flush=True)


if __name__=='__main__':main()


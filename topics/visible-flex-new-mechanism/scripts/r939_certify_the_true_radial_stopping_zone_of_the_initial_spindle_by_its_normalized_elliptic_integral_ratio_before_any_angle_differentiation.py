"""Evaluate the stopped spindle shape in normalized coordinates before differentiating its physical support."""
import json
import sys
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r939_certify_only_unresolved_upper_spindle_sectors_by_centered_live_and_frozen_support_differences_and_the_actual_horizontal_size_map as last
polar=last.polar
p=polar.p
sharp=polar.sharp
I=polar.I
one=I(1)
two=I(2)


def positive_series(t,order):
    """Enclose R and its first two derivatives for F(x)=S*x*R(x²)."""
    # Both callers supply m=g² or m*cos²(u). Their exact lower endpoint is nonnegative.
    if np.any(t.h<0) or np.any(t.h>=1):raise ArithmeticError('Normalized polar series outside its physical interval')
    t=I(np.maximum(0,t.l),t.h)
    base=polar.SERIES;n=len(base)
    derivative=[]
    for j in range(order,n):
        factor=1
        for k in range(order):factor*=j-k
        derivative.append(factor*base[j])
    val=derivative[-1]
    for c in reversed(derivative[:-1]):val=c+t*val
    # Beyond n, each unscaled coefficient is between zero and one.
    T=I(t.h);start=one
    for _ in range(n-order):start=start*T
    for m in range(order):start=start*(n-m)
    ratio=T*(n+1)/(n+1-order)
    if np.any(ratio.h>=1):raise ArithmeticError('No geometric derivative tail bound')
    return val+I(np.zeros_like(t.h),(start/(one-ratio)).h)


def direct(station,A,B,tr):
    a=(station.v-polar.H+polar.b)/polar.b
    m=one-a.sq();mz=-2*a*station.d/polar.b
    mzz=-2*(station.d.sq()/polar.b.sq()+a*station.dd/polar.b)
    den,dp,dpp=[positive_series(m,k) for k in range(3)]
    c,s=tr[1];xc=c/B.v;ys=s/A.v
    qc=I((one/den).l,((den+2*m*dp)/den).h)
    for _ in range(7):
        v=ys/qc;norm=(xc.sq()+v.sq()).sqrt();ct=polar.intersect(xc/norm,I(-1,1));st=polar.intersect(v/norm,I(-1,1))
        mc=m*ct.sq();P=positive_series(mc,0);Pp=positive_series(mc,1)
        qc=polar.intersect(qc,(P+2*mc*Pp)/den)
    v=ys/qc;norm=(xc.sq()+v.sq()).sqrt();ct=polar.intersect(xc/norm,I(-1,1));st=polar.intersect(v/norm,I(-1,1))
    t=ct.sq();mc=m*t;P,Pp,Ppp=[positive_series(mc,k) for k in range(3)]
    q=ct*P/den;qm=(ct*t*Pp-q*dp)/den
    qmm=(ct*t.sq()*Ppp-2*qm*dp-q*dpp)/den
    qc=(P+2*mc*Pp)/den;qcc=(6*m*ct*Pp+4*m.sq()*ct*t*Ppp)/den
    qmc=(3*t*Pp+2*m*t.sq()*Ppp-qc*dp)/den
    X=A.v*q;Y=B.v*st;Xz=A.d*q+A.v*qm*mz;Yz=B.d*st
    Xzz=A.dd*q+2*A.d*qm*mz+A.v*(qmm*mz.sq()+qm*mzz);Yzz=B.dd*st
    Xu=-A.v*qc*st;Yu=B.v*ct;Xuu=A.v*(qcc*st.sq()-qc*ct);Yuu=-B.v*st
    Xzu=-(A.d*qc+A.v*qmc*mz)*st;Yzu=B.d*ct
    duu=c*Xuu+s*Yuu;dzv=c*Xzu+s*Yzu;dav=-s*Xu+c*Yu
    if np.any(duu.h>=0):raise ArithmeticError('Nonnegative support maximum in normalized coordinates')
    return [c*X+s*Y,c*Xz+s*Yz,c*Xzz+s*Yzz-dzv.sq()/duu,-s*X+c*Y,-s*Xz+c*Yz-dzv*dav/duu,-dav.sq()/duu]


def geometry(l,u,hi,d,mer,fr,terms,tr,wt,extra):
    M=polar.mirror_bounds(l,u,mer);A,B=[polar.Jet(*x) for x in M];stat=polar.station(l,u,hi,d)
    V=p.components(M,fr,terms,tr);V[1]=direct(stat,A,B,tr)
    return polar.combined(V,wt,extra)


def main(cfg,src,out):
    ctx.prec=128;start=time.perf_counter();op=cfg['support_belt']
    meta=json.loads((src/op['metadata']).read_text());lo,hi=p.q(meta['domain_lo']),p.q(meta['domain_hi']);d=p.q(meta['normalized_d'])
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    with np.load(src/op['metadata'].replace('.json','.npz')) as f:terms=p.profiles(f,meta);w=p.controls(f,lo,hi)
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as f:theta=f['theta']
    mer=[p.Table.hermite(m) for m in doc['meridians']]
    fr=[last.PointFrozen(doc[f'angular_{j}'][0],op['frozen_subdivision']) for j in (0,1)]
    old=json.loads((src/'centered-upper-remaining-boxes.json').read_text())
    info=json.loads((src/'centered-upper-summary.json').read_text())
    N=op['sectors']*op['transition_angle'];zdiv=op['normalized_subdivision']
    tr=p.trigonometry(N);angle=p.angular_corrections(tr);rn=op['support_normals'];rays=sharp.ray_grid(rn);ex=p.angular_corrections(rays)
    cs=p.arf((arb.pi()/rn).cos());r=I(356055)/I(1000000);records=[];strips=[];tested=failed=0
    for row in old:
        a,b=map(Q,row['z']);idx=np.array(row['failed'],dtype=int)
        if len(idx):
            if not hi-2*d<=a<b<=hi-d:raise ArithmeticError('Unresolved cell outside the polar stopping window')
            t={m:(x[idx],y[idx]) for m,(x,y) in tr.items()};ee=[tuple(y[idx] for y in x) for x in angle]
        for j in range(zdiv if len(idx) else 1):
            if len(idx):
                l,u=a+(b-a)*j/zdiv,a+(b-a)*(j+1)/zdiv;zz=p.bound(l,u);W=[x.span(l,u) for x in w]
                H=geometry(l,u,hi,d,mer,fr,terms,t,W,ee)
                hr=geometry(l,u,hi,d,mer,fr,terms,rays,W,ex)[0]
                hmax=I(float(hr.h.max()))/cs
                rr=H[0].sq()+H[3].sq();rr=I(rr.l,np.minimum(rr.h,hmax.sq().h))
                if np.any(rr.l>rr.h):raise ArithmeticError('Disjoint support enclosures')
                R=(rr+zz.sq()).sqrt();clearance=((one-I(op['width']))/(one+I(op['width']))).sq()*(I(op['budget']).sq()-zz.sq())-rr
                state=sharp.physical.start_state(zz,H,*t[1]);flow=sharp.physical.margins(state,r,theta)[-1]
                ok,idle=sharp.project(zz,H,t,theta,op,R);ok&=(clearance.l>0)&((~idle)|(flow.l>0))&(H[0].l>0)&(H[5].l>0)
                f=idx[~ok];tested+=len(idx);failed+=len(f)
                minima=[float(v.l.min()) for v in [H[0],H[5],clearance,flow]+sharp.physical.margins(state,r,theta)[:4]]
            else:l,u=a,b;f=idx;minima=None
            records.append(dict(z=[str(l),str(u)],failed=f.tolist(),minima=minima))
            if not len(f):
                if strips and strips[-1][1]==str(l):strips[-1][1]=str(u)
                else:strips.append([str(l),str(u)])
    if tested!=info['remaining']*zdiv:raise ArithmeticError('Unmatched unresolved count')
    stats=dict(seconds=time.perf_counter()-start,confirmed_inherited=(info['inherited']+info['newly_examined']-info['remaining'])*zdiv,
               newly_tested=tested,newly_passed=tested-failed,remaining=failed,full_circle_height_strips=strips)
    (out/'normalized-polar-final-boxes.json').write_text(json.dumps(records,allow_nan=False))
    (out/'summary.json').write_text(json.dumps(stats,allow_nan=False))
    print('REGISTERED_NORMALIZED_POLAR',json.dumps(stats),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

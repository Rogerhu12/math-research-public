"""Meridian-length correction of the entire lowered D2 waist.

Each sampled full upper-to-lower arc receives one physical displacement
relative to its own material chord and one arclength reparametrization. The
resulting position direction is fitted to an actual clamped quintic/Fourier
sheet, and its nonlinear metric and curvature are independently re-evaluated.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq,linprog

spec=importlib.util.spec_from_file_location('lowered',Path(__file__).with_name('3f95_strong_waist_twofold_lowered_rims.py'))
H=importlib.util.module_from_spec(spec);spec.loader.exec_module(H)
W,B,M=H.W,H.B,H.M


def smooth(q):
    t=np.clip(q,0.,1.)
    return t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2


def lengths(p,outer,b,nu,nq,trim,window):
    q=np.linspace(0,1,nq);u=np.arange(nu)*2*np.pi/nu
    values=[]
    for group in np.array_split(q,int(np.ceil(len(q)/14))):
        values.append(p.wall(outer,group,u)[:2])
    P,V=np.concatenate(values,axis=1)
    _,v,d,_=W.coords(q);e,_=p.m.target(5 if outer else 2,v)
    l=np.sqrt(e)*abs(d)
    # The clock remains identical on the two actual rim neighborhoods.
    L,dL=smooth((q-trim)/window);R,dR=smooth((1-trim-q)/window)
    free=L*R;fp=(dL*R-L*dR)/window
    speed=np.linalg.norm(V,axis=-1)
    target=(1-free[:,None])*speed+free[:,None]*l[:,None]
    chord=(1-q[:,None,None])*P[0]+q[:,None,None]*P[-1]
    C=free[:,None,None]*(P-chord)
    D=fp[:,None,None]*(P-chord)+free[:,None,None]*(V-(P[-1]-P[0])[None,...])
    def prim(a):
        return np.concatenate([np.zeros_like(a[:1]),np.cumsum((a[:-1]+a[1:])*.5*np.diff(q).reshape((-1,)+(1,)*(a.ndim-1)),axis=0)])
    dest=prim(target);old=prim(speed)[-1]
    roots=[];failed=[];moved=np.empty_like(P)
    for k in range(nu):
        def err(z):
            ss=np.linalg.norm(V[:,k]+z*D[:,k],axis=-1)
            return prim(ss)[-1]-dest[-1,k]
        tests=[-.97,-.75,-.5,-.25,0.,.25,.5,1.,1.7]
        vals=[err(z) for z in tests]
        intervals=[(a,b) for a,b,va,vb in zip(tests,tests[1:],vals,vals[1:]) if va*vb<=0]
        if not intervals:
            # An exact length match for this one template can be impossible.
            # Retain a well-defined proposal and expose both the failure count
            # and the post-fit residual in the physical report.
            z=tests[np.argmin(np.abs(vals))];failed.append(k)
        else:
            a0,b0=min(intervals,key=lambda w:min(abs(w[0]),abs(w[1])))
            z=brentq(err,a0,b0,xtol=3e-13)
        roots.append(z)
        Y=P[:,k]+z*C[:,k];Yq=V[:,k]+z*D[:,k]
        ell=prim(np.linalg.norm(Yq,axis=-1))
        if np.any(np.diff(ell)<=0):raise ArithmeticError('singular meridian trial')
        eta=np.interp(dest[:,k]*(ell[-1]/dest[-1,k]),ell,q)
        moved[:,k]=CubicHermiteSpline(q,Y,Yq,axis=0)(eta)-P[:,k]
    data=B.local(moved,u)
    ff=np.fft.rfft(data,axis=1)/nu;kk=2*np.arange(1,b.m+1)
    tr=np.concatenate([ff[:,:1].real,2*ff[:,kk].real,-2*ff[:,kk].imag],axis=1)
    BR=b.B[0](q)
    coef=[np.linalg.lstsq(BR,tr[...,j],rcond=1e-13)[0] for j in range(3)]
    out=np.concatenate([x.ravel() for x in coef])
    err=np.max(abs(np.stack([BR@x for x in coef],axis=-1)-tr))
    print(json.dumps(dict(stage='true-D2-muscle-and-clock',outer=outer,trim=trim,window=window,
             radial_points=nq,angles=nu,initial_length_defect=[float((old-dest[-1]).min()),float((old-dest[-1]).max())],
             roots=[min(roots),max(roots)],failed=failed,coefficient_fit_error=float(err),motion=float(abs(moved).max()))),flush=True)
    return out


def metrics(g,x):
    P,V,U,A,Bb,C=g.base+g.apply(x,W.ORD)
    e,f,gg=B.dot(V,V),B.dot(U,V),B.dot(U,U)
    _,ep,k,_=g.state(x)
    return dict(gram=float(ep.max()),curvature=float(abs(k).max()),components=[float(abs(e/g.e-1).max()),
         float(abs(f/np.sqrt(g.e*g.g)).max()),float(abs(gg/g.g-1).max())])


def run(p,outer,o,out):
    b=W.Basis(o.spans,o.modes)
    gs=[W.Grid(p,b,outer,o.rad+a,o.angles+j,v) for a,j,v in ((0,0,.14),(7,11,.57),(10,19,.82))]
    c=np.zeros(b.ends[-1]);baseline=[metrics(g,c) for g in gs]
    target=np.max([[x['gram'],x['curvature']] for x in baseline],axis=0)
    dirs=[lengths(p,outer,b,o.fit_angles,o.samples,.008,w) for w in (.07,.17,.31)]
    tables=[H.G.rows(g,c) for g in gs]
    contacts=sum((H.G.select(g,z,45,target) for g,z in zip(gs,tables)),[])
    intercept=np.array([v for _,v,_ in contacts]);rows=np.stack([a for _,_,a in contacts])
    directions=np.stack(dirs)
    # Combine the real E-correcting directions with the full physical
    # signed-gradient response at all current Gram and curvature contacts.
    green=H.G.Sobolev(b,.0007)
    c0=green.inverse(rows)
    norm=np.sqrt(np.maximum(np.sum(c0*rows,axis=1),1e-20));G=-c0/norm[:,None]
    G/=np.maximum(np.max(abs(rows@G.T),axis=0),1e-10)[:,None]
    all_dirs=np.vstack([directions,-directions,G])
    matrix=rows@all_dirs.T
    def report(d):
        rr=[metrics(g,d) for g in gs];peak=np.max([[x['gram'],x['curvature']] for x in rr],axis=0)
        return max(peak/target),rr
    best=None
    for i,d in enumerate(directions):
        sc,rr=report(d)
        print(json.dumps(dict(stage='actual-pure-clock-ray',outer=outer,selected=i,score=sc,rows=rr)),flush=True)
        for alpha in (1.,.65,.35,.15,.06,.02):
            sc,rr=report(alpha*d)
            if sc<1-1e-7 and (best is None or sc<best[0]):best=(sc,alpha*d,rr,dict(pure=i,alpha=alpha))
    for trust in (.18,.7,1.8):
        rm=np.r_[np.ones(2*len(directions))*.25,np.ones(len(G))]
        aug=np.vstack([np.column_stack([matrix,-np.ones(len(rows))]),np.r_[rm,0]])
        sol=linprog(np.r_[np.zeros(len(all_dirs)),1.],A_ub=aug,b_ub=np.r_[-intercept,trust],
              bounds=[(0,None)]*len(all_dirs)+[(None,None)],method='highs')
        if not sol.success:continue
        d=sol.x[:-1]@all_dirs
        for alpha in (1.,.65,.35,.15,.06,.02,.008):
            sc,rr=report(alpha*d)
            if sc<1-1e-7 and (best is None or sc<best[0]):
                best=(sc,alpha*d,rr,dict(trust=trust,alpha=alpha,clock_weights=(alpha*(sol.x[:3]-sol.x[3:6])).tolist()))
    if best is None:
        print(json.dumps(dict(stage='clock-search-no-increment',outer=outer,baseline=baseline)),flush=True);return
    _,c,rr,choice=best
    np.savez_compressed(out,c=c,outer=outer,reference=p.physical_id,spans=b.n,modes=b.m,metric='R395-original-angular-mean')
    print(json.dumps(dict(stage='joint-clock-physical-acceptance',outer=outer,rows=rr,choice=choice,
                          coefficient=hashlib.sha256(c.tobytes()).hexdigest())),flush=True)


def main():
    a=argparse.ArgumentParser()
    for k in ('shoulder','old','yaw','contact','lowered','out'):a.add_argument(k,type=Path)
    a.add_argument('--spans',type=int,default=44);a.add_argument('--modes',type=int,default=12)
    a.add_argument('--samples',type=int,default=651);a.add_argument('--fit-angles',type=int,default=128)
    a.add_argument('--rad',type=int,default=47);a.add_argument('--angles',type=int,default=91)
    o=a.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    p=H.Field(o.shoulder,o.old,o.yaw,o.contact,-.20)
    p.append(*H.pair(o.lowered))
    for outer,name in ((True,'outer.npz'),(False,'inner.npz')):run(p,outer,o,o.out/name)
    p.append(*H.pair(o.out))
    print(json.dumps(dict(stage='complete-D2-length-adjusted-field',joins=B.seams(p),**M.observe(p,63,127,7))),flush=True)


if __name__=='__main__':main()

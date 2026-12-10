"""Build a smooth closed analytic mouth with constant geodesic curvature and a real total-torsion control."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.optimize import brentq
from r940_use_a_compact_convex_maximum_and_a_translated_rolling_support_to_close_the_single_seat_positive_cap import Curve,TAU,dot
def jets(c,n,k=3):
    j=np.arange(len(c))[:,None]
    return np.stack([n*np.fft.irfft((1j*j)**m*c,n=n,axis=0) for m in range(k+1)])
def unit(x):return x/np.linalg.norm(x,axis=1)[:,None]
def geometry(X,d,d2,d3):
    speed=np.linalg.norm(d,axis=1);T=d/speed[:,None];cp=np.cross(d,d2);cw=np.linalg.norm(cp,axis=1)
    B=cp/cw[:,None];U=np.cross(B,T);kg=cw/speed**3;tt=dot(cp,d3)*speed/cw**2
    return speed,T,B,U,kg,tt
def normal(geo,cg):
    sp,T,B,U,k,total=geo;b=cg/k
    if abs(b).max()>=1:raise ValueError("prescribed signed geodesic curvature exceeds space curvature")
    a=np.sqrt(1-b*b);return -a[:,None]*U+b[:,None]*B
def variation(total,axis,mode,sincoef,u):
    return np.mean(total[:,axis]*(mode*np.cos(mode*u) if sincoef else -mode*np.sin(mode*u)))*TAU
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    raw=np.load(f);n=len(raw['k']);cur=Curve(raw,cfg['radius']);u=np.arange(n)*TAU/n
    X,N,T,V,Y,Yp,Ypp,Np=cur.data(u);a=cur.f(u,1)[:,:3];b=cur.f(u,2)[:,:3]
    sp=np.linalg.norm(a,axis=1);gc=dot(b,V)/sp**2
    # Freeze the scalar independently; only the new radial metric has to realize it.
    kg=float(np.round(dot(gc,sp)/np.sum(sp),7));rawc=np.fft.rfft(X,axis=0)/n
    records=[];pool=[]
    for m in cfg['degrees']:
        c=rawc[:m+1].copy()
        if cfg['fejer_tail']:
            j=np.arange(len(c));t=np.minimum(1,np.maximum(0,(j-.72*m)/(.28*m)))
            c*=((1-t**4*(35-84*t+70*t*t-20*t**3))[:,None])
        X0=jets(c,n);base=geometry(*X0);NN=normal(base,kg);sp,T,B,U,kap,tau=base
        deriv=kap[:,None]*B
        choices=sorted([(abs(h),h,axis,mode,sine)
            for mode in range(1,8) for axis in range(3) for sine in [False,True]
            for h in [variation(deriv,axis,mode,sine,u)]],reverse=True)
        good=None
        for _,sens,axis,mode,sine in choices[:4]:
            if not sens:continue
            dc=np.zeros_like(c);dc[mode,axis]=(-.5j if sine else .5)
            def tor(lam,nq):return float(np.mean(geometry(*jets(c+lam*dc,nq))[-1])*TAU)
            t0=tor(0,n);rad=max(2e-6,2*abs(t0/sens));ok=False
            for _ in range(6):
                if tor(-rad,n)*tor(rad,n)<0:ok=True;break
                rad*=2
            if not ok or rad>.02:continue
            root=brentq(lambda z:tor(z,n),-rad,rad,xtol=2e-16);z=c+root*dc
            new=jets(z,n);G=geometry(*new);NN=normal(G,kg);dd=max(np.linalg.norm(new[0]-X,axis=1))
            nd=max(np.linalg.norm(NN-N,axis=1))
            # Exact input normal at this coefficient: T_s=kg V−sqrt(kappa²−kg²)N.
            J2=geometry(*jets(z,4*n));tcheck=np.mean(J2[-1])*TAU
            row=dict(degree=m,root=root,mode=mode,axis=axis,sine=sine,sensitivity=sens,root_search_radius=rad,
                before=t0,independent_total_torsion=float(tcheck),curve_motion=dd,normal_motion=nd,
                curvature_min=float(J2[4].min()),positive_normal_curvature_min=float(np.sqrt(J2[4]**2-kg**2).min()),
                rim_length=TAU*float(J2[0].mean()))
            score=dd+.1*nd
            if good is None or score<good[0]:good=score,row,c,dc
        if good:records.append(good[1]);pool.append(good)
    if not pool:raise RuntimeError("no tolerable analytic torsion root")
    _,row,c,dc=min(pool,key=lambda t:t[0]);root=row['root'];f=out/'one-seat-analytic-mouth-and-one-physical-torsion-border.npz'
    np.savez_compressed(f,base=c,control=dc,approximate_lambda=root,geodesic_curvature=kg,period=TAU,source=cfg['sha'])
    ans=dict(old_geodesic_curvature=[float(gc.min()),float(gc.max())],new_constant=kg,degree_results=records,best=row,member=hashlib.sha256(f.read_bytes()).hexdigest())
    (out/'analytic-rim-full-frenet-curvature-and-torsion-control.json').write_text(json.dumps(ans));print(json.dumps(ans),flush=True)
if __name__=='__main__':main()

"""Develop finite, convergent complex polar data to both curvature drops.

The two supplied polar disks always satisfy the finite whole-disk bounds of
the accompanying proof.  The fitting objective transfers a full straight
ruling across the first cone.  Independent Cartesian integrations then
attempt the entire true meridian and compare the two material waists.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
import free_cartesian_polar_disk as world

OUT=Path("goursat_full_polar_native");OUT.mkdir(exist_ok=True)
G=.6
T=1.52
R=.75
R2=world.R2
powers=np.array([1,2,3])
raw_inpolar=world.inpolar


def payload(control):
    z=np.asarray(control[:3])+1j*np.asarray(control[3:])
    # Reserve a nonzero first angular coefficient on each finite terminal word.
    z[0]+=.09+.04j
    return .0195*z/((.10+np.sum(abs(z)))*T**powers)


def homogeneous(lam,co,degree):
    c0=(1-lam)/(1+lam)
    H=[np.array([c0+0j])];K=[H[0].conj()];dw=[np.zeros(1,dtype=complex)]
    for n in range(1,degree+1):
        f=np.zeros(n,dtype=complex)
        for j in range(1,n):f-=np.convolve(K[j],dw[n-j])
        if n>=3:
            for j in range(n-2):
                f[1:n-1]-=G*G*np.convolve(K[j],dw[n-2-j])
        if n>=2:
            for j in range(n-1):
                f[1:n]-=2*G*G*np.convolve(K[j],H[n-2-j])
        a=np.zeros(n+1,dtype=complex)
        if n<=len(co):a[0]=co[n-1]
        for i in range(n):a[i+1]=(f[i]-c0*(n-i)*a[i])/(i+1)
        H.append(a);K.append(a[::-1].conj())
        dw.append(np.arange(n,0,-1)*a[:-1])
    return H


def polar(h,r,q):
    # Evaluation and full-ring field are cached only within the current disk.
    cc=np.cos(q);ss=np.sin(q);D=1+(G*r)**2
    key=(len(h),len(q),float(q[0]))
    table=polar.cache.get(key)
    if table is None:
        table=[np.exp(1j*np.outer(q,2*np.arange(n+1)-n)) for n in range(len(h))]
        polar.cache[key]=table
    rows=[e@a for e,a in zip(table,h)]
    v=np.zeros_like(q,dtype=complex)
    for row in reversed(rows):v=v*r+row
    mu=D*v;den=1-abs(mu)**2
    if den.min()<=0:raise ArithmeticError("positive polar chart left its disk")
    fac=G/np.sqrt(D)/den
    A=fac*abs(1-mu)**2;B=-2*fac*mu.imag;C=fac*abs(1+mu)**2
    p=1/np.sqrt(D)
    return p,ss*ss*A-2*ss*cc*B+cc*cc*C,p*((C-A)*ss*cc+B*(cc*cc-ss*ss)),p*p*(cc*cc*A+2*cc*ss*B+ss*ss*C)
polar.cache={}


def boundary(lam,c,deg,J,Q,steps):
    q=np.arange(Q)*2*np.pi/Q
    H=homogeneous(lam,c,deg)
    _,n,m,e=polar(H,R,q)
    v=np.stack([n,m]);D=world.fops(Q,J)
    rr=[];trace=[]
    sample=2
    def record(r,V,k):
        p,nu,kr,_=world.geo(k,r);nn,mm=V
        ee=(kr*nu/r+mm**2)/np.maximum(.020,nn)
        curb=world.cmax(ee,mm,nn)
        rr.extend(np.maximum(curb-.80,0)[::sample])
        rr.extend((2.5*np.maximum(.06-nn,0))[::sample])
        trace.append([float(r),float(nn.min()),float(curb.max())])
    def interval(v,sec,stations):
        for a,b in zip(stations[:-1],stations[1:]):
            def rhs(r,field):
                p,nu,kr,_=world.geo(sec,r);nn,mm=field
                nx=.032+np.logaddexp(0,55*(nn-.032))/55
                ee=(kr*nu/r+mm*mm)/nx
                return np.stack([D(D(mm,1)+p*(ee-nn),0),D(D(ee,1)-2*p*mm,0)])/(r*p)
            for j in range(steps):
                v=world.advance(v,a+j*(b-a)/steps,(b-a)/steps,rhs)
                v=np.nan_to_num(v,nan=5.,posinf=5.,neginf=-5.).clip(-5.,5.)
            record(b,v,sec)
        return v
    v=interval(v,1,[.75,.795,.90,1.02,1.125,1.205,1.25])
    a,b=1.25,R2-.25;p,*_=world.geo(2,a)
    nn,mm=v
    u=mm/np.maximum(.02,nn);A=u/np.hypot(1.,u)
    b0=np.sqrt(1-A*A);b1=np.sqrt(1-(a*A/b)**2)
    q1=q+(np.arcsin(a*A/b)-np.arcsin(A))/p
    J0=1+D(A,1)/p*(a/(b*b1)-1/b0)
    rr.extend((3*np.maximum(.18-J0,0))[::sample])
    # During a trial that fails monotonicity there is no downstream cone.
    # Fill that trial's remaining objective with its actual failure cost.
    grid=np.r_[q1,q1[0]+2*np.pi]
    if J0.min()<.06 or np.diff(grid).min()<=0:
        missing=(1+5)*(Q//sample)*2
        rr.extend(np.full(missing,2+max(0.,-J0.min())))
        return np.asarray(rr),trace
    mat=(q-q1[0])%(2*np.pi)+q1[0]
    nn1=a*nn*b1/(b*b0*J0);mm1=(a*A/(b*b1))*nn1
    vf=np.stack([np.interp(mat,grid,np.r_[z,z[0]]) for z in (nn1,mm1)])
    record(b,vf,2)
    interval(vf,3,[b,b+.045,b+.10,b+.19,b+.28,b+.39])
    return np.asarray(rr),trace


def fit(tag,lams):
    fits=[]
    for side,lam in enumerate(lams):
        seed=np.array([.18,-.08,.11,.07,.23,-.10])*(1-2*side)
        def residual(x):
            a,tr=boundary(lam,payload(x),18,10,40,5)
            return np.r_[a,.003*x]
        f=least_squares(residual,seed,bounds=(-2.,2.),max_nfev=14,diff_step=.001)
        c=payload(f.x)
        assert sum(abs(c)*T**powers)<.020
        audit,tr=boundary(lam,c,24,16,72,9)
        fits.append(c)
        r=dict(tag=tag,side=side,lambda_value=lam,initial=seed.tolist(),control=f.x.tolist(),
               real=c.real.tolist(),imag=c.imag.tolist(),norm=float(sum(abs(c)*T**powers)),
               cost=float(f.cost),calls=int(f.nfev),status=int(f.status),
               independentPeak=float(np.max(abs(audit))),coneAndSecondDrop=tr)
        print("GOURSAT-FIT",json.dumps(r),flush=True)
        (OUT/f"fit_{tag}_{side}.json").write_text(json.dumps(r,indent=2))
    return fits


def main():
    results=[];world.inpolar=polar;world.center_series=homogeneous
    for tag,ll in (("strong",(1.20,1/1.17)),("intermediate",(1.115,1/1.085)),
                   ("mild",(1.065,1/1.052))):
        c=fit(tag,ll)
        for deg,J,Q,tol,ts in ((24,12,56,2e-9,[0.,.5,1.]),(40,20,88,1e-10,[0.,.25,.5,.75,1.])):
            for h in ts:
                pair=[];frames=[]
                for side in (0,1):
                    lam=ll[side]**h;co=h*c[side];phase=side*h*np.pi/5
                    r,w,rows,fs=world.build_world(lam,co,deg,J,Q,phase,tol)
                    np.savez_compressed(OUT/f"{tag}_{side}_{deg}_{h:.2f}.npz",rows=rows,fields=fs,frame=w,
                                        complex_data=co,angular_phase=phase,lambda_value=lam)
                    pair.append(r);frames.append(w)
                chord=world.POLE0+4.71*h**3-.03901*h*h*(1-h)
                join=world.join(*frames,chord) if all(z["status"]=="waist" for z in pair) else None
                out=dict(tag=tag,degree=deg,J=J,Q=Q,time=h,target=chord,halves=pair,join=join)
                results.append(out)
                print("GOURSAT-WORLD",json.dumps(out),flush=True)
                (OUT/"summary.json").write_text(json.dumps(results,indent=2))
if __name__=="__main__":main()

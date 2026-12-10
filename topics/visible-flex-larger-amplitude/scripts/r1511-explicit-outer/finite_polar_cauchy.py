"""Finite Gauss-Codazzi and spatial development from the exact parabolic cap.

For the common R1594 metric, start each angular resolution on the complete
true r=.75 rim at its prescribed finite curvature. Integrate n, m and the
actual position and frame to the mirror latitude, or the first finite
denominator/curvature guard. No independent Cartesian fitting or motion of
the material angular clock is used. The opposite cap has independently
specified amplitude and angle, evaluated on the same true meridian.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from parabolic_caps_stroke import polar_frames
from smooth_normal_drop_controls import Shape, ramp
from full_opposite_ring_movie import CENTER

OUT=Path("cap_cauchy_native")
OUT.mkdir(exist_ok=True)
RIM=.75;GAMMA=.6


def rim(Q,lam,phase):
    q=2*np.pi*np.arange(Q)/Q
    angle=q-phase;c,s=np.cos(angle),np.sin(angle)
    x,y=RIM*c,RIM*s
    ga=GAMMA;A=np.sqrt(1+(1-lam**2)*(ga*x)**2)
    B=np.sqrt(1+(1-lam**-2)*(ga*y)**2)
    ca,sa=np.cos(phase),np.sin(phase)
    def v(a,b,z):return np.stack(np.broadcast_arrays(ca*a-sa*b,sa*a+ca*b,z),axis=-1)
    vx=v(A,0*y,ga*lam*x);vy=v(0*x,B,ga*y/lam)
    p=1/np.sqrt(1+(ga*RIM)**2);U=p*(c[:,None]*vx+s[:,None]*vy)
    T=-s[:,None]*vx+c[:,None]*vy;N=np.cross(U,T)
    Lx=ga*lam*N[:,2]/A**2;Ly=ga/lam*N[:,2]/B**2
    n=Lx*s**2+Ly*c**2
    m=p*(Ly-Lx)*s*c
    l=p*p*(Lx*c**2+Ly*s**2)
    X=polar_frames(np.full(Q,RIM),q,np.ones(Q),np.log(lam),phase)[1]
    K=ga**2/(1+(ga*RIM)**2)**2
    return (X,U,T,N,n,m),float(np.max(abs(l*n-m*m-K)))


def develop(lam,phase,jmax,Q,tol,save=False):
    o=Shape(.6,.25,.72,np.log([2.0134,3.2061,*CENTER]))
    state,raw=rim(Q,lam,phase)
    X,U,T,N,n,m=state;p0=1/np.sqrt(1+(GAMMA*RIM)**2)
    y=np.concatenate([np.array([RIM,0.]),(n-GAMMA*p0),m,X.ravel(),U.ravel(),T.ravel(),N.ravel()])
    freq=np.fft.fftfreq(Q)*Q
    keep=(abs(freq)<=jmax)
    def project(z,order=0):
        fac=(keep*(1j*freq)**order).reshape((-1,)+(1,)*(z.ndim-1))
        return np.fft.ifft(np.fft.fft(z,axis=0)*fac,axis=0).real
    def D(z):
        return np.fft.ifft(np.fft.fft(z,axis=0)*(1j*freq)[:,None],axis=0).real
    def unpack(v):
        r,s=v[:2];d,m=v[2:2+2*Q].reshape(2,Q)
        X,U,T,N=v[2+2*Q:].reshape(4,Q,3)
        return r,s,d,m,X,U,T,N
    def geo(sec,x,r):
        if sec==5:
            h,hp=ramp(x);th=o.th+(np.pi/2-o.th)*h
            p,c=np.cos(th),np.sin(th)
            k=(np.pi/2-o.th)*hp/o.turn;speed=o.turn
        else:
            _,p,c,k,speed=o.calc(sec,x)
        return p,c,k,speed
    def derived(sec,x,v):
        r,s,d,m,X,U,T,N=unpack(v);p,c,k,speed=geo(sec,x,r)
        n=c/r+d;K=k*c/r
        l=(K+m*m)/np.maximum(.005,n)
        C=.5*(abs(l+n)+np.hypot(l-n,2*m))
        return r,s,X,U,T,N,p,c,k,speed,d,n,m,l,C
    def rhs(sec,x,v):
        r,s,X,U,T,N,p,c,k,speed,d,n,m,l,C=derived(sec,x,v)
        dn=project(project(m,1)+p*(l-k-d))/r
        dm=project(project(l,1)-2*p*m)/r
        return speed*np.concatenate([[p,1.],dn,dm,U.ravel(),(l[:,None]*N).ravel(),
               (m[:,None]*N).ravel(),(-l[:,None]*U-m[:,None]*T).ravel()])
    checked=[];history=[];reason="waist"
    for lo,hi,sec in o.parts[1:]:
        knots=lo+(hi-lo)*(np.array([0.,.09,.91,1.]) if sec in (1,3,5) else np.array([0.,1.]))
        for a,b in zip(knots[:-1],knots[1:]):
            def guard(x,v):
                *_,n,m,l,C=derived(sec,x,v)
                return min(np.min(n)-.025,2.50-np.max(C))
            guard.terminal=True;guard.direction=-1
            sol=solve_ivp(lambda x,v:rhs(sec,x,v),[a,b],y,method="DOP853",
                          atol=tol,rtol=tol,max_step=(b-a)/8,events=guard,dense_output=True)
            if not sol.success:reason="integration failure"
            if len(sol.t_events[0]):
                xx=sol.t_events[0][0];u=derived(sec,xx,sol.y_events[0][0])
                reason="normal denominator" if np.min(u[-4])<.025001 else "curvature ceiling"
            else:xx=sol.t[-1]
            for x in np.linspace(a,xx,10)[int(bool(checked)):]:
                r,s,X,U,T,N,p,c,k,speed,d,n,m,l,C=derived(sec,x,sol.sol(x))
                Xq=D(X)/r;Uq=D(U)/r;Tq=D(T)/r
                dot=lambda a,b:np.sum(a*b,axis=-1)
                e=dot(U,U);f=dot(U,Xq);g=dot(Xq,Xq)
                err=.5*abs(e+g-2)+np.hypot(.5*(e-g),f)
                nr=np.linalg.norm
                row=[float(z) for z in (s,r,np.min(n),np.max(C),np.max(err),
                     np.max(nr(Xq-T,axis=-1)),np.max(nr(Uq-(p/r)*T-m[:,None]*N,axis=-1)),
                     np.max(nr(Tq+(p/r)*U-n[:,None]*N,axis=-1)),np.ptp(X[:,2]),
                     np.max(nr(U[:,:2],axis=-1)),np.mean(X[:,2]))]
                checked.append(row)
                history.append(np.stack([X,U,T,N]))
            y=sol.sol(xx)
            if reason!="waist":break
        if reason!="waist":break
    z=np.array(checked)
    if save:np.savez_compressed(OUT/f"collar_{lam:.6f}_{jmax}.npz",stations=z,world=np.array(history))
    return dict(lam=lam,phase=phase,jmax=jmax,Q=Q,tol=tol,capGauss=raw,
        reason=reason,end=z[-1].tolist(),minN=float(z[:,2].min()),maxC=float(z[:,3].max()),
        maxGram=float(z[:,4].max()),maxClosure=np.max(z[:,5:8],axis=0).tolist(),
        firstCurvature=next((r[:5] for r in checked if r[3]>.878),None))


if __name__=="__main__":
    result=[]
    for j,Q,tol in ((8,44,3e-10),(14,68,8e-11),(22,104,5e-11)):
        for lam,phase in ((1.,0.),(1.2**.25,0.),(1.2**.60,0.),(1.2,0.),(1/1.17,np.pi/5)):
            z=develop(lam,phase,j,Q,tol,save=lam!=1.)
            result.append(z);print("FINITE-CAP-CAUCHY",json.dumps(z),flush=True)
            (OUT/"diagnostics.json").write_text(json.dumps(result,indent=2))

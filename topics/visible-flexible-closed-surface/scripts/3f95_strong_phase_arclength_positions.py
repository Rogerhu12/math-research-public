"""Fit material-arclength, shear and normal-curvature equations by a genuine clamped physical displacement."""
import argparse
import importlib.util
import os
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from scipy.linalg import solve

HERE=Path(os.environ.get("VISIBLE_FRAME_SCRIPTS",Path(__file__).resolve().parent))
spec=importlib.util.spec_from_file_location("screw",HERE/"3f95_strong_free_rigid_receiver.py")
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
J,X,C,T=S.J,S.X,S.C,S.T


def primitive(v):
    # Spectral periodic antiderivative of the zero-mean component.
    n=v.shape[1];k=np.arange(n//2+1)
    mode=np.fft.rfft(v,axis=1)
    mode[:,0]=0.
    mode[:,1:]/=1j*k[1:]
    if n%2==0:mode[:,-1]=0.
    return np.fft.irfft(mode,n=n,axis=1)


def angular(v):
    n=v.shape[1]
    modes=np.fft.rfft(v,axis=1)*np.arange(n//2+1)[None,:]*1j
    if n%2==0:modes[:,-1]=0.
    return np.fft.irfft(modes,n=n,axis=1)


def smooth(x):
    y=np.clip(x,0.,1.)
    return y**3*(10.+y*(-15.+6*y))


def displacement(s,raw,tv,tw,how):
    p,v,w,rr,ru,uu=raw
    e,f,g=T.dot(v,v),T.dot(v,w),T.dot(w,w)
    et,ft,gt=T.dot(tv,tv),T.dot(tv,tw),T.dot(tw,tw)
    speed=np.sqrt(g);ref=np.sqrt(gt)
    normal=np.cross(v,w);normal/=np.linalg.norm(normal,axis=2)[...,None]
    l,m,n=(T.dot(normal,x) for x in (rr,ru,uu))
    slope=f/g
    schur=e-f*f/g;star=et-ft*ft/gt
    hess=l-2*slope*m+slope*slope*n
    amplitude=np.zeros_like(g)
    if "normal" in how:
        amplitude=(schur-star)*hess/(2*(hess*hess+.19**2))
        amplitude=np.clip(amplitude,-.0018,.0018)
    # The arc variation from a normal displacement is -n*h/speed. Correct the
    # alternating angular speed via d_u(speed*b). Its constant term is free.
    desired=ref-speed+n*amplitude/speed
    b=primitive(desired)/speed
    if "shear" in how:
        # First variation Ftilde=F+b*F_u+G*b_s+F*b_u-2*h*m for bU+hN.
        # Adding k(s)/speed changes the circle-mean shear by A*k_s+B*k.
        fu=T.dot(ru,w)+T.dot(v,uu)
        sp_u=T.dot(w,uu)/speed
        sp_s=T.dot(w,ru)/speed
        b_u=angular(b);b_s=CubicSpline(s,b,axis=0)(s,nu=1)
        rhs=(ft-f-b*fu-g*b_s-f*b_u+2*amplitude*m).mean(axis=1)
        a=speed.mean(axis=1)
        beta=(fu/speed-f*sp_u/g-sp_s).mean(axis=1)/a
        phi=cumulative_trapezoid(beta,s,initial=0.)
        gauge=np.exp(-phi)*cumulative_trapezoid(np.exp(phi)*rhs/a,s,initial=0.)
        b=b+gauge[:,None]/speed
    width=.025*s[-1]
    window=smooth(s/width)*smooth((s[-1]-s)/width)
    # The finite quintic/Fourier field below defines the actual physical
    # position. These continuum linearized equations generate only proposals.
    move=window[:,None,None]*(b[...,None]*w+amplitude[...,None]*normal+.5*(b*b)[...,None]*uu)
    return move,dict(angular_speed_amplitude=float(np.max(abs(b))),
                     normal_amplitude=float(np.max(abs(amplitude))),
                     circumference_ratio=float(np.max(abs(speed.mean(axis=1)/ref.mean(axis=1)-1))),
                     schur_range=float(np.max(abs(schur/star-1.))))


def fit(data,groups,n,m,nt,method):
    knots=np.r_[np.zeros(6),np.arange(1,n)/n,np.ones(6)]
    free=np.arange(3,n+2)
    grev=np.array([np.mean(knots[i+1:i+6]) for i in free])
    t=np.r_[0.,grev,1.]
    nu=6*nt*max(6,int(np.ceil((10*m+1)/(6*nt))))
    u=2*np.pi*(np.arange(nu)+.271)/nu
    raw,old=S.cache(data,groups,t,u,True)
    basis=T.Shapes(n,m,t,u,data.L)
    vals=[np.zeros(basis.shape)]
    for j in range(1,nt+1):
        h=-j*np.pi/(3*nt)
        tv,tw=(np.roll(x,j*(nu//(6*nt)),axis=1) for x in raw[1:3])
        active=S.actual(raw,old,h)
        move,rec=displacement(t*data.L,active,tv,tw,method)
        phi=basis.analyze(move)/nu
        phi[:,1:]*=2.
        coeff=solve(basis.B[0].toarray()[1:-1],phi[1:-1].reshape(n-1,-1),check_finite=False).reshape(basis.shape)
        vals.append(coeff)
        T.emit("true-current-ring-position-proposal",spans=n,modes=m,which=method,h=h,**rec)
    table,err=J.interpolate(vals)
    return n,m,table


def run(o):
    o.work.mkdir(parents=True,exist_ok=False)
    data=T.Actual(None,o.prefix);X.fixed_identity(data,o.prefix)
    replay_path=Path(__file__).resolve().with_name("3f95_strong_phase_selected_replay.py")
    binding=importlib.util.spec_from_file_location("selected_phase_replay",replay_path)
    replay=importlib.util.module_from_spec(binding);binding.loader.exec_module(replay)
    groups,ids=replay.actual_groups(o)
    if not groups:groups=[(6,1,{(3,"cos"):np.zeros((5,3,3))})]
    obs=[X.Grid(data,groups,g) for g in X.grids(data,True)]
    checks=[]
    for meth in o.methods:
        d=fit(data,groups,o.spans,o.modes,o.phases,meth)
        z,_=J.supported(data,groups,d,obs,o.spans,o.modes,o.phases)
        for name,q in (("direct",d),("priced",z)):
            if q is None:continue
            out,rec=J.ray(data,groups,q,obs)
            T.emit("actual-clamped-arclength-and-shear-ray",mechanism=meth,branch=name,selected=out is not None,**rec)
            if out is not None:checks.append((max(rec["all_after"]),meth,name,out,rec))
    if not checks:
        T.emit("closed-ring-arclength-and-normal-no-selected-position",complete_metric=X.COMPLETE,parents=ids)
        return
    _,label,name,out,rec=min(checks,key=lambda v:v[0])
    file=o.work/"closed-ring-nonlinear-increment.npz";code=C.save_group(file,out)
    T.emit("actual-clamped-arclength-and-normal-position",complete_metric=X.COMPLETE,group=code,physical_groups=ids+[code],
           mechanism=label,branch=name,spans=o.spans,modes=o.modes,phases=o.phases,**rec)


def fixture():
    x=np.linspace(0.,1.,27)
    u=2*np.pi*(np.arange(126)+.271)/126
    a=(.12+.04*x*x)[:,None]
    v=np.sin(6*u)[None,:]*a
    f=v+3*np.cos(9*u)[None,:]*a
    if np.max(abs(angular(primitive(f))-f))>1e-12:raise ArithmeticError("Periodic primitive mismatch")
    speed=1.2+.1*np.cos(9*u)[None,:]+.05*x[:,None]
    b=primitive(f)/speed
    d=angular(speed*b)
    if np.max(abs(d-f))>1e-12:raise ArithmeticError("Closed-circle arclength residual")
    T.emit("closed-ring-arclength-primitive-and-normal-differentiation",primitive=float(np.max(abs(d-f))))


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fixture",action="store_true");p.add_argument("--bare-prefix",action="store_true")
    for k in ("prefix","work","physical-log"):p.add_argument("--"+k,type=Path)
    p.add_argument("--directories",type=Path,nargs="+");p.add_argument("--expect")
    p.add_argument("--spans",type=int,default=64);p.add_argument("--modes",type=int,default=24);p.add_argument("--phases",type=int,default=12)
    p.add_argument("--methods",nargs="+",choices=("arc","arc-shear","arc-normal","arc-shear-normal"),default=("arc","arc-shear","arc-normal","arc-shear-normal"))
    o=p.parse_args()
    if o.fixture:fixture()
    elif o.prefix and o.work and (o.bare_prefix or all((o.expect,o.physical_log,o.directories))):run(o)
    else:p.error("Supply the actual f09b seven-file input and real physical group order")

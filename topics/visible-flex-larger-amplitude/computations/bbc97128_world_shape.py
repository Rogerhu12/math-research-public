"""Actual support and principal curvatures of the developed radial potential.

The moving frame has radial first column and positive orientation. This evaluates
the same physical X as complete meridional world development without an ODE per
frame column or angular finite differences of X. The only angular spectral
derivatives are of the integrated angular frame defect. The base cap is separate.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from bbc97128_potential_transport import _Jet, _sqrt, midpoint_grid, state_inputs, transport


def _derivative(x, odd):
    """Spectral angular derivative on the uniform inclusive mirror quadrant."""
    y = np.array(x, copy=True) if odd else x
    if odd:
        y[0] = y[-1] = 0.
    periodic = np.concatenate((y, (-1 if odd else 1)*y[-2:0:-1]), axis=0)
    spec = np.fft.rfft(periodic, axis=0)
    modes = 2*np.arange(spec.shape[0], dtype=float)
    modes[-1] = 0.
    spec *= (1j*modes).reshape((-1,)+(1,)*(spec.ndim-1))
    return np.fft.irfft(spec, n=len(periodic), axis=0)[:len(y)]


def _hypot(x, y):
    if isinstance(x,_Jet):
        val=np.hypot(x.v,y.v)
        return _Jet(val, np.divide(x.v[...,None]*x.d+y.v[...,None]*y.d, val[...,None],
                                     out=np.zeros_like(x.d),where=val[...,None]>0))
    return np.hypot(x,y)


def _abs(x):
    return _Jet(abs(x.v),np.sign(x.v)[...,None]*x.d) if isinstance(x,_Jet) else abs(x)


def _dot(v, w):
    return sum(x*y for x,y in zip(v,w))


def _kinematics(P, rad, L, v, vu):
    p,pt,pu,ptt,ptu,puu=P
    r,rt=rad[:2]
    x,y,z=v
    yu,zu=vu
    S=2*p
    R=_sqrt(S)
    LS=L*L
    E=LS/S-pt*pt/(S*S)
    F=-pt*pu/(S*S)
    G=r*r/S-pu*pu/(S*S)
    a=_sqrt(E)
    b=F/a
    c=_sqrt(G-b*b)
    def partial(pi,pti,pui,ri):
        ds=2*pi/S
        de=(-(LS/S)*ds-2*pt*pti/(S*S)+2*pt*pt/(S*S)*ds)
        df=-(pti*pu+pt*pui)/(S*S)-2*F*ds
        dg=2*r*ri/S-r*r/S*ds-2*pu*pui/(S*S)+2*pu*pu/(S*S)*ds
        ai=de/(2*a)
        bi=(df-b*ai)/a
        ci=(dg-2*b*bi)/(2*c)
        return ai,bi,ci
    at,bt,ct=partial(pt,ptt,ptu,rt)
    au,bu,cu=partial(pu,ptu,puu,0.)
    omega=(au-bt)/c
    f,h=b+z,c-y
    q=(ct-b*omega)/a+x
    fu,hu=bu+zu,cu-yu
    Rt,Ru=pt/R,pu/R
    Rtt,Rtu,Ruu=(ptt-Rt*Rt)/R,(ptu-Rt*Ru)/R,(puu-Ru*Ru)/R
    ra=R*a
    xt=(Rt,ra,0.)
    xu=(Ru,R*f,R*h)
    xtt=(Rtt-ra*a,2*Rt*a+R*at,-ra*omega)
    xtu=(Rtu-ra*f,Rt*f+Ru*a+R*au,Rt*h+ra*q)
    xuu=(Ruu-R*(f*f+h*h),2*Ru*f+R*(fu-h*q),2*Ru*h+R*(hu+f*q))
    N=(ra*xu[2],-Rt*xu[2],Rt*xu[1]-ra*Ru)
    det=_dot(N,N)
    area=_sqrt(det)
    e=_dot(xt,xt)
    g=_dot(xu,xu)
    ff=_dot(xt,xu)
    ell,mix,enn=[_dot(j,N)/area for j in (xtt,xtu,xuu)]
    # Orthonormal tangent basis X_t/sqrt(E), orthogonalized X_u.
    s11=ell/e
    s12=(mix-ff*s11)/area
    s22=(e*enn-2*ff*mix+ff*ff*s11)/det
    half=(s11+s22)/2
    split=_hypot((s11-s22)/2,s12)
    return dict(support=R*N[0]/area, curvature=_abs(half)+split,
                kmin=half-split,kmax=half+split, area_ratio=area/(L*r),
                B=ff/(L*r), C=g/(r*r)-1, ell=ell, mix=mix, enn=enn,
                s11=s11,s12=s12,s22=s22)


def geometry(t,u,P,radial,L,path,dP=None,dr=None,dL=None,dpath=None,
             fields=("support","curvature")):
    """Evaluate endpoints of an interleaved t grid and optionally parameter Jacobians.

    path and dpath are appended by transport(...,return_path=True).
    Returns (values,derivatives) dicts of (nendpoint,nu[,m]); derivatives
    are None without all four inputs. At a repeated principal curvature or
    zero mean curvature the returned derivative is a centered subgradient.
    """
    t,u=np.asarray(t),np.asarray(u)
    if len(t)<3 or len(t)%2!=1 or not np.allclose(u,np.linspace(0,np.pi/2,len(u)),atol=1e-13,rtol=0):
        raise ValueError("supply an interleaved meridian and inclusive uniform material quadrant")
    nt,nu=len(t),len(u)
    pp=np.asarray(P).reshape(6,nt,nu)
    rr=np.asarray(radial).reshape(3,nt,nu)
    pth=np.asarray(path)
    if pth.shape!=(nt//2+1,nu,3):
        raise ValueError("incorrect transport path shape")
    jac=dP is not None
    if jac!=(dr is not None) or jac!=(dL is not None) or jac!=(dpath is not None):
        raise ValueError("supply all derivative arrays or none")
    val={k:[] for k in fields}
    if jac:
        m=len(dL); pjac=np.asarray(dP).reshape(6,nt,nu,m);rjac=np.asarray(dr).reshape(3,nt,nu,m)
        vjac=np.asarray(dpath)
        if vjac.shape!=pth.shape+(m,):
            raise ValueError("incorrect transport derivative shape")
        deriv={k:[] for k in fields};length=_Jet(L,np.asarray(dL))
    else:
        deriv=None; length=L
    for j,i in enumerate(range(0,nt,2)):
        if jac:
            p=[_Jet(pp[k,i],pjac[k,i]) for k in range(6)]
            r=[_Jet(rr[k,i],rjac[k,i]) for k in range(3)]
            v=[_Jet(pth[j,:,k],vjac[j,:,k]) for k in range(3)]
            vu=[_Jet(_derivative(v[k].v,k==2),_derivative(v[k].d,k==2)) for k in (1,2)]
        else:
            p,r=pp[:,i],rr[:,i]
            v=pth[j].T
            vu=[_derivative(v[k],k==2) for k in (1,2)]
        out=_kinematics(p,r,length,v,vu)
        for name in fields:
            z=out[name]
            val[name].append(z.v if jac else z)
            if jac:deriv[name].append(z.d)
    return {k:np.stack(a) for k,a in val.items()}, (
        {k:np.stack(a) for k,a in deriv.items()} if jac else None)


def world_fields(world, nu):
    X,Xt,Xu,Xtt,Xtu,Xuu=[np.asarray(world[key])[:,:nu] for key in ("X","Xt","Xu","Xtt","Xtu","Xuu")]
    normal=np.cross(Xt,Xu);area=np.linalg.norm(normal,axis=2);normal/=area[:,:,None]
    dot=lambda a,b:np.einsum("tui,tui->tu",a,b)
    e,ff,g=dot(Xt,Xt),dot(Xt,Xu),dot(Xu,Xu)
    ell,mix,enn=[dot(j,normal) for j in (Xtt,Xtu,Xuu)]
    H=(g*ell+e*enn-2*ff*mix)/(2*area**2)
    KG=(ell*enn-mix**2)/area**2
    split=np.sqrt(np.maximum(0.,H*H-KG))
    L=float(world["L"]);r=world["metric_r"]
    return dict(support=dot(X,normal),curvature=abs(H)+split,kmin=H-split,kmax=H+split,
                area_ratio=area/(L*r), B=ff/(L*r), C=g/r**2-1, ell=ell,mix=mix,enn=enn)


def chain_check(state):
    t=midpoint_grid(np.linspace(0.,1.,27))
    u=np.linspace(0.,np.pi/2,23)
    P,r=state_inputs(state,t,u)
    T,U=np.meshgrid(t,u,indexing="ij")
    tf,uf=T.ravel(),U.ravel()
    c,s=np.cos(2*uf),np.sin(2*uf)
    d=.02*np.stack((np.cos(tf)*c,-np.sin(tf)*c,-2*np.cos(tf)*s,
                     -np.cos(tf)*c,2*np.sin(tf)*s,-4*np.cos(tf)*c))
    dp=np.stack((d,.7*d),axis=-1); dr=np.zeros((*r.shape,2))
    dr[:,:,1]=.013*np.stack((np.cos(tf),-np.sin(tf),-np.cos(tf)))
    dl=np.array([0.,.07*state.L]);fields=("support","curvature","ell","mix","enn")
    *_,vp,dvp=transport(t,u,P,r,state.L,dp,dr,dl,return_path=True)
    _,deriv=geometry(t,u,P,r,state.L,vp,dp,dr,dl,dvp,fields=fields)
    errors=[]
    for j in range(2):
        trials=[]
        for h in (2e-6,5e-7):
            sides=[]
            for step in (-h,h):
                p1=P+step*dp[:,:,j];r1=r+step*dr[:,:,j];l1=state.L*np.exp(step*dl[j]/state.L)
                *_,v1,_=transport(t,u,p1,r1,l1,return_path=True)
                sides.append(geometry(t,u,p1,r1,l1,v1,fields=fields)[0])
            dif={k:(sides[1][k]-sides[0][k])/(2*h) for k in fields}
            trials.append({k:float(np.max(abs(dif[k]-deriv[k][...,j]))/max(1.,np.max(abs(dif[k])))) for k in fields})
        errors.append(trials)
    if any(min(max(trial.values()) for trial in col)>3e-5 for col in errors):
        raise ArithmeticError(f"actual shape chain check failed: {errors}")
    return errors


def diagnose(state, world_path, radial_factors, angle_factor, check):
    with np.load(world_path,allow_pickle=False) as w:
        t0,u0=w["t"],w["u"]
        if str(w["metric_id"])!=state.metric_id or len(u0)%4 or not np.allclose(u0,2*np.pi*np.arange(len(u0))/len(u0),rtol=0,atol=2e-13):
            raise ValueError("independent world/archive metric or uniform angular grid mismatch")
        nq=len(u0)//4+1;u0=u0[:nq]
        norms=.5*np.sum(w["X"][:,:nq]**2,axis=2)
        perror=float(abs(norms-state.fields(t0,u0)[0].reshape(len(t0),nq)).max())
        if perror>1e-7:raise ArithmeticError("independent world comes from a different potential")
        reference=world_fields(w,nq)
    fields=tuple(reference)
    runs=[]
    old=None
    for radial,theta in [(radial_factors[0],1),(radial_factors[1],1),(radial_factors[1],angle_factor)]:
        te=np.linspace(0,1,(len(t0)-1)*radial+1);t=midpoint_grid(te)
        u=np.linspace(0,np.pi/2,(nq-1)*theta+1)
        p,r=state_inputs(state,t,u)
        B,C,_,_,v,_=transport(t,u,p,r,state.L,return_path=True)
        vals,_=geometry(t,u,p,r,state.L,v,fields=fields)
        rec={"radial_subdivision":radial,"angle_multiplier":theta,"sampled_support_min":float(vals["support"].min()),
             "sampled_curvature_peak":float(vals["curvature"].max()),
             "support_min_tu":[float(x) for x in (te[np.unravel_index(vals["support"].argmin(),B.shape)[0]],u[np.unravel_index(vals["support"].argmin(),B.shape)[1]])],
             "curvature_max_tu":[float(x) for x in (te[np.unravel_index(vals["curvature"].argmax(),B.shape)[0]],u[np.unravel_index(vals["curvature"].argmax(),B.shape)[1]])],
             "transport_BC_internal_check":max(float(abs(B-vals["B"]).max()),float(abs(C-vals["C"]).max()))}
        if rec["transport_BC_internal_check"]>5e-11:raise ArithmeticError("transport/world frame mismatch")
        short={k:a[::radial,::theta] for k,a in vals.items()}
        rec["minus_independent_FFT_world_max"]={k:float(abs(short[k]-reference[k]).max()) for k in fields}
        if old is not None:rec["minus_previous_on_archived_grid_max"]={k:float(abs(short[k]-old[k]).max()) for k in fields}
        old=short;runs.append(rec)
    out=dict(metric_id=state.metric_id,archived_world_grid=[len(t0),4*(nq-1)],potential_match=perror,refinements=runs,
             independent_world_support_min=float(reference["support"].min()),
             independent_world_curvature_peak=float(reference["curvature"].max()))
    if check:out["fixed_and_design_directional_FD"]=chain_check(state)
    return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("state");ap.add_argument("world");ap.add_argument("--radial",type=int,nargs=2,default=(1,2))
    ap.add_argument("--angle-factor",type=int,default=2);ap.add_argument("--jac-check",action="store_true")
    a=ap.parse_args()
    if min(a.radial)<1 or a.angle_factor<1:raise ValueError("refinement factors must be positive")
    from bbc97128_whole_potential import State
    out=diagnose(State(a.state),a.world,a.radial,a.angle_factor,a.jac_check)
    out["state_sha256"]=hashlib.sha256(Path(a.state).read_bytes()).hexdigest()
    print(json.dumps(out),flush=True)


if __name__=="__main__":
    main()

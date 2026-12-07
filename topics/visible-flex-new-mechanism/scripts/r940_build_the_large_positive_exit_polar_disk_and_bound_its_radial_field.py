"""Validated radial evolution and physical six-jets of one scale-one mixed-curvature disk."""
import argparse
import importlib.util
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.distance import cdist
from scipy.spatial import cKDTree
from flint import arb, ctx

ctx.prec = 136
C0, D0, PEND = .25, .13, 2.23
R, H, A = .43, -2., .35


def read_radial():
    path = Path(__file__).with_name("r940_enclose_the_first_positive_curvature_exit_and_both_actual_principal_meridians_of_the_seven_variable_mean_disks.py")
    spec = importlib.util.spec_from_file_location("old_radial", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def validated(out, profile=None):
    if profile is None:
        profile=dict(C=".25",d=".13",end=[223,100],B="2.251",K=".163",k=".075")
    rad = read_radial()
    N = 16000
    x0 = N//1000
    p0 = arb(1)/1000
    c0, d = rad.num(profile["C"]), rad.num(profile["d"])
    ep, eq=profile["end"]
    two = arb(2)
    t0 = p0**2
    t = rad.hull(arb(0), t0)
    cb = rad.hull(rad.num("1.99998"), rad.num("2.00002"))
    z = 4-c0**2+rad.hull(rad.num("-.0001"), rad.num(".0001"))
    az = ((1-d*t)*(1+t*z)).sqrt()
    f = (d-z+d*t*z)/(az*(1+az))
    dz = cb**2-c0**2/(1-d*t)**2
    if not rad.subset(dz,z) or not rad.subset(two+t*cb*f,cb):
        raise ArithmeticError("center Volterra box")
    Z = 1+t0*dz
    c = two+t0*cb*f
    s = p0/(1+t*z).sqrt()
    capB = c0/(1-d*t).sqrt()**3+cb/(1-d*t).sqrt()
    first = None
    h = arb(1)/N
    span = rad.hull(arb(0), h)
    pk = ep*N//eq
    assert pk*eq==ep*N
    bmax = capB.upper()
    pps = [rad.limits(1+t*z)[0]]
    grid = []
    def lohi(v):
        return rad.limits(v)
    for i in range(x0, pk):
        left = arb(i)/N
        P = rad.hull(left, arb(i+1)/N)
        rd0 = rad.derivatives(left,Z,c,c0,d)
        for pad in (2,4,8,16,32,64,128,256):
            zb=Z+rad.hull(-h*pad,h*pad)
            cb=c+rad.hull(-h*pad,h*pad)
            if not zb>0:
                continue
            rr=rad.derivatives(P,zb,cb,c0,d)
            if rad.subset(Z+span*rr[2],zb) and rad.subset(c+span*rr[3],cb):
                break
        else:
            raise ArithmeticError(("invariant box",i))
        for _ in range(2):
            zb=Z+span*rr[2]
            cb=c+span*rr[3]
            rr=rad.derivatives(P,zb,cb,c0,d)
        w,V,Zp,cp,Zpp,cpp,Vp,_,_,wp=rr
        K=c0**2*w**4-cb**2
        if K.contains(0):
            if not 4*c0**2*w**3*wp-2*cb*cp>0:
                raise ArithmeticError(("unresolved K zero",i))
            first=P if first is None else rad.hull(first,P)
        bmax=bmax.max((c0*w**3+cb*w).upper())
        pps.append(rad.limits(zb)[0])
        grid.append([*lohi(V),*lohi(V*c0*w**3),*lohi(V*cb),*lohi(V*cb*w)])
        Z+=h*rd0[2]+h*h*Zpp/2
        c+=h*rd0[3]+h*h*cpp/2
        s+=h*rd0[1]+h*h*Vp/2
    w=1/(1-d*(arb(ep)/eq)**2).sqrt()
    K=c0**2*w**4-c**2
    kmin=c0*w-c/w
    if not (bmax<rad.num(profile["B"]) and K>rad.num(profile["K"]) and kmin>rad.num(profile["k"]) and min(pps)>.99):
        raise ArithmeticError(("true radial endpoint",str(bmax),str(K),str(kmin),min(pps)))
    box = dict(P=[ep,eq],C=profile["C"],d=profile["d"],c0=2,radial_cells=pk-x0,
               Pprime=lohi(Z.sqrt()),s=lohi(s),c=lohi(c),w=lohi(w),K=lohi(K),
               first_zero_P=lohi(first),rim_k_min=lohi(kmin),rim_k_max=lohi(c0*w+c/w),
               curvature_bound=lohi(bmax)[1],all_Z_lower=min(pps))
    np.savez_compressed(out/"directed-radial-cells.npz",P0=.001,dP=1/N,
                        V_J_A_K=np.array(grid),origin_c=np.array(rad.limits(rad.hull(rad.num("1.99998"),rad.num("2.00002")))))
    (out/"directed-radial-summary.json").write_text(json.dumps(box,indent=2)+"\n")
    print("DIRECTED_RADIAL",json.dumps(box),flush=True)


def transport(n,steps,nrad,constants=(C0,D0,PEND)):
    C0,D0,PEND=constants
    # All spatial derivatives are of the same physical F; rows are evaluated in world xyz.
    pu=np.linspace(0,PEND,nrad)
    u=2*np.pi*np.arange(n)/n
    cu,su=np.cos(u),np.sin(u)
    co,si=np.cos(2*u),np.sin(2*u)
    T0=np.stack([cu,su,np.zeros(n)],axis=-1)
    E0=np.stack([-su,cu,np.zeros(n)],axis=-1)
    N0=np.tile([0.,0.,1.],(n,1))
    eps=1e-6
    zs=4-C0*C0
    cp=2*(D0-zs)
    p1=1+zs*eps*eps/2
    c=2+cp*eps*eps/2
    s=eps
    n0=(C0-2*co)[:,None]
    m0=(2*si)[:,None]
    A0=np.stack([eps*T0+.5*eps**2*n0*N0,T0+eps*n0*N0,E0+eps*m0*N0,N0-eps*(n0*T0+m0*E0)],axis=1)
    y0=np.r_[p1,c,s,A0.ravel()]
    def rhs(p,y):
        v=1/y[0]; c=y[1]; w=(1-D0*p*p)**(-.5)
        a=y[3:].reshape(n,4,3)
        n2=((C0*w**3-c*w*co)*v)[:,None]
        m2=(c*si*v)[:,None]
        return np.r_[p*(c*c-C0*C0*w**4)*v,2*c*(w*v-1)/p,v,
                     np.stack([v*a[:,1],n2*a[:,3],m2*a[:,3],-n2*a[:,1]-m2*a[:,2]],axis=1).ravel()]
    sol=solve_ivp(rhs,(eps,PEND),y0,method="DOP853",t_eval=pu[1:],rtol=2.e-12,atol=3.e-14,max_step=PEND/steps)
    if not sol.success:raise ArithmeticError(sol.message)
    ycenter=np.r_[1.,2.,0.,np.stack([np.zeros_like(T0),T0,E0,N0],axis=1).ravel()]
    y=np.column_stack((ycenter,sol.y)).T.copy()
    pp,c,s=y[:,0],y[:,1],y[:,2];w=(1-D0*pu**2)**(-.5)
    a=y[:,3:].reshape(nrad,n,4,3)
    X,T,E,N=[a[:,:,j] for j in range(4)]
    pc=lambda v:v[:,None,None]
    n2=C0*w[:,None]**3-c[:,None]*w[:,None]*co
    m2=c[:,None]*si
    k2=C0*w[:,None]+c[:,None]/w[:,None]*co
    six=np.stack((X,T,pc(pu)*E,n2[:,:,None]*N,pc(pp)*E+pc(pu)*m2[:,:,None]*N,
                  -pc(pu*pp)*T+pc(pu**2)*k2[:,:,None]*N),axis=2)
    sh=np.stack((n2,m2,m2,k2),axis=-1).reshape(nrad,n,2,2)
    return dict(P=pu,Ps=pp,s=s,u=u,c=c,w=w,K=C0*C0*w**4-c**2,
                six=six,normal=N,unit_circumferential=E,shape=sh)


def actual(out):
    import os
    coarse=transport(128,60,65)
    a=transport(512,90,129)
    p,s,u=a["P"],a["s"],a["u"]
    x,n=a["six"][:,:,0,:],a["normal"]
    b=a["six"][::2,::4]
    error=np.max(np.abs(b-coarse["six"]))
    # Independent angular FFT checks include all radii and both connection coefficients.
    mode=np.fft.fftfreq(len(u),1/len(u))
    def du(v):
        return np.fft.ifft(1j*mode[None,:,None]*np.fft.fft(v,axis=1),axis=1).real
    angular=[np.max(np.abs(du(a["six"][:,:,k])-a["six"][:,:,j])) for k,j in ((0,2),(1,4),(2,5))]
    np.savez_compressed(out/"actual-positive-exit-complete-disk.npz",**a)
    for j in (len(p)-1,int(np.searchsorted(a["K"]>0,True))):
        np.savez_compressed(out/("actual-circle-%04d.npz"%j),P=p[j],s=s[j],Ps=a["Ps"][j],
                            six=a["six"][j],normal=n[j],shape=a["shape"][j],u=u)
    speed=np.linalg.eigvalsh(a["shape"])
    def spectrum(phase):
        assert len(u)%8==0
        k=round(phase*len(u)/(2*np.pi))
        mat=np.roll(x[-1],-k,axis=0)
        t=x[-1]-np.mean(x[-1],axis=0);m=mat-np.mean(mat,axis=0)
        sing=np.linalg.svd(t.T@m/len(u),compute_uv=False)
        return float(np.sqrt(np.mean(np.sum(t*t+m*m,axis=1))-2*np.sum(sing)))
    # Exact nearest nonlocal point opposite-sphere price on a stated finite independent grid.
    X=x[::4,::4].reshape(-1,3);N=n[::4,::4].reshape(-1,3)
    pp=np.repeat(p[::4],len(u[::4]));uu=np.tile(u[::4],len(p[::4]))
    plus=X+R*N;minus=X-R*N
    minfar=100.;maxd=0.;worst=None
    for i in range(0,len(X),128):
        d=cdist(plus[i:i+128],minus)
        da=np.abs(np.arctan2(np.sin(uu[i:i+128,None]-uu),np.cos(uu[i:i+128,None]-uu)))
        path=np.abs(np.interp(pp[i:i+128,None],p,s)-np.interp(pp,p,s))+np.minimum(pp[i:i+128,None],pp)*da
        d[path<.21]=np.inf
        j,k=np.unravel_index(np.argmin(d),d.shape)
        if d[j,k]<minfar:minfar=float(d[j,k]);worst=[i+int(j),int(k)]
        maxd=max(maxd,float(np.max(cdist(minus[i:i+128],minus))))
    def price(X,N):
        vals={}
        for i,j in ((0,0),(1,0),(-1,0),(0,-1),(0,1),(1,-1),(-1,1)):
            V=X+i*R*N
            h=np.hypot(V[:,0],V[:,1])
            dist=np.hypot(np.maximum(0,h-A),V[:,2]-(H-j*R))
            vals[str((i,j))]=float(np.min(dist)-R*(abs(i)+abs(j)))
        V=X-R*N
        far=np.hypot(np.hypot(V[:,0],V[:,1])+A,V[:,2]-(H+R))
        return vals,float(np.max(far)+2*R)
    vals,far=price(x.reshape(-1,3),n.reshape(-1,3))
    report=dict(two_mesh_max_six_error=error,independent_theta_derivative_errors=angular,
                principal=[float(speed.min()),float(speed.max())],angular_count=len(u),radial_count=len(p),
                endpoint_P=float(p[-1]),endpoint_s=float(s[-1]),rim_orbit_rms=spectrum(np.pi/4),
                finite_grid_center_min_minus_2r=minfar-2*R,excluded_only_short_intrinsic_upper_paths=.21,
                closest_retained_sample_pair=worst,inward_donor_sample_diameter=maxd+2*R,
                inward_cross_sample_diameter=far,receiver_clearances=vals,
                notice="Geometry array values are floating point. Only the separate radial interval report is directed.")
    if error>3e-8 or max(angular)>3e-7:raise ArithmeticError(("six jet replay",report))
    (out/"actual-disk-summary.json").write_text(json.dumps(report,indent=2)+"\n")
    print("ACTUAL_NEW_DISK",json.dumps(report),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("out",type=Path);p.add_argument("stage",choices=["all","radial","actual"])
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    if a.stage in ("all","radial"):validated(a.out)
    if a.stage in ("all","actual"):actual(a.out)

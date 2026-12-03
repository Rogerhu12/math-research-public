"""Join the true negative-shoulder outlet to a complete regular positive spherical disk.

The mixed bridge satisfies both linear Codazzi equations and all six boundary
traces in its continuum modal construction. The complete tilted spindle solves
Gauss exactly on its own round disk. Each junction, meridian and physical pole
is checked independently of the fitted middle-annulus Gauss residual.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np
from numpy.polynomial import Polynomial, Legendre
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from scipy.interpolate import CubicSpline

import r938_true_mild_negative_shoulder_outlet_for_the_mixed_polar_cap as lower


A = .5
B = 1.4
R = np.pi/2-181/400
S = np.sin(R)
C = np.cos(R)
END = B+R
PI = np.pi


def quintic(bottom, top):
    """Position, slope and second derivative with respect to actual meridian t."""
    w = B-A
    a = np.asarray([bottom[0],w*bottom[1],.5*w*w*bottom[2]])
    rem = np.array(top)*[1,w,w*w]-[sum(a),a[1]+2*a[2],2*a[2]]
    b = np.linalg.solve([[1,1,1],[3,4,5],[6,12,20]],rem)
    return Polynomial(np.r_[a,b])


class Bridge:
    def __init__(self, design):
        x=Polynomial([0.,1.])
        bump=64*x**3*(1-x)**3
        self.poly=quintic(lower.profile(A),(S,-C,-S))+bump*(design[0]+design[1]*(2*x-1))
        self.d1=self.poly.deriv()/(B-A)
        self.d2=self.d1.deriv()/(B-A)
        # These guards use all real polynomial critical points on the material interval.
        def extrema(f):
            roots=f.deriv().roots()
            pts=np.r_[0.,1.,roots.real[(abs(roots.imag)<1e-9)&(roots.real>0)&(roots.real<1)]]
            return [float(np.min(f(pts))),float(np.max(f(pts)))]
        self.range=extrema(self.poly)
        self.slope=extrema(self.d1)
        self.k2_monotone=extrema(4+self.poly*self.d2-self.d1*self.d1)[0]
        if self.k2_monotone<=0:
            raise ValueError("The uniform two-pulse angular determinant lost its signed lower test")
        if self.range[0]<.70 or max(abs(y) for y in self.slope)>.97:
            raise ValueError("The meridian profile leaves the reference representation")
    def at(self,t):
        x=(np.asarray(t)-A)/(B-A)
        return self.poly(x),self.d1(x),self.d2(x)


def spectrum(v, odd):
    n=len(v)
    freq=np.arange(0,n//2+1,2)
    ff=np.fft.rfft(v,axis=0)[freq]/n
    co=(-ff.imag if odd else ff.real)*2
    co[0]*=.5
    if n%4==0:
        co[-1]*=.5
    return co


class Basis:
    def __init__(self,u,outlet,shape,settings):
        self.u=np.array(u)
        self.k=np.arange(0,len(u)//2+1,2)
        self.L0=spectrum(outlet[:,0],False)
        self.M0=spectrum(outlet[:,1],True)
        self.N0=spectrum(shape[:,2],False)
        self.pose=outlet[:,3:15].copy()
        L=self.L0.copy()
        L[0]=0
        inv=np.divide(1.,self.k,out=np.zeros(len(self.k)),where=self.k!=0)
        self.atoms={}
        for k in range(0,settings["bridge_mode"]+1,2):
            h=np.zeros_like(L);h[k//2]=1.
            self.atoms["c"+str(k)]=h
        # The three full angular columns are tied to the physical outlet and
        # include all its resolved frequencies. Two primitives keep their L
        # responses from differentiating the sharp transition twice.
        self.atoms["L_primitive"]=-L*inv**2
        self.atoms["M_primitive"]=-self.M0*inv
        self.atoms["N_outlet"]=self.N0.copy()
        self.ra=settings["bridge_radials"]
        self.terms=[("bridge",name,j) for name in self.atoms for j in range(self.ra)]
        self.ids=self.terms
        self.nb=len(self.ids)+1  # first column is the actual inhomogeneous field
        self.radial_polynomials=[Legendre.basis(j) for j in range(self.ra)]
        c0=np.cos(np.outer(self.k,u));s0=np.sin(np.outer(self.k,u))
        self.symmetry_error=float(max(np.max(abs(self.L0@c0-outlet[:,0])),
                                      np.max(abs(self.M0@s0-outlet[:,1])),np.max(abs(self.N0@c0-shape[:,2]))))
    def radial_sources(self,t,profile):
        x=(t-A)/(B-A)
        cutoff=x**3*(10-15*x+6*x*x)
        p,dp,ddp=profile.at(t)
        # n0 on the entire lower side, followed by an axisymmetric particular
        # continuation. The bridges may change shape all the way to the outer rim.
        nrev=-ddp/np.sqrt(1-dp*dp)
        def pulse(lo,hi):
            a=np.clip((x-lo)/(hi-lo),0.,1.)
            return (4*a*(1-a))**3
        early=np.clip(x/.22,0.,1.)
        early=early**3*(10-15*early+6*early*early)
        return np.array([1-early,early*nrev,pulse(.015,.47),pulse(.53,.985),cutoff]+
            [x*poly(2*x-1)/(1+j) for j,poly in enumerate(self.radial_polynomials)])

    def antiderivatives(self,profile):
        count=5+self.ra
        def ode(t,z):
            p,dp,_=profile.at(t)
            f=self.radial_sources(t,profile)
            J=z[1:1+count]
            return np.r_[1/p**2,p*f,dp*f,J/p**2]
        sol=solve_ivp(ode,(A,B),np.zeros(1+3*count),method="DOP853",rtol=4e-12,atol=2e-14,
                      dense_output=True,max_step=(B-A)/8)
        if not sol.success:raise ArithmeticError(sol.message)
        return sol.sol

    def annular(self,t,profile,sol):
        p,dp,_=profile.at(t)
        z=sol(t);D=z[0]
        J,I,H=np.split(z[1:],3)
        f=self.radial_sources(t,profile)
        l=np.zeros((self.nb,len(self.k)));m=np.zeros_like(l);n=np.zeros_like(l)
        # M_t=(pn)_u, L_t=M_u/p²+p'n. For n=f(t)h(u) the complete
        # response in p*l is I*h+H*h'', with H'=J/p² and J'=pf.
        l[0]=self.L0+self.k*self.M0*D+(I[0]-H[0]*self.k**2)*self.N0
        l[0,0]+=I[1]
        m[0]=self.M0-self.k*J[0]*self.N0
        n[0]=f[0]*self.N0;n[0,0]+=f[1]
        for row,(_,name,j) in enumerate(self.terms,1):
            a=j+5
            h=self.atoms[name]
            l[row]=(I[a]-H[a]*self.k**2)*h
            m[row]=-self.k*J[a]*h
            n[row]=f[a]*h
        return l/p,m/p**2,n


def spindle(r,u,sigma,position=False):
    """A true smooth round-metric disk. Its symmetry axis misses every material point."""
    sr,cr=np.sin(r),np.cos(r)
    cu,su=np.cos(u),np.sin(u)
    a=1-(sr*cu)**2
    lam=np.sqrt(1+sigma/a)
    g1=-su/np.sqrt(a)
    g2=-cr*cu/np.sqrt(a)
    v=1/lam-lam
    shape=np.array([lam+v*g1*g1,v*g1*g2,lam+v*g2*g2]).T
    if not position:return shape
    h=1/np.sqrt(1+sigma)
    theta=np.arccos(sr*cu)
    alpha=np.arctan2(sr*su,cr)/h
    ct=np.cos(theta);st=np.sqrt(a);zp=np.sqrt(1-(h*ct)**2)
    x,w=np.polynomial.legendre.leggauss(26)
    dz=(theta-PI/2)/2
    nodes=PI/2+dz[:,None]*(1+x)
    height=dz*(np.sqrt(1-(h*np.cos(nodes))**2)@w)
    X=np.column_stack((h*st*np.cos(alpha),h*st*np.sin(alpha),height))
    xt=np.column_stack((h*ct*np.cos(alpha),h*ct*np.sin(alpha),zp))
    xf=np.column_stack((-st*np.sin(alpha),st*np.cos(alpha),0*u))
    e=(su/st)[:,None]*xt+(cr*cu/a)[:,None]*xf
    T=(cr*cu/st)[:,None]*xt-(su/a)[:,None]*xf
    N=np.column_stack((-zp*np.cos(alpha),-zp*np.sin(alpha),h*ct))
    return X,np.stack((e,T,N),axis=-1),shape


class Matched:
    def __init__(self,basis,design):
        self.basis=basis;self.design=np.array(design)
        self.profile=Bridge(design[:2])
        self.sol=basis.antiderivatives(self.profile)
        self.sigma=float(design[2])
        if not .005<=self.sigma<=.70:
            raise ValueError("Invalid selected off-axis spindle")
        k=basis.k
        seam=basis.annular(B,self.profile,self.sol)
        w=spindle(R,basis.u,self.sigma)
        goal=[np.zeros_like(x) for x in seam]
        for j in range(3):goal[j][0]=spectrum(w[:,j],j==1)
        self.h3=goal[2]-seam[2]
        J,I,H=np.split(self.sol(B)[1:],3)
        im=[I[j]-k*k*H[j] for j in (2,3,4)]
        mu=S*S*(goal[1]-seam[1])+k*J[4]*self.h3
        ell=S*(goal[0]-seam[0])-im[2]*self.h3
        selected=np.divide(-mu,k,out=np.zeros_like(mu),where=k!=0)
        denom=J[2]*im[1]-J[3]*im[0]
        if J[2]<=0 or J[3]<=0 or abs(I[3])<1e-5 or np.min(denom[1:]/(J[2]*J[3]*k[1:]**2))<1e-4:
            raise ArithmeticError("The two actual compact pulses do not span the required rim conditions")
        self.h1=np.zeros_like(ell);self.h2=np.zeros_like(ell)
        self.h1[:,1:]=(selected[:,1:]*im[1][1:]-J[3]*ell[:,1:])/denom[1:]
        self.h2[:,1:]=(J[2]*ell[:,1:]-selected[:,1:]*im[0][1:])/denom[1:]
        self.h2[:,0]=ell[:,0]/I[3]
        self.transfer=dict(mean_I=float(I[3]),min_normalized_determinant=float(
            np.min(denom[1:]/(J[2]*J[3]*k[1:]**2))),min_all_mode_drift=self.profile.k2_monotone)
    def ann(self,t):
        basis=self.basis;k=basis.k;p=self.profile.at(t)[0]
        l,m,n=basis.annular(t,self.profile,self.sol)
        J,I,H=np.split(self.sol(t)[1:],3)
        f=basis.radial_sources(t,self.profile)
        for j,h in ((2,self.h1),(3,self.h2),(4,self.h3)):
            l+=(I[j]-k*k*H[j])*h/p
            m-=k*J[j]*h/p**2
            n+=f[j]*h
        return l,m,n

    def array(self,ts,u):
        k=self.basis.k
        co=np.cos(np.outer(k,u));si=np.sin(np.outer(k,u))
        records=[]
        for t in ts:
            l,m,n=self.ann(t)
            records.append(np.stack((l@co,m@si,n@co),axis=1))
        field=np.stack(records).transpose(0,3,2,1)
        p,_,ddp=self.profile.at(ts)
        return field,-ddp/p

    def physical_coeff(self,t,x,co,si):
        cc=np.r_[1.,x]
        l,m,n=self.ann(t)
        return (cc@l)@co,(cc@m)@si,(cc@n)@co


def grids(level,independent):
    sh=.37 if independent else .5
    nt=level["radial_checks" if independent else "radial_fit"]
    na=level["angular_checks" if independent else "angular_fit"]
    u=(np.arange(na)+sh)*2*PI/na
    offsets=[-.99,-.8,-.52,-.23,.14,.47,.73,.96] if independent else [-.91,-.55,0.,.55,.91]
    u=np.unique(np.r_[u,*[c+lower.EPS*np.array(offsets) for c in
                     (lower.SWITCH,PI-lower.SWITCH,PI+lower.SWITCH,2*PI-lower.SWITCH)]])
    t=np.unique(np.r_[A,B,A+(B-A)*(np.arange(nt)+sh)/nt,A+(B-A)*np.array([.015,.47,.53,.985])])
    return t,u


def residue(bundle,x,jac=False):
    lin,K=bundle
    val=lin@np.r_[1.,x]
    l,m,n=val.transpose(2,0,1)
    ga=l*n-m*m-K[:,None]
    mid=(l+n)/2;dif=(l-n)/2;d=np.sqrt(dif*dif+m*m+1e-24)
    peak=abs(mid)+d
    pk=np.maximum(peak-3.5,0.)
    pos=np.maximum(.10-l,0.)
    if not jac:return np.r_[ga.ravel(),(.18*pk).ravel(),(.35*pos).ravel()]
    co=np.stack((n,-2*m,l),axis=2)
    cp=np.stack(((np.sign(mid)+dif/d)/2,m/d,(np.sign(mid)-dif/d)/2),axis=2)
    def contract(a):return np.einsum("tuc,tucj->tuj",a,lin[:,:,:,1:],optimize=True)
    return np.concatenate([contract(co).reshape(-1,len(x)),(.18*contract(cp)*(pk>0)[:,:,None]).reshape(-1,len(x)),
                      (-.35*lin[:,:,0,1:]*(pos>0)[:,:,None]).reshape(-1,len(x))])


def solve_shape(basis,level,initial,design,change_design):
    ts,u=grids(level,False)
    last=None
    def cached(g):
        nonlocal last
        key=tuple(g)
        if last is None or key!=last[0]:last=(key,Matched(basis,g).array(ts,u))
        return last[1]
    if change_design:
        y0=np.r_[design,initial]
        def fun(y):return residue(cached(y[:3]),y[3:])
        def jac(y):
            dm=[]
            for i in range(3):
                d=np.zeros(3);d[i]=2e-6
                dm.append((residue(cached(y[:3]+d),y[3:])-residue(cached(y[:3]-d),y[3:]))/(2*d[i]))
            return np.column_stack((*dm,residue(cached(y[:3]),y[3:],True)))
        lo=np.r_[[-.021,-.014,.016],np.full(len(initial),-np.inf)]
        hi=np.r_[[.021,.014,.64],np.full(len(initial),np.inf)]
    else:
        y0=initial
        def fun(y):return residue(cached(design),y)
        def jac(y):return residue(cached(design),y,True)
        lo,hi=-np.inf,np.inf
    if level["iterations"]:
        q=least_squares(fun,y0,jac=jac,bounds=(lo,hi),x_scale="jac",max_nfev=level["iterations"],
                        ftol=3e-9,xtol=3e-9,gtol=3e-9,tr_solver="exact")
        fit=dict(nfev=q.nfev,njev=q.njev,cost=float(q.cost),optimality=float(q.optimality))
        y=q.x
    else:
        y=y0;fit=dict(nfev=0,njev=0)
    return (y[:3],y[3:],fit) if change_design else (design,y,fit)


def diagnose(model,x,level):
    ts,u=grids(level,True)
    lin,K=model.array(ts,u)
    v=lin@np.r_[1.,x];l,m,n=v.transpose(2,0,1)
    ga=l*n-m*m-K[:,None]
    mid=(l+n)/2;peak=abs(mid)+np.sqrt(((l-n)/2)**2+m*m)
    profile=model.profile
    tail=spindle(R,u,model.sigma)
    dense=2*PI*np.arange(4*len(model.basis.u))/(4*len(model.basis.u))
    d=spindle(R,dense,model.sigma);dr=lower.derivative(d)
    L,M,N=d.T
    curv=C+(L*dr[:,1]-M*dr[:,0])/(L*L+M*M)
    trace=L+N
    capmax=np.max((trace+np.sqrt(np.maximum(0.,trace*trace-4)))/2)
    zones=np.array_split(np.arange(len(ts)),3)
    return dict(bridge_Gauss_max=float(np.max(abs(ga))),bridge_Gauss_RMS=float(np.sqrt(np.mean(ga*ga))),
        bridge_zone_max=[float(np.max(abs(ga[z]))) for z in zones],prescribed_bridge_principal_peak=float(np.max(peak)),
        min_bridge_l=float(np.min(l)),held_true_spindle_three_trace_errors=np.max(abs(v[-1]-tail),axis=0).tolist(),
        area_primitive_halfperiod_projection_input_error=model.basis.symmetry_error,
        incoming_outgoing_mean_transfer=model.transfer,bridge_p_range=profile.range,bridge_dp_range=profile.slope,
        spindle_rim_L_range=[float(np.min(L)),float(np.max(L))],spindle_rim_M_range=[float(np.min(M)),float(np.max(M))],
        spindle_rim_LM_length=float(2*PI*S*np.mean(np.hypot(L,M))),spindle_rim_convex_Gauss_min=float(np.min(curv)),
        rim_disk_principal_peak=float(capmax),cap_winding_in_unwrapped_azimuth=float(2*R*np.sqrt(1+model.sigma)/(2*PI)),
        disk_Gauss_algebraic_error=float(np.max(abs(L*N-M*M-1))))

def actual_position(model,x,lower_arrays,level):
    from scipy.signal import resample
    from scipy.spatial.distance import cdist,pdist
    nphi=level["position_angles"];nt=level["position_timesteps"]
    if nphi%8 or nt<20:raise ValueError("Invalid independent position grid")
    u=2*PI*np.arange(nphi)/nphi;k=model.basis.k
    co=np.cos(np.outer(k,u));si=np.sin(np.outer(k,u))
    f=resample(model.basis.pose,nphi,axis=0)
    def deriv(y,fields):
        _,m,n=fields
        e,T,N=[y[:,j:j+3] for j in (0,3,6)]
        return np.column_stack((m[:,None]*N,n[:,None]*N,-m[:,None]*e-n[:,None]*T,T))
    # Every trajectory starts at its own actual outlet frame and position.
    tm=np.linspace(A,B,nt+1)
    mid=(tm[1:]+tm[:-1])/2
    knots=np.sort(np.r_[tm,mid])
    coeff=[model.physical_coeff(t,x,co,si) for t in knots]
    bridge=[f.copy()]
    for j,dt in enumerate(np.diff(tm)):
        idx=2*j;a=deriv(f,coeff[idx]);b=deriv(f+dt*a/2,coeff[idx+1])
        d=deriv(f+dt*b/2,coeff[idx+1]);e=deriv(f+dt*d,coeff[idx+2])
        f=f+dt*(a+2*b+2*d+e)/6
        bridge.append(f.copy())
    bridge=np.array(bridge)
    X0,E0,_=spindle(R,u,model.sigma,True)
    EF=np.stack((f[:,:3],f[:,3:6],f[:,6:9]),axis=-1)
    Oraw=EF@np.transpose(E0,(0,2,1))
    left,sv,right=np.linalg.svd(Oraw)
    signs=np.linalg.det(left@right)
    if np.min(signs)<0:raise ArithmeticError("The propagated true frame changed orientation")
    O=left@right
    rotation_drift=float(np.max(abs(sv-1)))
    Xseam=f[:,9:12]
    error=Xseam-Xseam[0]-(X0-X0[0])@O[0].T
    frame_error=EF-O[0]@E0
    td=np.linspace(B,END,nt+1)
    disk=[]
    for t in td:
        X,frame,_=spindle(END-t,u,model.sigma,True)
        # Unresolved annular curvature leaves a different rigid alignment on
        # each meridian. A single common alignment would make both rim errors
        # zero and collapse the whole actual material pole.
        rotation=O@frame
        v=Xseam+np.einsum("uij,uj->ui",O,X-X0)
        disk.append(np.column_stack((rotation[:,:,0],rotation[:,:,1],rotation[:,:,2],v)))
    disk=np.array(disk)
    def key_time(key):
        return int(key.split("_",1)[0][1:])/1.e6
    keys=sorted([k for k in lower_arrays if k.endswith("_state")],key=key_time)
    tz=np.array([key_time(k) for k in keys])
    collar=np.array([resample(lower_arrays[k][:,3:15],nphi,axis=0) for k in keys])
    t=np.r_[tz,tm[1:],td[1:]]
    full=np.concatenate([collar,bridge[1:],disk[1:]])
    X=full[:,:,9:12]
    def posjets(t,Y,rad):
        # Separate one-sided interpolants at each genuine material join.
        # A nonclosed pole has no validated Cartesian tangent plane and is excluded.
        spl=CubicSpline(t,Y,axis=0);dt=spl(t,1);dtt=spl(t,2)
        du=np.stack([lower.derivative(y) for y in Y]);duu=np.stack([lower.derivative(y) for y in du])
        dtu=CubicSpline(t,du,axis=0)(t,1)
        N=np.cross(dt,du)
        det=np.sum(N*N,axis=2)
        valid=(rad[:,None]>.012)&(det>1.e-14)
        N=np.divide(N,np.sqrt(det)[:,:,None],out=np.zeros_like(N),where=(det>1.e-14)[:,:,None])
        def dot(a,b):return np.sum(a*b,axis=2)
        e,g,z=dot(dt,dt),dot(dt,du),dot(du,du)
        rp=np.maximum(rad,1e-16)[:,None]
        gram=[float(np.max(abs(a[valid]))) for a in (e-1,g/rp,z/rp**2-1)]
        aa,bb,cc=dot(dtt,N),dot(dtu,N),dot(duu,N)
        half=(aa*z-2*bb*g+cc*e)[valid]/(2*det[valid])
        kg=(aa*cc-bb*bb)[valid]/det[valid]
        cur=np.max(abs(half)+np.sqrt(np.maximum(0.,half*half-kg)))
        return dict(relative_position_Gram=gram,principal_peak=float(cur),
                    excluded_nodes=int(np.size(valid)-np.count_nonzero(valid))),N,valid
    pieces=[(tz,collar,lower.profile(tz)[0]),(tm,bridge,model.profile.at(tm)[0]),(td,disk,np.sin(END-td))]
    info={};normals=[];masks=[]
    for j,(name,(ts,yy,rad)) in enumerate(zip(("collar","bridge","disk"),pieces,strict=True)):
        inf,normal,valid=posjets(ts,yy[:,:,9:12],rad)
        info[name]=inf;normals.append(normal[int(j>0):]);masks.append(valid[int(j>0):])
    normals=np.concatenate(normals);masks=np.concatenate(masks)
    # Lower half is the physical horizontal-plane reflection; the cylinder at
    # height ±WAIST_HALF fits the genuine upper inlet. All motions here are
    # diagnostic label shifts; the nonzero image marks have not been installed.
    ids=np.unique(np.r_[np.linspace(0,len(t)-1,26).astype(int),len(tz)-1,len(tz)+len(tm)-2])
    X=X[ids];N=normals[ids];mask=masks[ids]
    ang=np.arange(0,nphi,max(1,nphi//64))
    # The same original label at quarter phase is used even if ang is decimated.
    X0=X[:,ang].reshape(-1,3);X1=X[:,(ang+nphi//4)%nphi].reshape(-1,3)
    plane=np.array([1.,1.,-1.]);whole=np.vstack((X0,X0*plane));after=np.vstack((X1,X1*plane))
    D=0.;dmat=0.
    for i in range(0,len(whole),80):
        a=cdist(whole[i:i+80],whole);b=cdist(after[i:i+80],after)
        D=max(D,float(np.max(a)));dmat=max(dmat,float(np.max(abs(a-b)))/2)
    good=mask[:,ang];pt=X[:,ang][good];norm=N[:,ang][good]
    pt=np.vstack((pt,pt*plane));norm=np.vstack((norm,norm*plane));rr=np.inf
    for i in range(0,len(pt),64):
        diff=pt[None,:,:]-pt[i:i+64,None,:]
        d2=np.sum(diff*diff,axis=2)
        dp=abs(np.einsum("bui,bi->bu",diff,norm[i:i+64]))
        ok=(d2>1.e-14)&(dp>1.e-13)
        if np.any(ok):rr=min(rr,float(np.min(d2[ok]/(2*dp[ok]))))
    a=1/np.sqrt(1+model.sigma);true_radius=1/np.sqrt(1+model.sigma/C**2)
    return dict(X=full[:,:,9:12],frames=full[:,:,:9],u=u,t=t),dict(one_anchor_rim_position_mismatch=float(
        np.max(np.linalg.norm(error,axis=1))),one_anchor_rim_frame_mismatch=float(np.max(abs(frame_error))),rim_rotation_polar_correction=rotation_drift,
        last_cap_pole_spread=float(np.max(pdist(disk[-1,:,9:12]))),
        last_cap_pole_normal_spread=float(np.max(pdist(disk[-1,:,6:9]))),position_by_piece=info,
        sampled_D=float(D),sampled_material_change_lower=float(dmat),lower_over_sample_D=float(dmat/D),
        sampled_true_position_normal_ball=rr,whole_closed_surface_verified=False,
        true_isolated_spindle_a=float(a),analytic_within_spindle_normal_radius=float(true_radius),
        spindle_radius_applies_to_single_rigid_copy=True,separate_image_marks_installed=False)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config",required=True,type=Path);ap.add_argument("--out",required=True,type=Path)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes())
    root=args.out;root.mkdir(exist_ok=True,parents=True);start=time.perf_counter_ns()
    ans=dict(status="entered",levels=[],source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        physical_inlet=[lower.C,lower.K_LOW,lower.K_HIGH,lower.EPS,lower.SWITCH],profile_interval=[A,B,R],
        old_narrow_stadium_rerun=False,old_affine_G_rerun=False,science_ns=0)
    def save():
        ans["science_ns"]=time.perf_counter_ns()-start
        tmp=root/"summary.tmp";tmp.write_text(json.dumps(ans,allow_nan=False)+"\n");tmp.replace(root/"summary.json")
    save()
    try:
        design=np.array(cfg["initial_static_design"],float)
        previous={}
        for i,level in enumerate(cfg["levels"]):
            rec=dict(level=i,settings=level);ans["levels"].append(rec);save()
            times=np.unique(np.r_[np.arange(1,11)*.05,.43,.5])
            u,ls,ld=lower.develop(level["shoulder_angles"],level["shoulder_steps"],level["shoulder_quadrature"],
                                        times,root/f"physical-shoulder-{i}.npz")
            rec["lower"]=ld;save()
            print("MILD_SHOULDER_OUTLET",json.dumps(dict(level=i,checkpoint=ld["checkpoint"],
                 outlets=[v for v in ld["rows"] if any(abs(v["t"]-target)<1e-12 for target in (.43,.5))])),flush=True)
            basis=Basis(u,ls["t500000_state"],ls["t500000_shape"],level)
            if basis.symmetry_error>3.e-6:raise ArithmeticError("Incoming measured deformation is no longer in its actual symmetric branch")
            x=np.array([previous.get(k,0.) for k in basis.ids])
            if i and cfg["levels"][i-1]["iterations"]>0 and level["iterations"]==0 and set(previous)!=set(basis.ids):
                raise ValueError("The independent read must lock the entire previously selected shape space")
            before=design.copy()
            design,x,info=solve_shape(basis,level,x,design,bool(level["change_static_design"]))
            if not level["change_static_design"] and not np.array_equal(before,design):
                raise ArithmeticError("The supposedly frozen complete metric changed")
            previous=dict(zip(basis.ids,map(float,x),strict=True));model=Matched(basis,design)
            rec.update(fit=info,design=design.tolist(),ids=basis.ids,coefficients=x.tolist(),held=diagnose(model,x,level))
            # Retain all expensive fields before true position postprocessing.
            f=root/f"matched-bridge-disk-{i}.npz"
            np.savez_compressed(f,design=design,ids=np.array(basis.ids,dtype=str),coefficients=x,
                inlet_u=u,metric_polynomial_ascending=model.profile.poly.coef,spindle_sigma=model.sigma,
                three_terminal_controls=np.stack((model.h1,model.h2,model.h3)),
                lower_file_sha256=ld["checkpoint"]["sha256"])
            rec["field_checkpoint"]=dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest());save()
            xyz,read=actual_position(model,x,ls,level)
            pos=root/f"actual-positions-{i}.npz";np.savez_compressed(pos,**xyz)
            rec["positions"]=read
            rec["position_checkpoint"]=dict(name=pos.name,bytes=pos.stat().st_size,sha256=hashlib.sha256(pos.read_bytes()).hexdigest())
            save()
            print("MATCHED_MILD_BRIDGE",json.dumps({k:rec[k] for k in (
                  "level","design","fit","held","positions","field_checkpoint","position_checkpoint")}),flush=True)
        ans["status"]="measured every fixed-material requested level"
        save()
    except Exception as exc:
        ans.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save()
        print("MATCHED_BRIDGE_FAILURE",ans["traceback"],flush=True)
        raise


if __name__=="__main__":
    main()

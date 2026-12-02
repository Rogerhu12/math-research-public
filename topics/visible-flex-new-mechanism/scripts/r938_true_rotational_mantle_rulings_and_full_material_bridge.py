#!/usr/bin/env python3
"""True rotational-material continuation of the R938 moving spherical pole.

Run beside r938_true_two_sided_polar_cap_positions_and_geodesic_jets.py.
No Fermi mesh or Cartesian ray interpolation is used to evolve the mantle.
The positive inner shoulder is resolved, the entire flat cone is transferred
along its true straight rulings, and the actual outer turning layer is evolved in
source meridian arclength. Metrics, focal estimates, ruling rank and mesh
convergence are sampled. Initial and final belt-registered chord necessities
are checked from physical points, including earlier real cut checkpoints if supplied.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
from scipy.special import ellipeinc

import r938_true_two_sided_polar_cap_positions_and_geodesic_jets as two
import r938_cartesian_cauchy_on_the_original_released_oval_ring as old


D,DS,RF,EPS=two.D,two.DSTAR,two.RF,two.EPS
PHASE=-np.pi/2
OLD_ETA=1-.21827011721574086


def dot(x,y):
    return np.sum(x*y,axis=-1)


def maxnorm(x):
    return float(np.linalg.norm(x,axis=-1).max())


def deriv(x,d=1):
    k=old.spectral(len(x))[d-1][:,0]
    return np.fft.irfft(np.fft.rfft(x,axis=0)*k.reshape((len(k),)+(1,)*(x.ndim-1)),n=len(x),axis=0)


def truncate(y,m):
    coeff=np.fft.rfft(y,axis=1); coeff[:,m+1:]=0
    return np.fft.irfft(coeff,n=y.shape[1],axis=1)


def trig(x,t):
    freq=np.fft.fftfreq(len(x),1/len(x))
    return np.real(np.exp(1j*np.outer(t,freq))@(np.fft.fft(x,axis=0)/len(x)))


class Profile:
    def __init__(self,size):
        self.S,self.pole,_=two.physical_profile(size)
        v,b,db,p,z=two.profile_grid(self.S,size)
        self.p=CubicHermiteSpline(v,p,np.cos(b))
        self.z=CubicHermiteSpline(v,z,-np.sin(b))
        self.switch=np.array([DS,DS+self.S,DS+self.S+RF*(np.pi/2-DS)])
        self.inner=DS+EPS
        self.outer=DS+self.S-EPS
        self.far=self.switch[-1]+EPS

    def angle(self,v):
        b=v; db=1.
        for pos,change in zip(self.switch,(-1.,1/RF,-1/RF)):
            y,dy=two.hinge(np.array([v-pos]))
            b+=change*y[0]; db+=change*dy[0]
        return float(b),float(db)

    def source(self,v,theta):
        b,db=self.angle(v); p=float(self.p(v)); z=float(self.z(v))
        radial=np.column_stack((np.cos(theta),np.sin(theta),np.zeros(len(theta))))
        tau=np.column_stack((-np.sin(theta),np.cos(theta),np.zeros(len(theta))))
        ez=np.zeros_like(radial); ez[:,2]=1
        X=p*radial+z*ez
        m=np.cos(b)*radial-np.sin(b)*ez; N=np.sin(b)*radial+np.cos(b)*ez
        return X,m,N,p*np.sin(b),p,np.cos(b),db,radial,tau


def profile_checks(profile):
    """Differentiate the actual stored cubic positions at off-grid points.
    Compare independently with the prescribed exact profile derivatives, including
    514 substeps in EACH narrow shoulder rather than sampling only its endpoints."""
    def check(grid):
        angles=np.array([profile.angle(float(v)) for v in grid]); b,db=angles.T
        errors=np.stack((profile.p(grid,1)-np.cos(b),profile.z(grid,1)+np.sin(b),
                         profile.p(grid,2)+db*np.sin(b),profile.z(grid,2)+db*np.cos(b)))
        return dict(max_abs=np.max(abs(errors),axis=1).tolist(),
                    at_v=grid[np.argmax(abs(errors),axis=1)].tolist(),n=len(grid))
    # Adjacent interior samples, displaced from the 24 tabulation subdivisions.
    return dict(components=['p_prime-cos_beta','z_prime+sin_beta',
                            'p_second+beta_prime*sin_beta','z_second+beta_prime*cos_beta'],
                whole=check(np.linspace(0,profile.far,4098)[1:-1]),
                narrow=[check(sw+EPS*((np.arange(514)+.371)/257-1)) for sw in profile.switch])


def disk(r,u,eta,phase,pole):
    th=u+phase; p,c=np.sin(r),np.cos(r); v=np.arcsin(p*np.sin(th)); cv=np.cos(v)
    ph=np.arctan2(p*np.cos(th),c)
    sn,cs=np.sin(ph/eta),np.cos(ph/eta); zz=np.sqrt(1-(eta*np.sin(v))**2)
    loc=np.stack((eta*cv*cs,eta*cv*sn,ellipeinc(v,eta**2)),axis=1)
    col1=np.stack((-eta*np.sin(v)*cs,-eta*np.sin(v)*sn,zz),axis=1)
    col2=np.stack((-cv*sn,cv*cs,np.zeros_like(sn)),axis=1)
    vel=col1*(c*np.sin(th)/cv)[:,None]+col2*(np.cos(th)/cv**2)[:,None]
    def world(a):
        mat=np.array([[np.cos(phase),-np.sin(phase)],[np.sin(phase),np.cos(phase)]])
        return np.column_stack((a[:,[1,2]]@mat,a[:,0]))
    X=world(loc); X[:,2]+=pole-eta
    return np.stack((X,world(vel)))


def field(v,y,theta,profile,guard=True):
    X0,V0,N0,minusL0,p,pv,db,radial,tau=profile.source(v,theta)
    dy,dv=y
    d1=deriv(dy); d2=deriv(dy,2); dv1=deriv(dv)
    # Ambient orientation is increasing meridian followed by positive parallel.
    cross=np.cross(dv,p*tau)+np.cross(V0,d1)+np.cross(dv,d1)
    square=dot(cross,cross)+2*p*dot(N0,cross)
    area=np.sqrt(np.maximum(0,p*p+square))
    if area.min()<1e-8 or not np.isfinite(area).all():
        raise ValueError('rank loss')
    dN=(cross-(square/(area+p))[:,None]*N0)/area[:,None]
    N=N0+dN
    dL=dot(dN,-p*radial)+dot(N,d2)
    L=-minusL0+dL
    if guard and (np.max(L)>=-1e-6 or not np.isfinite(L).all()):
        raise ValueError('signed circumferential II reaches zero')
    dk=(2*pv*dot(tau,dv1)+dot(dv1,dv1)+db*dL)/L
    accdiff=dk[:,None]*N-db*dN
    derivative=np.stack((dv,accdiff))
    T=p*tau+d1; U=V0+dv
    e,f,g=dot(T,T),dot(T,U),dot(U,U)
    E,F,G=e/(p*p)-1,f/p,g-1
    gram=(abs(E+G)+np.hypot(E-G,2*F))/2
    M=dot(N,pv*tau+dv1); k=-db+dk
    det=area**2
    tr=(g*L-2*f*M+e*k)/det
    kg=(L*k-M*M)/det
    kap=(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*kg)))/2
    return derivative,dict(gram=float(gram.max()),curvature=float(kap.max()),min_minus_L=float(np.min(-L)),
                           min_area=float(area.min())), (X0+dy,U,N,T,M,L)


def march(nodes,y,theta,profile,modes):
    last=float(nodes[0]); states=[]; maxgram=0.; maxkap=0.; stop=None
    def fn(t,s):
        return truncate(field(t,s,theta,profile)[0],modes)
    for i,v in enumerate(nodes):
        try:
            if i:
                dt=v-nodes[i-1]; a=fn(last,y)
                b=fn(last+dt/2,y+dt*a/2); c=fn(last+dt/2,y+dt*b/2)
                d=fn(v,y+dt*c); new=truncate(y+dt*(a+2*b+2*c+d)/6,modes)
            else:
                new=y
            _,diag,data=field(v,new,theta,profile)
            if diag['gram']>.08 or not np.isfinite(diag['curvature']):
                raise ValueError('physical Gram/nonfinite guard')
        except ValueError as exc:
            stop=dict(at_v=float(v),reason=str(exc)); break
        y=new; last=float(v)
        maxgram=max(maxgram,diag['gram']); maxkap=max(maxkap,diag['curvature'])
        if i==0 or i==len(nodes)-1 or i%max(1,(len(nodes)-1)//8)==0:
            states.append(dict(v=last,**diag))
    _,diag,data=field(last,y,theta,profile)
    return y,data,dict(v=last,reached=stop is None,stop=stop,last=diag,max_gram=maxgram,
                       max_curvature=maxkap,anchors=states)


def periodic_interpolant(samples):
    """Scalar periodic trigonometric interpolant with analytic derivative."""
    n=len(samples); coeff=np.fft.rfft(samples)/n; k=np.arange(len(coeff))
    coeff[1:-1]*=2
    def value(t):
        return float(np.real(np.dot(coeff,np.exp(1j*k*t))))
    return value


def cone(data,profile,theta,modes):
    C,m,N,T,M,L=data
    p0=float(profile.p(profile.inner)); p1=float(profile.p(profile.outer)); a=np.cos(DS)
    rho=p0/a; rho1=p1/a
    tau=T/p0
    slope=-p0*M/L
    # Retain precisely the finite input bandwidth for the spatial sector.
    # The nonlinear l=-pM/L is evaluated on all angular points without this cutoff.
    dl=deriv(slope); lfun=periodic_interpolant(slope)
    def distance(l):
        return (rho1*rho1-rho*rho)/(rho+np.sqrt(rho*rho+(1+l*l)*(rho1*rho1-rho*rho)))
    def tagged(t):
        l=lfun(t); v=distance(l)
        return t+np.arctan2(l*v,rho+v)/a
    t=distance(slope)
    jac_outer=a*rho+(a*(1+slope*slope)+dl)*t
    report=dict(radius_start=rho,radius_end=rho1,slope_max=float(np.abs(slope).max()),
                min_slope_derivative=float(dl.min()),minimum_ruling_area=float(min(a*rho,jac_outer.min())),
                expected_source_slope_zero=bool(np.max(np.abs(slope))<1e-12))
    if np.min(jac_outer)<=0:
        report['stop']='cone ruling fan crosses on the sampled input'
        return None,report
    inv=np.array([brentq(lambda t:tagged(t)-target,target-np.pi/a,target+np.pi/a,
                         xtol=3e-14) for target in theta])
    m0=trig(m,inv); t0=trig(tau,inv); C0=trig(C,inv); l=trig(slope,inv)
    dist=distance(l)
    da=np.arctan2(l*dist,rho+dist)
    X=C0+dist[:,None]*(m0+l[:,None]*t0)
    V=np.cos(da)[:,None]*m0+np.sin(da)[:,None]*t0
    X0,V0,*_=profile.source(profile.outer,theta)
    y=np.stack((X-X0,V-V0))
    report['max_label_residual']=float(max(abs(tagged(t)-g) for t,g in zip(inv,theta)))
    report['end_span_xy']=[float(np.ptp(X[:,i])) for i in (0,1)]
    raw=deriv(X)
    report['true_end_gram']=float(max(np.max(abs(dot(raw,raw)/p1**2-1)),
                                      np.max(abs(dot(raw,V)/p1)),np.max(abs(dot(V,V)-1))))
    return y,report

def trace(profile,u,eta,modes,steps,phase=PHASE):
    # The material spherical cap contains an open collar. Its exact endpoint is
    # the start of the smoothed shoulder, not merely the disk of radius .55.
    a=DS-EPS
    y=disk(a,u,eta,phase,profile.pole)-disk(a,u,1.,phase,profile.pole)
    inner_nodes=np.linspace(a,profile.inner,max(12,steps//12)+1)
    y,data,short=march(inner_nodes,y,u,profile,modes)
    rep=dict(eta=float(eta),phase=float(phase),inner_shoulder=short,cone=None,outer_bend=None)
    if not short['reached']:
        return rep,None,None
    y,con=cone(data,profile,u,modes); rep['cone']=con
    if y is None: return rep,None,None
    try:
        acc,_,data=field(profile.outer,y,u,profile)
    except ValueError as exc:
        con['end_field_guard']=str(exc)
        return rep,None,None
    X,V=data[:2]; b,db=profile.angle(profile.outer)
    src=profile.source(profile.outer,u)
    cone_xva=np.stack((X,V,acc[1]-db*src[2]))
    cuts=[profile.outer,profile.switch[1]+EPS,profile.switch[2]-EPS,profile.far]
    chunks=[np.linspace(lo,hi,num+1)[:-1] for lo,hi,num in zip(cuts,cuts[1:],
                                         [max(12,steps//12),steps,max(12,steps//12)])]
    nodes=np.r_[np.concatenate(chunks),profile.far]
    y,data,bend=march(nodes,y,u,profile,modes); rep['outer_bend']=bend
    if eta==1.:
        rep['source_out_position_velocity']=[maxnorm(y[0]),maxnorm(y[1])]
        X0,V0,*_=profile.source(bend['v'],u)
        rep['independent_spatial_source_errors']=[maxnorm(data[0]-X0),maxnorm(data[1]-V0)]
    return rep,cone_xva,(data[0],data[1]) if bend['reached'] else None


def ring_labels(u):
    n=len(u); z0=np.zeros(n)
    init=np.stack((u,z0,np.ones(n),z0,z0))
    sol=solve_ivp(lambda z,y:two.ring_deriv(z,y.reshape(5,n)).reshape(-1),(0.,old.LENGTH),
                  init.ravel(),method='DOP853',rtol=2e-11,atol=2e-13,max_step=old.LENGTH/64)
    if not sol.success: raise ValueError(sol.message)
    phi,alpha,j,jr,reach=sol.y[:,-1].reshape(5,n)
    return phi,reach


def physical_necessity(far,registered,source_re,waist):
    def dist(P):
        return np.linalg.norm(P[:,None,:]-P[None,:,:],axis=2)
    r=source_re[:,None]+source_re[None,:]
    delta=dist(far)-dist(registered)-r
    i,j=np.unravel_index(np.argmax(delta),delta.shape)
    return dict(max_excess=float(delta[i,j]),pair=[int(i),int(j)],
          short_axis_diameter=float(np.linalg.norm(far[len(far)//4]-far[3*len(far)//4])),
          short_axis_bound=float(dist(registered)[len(far)//4,3*len(far)//4]+r[len(far)//4,3*len(far)//4]),
          comparison=waist)


def source_chart(profile,u,t):
    """Material coordinates phi=u and auxiliary z on the ring, then the true
    rotational meridian t increasing inward. Full source metric has its real cross-term."""
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros(len(u))))
    et=np.column_stack((-np.sin(u),np.cos(u),np.zeros(len(u))))
    ez=np.zeros_like(er); ez[:,2]=1
    cc,ss=np.cos(u),np.sin(u)
    w=.02+.98*cc**96; wp=-.98*96*cc**95*ss
    wpp=.98*96*cc**94*(95*ss**2-cc**2)
    x=[]; xt=[]; xu=[]; xtt=[]
    for z in t:
        if z<=old.LENGTH:
            ang=np.pi*z/old.LENGTH
            b,bz=old.profile(z)[:2]
            bzz=4*old.BULGE*(np.pi/old.LENGTH)**2*(3*np.sin(ang)**2*np.cos(ang)**2-np.sin(ang)**4)
            h=1-two.R+.35*b*w; hp=.35*b*wp; hpp=.35*b*wpp
            hz=.35*bz*w; hzp=.35*bz*wp; hzz=.35*bzz*w
            q=1/np.hypot(1,hz)
            h3=.35*4*old.BULGE*(np.pi/old.LENGTH)**3*(6*np.sin(ang)*np.cos(ang)**3-10*np.sin(ang)**3*np.cos(ang))*w
            qzz=-(hzz**2+hz*h3)*q**3+3*hz**2*hzz**2*q**5
            xtt.append((hzz+two.R*qzz)[:,None]*er+(.35*bzz*wp)[:,None]*et-
                       (two.R*(h3*q**3-3*hz*hzz**2*q**5))[:,None]*ez)
            x.append((h+two.R*q)[:,None]*er+hp[:,None]*et+
                     (old.H+old.D_STRAIGHT+z-two.R*hz*q)[:,None]*ez)
            xt.append((hz-two.R*hz*hzz*q**3)[:,None]*er+hzp[:,None]*et+
                      (1-two.R*hzz*q**3)[:,None]*ez)
            xu.append((-two.R*hz*hzp*q**3)[:,None]*er+(h+hpp+two.R*q)[:,None]*et-
                      (two.R*hzp*q**3)[:,None]*ez)
        else:
            v=profile.far-(z-old.LENGTH)
            X,V,N,_,p,_,db,_,tau=profile.source(v,u)
            xtt.append(-db*N)
            x.append(X); xt.append(-V); xu.append(p*tau)
    return np.stack(x),np.stack(xt),np.stack(xu),np.stack(xtt)


def along(values,k):
    return np.stack([deriv(q,k) for q in values])


def base_grid(profile,u,nt):
    end=old.LENGTH+profile.far-profile.outer
    # Include both sides of the two 2epsilon physical shoulder layers explicitly.
    physical=[0.,old.LENGTH]
    for v in (profile.switch[2]+EPS,profile.switch[2]-EPS,
              profile.switch[1]+EPS,profile.switch[1]-EPS):
        physical.append(old.LENGTH+profile.far-v)
    edge=sorted(set(float(a) for a in physical))
    t=np.unique(np.r_[np.linspace(0,end,nt),edge,
                      [a+(b-a)/2 for a,b in zip(edge,edge[1:]) if b-a<3*EPS]])
    x=t/end; X,T,U,TT=source_chart(profile,u,t)
    p=np.sqrt(dot(U,U)); cross=dot(U,T)/p**2; h=np.sqrt(dot(T,T)-p**2*cross**2)
    basis=two.poly_basis(x)
    e=np.column_stack((np.cos(u),np.sin(u),np.zeros(len(u))))
    f=np.column_stack((-np.sin(u),np.cos(u),np.zeros(len(u))))
    z=np.zeros_like(e); z[:,2]=1
    fields=[]; names=[]
    for label,vector,angles in [('radial',e,(0,2,4,6)),('tangent',f,(2,4,6)),('vertical',z,(0,2,4,6))]:
        for k in angles:
            wave=np.sin(k*u) if label=='tangent' else np.cos(k*u)
            names.append(label+str(k)); fields.append(wave[:,None]*vector)
    fields=np.array(fields); df=np.stack([deriv(ff) for ff in fields])
    pol=np.polynomial.Polynomial([0,1]); bubble=64*pol**3*(1-pol)**3
    rad=[bubble*(2*pol-1)**k for k in range(4)]
    B=np.stack([r(x) for r in rad]); dt=np.stack([r.deriv()(x)/end for r in rad])
    return dict(t=t,u=u,end=end,X=X,T=T,U=U,TT=TT,p=p,cross=cross,h=h,basis=basis,
                dtt=np.stack([r.deriv(2)(x)/end**2 for r in rad]),
                fields=fields,df=df,B=B,dt=dt,names=names)


def boundary(chart,src,xva,s):
    u=chart['u']; end=chart['end']
    base=old.oval(s,len(u)); start_ref=old.oval(0.,len(u))
    left=np.stack((base[0]-start_ref[0],np.zeros_like(base[0]),np.zeros_like(base[0])))
    # Both physical source endpoint derivatives are w.r.t. the same increasing t.
    X,V,A=xva; X0,V0,A0=src
    right=np.stack((X-X0,-(V-V0),A-A0))
    scale=np.array([1,end,end**2])[:,None,None]
    data=np.concatenate((left*scale,right*scale))
    H,H1,H2=chart['basis']
    add=np.einsum('ij,juc->iuc',H,data,optimize=True)
    # Analytic waist oval derivatives avoid spectral Gibbs in its tight arclength curvature.
    du=np.stack([deriv(d) for d in data]); du[0]=base[1]-start_ref[1]
    return (chart['X']+add,chart['U']+np.einsum('ij,juc->iuc',H,du,optimize=True),
            chart['T']+np.einsum('ij,juc->iuc',H1,data,optimize=True)/end,
            chart['TT']+np.einsum('ij,juc->iuc',H2,data,optimize=True)/end**2)


def orth(chart,U,T):
    return U/chart['p'][:,:,None],(T-chart['cross'][:,:,None]*U)/chart['h'][:,:,None]


def workspace(chart):
    B,dt=chart['B'],chart['dt']; fields,df=chart['fields'],chart['df']
    get=lambda b,f: np.einsum('rx,huc->xurhc',b,f).reshape(len(chart['t']),len(chart['u']),-1,3)
    U,T=get(B,df),get(dt,fields)
    h,p,c=chart['h'],chart['p'],chart['cross']
    S=U/p[:,:,None,None]; W=(T-c[:,:,None,None]*U)/h[:,:,None,None]
    base=get(B,fields)
    # The last coefficient shifts the whole true polar/mantle patch vertically.
    sh=np.zeros((*h.shape,1,3)); st=sh.copy()
    sh[:,:,:,2]=chart['basis'][0][:,3,None,None]
    st[:,:,:,2]=chart['basis'][1][:,3,None,None]/chart['end']/h[:,:,None]
    return np.concatenate((base,sh),axis=2),np.concatenate((S,sh*0),axis=2),np.concatenate((W,st),axis=2)


def design_sample(grid,base,field,s,idx,idu):
    _,U,T,_=base
    A,B=orth(grid,U,T)
    _,gS,gW=field
    sel=lambda arr: arr[idx][:,idu].reshape((-1,)+arr.shape[2:])
    A,B,DS,DW=map(sel,(A,B,gS,gW))
    # Common continuous linear+quadratic material time strategy.
    DS=np.concatenate((s*DS,s*(1-s)*DS),axis=1)
    DW=np.concatenate((s*DW,s*(1-s)*DW),axis=1)
    return A,B,DS,DW


def residual_group(group,vec,with_jac):
    A,B,DS,DW=group
    a=A+np.einsum('ikc,k->ic',DS,vec); b=B+np.einsum('ikc,k->ic',DW,vec)
    e=dot(a,a)-1; f=dot(a,b); g=dot(b,b)-1
    op=(abs(e+g)+np.hypot(e-g,2*f))/2
    residual=np.stack((e,np.sqrt(2)*f,g),axis=1).ravel()
    if not with_jac: return residual,op
    mul=lambda data,v: np.einsum('ikc,ic->ik',data,v)
    jac=np.stack((2*mul(DS,a),np.sqrt(2)*(mul(DS,b)+mul(DW,a)),2*mul(DW,b)),axis=1)
    return residual,jac.reshape(len(residual),-1)


def fit(inputs,guess,iters):
    v=guess.copy(); hist=[]; damping=.0001
    for k in range(iters):
        rj=[residual_group(g,v,True) for g in inputs]
        F=np.concatenate([r for r,_ in rj]); J=np.vstack([j for _,j in rj])
        val=float(np.mean(F**2)); hist.append(val)
        gram=J.T@J; grad=J.T@F
        scale=np.maximum(1.,np.diag(gram))
        move=np.linalg.solve(gram+damping*np.diag(scale),-grad)
        accepted=False
        for t in (1.,.5,.25,.125,.0625):
            w=v+t*move
            norm=sum(np.sum(residual_group(g,w,False)[0]**2) for g in inputs)/len(F)
            if norm<val:
                v=w; damping=max(1e-8,damping*.6); accepted=True; break
        if not accepted: damping*=10
    return v,hist


def guess_coeffs():
    # The eight returned physical bubble coefficients in their original parity.
    # New endpoints and material coordinate differ, so their fit is measured anew.
    initial=np.zeros((2,4,11))
    for k,value in {0:.018236940528854616,1:-.1081268571214616,2:-.025963988168868954,
                    4:.052998397734884545,7:-.08271709967975721,8:.08837626833313332}.items():
        initial[0,0,k]=value
    initial[0,1,1]=.1099842437249347; initial[0,1,8]=-.09861010715206736
    return np.column_stack((initial.reshape(2,-1),[-.05475290266335752,0.])).ravel()

def bridge_metrics(chart,base,allfields,s,weights,pairs):
    X,U,T,TT=base
    coeff=weights.reshape(2,-1); w=s*coeff[0]+s*(1-s)*coeff[1]
    mat,S,W=allfields
    A,B=orth(chart,U,T); A=A+np.einsum('xukc,k->xuc',S,w); B=B+np.einsum('xukc,k->xuc',W,w)
    X=X+np.einsum('xukc,k->xuc',mat,w)
    U=A*chart['p'][:,:,None]; T=B*chart['h'][:,:,None]+chart['cross'][:,:,None]*U
    wmat=w[:-1].reshape(4,11)
    TT=TT+np.einsum('rx,rf,fuc->xuc',chart['dtt'],wmat,chart['fields'],optimize=True)
    TT[:,:,2]+=w[-1]*chart['basis'][2][:,3,None]/chart['end']**2
    e,f,g=dot(A,A)-1,dot(A,B),dot(B,B)-1
    op=(abs(e+g)+np.hypot(e-g,2*f))/2
    n=len(chart['u']); o=old.oval(s,n); ref=old.oval(0.,n)
    # Correct the only non-Fourier term, the true endpoint ellipse's arclength jets.
    Uu=along(U,1)+chart['basis'][0][:,0,None,None]*(o[2]-ref[2]-deriv(o[1]-ref[1]))
    Tu=along(T,1)+chart['basis'][1][:,0,None,None]/chart['end']*(o[1]-ref[1]-deriv(o[0]-ref[0]))
    raw=np.cross(U,T); area=np.linalg.norm(raw,axis=2); N=raw/np.maximum(area,1e-15)[:,:,None]
    L,M,kn=dot(N,Uu),dot(N,Tu),dot(N,TT)
    E,F,G=dot(U,U),dot(U,T),dot(T,T)
    den=np.maximum(area**2,1e-30)
    tr=(G*L-2*F*M+E*kn)/den; kg=(L*kn-M**2)/den
    kap=(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*kg)))/2
    ix,iu=np.unravel_index(np.argmax(op),op.shape)
    rep=dict(s=s,gram_op=float(op.max()),gram_rms=float(np.sqrt(np.mean(op**2))),
             three_gram_max=[float(abs(q).max()) for q in (e,f,g)],max_at_t_u=[float(chart['t'][ix]),float(chart['u'][iu])],
             curvature=float(kap.max()),minimum_area=float(area.min()),polar_translation=float(w[-1]))
    if pairs:
        stride=math.gcd(n,max(1,n//64)); ids=np.arange(0,n,stride)
        rows=[]
        for sign in (1.,-1.):
            sy=np.array([1.,1.,sign])
            for j in np.unique(np.linspace(0,len(X)-1,min(16,len(X))).round().astype(int)):
                rows.append([float(sign*(.01+chart['t'][j])),X[j,ids]*sy,N[j,ids]*sy])
        rep['both_caps_partial_chords']=old.secants(rows)
    return rep


def levels(value):
    return [tuple(map(int,part.split(':'))) for part in value.split(',')]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--levels',type=levels,default=levels('128:10:120:35,192:16:240:49,256:22:360:65'))
    ap.add_argument('--iterations',type=int,default=12)
    ap.add_argument('--checkpoint',help='optional prior physical_r938_n320_m1152_x49.npz')
    ap.add_argument('--output',default='r938_ruled_pole.json')
    ap.add_argument('--state-dir',default='r938_ruled_pole_states')
    args=ap.parse_args()
    if any(n%4 or n<64 or m<4 or m>n//3 or steps<16 or nt<9 for n,m,steps,nt in args.levels):
        ap.error('levels are angular:retained_frequency:bend_steps:bridge_radial_nodes')
    dest=Path(args.state_dir); dest.mkdir(parents=True,exist_ok=True)
    prev=np.load(args.checkpoint) if args.checkpoint else None
    t0=time.perf_counter_ns(); weights=None; chosen=None
    result=dict(inputs=dict(eta_previous=OLD_ETA,eta_end_candidates=[.5,.45,.4,.36],
                 preferred_joint_endpoints=[.4,.45],time_strategy='eta(s)=1-(1-eta_end)*s',
                 phase=PHASE,initial_metric='untouched R938 anisotropic ring and smoothed spherical/conical deep cap',
                 bridge='true (phi,z), then (theta,v); 4 radial functions x 11 angular fields plus vertical polar shift, 2 shared time terms',
                 checkpoint_sha256=hashlib.sha256(Path(args.checkpoint).read_bytes()).hexdigest() if prev is not None else None),
                levels=[],source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    train=[0.,.25,.5,.75,1.]; hold=[.02,.125,.375,.625,.875]; ts=sorted(train+hold)
    for n,m,steps,nt in args.levels:
        tic=time.perf_counter_ns(); u=np.arange(n)*2*np.pi/n
        profile=Profile(max(384,2*steps)); phi_e,r_e=ring_labels(u)
        report=dict(n=n,modes=m,steps=steps,bridge_radial_nodes=nt,S=profile.S,pole_height=profile.pole,
                    hemisphere_D_lower=float(2*np.hypot(1,old.H+old.D_STRAIGHT+old.LENGTH)),
                    source_profile_differentiated=profile_checks(profile),samples=[],belt_necessary=[],direct_bridge=[])
        states={}; saved=dict(u=u,theta_far_ring=phi_e,true_ring_length=r_e)
        needed={round(1-(1-end)*s,12) for end in [OLD_ETA,.5,.45,.4,.36] for s in train}
        needed.update(round(1-(1-end)*s,12) for end in (.4,.45) for s in ts)
        for eta in sorted(needed,reverse=True):
            try:
                rec,cone_state,far=trace(profile,u,eta,m,steps)
            except (ValueError,FloatingPointError) as exc:
                rec=dict(eta=eta,phase=PHASE,inner_shoulder=None,cone=None,outer_bend=None,guard=str(exc))
                cone_state,far=None,None
            report['samples'].append(rec); states[eta]=(cone_state,far)
            key='eta'+str(round(eta*1e9))
            if cone_state is not None: saved[key+'_cone_XVA']=cone_state
            if far is not None: saved[key+'_far_XV']=np.stack(far)
        prior_ends={}
        for s in train[1:]:
            eta=1-(1-OLD_ETA)*s
            try:
                r,c,f=trace(profile,u,eta,m,steps,phase=-1.5704420521165297)
            except (ValueError,FloatingPointError) as exc:
                r,c,f=dict(eta=eta,guard=str(exc)),None,None
            r['prior_exact_shape']=s
            report['samples'].append(r); prior_ends[s]=f
        for end in (OLD_ETA,.5,.45,.4,.36):
            for s in train:
                eta=round(1-(1-end)*s,12); far=prior_ends[s] if end==OLD_ETA and s else states[eta][1]
                if far is None: continue
                xf=trig(far[0],phi_e)
                waist=old.oval(s,n)[0]
                nec=physical_necessity(xf,waist,r_e,'physical waist')
                row=dict(end=end,s=s,waist=nec)
                if prev is not None:
                    nm='s'+str(round(1000*s))+'_cut_XVA'
                    if nm in prev:
                        cut=trig(prev[nm][0],u)
                        row['prior_cut']=physical_necessity(xf,cut,r_e-two.CUT,'prior actual r=.14 cut')
                report['belt_necessary'].append(row)
        if chosen is None:
            for end in (.4,.45):
                if all(states[round(1-(1-end)*s,12)][0] is not None for s in ts):
                    chosen=end; break
        eligible=chosen is not None and all(states[round(1-(1-chosen)*s,12)][0] is not None for s in ts)
        if eligible:
            chart=base_grid(profile,u,nt); space=workspace(chart)
            X0,V0,N0,_,_,_,db,*_=profile.source(profile.outer,u)
            ref=np.stack((X0,V0,-db*N0))
            bases={s:boundary(chart,ref,states[round(1-(1-chosen)*s,12)][0],s) for s in ts}
            if weights is None:
                iu=np.arange(0,n,math.gcd(n,max(1,n//40)))
                # Use nodes covering the physical interval, independent of concentrated shoulder knots.
                wanted=np.linspace(0,chart['end'],min(31,nt))
                ix=np.unique([int(np.argmin(abs(chart['t']-v))) for v in wanted])
                ins=[design_sample(chart,bases[s],space,s,ix,iu) for s in train[1:]]
                weights,hist=fit(ins,guess_coeffs(),args.iterations)
                report['train_squared_residual_history']=hist
            report['used_eta_end']=chosen; report['coefficients']=weights.tolist()
            for s in ts:
                rep=bridge_metrics(chart,bases[s],space,s,weights,pairs=s in train)
                rep['gram_returned_seed']=bridge_metrics(chart,bases[s],space,s,guess_coeffs(),False)['gram_op']
                report['direct_bridge'].append(rep)
        else: report['bridge_unavailable']='fixed planned eta family did not reach the true cone end at all requested times'
        name=dest/f'ruled_r938_n{n}_m{m}.npz'
        np.savez_compressed(name,**saved)
        report['state_file']=dict(name=name.name,bytes=name.stat().st_size,sha256=hashlib.sha256(name.read_bytes()).hexdigest())
        report['elapsed_ns']=time.perf_counter_ns()-tic
        result['levels'].append(report); result['total_elapsed_ns']=time.perf_counter_ns()-t0
        Path(args.output).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
        src=report['samples'][0]
        print(json.dumps(dict(n=n,modes=m,source_reached=src['outer_bend']['reached'] if src['outer_bend'] else False,
                      source_error=src.get('source_out_position_velocity'),cone_count=sum(c is not None for c,_ in states.values()),
                      far_count=sum(f is not None for _,f in states.values()),trial_s1=report['direct_bridge'][-1]['gram_op']
                      if report['direct_bridge'] else None)),flush=True)


if __name__=='__main__':
    main()

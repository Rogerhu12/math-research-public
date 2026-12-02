#!/usr/bin/env python3
"""Physical two-sided fit on the R938 closed anisotropic/spherical input.

The ellipse waist, true anisotropic ring, mollified conical mantle and spherical
inner disk are fixed material. Read R938-a-thick-closed-source-and-the-true-
boundary-of-an-exact-moving-polar-disk.md. The forward Cauchy field uses that
one metric. Its forward interval extends past the physical far ring seam if
the numerical guards permit. For the independently joined trial we keep its
actual state at fixed r=.14. The opposite boundary is at r_hit(u), theta_hit(u)
with true oblique velocity. A quintic Hermite bridge inserts the prescribed
two radial spatial jets and then fits the entire intermediate physical patch.
All fitted finite parameters are shared across time, including a nonzero
polar deformation. Checks are samples. No embedding/reach certificate.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import cumulative_simpson, solve_ivp
from scipy.interpolate import PPoly, PchipInterpolator
from scipy.optimize import brentq, least_squares
from scipy.special import ellipeinc

import r938_cartesian_cauchy_on_the_original_released_oval_ring as old
import r938_cauchy_from_an_actual_anisotropic_initial_metric as an


D, DSTAR, RF, EPS = .55,.551,.24,1e-5
CUT, OUT, R = .14,.476,.235
KNOTS=np.array([0.,.25,.5,.75,1.])
TESTS=np.array([.02,.125,.375,.625,.875])
GL,GW=leggauss(40)
MOLL=float(np.dot(GW,np.exp(-1/(1-GL**2))))


def hinge(x):
    x=np.asarray(x)
    t=x/EPS
    y=np.maximum(x,0.).copy()
    d=(x>0).astype(float)
    mask=abs(t)<1
    if mask.any():
        b=t[mask,None]
        pts=(b+1)*(GL+1)/2-1
        W=(b+1)/2*GW*np.exp(-1/(1-pts**2))/MOLL
        y[mask]=EPS*np.sum((b-pts)*W,axis=1)
        d[mask]=np.sum(W,axis=1)
    return y,d


def profile_grid(S,base):
    f=RF*(np.pi/2-DSTAR)
    switches=[DSTAR,DSTAR+S,DSTAR+S+f]
    bounds=sorted(set([0.,D]+[x+d for x in switches for d in (-EPS,EPS)]))
    chunks=[]
    for lo,hi in zip(bounds,bounds[1:]):
        cells=(max(16,2*math.ceil((hi-lo)*base/2)) if hi-lo>3*EPS else 24)
        chunks.append(np.linspace(lo,hi,cells+1)[:-1])
    x=np.r_[np.concatenate(chunks),bounds[-1]]
    b=x.copy(); db=np.ones_like(x)
    for change,sw in zip((-1,1/RF,-1/RF),switches):
        y,dy=hinge(x-sw); b+=change*y; db+=change*dy
    p=cumulative_simpson(np.cos(b),x=x,initial=0.)
    drop=cumulative_simpson(np.sin(b),x=x,initial=0.)
    return x,b,db,p,old.H+old.D_STRAIGHT+old.LENGTH+drop[-1]-drop


def physical_profile(base):
    guess=(1-RF)*(1-np.sin(DSTAR))/np.cos(DSTAR)
    S=brentq(lambda s: profile_grid(s,base)[3][-1]-1,guess-.001,guess+.001,
             xtol=2e-14,rtol=1e-14)
    v,b,db,p,z=profile_grid(S,base)
    mask=v>=D
    return S,float(z[0]),tuple(a[mask][::-1] for a in (v,b,db,p,z))


def ring_deriv(z,state):
    phi,ang,j,v,r=state
    st=np.stack((phi,np.full_like(phi,z),ang,j,v))
    dr=an.source(st)[0]
    zr=dr[1]
    return np.stack((dr[0]/zr,dr[2]/zr,dr[3]/zr,dr[4]/zr,1/zr))


def spatial_spline(r,x,v,a):
    """C2 piecewise quintic for the actual Cartesian position and both jets."""
    h=np.diff(r)[:,None]
    ep=np.diff(x,axis=0)-h*v[:-1]-.5*h**2*a[:-1]
    ev=h*np.diff(v,axis=0)-h**2*a[:-1]
    ea=h**2*np.diff(a,axis=0)
    co=np.stack(((6*ep-3*ev+.5*ea)/h**5,(-15*ep+7*ev-ea)/h**4,
                 (10*ep-4*ev+.5*ea)/h**3,.5*a[:-1],v[:-1],x[:-1]))
    return PPoly(co,r)


def source_geometry(n,radial):
    """All u reach z=l and the true disk circle; no artificial constant-r join."""
    u=np.arange(n)*2*np.pi/n
    z=np.linspace(0,old.LENGTH,radial+1)
    init=np.stack((u,np.zeros(n),np.ones(n),np.zeros(n),np.zeros(n)))
    sol=solve_ivp(lambda zz,y:ring_deriv(zz,y.reshape(5,n)).reshape(-1),
                  (0,old.LENGTH),init.reshape(-1),t_eval=z,method='DOP853',
                  rtol=2e-10,atol=2e-12,max_step=old.LENGTH/48)
    if not sol.success:
        raise RuntimeError(sol.message)
    phi,a,j,jr,r=sol.y.reshape(5,n,-1).transpose(0,2,1)
    target=[]; points=[]; velocity=[]; accels=[]
    for i,zz in enumerate(z):
        dr,t,_,x,vel=an.source(np.stack((phi[i],np.full(n,zz),a[i],j[i],jr[i])))
        cp,sp=np.cos(phi[i]),np.sin(phi[i]); bp,bpp=old.profile(zz)[1],0.
        sn,cs=np.sin(np.pi*zz/old.LENGTH),np.cos(np.pi*zz/old.LENGTH)
        bpp=4*old.BULGE*(np.pi/old.LENGTH)**2*(3*sn**2*cs**2-sn**4)
        w=.02+.98*cp**96; wp=-.98*96*cp**95*sp
        hz=.35*bp*w; q=1/np.hypot(1,hz)
        kn=q*q*(.35*bp*wp*dr[0]+.35*bpp*w*dr[1])*np.cos(a[i])-q*dr[0]*np.sin(a[i])
        norm=np.column_stack((q*cp,q*sp,-q*hz))
        accels.append(kn[:,None]*norm)
        target.append(t); points.append(x); velocity.append(vel)
    c=np.sin(a[-1])
    S,pole,(v,b,db,p,zgeo)=physical_profile(radial)
    ar=v[0]-v
    p=p[:,None]; b=b[:,None]; db=db[:,None]
    ca=np.sqrt(1-(c/p)**2)
    dr=cumulative_simpson(1/ca,x=ar,axis=0,initial=0.)
    dtheta=cumulative_simpson(c/(p*p*ca),x=ar,axis=0,initial=0.)
    J1=p*ca
    integ=cumulative_simpson(1/(J1*J1*ca),x=ar,axis=0,initial=0.)
    C0=j[-1]/J1[0]; C1=jr[-1]*J1[0]
    JM=J1*(C0+C1*integ)
    # p_s=-cos(beta), directed from equator toward the pole.
    DJ=-np.cos(b)*(C0+C1*integ)+C1/J1
    KM=db*np.sin(b)/p
    theta=phi[-1]+dtheta
    sn,cs=np.sin(theta),np.cos(theta)
    pos=np.stack((p*cs,p*sn,np.broadcast_to(zgeo[:,None],cs.shape)),axis=2)
    vel=np.stack((-ca*np.cos(b)*cs-c/p*sn,-ca*np.cos(b)*sn+c/p*cs,
                  ca*np.sin(b)),axis=2)
    normal=np.stack((np.sin(b)*cs,np.sin(b)*sn,np.broadcast_to(np.cos(b),cs.shape)),axis=2)
    km=-(db*ca**2+(np.sin(b)/p)*(c/p)**2)
    acc=np.concatenate((accels,(km[:,:,None]*normal)[1:]))
    rfull=np.concatenate((r,r[-1]+dr[1:]))
    jj=np.concatenate((j,JM[1:]))
    tt=np.concatenate((target,(DJ**2-KM*JM**2)[1:]))
    xx=np.concatenate((points,pos[1:]))
    vv=np.concatenate((velocity,vel[1:]))
    if np.min(jj)<=0 or np.any(np.diff(rfull,axis=0)<=0):
        raise ValueError('nonpositive true source fan')
    splines=[]
    for i in range(n):
        arcl=rfull[:,i]
        splines.append((spatial_spline(arcl,xx[:,i],vv[:,i],acc[:,i]),
                        PchipInterpolator(arcl,jj[:,i]),
                        PchipInterpolator(arcl,tt[:,i]), PchipInterpolator(arcl,acc[:,i])))
    return dict(u=u,S=S,pole=pole,c=c,re=r[-1],theta_e=phi[-1],hit=rfull[-1],
                th=theta[-1],spl=splines,min_j=float(np.min(jj)),rhs=sol.nfev)


def per_ray(src,rs,which,der=0):
    """rs[radial node, angular label]."""
    return np.stack([row[which](rs[:,i],nu=der) for i,row in enumerate(src['spl'])],axis=1)


def magnitude(x):
    return float(np.max(np.linalg.norm(x,axis=-1)))


def outer(src,s,n,steps):
    """One new extended march. Keep physical arrays at CUT and last valid point."""
    # A fixed point actually at CUT, no rounding of the shot time.
    steps1=max(4,round(steps*CUT/OUT))
    rr=np.r_[np.linspace(0,CUT,steps1+1),np.linspace(CUT,OUT,steps-steps1+1)[1:]]
    half=np.empty(2*steps+1); half[::2]=rr; half[1::2]=(rr[:-1]+rr[1:])/2
    halfs=np.broadcast_to(half[:,None],(len(half),n))
    tar=per_ray(src,halfs,2); j=per_ray(src,halfs[::2],1)
    base=old.oval(s,n); mult=old.spectral(n)
    V=np.zeros((n,3)); V[:,2]=1
    st=np.stack((np.zeros_like(V),V))
    rows_x=[]; rows_v=[]
    stop=None; cut=None; accepted=0; vals=[]; lastrec=None; crossed=[]; seen=set()
    def rhs(y,idx):
        _,_,norm,_,k=an.field(y,base,mult,tar[idx],half[idx])
        return np.stack((y[1],k[:,None]*norm))
    for i,r in enumerate(rr):
        try:
            if i:
                di=r-rr[i-1]; ix=2*i-2
                a=rhs(st,ix); b=rhs(st+di*a/2,ix+1)
                c=rhs(st+di*b/2,ix+1); d=rhs(st+di*c,ix+2)
                proposal=st+di*(a+2*b+2*c+d)/6
            else:
                proposal=st
            xu,vu,norm,Lc,k=an.field(proposal,base,mult,tar[2*i],r)
            vel=proposal[1]
            E,F,G=old.dot(xu,xu),old.dot(xu,vel),old.dot(vel,vel)
            aa,bb,cc=E/j[i]**2-1,F/j[i],G-1
            err=(abs(aa+cc)+np.hypot(aa-cc,2*bb))/2
            if not np.all(np.isfinite(err)) or err.max()>old.GRAM_GUARD:
                raise old.Guard('relative_Gram_guard',r,float(err.max()))
            mixed=old.dot(norm,vu); det=E*G-F**2
            tr=(G*Lc-2*F*mixed+E*k)/det
            K=(Lc*k-mixed**2)/det
            kap=(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*K)))/2
        except old.Guard as exc:
            stop=dict(reason=exc.reason,attempted_r=exc.z,value=exc.value if np.isfinite(exc.value) else None)
            break
        st=proposal; accepted=i
        xyz=base[0]+st[0]
        rows_x.append(xyz.copy()); rows_v.append(st[1].copy())
        if i==steps1:
            cut=np.stack((xyz.copy(),st[1].copy(),(k[:,None]*norm).copy()))
        im=int(np.argmax(kap))
        rec=dict(r=float(r),gram=float(err.max()),min_signed_L=float((-Lc).min()),
                 curvature=float(kap[im]),angle=im*2*np.pi/n)
        for label,bound in [('R',1/R),('Dupper',1/.229),('Dlower',5.)]:
            if label not in seen and kap[im]>bound:
                seen.add(label); crossed.append([label,dict(rec)])
        if i in (0,steps1,steps) or i%max(1,steps//16)==0:
            vals.append(rec)
        lastrec=rec
    return cut,(rr[:len(rows_x)],np.array(rows_x),np.array(rows_v)),dict(s=s,n=n,steps=steps,accepted=accepted,last=lastrec,
                   reached_all_ring_labels=bool(rr[accepted]>=np.max(src['re'])),
                   first_curvature=crossed,anchors=vals,stop=stop)


def polar(src,eta,phase,displacement):
    """Position, incoming normal-geodesic velocity and its acceleration at r_hit(u)."""
    th=src['th']+phase
    sd,cd=np.sin(D),np.cos(D)
    v=np.arcsin(sd*np.sin(th)); cv=np.cos(v)
    ph=np.arctan2(sd*np.cos(th),cd)
    av=ph/eta; cvv=np.cos(av); svv=np.sin(av)
    zp=np.sqrt(1-eta**2*np.sin(v)**2)
    loc=np.stack((eta*cv*cvv,eta*cv*svv,ellipeinc(v,eta**2)),axis=1)
    Yv=np.stack((-eta*np.sin(v)*cvv,-eta*np.sin(v)*svv,zp),axis=1)
    Yp=np.stack((-cv*svv,cv*cvv,np.zeros_like(v)),axis=1)
    normal=np.stack((zp*cvv,zp*svv,eta*np.sin(v)),axis=1)
    c=src['c']; co=np.sqrt(1-(c/sd)**2)
    ev=-co*cd*np.sin(th)/cv+c*np.cos(th)/(sd*cv)
    ep=-co*np.cos(th)/cv**2-c*cd*np.sin(th)/(sd*cv**2)
    kn=-(eta*cv/zp)*ev**2-(zp*cv/eta)*ep**2
    vel=ev[:,None]*Yv+ep[:,None]*Yp
    def world(A):
        horiz=A[:,[1,2]]
        mat=np.array([[np.cos(phase),-np.sin(phase)],[np.sin(phase),np.cos(phase)]])
        # row-vector multiplication by R(+phase) implements world R(-phase)
        return np.column_stack((horiz@mat,A[:,0]))
    X=world(loc)
    X[:,2]+=src['pole']-eta+displacement
    return np.stack((X,world(vel),world(kn[:,None]*normal)))


def poly_basis(x):
    # columns: P, dP/dxi and d²P/dxi² for each unit endpoint jet
    co=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
                 [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]],float)
    coef=np.polynomial.polynomial
    return [np.stack([coef.polyval(x,coef.polyder(row,m=d)) for row in co],axis=1)
            for d in range(3)]

def angular(values,order=1):
    n=values.shape[1]
    k=old.spectral(n)[order-1][:,0]
    shape=(1,len(k))+(1,)*(values.ndim-2)
    return np.fft.irfft(np.fft.rfft(values,axis=1)*k.reshape(shape),n=n,axis=1)


def bridge_chart(src,cuts,count):
    u=src['u']; n=len(u)
    x=(1-np.cos(np.linspace(0,np.pi,count)))/2
    delta=src['hit']-CUT
    rs=CUT+x[:,None]*delta
    truth=np.stack([per_ray(src,rs,0,d) for d in range(3)])
    j=per_ray(src,rs,1)
    c,s=np.cos(u),np.sin(u)
    radial=np.stack((c,s,np.zeros(n)),axis=1)
    tangent=np.stack((-s,c,np.zeros(n)),axis=1)
    vert=np.zeros_like(radial); vert[:,2]=1
    c2=np.cos(2*u)[:,None]; c4=np.cos(4*u)[:,None]
    fields=np.stack([radial,c2*radial,c4*radial,np.sin(2*u)[:,None]*tangent,
                     vert,c2*vert,c2*radial,c2*vert])
    # Bubble and its first two derivatives vanish at both material ends.
    primitive=np.polynomial.Polynomial([0.,1.])**3*np.polynomial.Polynomial([1.,-1.])**3*64
    odd=primitive*np.polynomial.Polynomial([-1.,2.])
    bubble=[np.stack([fn.deriv(d)(x) for fn in [primitive]*6+[odd]*2],axis=1)
            for d in range(3)]
    equal0=polar(src,1.,0.,0.)
    equal1=polar(src,1.,.53,0.)
    source_report=dict(polar_identity=[magnitude(a-b) for a,b in zip(equal0,truth[:,-1])],
                       polar_identity_phase=[magnitude(a-b) for a,b in zip(equal1,truth[:,-1])],
                       r_hit_range=[float(src['hit'].min()),float(src['hit'].max())],
                       r_far_ring_range=[float(src['re'].min()),float(src['re'].max())],
                       theta_minus_u=magnitude((src['th']-u)[:,None]),
                       clairaut_abs=float(abs(src['c']).max()),source_fan_min=src['min_j'],
                       straight_length=src['S'],pole_height=src['pole'])
    return dict(src=src,cuts=cuts,x=x,delta=delta,delta_u=angular(delta[None,:])[0],
                truth=truth,j=j,H=poly_basis(x),fields=fields,bubble=bubble,report=source_report)


def trial(chart,time_shape,parameters,derivatives=2):
    q,phase,height=parameters[:3]; weights=parameters[3:]*time_shape
    src=chart['src']; delta=chart['delta']; tr=chart['truth']; cuts=chart['cuts']
    endpoint=polar(src,1-q*time_shape,phase,height*time_shape)
    # Matching is to the two actual traces at their real material locations.
    left=cuts[time_shape]-tr[:,0]
    right=endpoint-tr[:,-1]
    scale=np.stack((np.ones_like(delta),delta,delta**2))[:,:,None]
    data=np.concatenate((left*scale,right*scale))
    xyz=[]
    for d in range(derivatives+1):
        lift=np.einsum('xb,buc->xuc',chart['H'][d],data,optimize=True)
        free=np.einsum('xb,b,buc->xuc',chart['bubble'][d],weights,chart['fields'],optimize=True)
        xyz.append(tr[d]+(lift+free)/delta[None,:,None]**d)
    return xyz,endpoint


def gram(chart,X,V):
    xi=chart['x']; j=chart['j']
    Xu=angular(X)
    U=Xu-V*(xi[:,None]*chart['delta_u'])[:,:,None]
    dot=lambda a,b: np.sum(a*b,axis=-1)
    E=dot(U,U)/j**2-1; F=dot(U,V)/j; G=dot(V,V)-1
    return np.stack((E,F,G)),Xu


def metrics(chart,s,pars,include_pairs):
    (X,V,A),target=trial(chart,s,pars)
    efg,Xu=gram(chart,X,V)
    E,F,G=efg
    gramerr=(np.abs(E+G)+np.hypot(E-G,2*F))/2
    ix,iu=np.unravel_index(np.argmax(gramerr),gramerr.shape)
    delta=chart['delta']
    Xx=V*delta[None,:,None]
    raw=np.cross(Xu,Xx)
    normsize=np.linalg.norm(raw,axis=2)
    eps=1e-14
    N=raw/np.maximum(normsize,eps)[:,:,None]
    spu=lambda a,b: np.sum(a*b,axis=2)
    e,f,g=spu(Xu,Xu),spu(Xu,Xx),spu(Xx,Xx)
    l,m,nn=spu(N,angular(X,2)),spu(N,angular(Xx)),spu(N,A*delta[None,:,None]**2)
    det=normsize**2
    valid=normsize>eps
    mat_tr=(g*l-2*f*m+e*nn)/np.maximum(det,eps**2)
    mat_det=(l*nn-m*m)/np.maximum(det,eps**2)
    kap=(abs(mat_tr)+np.sqrt(np.maximum(0,mat_tr**2-4*mat_det)))/2
    src=chart['src']; x=chart['x']
    result=dict(s=float(s),gram_op=float(gramerr.max()),gram_rms=float(np.sqrt(np.mean(gramerr**2))),
                gram_max_absolute=[float(abs(a).max()) for a in efg],maximum_at_xi_u=[float(x[ix]),float(src['u'][iu])],
                min_area_density=float(normsize.min()),rank_at_every_sample=bool(valid.all()),
                curvature_max=float(np.max(kap)) if valid.all() else None,
                left_jet_error=[magnitude(a[0]-b) for a,b in zip((X,V,A),chart['cuts'][s])],
                right_jet_error=[magnitude(a[-1]-b) for a,b in zip((X,V,A),target)],
                correction_from_source=[magnitude(a-b) for a,b in zip((X,V,A),chart['truth'])])
    if include_pairs and valid.all():
        # All retained vectors are values at actual nodes. Include both opposite
        # caps and the two waist boundaries, without counting coincident seams twice.
        # secants requires equally spaced nodes for the reported partner labels.
        stride=math.gcd(len(src['u']),max(1,len(src['u'])//80)); ids=np.arange(0,len(src['u']),stride)
        rows=[]
        ring=old.oval(s,len(src['u']))
        for sign in (1.,-1.):
            sym=np.array([1.,1.,sign])
            rows.append([sign*.00001,ring[0][ids]*sym,ring[3][ids]*sym])
            for i in np.unique(np.linspace(0,len(x)-1,min(11,len(x))).round().astype(int)):
                rows.append([float(sign*(.01+x[i])),X[i,ids]*sym,N[i,ids]*sym])
        result['sample_chords_both_caps_and_waist']=old.secants(rows)
    return result


# All times share the same three polar/motion parameters and eight bridge
# coefficients. Only time zero has zero displacement independently of parameters.
START=np.array([.24,0.,-.09]+[0.]*8)
LOW=np.array([.02,-np.pi/2,-.65]+[-.8]*8)
HIGH=np.array([.5,np.pi/2,.5]+[.8]*8)


def fit(chart,limit):
    stride=max(1,len(chart['src']['u'])//80)
    index=np.linspace(0,len(chart['x'])-1,min(len(chart['x']),25)).round().astype(int)
    def residual(p):
        blocks=[]
        for s in KNOTS[1:]:
            (X,V),_=trial(chart,s,p,derivatives=1)
            vals,_=gram(chart,X,V)
            vals=vals[:,index,::stride].copy()
            vals[1]*=np.sqrt(2)
            blocks.append(vals.ravel())
        return np.concatenate(blocks)
    first=residual(START)
    result=least_squares(residual,START,bounds=(LOW,HIGH),max_nfev=limit,
                         ftol=3e-8,xtol=3e-8,gtol=3e-8,x_scale='jac')
    return result.x,dict(evaluations=int(result.nfev),termination=result.message,
                       initial_rms=float(np.sqrt(np.mean(first**2))),
                       final_rms=float(np.sqrt(np.mean(result.fun**2))),
                       optimality=float(result.optimality),cost=float(result.cost),
                       angular_stride=stride,radial_nodes=len(index))

def forward_at(table,r):
    """Cubic Hermite interpolation of an accepted forward shot, only in range."""
    rr,xx,vv=table
    if len(rr)<2 or r.min()<rr[0]-2e-12 or r.max()>rr[-1]+2e-12:
        return None
    i=np.clip(np.searchsorted(rr,r,side='right')-1,0,len(rr)-2)
    u=np.arange(len(i)); h=(rr[i+1]-rr[i])[:,None]
    t=np.clip((r-rr[i])[:,None]/h,0,1)
    x0,x1,v0,v1=xx[i,u],xx[i+1,u],vv[i,u],vv[i+1,u]
    lift=(3-2*t)*t*t*(x1-x0)+h*t*(1-t)*((1-t)*v0-t*v1)
    du=6*t*(1-t)*(x1-x0)/h+(1-t)*(1-3*t)*v0+t*(3*t-2)*v1
    return x0+lift,du


def reverse(src,s,pars,forward,steps):
    """An independent inward shot from the true oblique polar edge.

    With t=r-h(u), in the shifted material chart one has E=j²+h'²,
    F=h', G=1. Twice differentiating E/2 in t gives exactly the same
    Cartesian formula with partial-u at fixed t. This is not an equal-r cap.
    March t downwards. Compare independent positions/velocities at common
    physical labels whenever the complete reverse latitude enters the forward shot.
    """
    n=len(src['u'])
    q,phase,height=pars[:3]; pole=polar(src,1-q*s,phase,height*s)
    x0,v0,a0=pole
    base=(x0,angular(x0[None,:,:])[0],angular(x0[None,:,:],2)[0])
    mult=old.spectral(n); slope=angular(src['hit'][None,:])[0]
    last_b=float(np.max(src['hit'])-CUT)
    nstep=math.ceil(steps*last_b/OUT); db=last_b/nstep
    b=np.arange(nstep+1)*db
    half=np.arange(2*nstep+1)*(db/2)
    rs=src['hit'][None,:]-half[:,None]
    if rs.min()<0:
        raise ValueError('reverse chart leaves actual source')
    target=per_ray(src,rs,2); jac=per_ray(src,rs[::2],1)
    st=np.stack((np.zeros_like(x0),v0)); accepted=0; stop=None
    last=None; touch=None; best=None; cross=[]; seen=set(); initial_kn=None
    def rhs(y,k):
        _,_,norm,_,kn=an.field(y,base,mult,target[k],-half[k])
        return np.stack((-y[1],-kn[:,None]*norm))
    for i,bi in enumerate(b):
        try:
            if i:
                k=2*i-2
                aa=rhs(st,k); bb=rhs(st+db*aa/2,k+1)
                cc=rhs(st+db*bb/2,k+1); dd=rhs(st+db*cc,k+2)
                new=st+db*(aa+2*bb+2*cc+dd)/6
            else:
                new=st
            xu,vu,N,Lc,kn=an.field(new,base,mult,target[2*i],-bi)
            V=new[1]; U=xu-slope[:,None]*V
            e,f,g=old.dot(U,U)/jac[i]**2-1,old.dot(U,V)/jac[i],old.dot(V,V)-1
            err=(abs(e+g)+np.hypot(e-g,2*f))/2
            if not np.all(np.isfinite(err)) or err.max()>old.GRAM_GUARD:
                raise old.Guard('reverse_relative_Gram_guard',-bi,float(err.max()))
            E,F,G=old.dot(xu,xu),old.dot(xu,V),old.dot(V,V)
            M=old.dot(N,vu); det=E*G-F**2
            tr=(G*Lc-2*F*M+E*kn)/det
            kg=(Lc*kn-M*M)/det
            kap=(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*kg)))/2
        except old.Guard as exc:
            stop=dict(reason=exc.reason,attempted_back_distance=-exc.z,
                      value=exc.value if np.isfinite(exc.value) else None)
            break
        if i==0:
            initial_kn=magnitude(kn[:,None]*N-a0)
        st=new; accepted=i
        r=rs[2*i]; X=x0+st[0]
        last=dict(back_distance=float(bi),fermi_r=[float(r.min()),float(r.max())],
                  gram=float(err.max()),curvature=float(kap.max()),min_signed_L=float(np.min(-Lc)))
        for label,bound in [('R',1/R),('Dupper',1/.229),('Dlower',5.)]:
            if label not in seen and kap.max()>bound:
                seen.add(label); cross.append([label,dict(last)])
        pair=forward_at(forward,r)
        if pair is not None and (touch is None or i%max(1,nstep//80)==0 or i==nstep):
            rec=dict(back_distance=float(bi),fermi_r=[float(r.min()),float(r.max())],
                     position=magnitude(X-pair[0]),velocity=magnitude(V-pair[1]))
            if touch is None: touch=rec
            if best is None or rec['position']+rec['velocity']<best['position']+best['velocity']:
                best=rec
    r=src['hit']-b[accepted]
    source_check=None
    if s==0:
        source_check=[magnitude(st[0]+x0-per_ray(src,r[None,:],0)[0]),
                      magnitude(st[1]-per_ray(src,r[None,:],0,1)[0])]
    return dict(s=float(s),last=last,accepted=accepted,steps=nstep,stop=stop,
                reached_requested_back_distance=(accepted==nstep),initial_acceleration_error=initial_kn,
                first_curvature=cross,first_all_label_overlap=touch,best_sampled_overlap=best,
                remaining_gap_max=float(np.max(np.maximum(r-forward[0][-1],0))),
                remaining_gap_min=float(np.min(np.maximum(r-forward[0][-1],0))),
                reference_end_errors_if_zero=source_check), (r,st[0]+x0,st[1])


def planned_levels(value):
    levels=[tuple(map(int,part.split(':'))) for part in value.split(',')]
    if any(len(a)!=3 or a[0]<96 or a[1]<128 or a[2]<9 or a[0]%2 for a in levels):
        raise argparse.ArgumentTypeError('use angular:forward_steps:bridge_nodes; even angular>=96, steps>=128, nodes>=9')
    return levels


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--levels',type=planned_levels,default=planned_levels('224:768:33,320:1152:49'))
    ap.add_argument('--fit-evals',type=int,default=32)
    ap.add_argument('--output',default='r938_two_sided_polar.json')
    ap.add_argument('--checkpoint-dir',default='r938_two_sided_states')
    args=ap.parse_args()
    if args.fit_evals<1: ap.error('--fit-evals must be positive')
    checkpoint=Path(args.checkpoint_dir); checkpoint.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns(); pars=None
    result=dict(inputs={'ring':'R=.235,L=.47,B=.018,amplitude=.35,w=.02+.98*cos(phi)^96',
                 'polar_disk':[D,DSTAR,RF,EPS],'forward_cut':CUT,'forward_end':OUT,
                 'train_times':KNOTS.tolist(),'validation_times':TESTS.tolist(),
                 'trial':'same q,phase,vertical shift and eight vector bubble coefficients for all times; fit on first level furnishing all traces then freeze',
                 'coefficients':['q','phase','vertical','radial0','radial2','radial4','tangent2','vertical0','vertical2','odd_radial2','odd_vertical2']},
                files={},levels=[],interpretation='Floating samples. Exact source and polar fan are analytic. A large metric defect, focal violation, failed shot, or open overlap is not a cap solution.')
    for name in (__file__,an.__file__,old.__file__):
        result['files'][Path(name).name]=hashlib.sha256(Path(name).read_bytes()).hexdigest()
    times=sorted(set(KNOTS.tolist()+TESTS.tolist()))
    for n,steps,count in args.levels:
        level_start=time.perf_counter_ns()
        radial=max(192,steps//3)
        src=source_geometry(n,radial)
        info=dict(n=n,steps=steps,bridge_nodes=count,reference_z_intervals=radial,
                  source_ivp_evals=src['rhs'],outer=[],reverse=[],trial=[])
        cuts={}; fwd={}; saved=dict(u=src['u'],hit=src['hit'],theta_hit=src['th'],ring_exit=src['re'])
        for s in times:
            cut,forward,rep=outer(src,s,n,steps)
            info['outer'].append(rep); fwd[s]=forward
            key='s'+str(round(s*1000))
            if cut is not None: cuts[s]=cut; saved[key+'_cut_XVA']=cut
            rr,xx,vv=forward
            saved[key+'_outer_last_XV']=np.stack((xx[-1],vv[-1])); saved[key+'_outer_last_r']=rr[-1]
            if s==0:
                fixed=np.full((1,n),rr[-1])
                rep['source_last_errors']=[magnitude(xx[-1]-per_ray(src,fixed,0)[0]),
                                           magnitude(vv[-1]-per_ray(src,fixed,0,1)[0])]
        if len(cuts)==len(times):
            chart=bridge_chart(src,cuts,count); info['source']=chart['report']
            if pars is None: pars,info['least_squares']=fit(chart,args.fit_evals)
            for s in times:
                rep=metrics(chart,s,pars,include_pairs=(s in KNOTS))
                rep['gram_before_fitting']=metrics(chart,s,START,False)['gram_op']
                info['trial'].append(rep)
            info['fixed_parameters']=pars.tolist()
        else:
            info['bridge_skipped_missing_genuine_cut_times']=[s for s in times if s not in cuts]
        # Reverse shooting remains meaningful independently of global fit success.
        pp=START if pars is None else pars
        for s in sorted(set(KNOTS.tolist()+[.02])):
            rep,values=reverse(src,float(s),pp,fwd[s],steps)
            info['reverse'].append(rep)
            key='s'+str(round(s*1000))
            saved[key+'_reverse_last_r']=values[0]
            saved[key+'_reverse_last_XV']=np.stack(values[1:])
        name=checkpoint/f'physical_r938_n{n}_m{steps}_x{count}.npz'
        np.savez_compressed(name,**saved)
        info['state_file']=dict(name=name.name,bytes=name.stat().st_size,
                               sha256=hashlib.sha256(name.read_bytes()).hexdigest())
        info['elapsed_ns']=time.perf_counter_ns()-level_start
        result['levels'].append(info)
        result['total_elapsed_ns']=time.perf_counter_ns()-start
        Path(args.output).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
        print(json.dumps({'n':n,'elapsed_ns':info['elapsed_ns'],'cut_count':len(cuts),
              's1_outer':info['outer'][-1]['last'],'s1_reverse':info['reverse'][-1]['last'],
              's1_bridge_weighted_gram':info['trial'][-1]['gram_op'] if info['trial'] else None}),flush=True)


if __name__=='__main__':
    main()

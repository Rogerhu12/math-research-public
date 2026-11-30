"""A resolved C² correction of the registered positive axis with all original material switches."""
from functools import lru_cache
import json
from math import factorial
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly,PchipInterpolator
import r938_lifted_ray_axis_and_correctly_oriented_material_arrays as broad
import r938_integrated_polar_codazzi_with_two_endpoint_moments as single
from r938_registered_darboux_shooting_and_true_enneper_frames import EPS,L,SCALE,hard,gram_radius
from r938_same_control_ray_across_resolved_metric_collars import guard_points,operands


def source_base(x):
    """Only mode two of the original base is needed on the registered axis."""
    x=np.asarray(x);s=np.unique(np.r_[0.,x,EPS,2*EPS,EPS+.065,
              L-EPS-.065,L-2*EPS,L-EPS,L,np.linspace(0,L,95)])
    gx,w=np.polynomial.legendre.leggauss(12)
    half=np.diff(s)/2;p=s[:-1,None]+half[:,None]*(1+gx);ww=half[:,None]*w
    D,U,_,_=gram_radius(p.ravel());D=D.reshape(p.shape);U=U.reshape(p.shape)
    def prefix(z):return np.r_[0.,np.cumsum((ww*z).sum(axis=1))]
    hs=np.r_[np.cumsum((ww/D**2).sum(axis=1)[::-1])[::-1],0.]
    h=(s[1:,None]-p)/2;xx=p[:,:,None]+h[:,:,None]*(1+gx)
    dd=gram_radius(xx.ravel())[0].reshape(xx.shape)
    H=hs[1:,None]+h*(w/dd**2).sum(axis=2)
    dn,un,_,_=gram_radius(s);g=single.smooth((p-EPS)/.065)*single.smooth((L-p-EPS)/.065)
    bn=single.base_k(s)/2;bp=single.base_k(p)/2
    v=U/D-4*H;mu=np.sum(ww*g*v)/np.sum(ww*g);sig=np.sqrt(np.sum(ww*g*(v-mu)**2)/np.sum(ww*g))
    I=(dn[-1]**2*bn[-1]-dn[0]**2*bn[0])/2
    J=-dn[-1]*bn[-1]+dn[0]*bn[0]+2*dn[0]**2*bn[0]*hs[0]
    ac=(I-np.sum(ww*D*bp))/np.sum(ww*g)
    bc=((J-np.sum(ww*D*v*bp))/np.sum(ww*g)-mu*ac)/sig
    k=bp+g/D*(ac+(v-mu)/sig*bc)
    gn=single.smooth((s-EPS)/.065)*single.smooth((L-s-EPS)/.065)
    kn=bn+gn/dn*(ac+(un/dn-4*hs-mu)/sig*bc)
    ia=prefix(D*k);ja=prefix(D*v*k)
    an=(ja+4*hs*ia-dn[0]*bn[0]-2*dn[0]**2*bn[0]*(hs[0]-hs))/dn
    idx=np.searchsorted(s,x);v=np.stack((-2*kn[idx],np.zeros(len(x)),-2*an[idx]),axis=1)
    return v+broad.profiles(x,22)[0]@broad.anchor()[0]


def remainder(x,q):
    x=np.asarray(x);k,o,_,p,b=operands(q,x)
    target=np.column_stack((k,o,p+b-k))
    delta=target-source_base(x)
    hard_ix=(x<=EPS)|(x>=L-EPS)
    delta[hard_ix]=0.
    return delta


@lru_cache(maxsize=1)
def correction():
    data=json.loads(Path('selected-actual-ray.json').read_bytes());q=np.asarray(data['q'])
    raw=np.r_[guard_points(data['located_K_zeros']),np.linspace(0,L,67),broad.knots(22)*L,
              np.linspace(EPS,2*EPS,17),np.linspace(L-2*EPS,L-EPS,17),
              EPS+.065,L-EPS-.065]
    x=np.unique(raw[(raw>=EPS)&(raw<=L-EPS)])
    x=x[np.r_[True,np.diff(x)>8*np.finfo(float).eps]]
    original=x.copy();history=[];fractions=np.array([.137,.371,.639,.863])
    for level in range(9):
        y=remainder(x,q);sl=PchipInterpolator(x,y,axis=0)(x,1)
        sl[[0,-1]]=0.;zero=np.zeros(3)
        # A common value, slope and zero second derivative at every knot give a bounded shape-preserving C² field.
        h=BPoly.from_derivatives(x,[[a,b,zero] for a,b in zip(y,sl,strict=True)])
        test=x[:-1,None]+np.diff(x)[:,None]*fractions
        truth=remainder(test.ravel(),q).reshape(len(x)-1,len(fractions),3)
        err=abs(h(test)-truth);peak=np.max(err,axis=(0,1))
        history.append(dict(knots=len(x),max_component_errors=peak.tolist()))
        bad=np.flatnonzero(np.max(err,axis=(1,2))>1.e-3)
        if not len(bad) or len(x)>=340 or level==8:break
        bad=bad[np.argsort(-np.max(err[bad],axis=(1,2)))[:340-len(x)]]
        mid=(x[bad]+x[bad+1])/2
        add=mid[(mid>x[bad])&(mid<x[bad+1])]
        if not len(add):break
        x=np.unique(np.r_[x,add])
    check=x[:-1,None]+np.diff(x)[:,None]*np.array([.2113248654051871,.5,.7886751345948129])
    val=remainder(check.ravel(),q);debit=abs(h(check.ravel())-val)
    # Freeze angular scale from the fitted radial derivatives. The measured spike and its location stay in the return.
    wide=x[:-1,None]+np.diff(x)[:,None]*np.array([.17,.38,.61,.83])
    z=wide.ravel();v=h(z);d=h(z,1);dd=h(z,2);D,U,A,_=gram_radius(z)
    f1=2*U*v[:,1]+D*d[:,1]
    v0=U*(v[:,2]-v[:,0])+D*d[:,2]
    f2=2*U*v0+D*(A*(v[:,2]-v[:,0])+U*(2*d[:,2]-d[:,0])+D*dd[:,2])
    width1=1./max(10.,float(np.max(abs(f1))))
    width2=1./max(10.,float(np.sqrt(np.max(abs(f2)))))
    width=min(width1,width2)
    if not np.isfinite(width) or width<=0:raise ArithmeticError('nonfinite physical axial transition')
    rep=dict(q_sha=data['q_sha'],original_switches=original.tolist(),knots=x.tolist(),refinement=history,
          independent_axial_reconstruction=np.max(debit,axis=0).tolist(),angular_width=width,first_and_second_widths=[width1,width2],
          measured_radial_angular_source_peaks=[float(np.max(abs(f1))),float(np.max(abs(f2)))])
    return x,h,width,rep


def radial(s):
    x=np.asarray(s);h=correction()[1];use=(x>EPS)&(x<L-EPS)
    rec=[np.zeros(x.shape+(3,)) for j in range(3)]
    for j in range(3):rec[j][use]=h(x[use],j)
    (b,o,a),(bs,os,as_),(bss,oss,ass)=map(lambda v:v.T,rec)
    D,U,Dss,_=gram_radius(x);v=U*(a-b)+D*as_
    f=D**2*o;p=D**2*v
    k1=2*U*o+D*os;k2=2*U*v+D*(Dss*(a-b)+U*(2*as_-bs)+D*ass)
    return D,U,Dss,b,o,a,f,p,k1,k2


def angle_jets(phi,widths):
    y=np.asarray(phi)-np.pi/2;n=6
    # 2*sin(y/2)^2 preserves the small positive angular scale.
    c=np.stack([np.cos(y+j*np.pi/2)/factorial(j) for j in range(n+1)])
    si=np.stack([np.sin(y+j*np.pi/2)/factorial(j) for j in range(n+1)])
    z=-c;z[0]=2*np.sin(y/2)**2
    center=(y==0.)
    if np.any(center):
        for j in range(n+1):
            si[j,center]=(0,1,0,-1)[j%4]/factorial(j)
            z[j,center]=(0 if j==0 else -((1,0,-1,0)[j%4]))/factorial(j)
    def window(width):
        h=z/width**2;win=np.zeros_like(z);win[0]=np.exp(-h[0])
        for k in range(1,n+1):win[k]=-sum(j*h[j]*win[k-j] for j in range(1,k+1))/k
        return win
    wa,wb=[window(v) for v in widths]
    def mul(a,b):return np.stack([sum(a[j]*b[k-j] for j in range(k+1)) for k in range(n+1)])
    one=np.zeros_like(z);one[0]=1.
    vals=[one,mul(si,wa),mul(z,wb),
          mul(mul(mul(si,si),si),wa)/6,mul(mul(z,z),wb)/6]
    return np.stack(vals)*np.array([factorial(j) for j in range(n+1)])[None,:,None]


@lru_cache(maxsize=5)
def transfers(edges):
    en=np.asarray(edges);s=np.unique(np.r_[en,(en[:-1]+en[1:])/2])
    x=np.unique(np.r_[s,correction()[0]]);gx,w=np.polynomial.legendre.leggauss(12)
    dt=np.diff(x)/2;points=x[:-1,None]+dt[:,None]*(1+gx);ww=dt[:,None]*w
    r=points.ravel();D,U,Dss,b,o,a,f,p,k1,k2=radial(r)
    ds,us,_,bs,os,aa,fs,ps,k1s,k2s=radial(x);alp=U/D;ap=Dss/D-alp**2
    H=np.r_[np.cumsum((ww/D.reshape(ww.shape)**2).sum(axis=1)[::-1])[::-1],0.]
    part=(x[1:,None]-points)/2;z=points[:,:,None]+part[:,:,None]*(1+gx)
    ht=(H[1:,None]+part*(w/gram_radius(z.ravel())[0].reshape(z.shape)**2).sum(axis=2)).ravel()
    def integ(y):
        y=np.asarray(y).reshape(len(x)-1,len(gx),-1)
        return np.vstack((np.zeros((1,y.shape[-1])),(ww[:,:,None]*y).sum(axis=1).cumsum(axis=0)))
    ub=integ(U*b)[:,0]
    K=np.column_stack((bs,k1s,k2s))
    I=np.column_stack((integ(D*b)[:,0],fs,ps))
    J=np.column_stack((ub,us/ds*fs-integ(ap*f)[:,0],us/ds*ps-integ(ap*p)[:,0]))
    E=np.column_stack((integ(D*ht*b)[:,0]-H*I[:,0],integ(o)[:,0],ds*aa-ub))
    # Cumulative columns of the three compact radial moment duals.
    F=np.column_stack((D,U,D*ht));Fn=np.column_stack((ds,us,ds*H))
    def window(z):return broad.turn((z-.09)/.12)[0]*broad.turn((L-.09-z)/.12)[0]
    basis=window(r)[:,None]*F;mat=(F.T*ww.ravel())@basis
    dual=np.linalg.solve(mat.T,basis.T).T;duals=np.linalg.solve(mat.T,(window(x)[:,None]*Fn).T).T
    di=integ(D[:,None]*dual);dj=integ(U[:,None]*dual);de=integ((D*ht)[:,None]*dual)-H[:,None]*di
    j=np.searchsorted(x,s)
    return s,ds[j],K[j],I[j],J[j],E[j],duals[j],di[j],dj[j],de[j]


def evaluation(edges,phi,ord):
    s,D,K,I,J,E,dual,di,dj,de=transfers(edges);widths=correction()[3]['first_and_second_widths']
    g=angle_jets(phi,widths);cen=angle_jets([broad.ANGLE],widths)[:,:,0]
    jj=J[-1];ee=E[-1];ii=I[-1]
    s1=-(jj@cen[:3,1]+ee@cen[:3,3]);s2=-(jj@cen[:3,2]+ee@cen[:3,4])
    def moments(j):
        ri=-(ii@g[:3,j])
        if j==0:ri+=ii@cen[:3,0]
        rb=s1*g[3,j]+s2*g[4,j]
        rj=-(jj@g[:3,j]+ee@g[:3,j+2]+s1*g[3,j+2]+s2*g[4,j+2])
        vals=np.stack((ri,rj,rb))
        if j<=2:vals[:,np.asarray(phi)==broad.ANGLE]=0.
        return vals
    z0=moments(ord);z1=moments(ord+1)
    # Only the H correction needs the (ord+2) derivative; J never needs a sixth-plus-two derivative.
    j=ord+2
    z2=moments(j)
    k=K@g[:3,ord]+dual@z0
    w=(I@g[:3,ord+1]+di@z1)/D[:,None]**2
    a=(J@g[:3,ord]+E@g[:3,ord+2]+dj@z0+de@z2)/D[:,None]
    return np.stack((k,w,a))

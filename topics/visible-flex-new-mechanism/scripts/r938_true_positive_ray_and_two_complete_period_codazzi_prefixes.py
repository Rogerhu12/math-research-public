"""The actual measured positive ray, pointwise Gauss, and the two complete-period Codazzi integrals."""
from collections import OrderedDict
from functools import lru_cache
from math import comb,factorial
from pathlib import Path
import hashlib
import json
import numpy as np
from r938_same_control_ray_across_resolved_metric_collars import law,guard_points,N,KNOT
from r938_refine_real_positive_darboux_ray_and_relative_pose import inputs
from r938_registered_darboux_shooting_and_true_enneper_frames import L,EPS,LIMIT,SCALE,hard,gram_radius,hat
from r938_periodic_darboux_whole_first_bridge_and_physical_six import hard_derivatives,blend,basis
import r938_integrated_polar_codazzi_with_two_endpoint_moments as single
import r938_infinite_harmonic_curvatures_and_direct_cartesian_material_angles as angles

VERSION='R938-pointwise-Gauss-on-the-resolved-original-axis-and-two-periodic-Volterra-equations-v1'
LABELS=[('resolved_positive_axis',field,i,angular) for field in ('logit','turn') for i in range(6) for angular in (0,1,2)]


@lru_cache(maxsize=1)
def physical_source():
    doc=json.loads(Path('selected-actual-ray.json').read_bytes())
    q=np.asarray(doc['q'],dtype='<f8')
    if q.shape!=(32,) or hashlib.sha256(q.tobytes()).hexdigest()!=doc['q_sha']:
        raise ValueError('different measured axial control')
    return q,guard_points(doc['located_K_zeros'])


@lru_cache(maxsize=24)
def radial(sbytes):
    s=np.frombuffer(sbytes,dtype='<f8');q,_=physical_source();m=inputs(s,N,KNOT)
    K=law(s);D,U=gram_radius(s)[:2];floor=np.hypot(K,1.e-8)/LIMIT
    if not np.isfinite(floor).all() or np.any(floor>=LIMIT):raise ValueError('invalid principal interval')
    return D,U,K,floor,m.offset+m.W@q[:16],m.W@q[16:],basis(s,6)


def columns(x):return np.ascontiguousarray(x,dtype='<f8').tobytes()
def product(a,b):return angles.jproduct(a,b,np.multiply)


def angular_operands(s,phi,controls):
    D,U,K,floor,base,turn,rad=radial(columns(s))
    y=np.asarray(phi)[None,:]-np.pi/2
    def trig(z):
        return (np.stack((np.sin(z),np.cos(z),-np.sin(z)/2)),
                np.stack((np.cos(z),-np.sin(z),-np.cos(z)/2)))
    phase=(s/L)[:,None]
    sy,cy=trig(y);_,moving=trig(y-.3-.7*phase);one=np.zeros_like(cy);one[0]=1.
    zero=one-cy
    mix=product(zero,moving)
    k0,k1=(rad@a for a in controls.reshape(2,6,3))
    def add(c):
        return (c[:,0,None]*one+c[:,1,None]*(sy+.18*product(sy,mix))
                +c[:,2,None]*(zero+.21*mix))
    # All added terms and both radial jets vanish on the two actual hard collars.
    planted=rad.sum(axis=1)[:,None]
    logits=add(k0)+.035*planted*mix
    logits[0]+=base[:,None]
    th=add(k1)-.027*planted*mix
    th[0]+=np.pi-np.asarray(phi)[None,:]+turn[:,None];th[1]-=1.
    u=logits[0];positive=u.real>=0;v=np.empty_like(u);dv=np.empty_like(u)
    t=np.exp(-u[positive]);v[positive]=1/(1+t);dv[positive]=t/(1+t)**2
    t=np.exp(u[~positive]);v[~positive]=t/(1+t);dv[~positive]=t/(1+t)**2
    ell=np.stack((v,dv*logits[1],dv*(logits[2]+.5*(1-2*v)*logits[1]**2)))
    p=(LIMIT-floor[:,None])*ell;p[0]+=floor[:,None]
    b=np.empty_like(p);b[0]=K[:,None]/p[0];b[1]=-p[1]*b[0]/p[0]
    b[2]=-(p[1]*b[1]+p[2]*b[0])/p[0]
    c=np.cos(th[0]);h=np.sin(th[0])
    cs=np.stack((c,-h*th[1],-h*th[2]-.5*c*th[1]**2))
    sn=np.stack((h,c*th[1],c*th[2]-.5*h*th[1]**2))
    k=product(p,product(cs,cs))+product(b,product(sn,sn))
    a=product(p,product(sn,sn))+product(b,product(cs,cs))
    omega=product(p-b,product(sn,cs))
    for right,mask in ((False,s<=EPS),(True,s>=L-EPS)):
        if not np.any(mask):continue
        rr=hard(s[mask],right);am=2/((SCALE if right else 1.)*(1+rr*rr)**2)
        for i in range(3):
            c=2**i*np.cos(2*np.asarray(phi)+i*np.pi/2)/factorial(i)
            h=2**i*np.sin(2*np.asarray(phi)+i*np.pi/2)/factorial(i)
            k[i,mask]=am[:,None]*c;omega[i,mask]=-am[:,None]*h;a[i,mask]=-am[:,None]*c
    return np.stack((k,omega,a),axis=1)


def model_grid(nr,na):
    _,critical=physical_source()
    e=np.sort(np.r_[critical,np.linspace(0,L,nr+1),np.linspace(EPS,2*EPS,13),
                  np.linspace(L-2*EPS,L-EPS,13),np.arange(4)*L/3])
    e=e[np.r_[True,np.diff(e)>8*np.finfo(float).eps]]
    return e,2*np.pi*np.arange(na)/na


class Model:
    def __init__(self,nr,na):
        self.edges,self.phi=model_grid(nr,na);self.ds=np.diff(self.edges)
        self.s=(self.edges[1:]+self.edges[:-1])/2
        self.gauss=(self.s[:,None]+self.ds[:,None]*np.array([-1,1])*np.sqrt(3)/6).ravel()
        self.p0,self.f0=angles.lift.hard_state(0.,self.phi,False)
        self.p1,self.f1=angles.lift.hard_state(L,self.phi,True)


def screw(k,o,h):
    twist=np.stack((o,-k,np.zeros_like(k)),axis=-1)*h[None,:,None,None]
    S=hat(twist);SS=angles.jproduct(S,S);norm=(product(twist,twist)).sum(axis=-1)
    f,g,j=[angles.sine_jet(norm,i) for i in (1,2,3)]
    R=angles.scl(f,S,2)+angles.scl(g,SS,2);R[0]+=np.eye(3)
    v=angles.scl(g,S[...,0],1)+angles.scl(j,SS[...,0],1);v[0,...,0]+=1.
    return R,v*h[None,:,None,None]


def propagate(m,q,phi,full=True):
    phi=np.asarray(phi);e=m.edges;g=angular_operands(m.gauss,phi,q)
    edge=angular_operands(e,phi,q)
    D,U,K,*_=radial(columns(m.gauss));dn,un,kn,*_=radial(columns(e))
    obs1=D[:,None]*g[1,0];obs2=U[:,None]*g[0,0]+g[1,1]
    def prefix(a):
        a=a.reshape(len(m.ds),2,len(phi)).mean(axis=1)*m.ds[:,None]
        return np.concatenate([np.zeros_like(a[:1]),np.cumsum(a,axis=0)])
    w=dn[:,None]**2*edge[0,1];a=dn[:,None]*edge[0,2]
    c0=(w-w[:1]-prefix(obs1))/dn[:,None]**2
    c1=(a-a[:1]-prefix(obs2))/dn[:,None]
    gauss=edge[0,0]*edge[0,2]-edge[0,1]**2-kn[:,None]
    constraints=np.stack((c0,c1,gauss),axis=-1)
    ga=g.reshape(3,3,len(m.ds),2,len(phi));ca=.5+np.sqrt(3)/3;cb=1-ca
    left=ca*ga[:,:,:,0]+cb*ga[:,:,:,1];right=cb*ga[:,:,:,0]+ca*ga[:,:,:,1]
    if not full:
        def leading(z):return np.stack((z[0],np.zeros_like(z[0]),np.zeros_like(z[0])))
        left,right=leading(left),leading(right)
    r1,u1=screw(left[:,0],left[:,1],m.ds/2);r2,u2=screw(right[:,0],right[:,1],m.ds/2)
    R=angles.jproduct(r1,r2);V=u1+angles.mv(r1,u2)
    X,F=angles.hard_frame(0.,phi,False);xs=[X];fs=[F]
    for i,(lo,hi) in enumerate(zip(e[:-1],e[1:],strict=True)):
        r=R[:,i];v=V[:,i]
        if hi<=EPS or lo>=L-EPS:
            side=lo>=L-EPS;xa,fa=angles.hard_frame(lo,phi,side);xb,fb=angles.hard_frame(hi,phi,side)
            r=angles.jproduct(angles.trans(fa),fb);v=angles.mv(angles.trans(fa),xb-xa)
        X=X+angles.mv(F,v);F=angles.jproduct(F,r)
        if full:xs.append(X);fs.append(F)
    if not full:return X[0],F[0],constraints
    return np.stack(xs,axis=1),np.stack(fs,axis=1),constraints,edge


def cartesian_jets(m,q,phi):
    X,F,C,edge=propagate(m,q,phi)
    return closed_jets(m,phi,X,F,edge)


def closed_jets(m,phi,X,F,edge):
    xr,fr=angles.hard_frame(L,phi,True)
    Q=angles.jproduct(fr,angles.trans(F[:,-1]))[:,None]
    dr=angles.mv(Q,X-X[:,-1:])+xr[:,None]-X
    T=F[...,0];N=F[...,2];Ts=angles.scl(edge[:,0],N,1)
    dT=angles.mv(Q,T)-T;dTs=angles.mv(Q,Ts)-Ts
    w,wp,wpp=[x[None,:,None,None] for x in blend(m.edges)]
    out=np.stack((X+w*dr,T+wp*dr+w*dT,Ts+wpp*dr+2*wp*dT+w*dTs),axis=1)
    for i,t in enumerate(m.edges):
        if t<=EPS or t>=L-EPS:
            for j in range(3):out[j,:,i]=hard_derivatives(t,phi,t>=L-EPS,j)/factorial(j)
    return out


def registered_surface(m,q,s,p):
    s=np.asarray(s,float);p=np.asarray(p,float)
    if not np.isfinite(s).all() or not np.isfinite(p).all() or np.any((s< -5.e-14)|(s>L+5.e-14)):
        raise ValueError('invalid registered surface labels')
    s=np.clip(s,0,L);ix=np.clip(np.searchsorted(m.edges,s,side='right')-1,0,len(m.edges)-2)
    h=m.edges[ix+1]-m.edges[ix];u=(s-m.edges[ix])/h;hh=h[:,None,None];data=cartesian_jets(m,q,p)
    out=[]
    for j in range(3):
        v=data[j]*factorial(j);l,r=v[:,ix],v[:,ix+1]
        c=np.stack((l[0],l[0]+hh*l[1]/5,l[0]+2*hh*l[1]/5+hh**2*l[2]/20,
                   r[0]-2*hh*r[1]/5+hh**2*r[2]/20,r[0]-hh*r[1]/5,r[0]),axis=1);a=[]
        for d in range(3-j):
            n=5-d;w=np.stack([comb(n,i)*u**i*(1-u)**(n-i) for i in range(n+1)],axis=1)
            v=np.einsum('si,sipc->spc',w,c,optimize=True)
            for i in np.flatnonzero((s<=EPS)|(s>=L-EPS)):v[i]=hard_derivatives(s[i],p,s[i]>=L-EPS,j)[d]
            a.append(v)
            if d<2-j:c=n*np.diff(c,axis=1)/hh[:,None]
        out.append(a)
    return np.stack((out[0][0],out[0][1],out[1][0],out[0][2],out[1][1],out[2][0]))


class Atlas:
    def __init__(self,q,sign=1,nr=36,na=40):
        self.q=np.asarray(q,float).copy();self.model=m=Model(nr,na);self.edges=m.edges
        X,F,C,edge=propagate(m,self.q,m.phi)
        # The existing common physical screen takes the prefix sum of these first two rows.
        source=np.concatenate((np.diff(C[:,:,:2],axis=0)/m.ds[:,None,None],C[1:,:,2:3]),axis=2)
        self.raw=dict(q=self.q,phi=m.phi,radial=m.edges,raw_position=X[0],raw_frame=F[0],curvature_equations=source,
                      complete_prefix_codazzi_and_pointwise_gauss=C)
        offsets=np.linalg.norm(X[0,-1]-m.p1,axis=-1);twists=np.linalg.norm(F[0,-1]-m.f1,axis=(-1,-2))
        self.info=dict(maximum_volterra_residuals_and_gauss=np.max(abs(C),axis=(0,1)).tolist(),
              peak_raw_endpoint_position=float(max(offsets)),peak_raw_endpoint_frame=float(max(twists)),
              hard_axis_position_error=float(offsets[na//4]),hard_axis_frame_error=float(twists[na//4]),
              raw_principal_limit=LIMIT,raw_principal_bound_applies_to_corrected_cartesian_surface=False,
              actual_metric='R924',registered_positive_source_unchanged_at_zero_control=True,
              angular_truncation_of_cartesian_position=False,exact_continuous_isometry=False)
        self.cache=OrderedDict()
    def six(self,s,p):
        key=(columns(s),columns(p))
        if key not in self.cache:
            self.cache[key]=registered_surface(self.model,self.q,s,p)
            if len(self.cache)>12:self.cache.popitem(last=False)
        return self.cache[key]
    def derivative(self,d):
        parent=self
        class Variation:
            def six(self,s,p):
                return registered_surface(parent.model,parent.q+1j*2.**-65*np.asarray(d),s,p).imag/2.**-65
        return Variation()


class World(single.World):
    def cached(self,q):
        key=columns(q)
        if key in self.cache:
            self.cache.move_to_end(key);return self.cache[key]
        at=Atlas(q);self.cache[key]=at
        if len(self.cache)>24:self.cache.popitem(last=False)
        return at
    def material(self,t,p,a,shape=(),values=(),direction=(),da=0.,certification=None):
        if list(shape[:36])!=LABELS:raise ValueError('different positive-axis control schema')
        return super().material(t,p,a,single.LABELS+list(shape[36:]),values,direction,da,certification)


class Candidate(single.Candidate):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs);old=self.world
        self.world=World.__new__(World);self.world.__dict__.update(vars(old))
        self.names=LABELS+self.names[36:];self.port_id=[VERSION,self.port_id,self.names]
    def pack(self,q,old_a,old_b):
        v=super().pack(q,old_a,old_b);v[338:374]=0.;return v

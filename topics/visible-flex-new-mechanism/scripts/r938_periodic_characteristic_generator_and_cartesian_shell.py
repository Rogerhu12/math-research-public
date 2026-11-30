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

from r938_characteristic_shear_and_six_endpoint_shooting_coordinates import corrected,spectral,E,B

VERSION='R938-repaired-characteristic-generator-and-full-circle-material-v1'
LABELS=[('repaired_characteristic_axis',field,i,angular) for field in ('logit','turn') for i in range(6) for angular in (0,1,2)]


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


def jet_trig(v):
    sn=np.sin(v[0]);cs=np.cos(v[0])
    return (np.stack((sn,cs*v[1],cs*v[2]-.5*sn*v[1]**2)),
            np.stack((cs,-sn*v[1],-sn*v[2]-.5*cs*v[1]**2)))


def inverse(x):
    a=1./x[0];b=-x[1]*a*a
    return np.stack((a,b,-(x[2]*a+x[1]*b)*a))


def exponential_jet(x):
    v=np.exp(x[0]);return np.stack((v,v*x[1],v*(x[2]+x[1]**2/2)))


@lru_cache(maxsize=72)
def axial_samples(key):
    s=np.frombuffer(key,dtype='<f8');r=corrected();return r.ray(s),r.generator_at(s),basis(s,6)


def angular_operands(s,phi,controls):
    field,G,pulses=axial_samples(columns(s));k,o,a=field.T;u,v,w=G.T
    k,o,a,u,v,w=[z[:,None] for z in (k,o,a,u,v,w)]
    phi=np.asarray(phi);y=phi[None,:]-np.pi/2
    zeros=np.zeros((len(s),len(phi)));ones=np.ones_like(zeros)
    phase=np.stack((zeros+y,ones,zeros));sy,cy=jet_trig(phase)
    delta=np.stack((zeros+2*np.sin(y/2)**2,sy[0],.5*cy[0]))
    norm2=2*u*u+v*v+w*w
    d=delta*(norm2/(2*E**2));d[0]+=1.
    f=product(sy,inverse(d));f0=f[0]
    chi=u*u+v*w
    root=np.sqrt(abs(chi));x=root*f0
    ch=np.where(chi>=0,np.cosh(x),np.cos(x))
    sh=np.array(f0,copy=True)
    big=np.broadcast_to(root,sh.shape)>1.e-14
    numerator=np.where(chi>=0,np.sinh(x),np.sin(x))
    np.divide(numerator,root,out=sh,where=big)
    cj=np.stack((ch,chi*sh*f[1],chi*sh*f[2]+.5*chi*ch*f[1]**2))
    sj=np.stack((sh,ch*f[1],ch*f[2]+.5*chi*sh*f[1]**2))
    m00=cj+u*sj;m01=v*sj;m10=w*sj;m11=cj-u*sj
    # The symmetric H0=exp(fG)^T H_axis exp(fG) is formed before the free periodic change.
    hk=k*product(m00,m00)+2*o*product(m00,m10)+a*product(m10,m10)
    ho=k*product(m00,m01)+o*(product(m00,m11)+product(m10,m01))+a*product(m10,m11)
    ha=k*product(m01,m01)+2*o*product(m01,m11)+a*product(m11,m11)
    k0,k1=(pulses@z for z in controls.reshape(2,6,3))
    dphi=phase.copy();dphi[0]-=.5+.6*(s/L)[:,None];_,moving=jet_trig(dphi)
    m=product(delta,moving)
    one=np.stack((ones,zeros,zeros))
    def add(z):
        return z[:,0,None]*one+z[:,1,None]*(sy+.15*product(sy,m))+z[:,2,None]*(delta+.15*m)
    logit=add(k0);t=np.tanh(logit[0]);der=1-t**2
    # The usable principal-value allowance is from the changed actual ray.
    room=np.maximum(0.,np.minimum(.75,.5*np.log(B/spectral(field))-E))[:,None]
    scale=room*np.stack((t,der*logit[1],der*(logit[2]-t*logit[1]**2)))
    spin=phase+add(k1);sn,cs=jet_trig(spin);sc=product(sn,cs);s2=product(sn,sn);c2=product(cs,cs)
    kr=product(hk,c2)+2*product(ho,sc)+product(ha,s2)
    ar=product(hk,s2)-2*product(ho,sc)+product(ha,c2)
    om=product(ho,c2-s2)+product(ha-hk,sc)
    H=np.stack((product(kr,exponential_jet(2*scale)),om,product(ar,exponential_jet(-2*scale))),axis=1)
    # Exact binary hard rows from the original prescribed surface at every hard label.
    for right,mask in ((False,s<=EPS),(True,s>=L-EPS)):
        if not np.any(mask):continue
        rr=hard(s[mask],right);am=2/((SCALE if right else 1.)*(1+rr*rr)**2)
        for i in range(3):
            c=2**i*np.cos(2*phi+i*np.pi/2)/factorial(i);h=2**i*np.sin(2*phi+i*np.pi/2)/factorial(i)
            H[i,0,mask]=am[:,None]*c;H[i,1,mask]=-am[:,None]*h;H[i,2,mask]=-am[:,None]*c
    return H


def model_grid(nr,na):
    _,critical=physical_source()
    e=np.sort(np.r_[critical,corrected().repair_edge,corrected().guide,np.linspace(0,L,nr+1),np.linspace(EPS,2*EPS,13),
                  np.linspace(L-2*EPS,L-EPS,13),np.arange(4)*L/3])
    e=e[np.r_[True,np.diff(e)>8*np.finfo(float).eps]]
    from r938_resolved_angular_feature_marks_in_both_complete_shell_grids import extras
    p=np.unique(np.r_[2*np.pi*np.arange(na)/na,np.pi/2,np.pi/2+extras(na>=48)])
    return e,p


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


def propagate(m,q,phi,full=True,return_increments=False):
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
    X,F=angles.hard_frame(0.,phi,False);xs=[X];fs=[F];increments=[]
    for i,(lo,hi) in enumerate(zip(e[:-1],e[1:],strict=True)):
        r=R[:,i];v=V[:,i]
        if hi<=EPS or lo>=L-EPS:
            side=lo>=L-EPS;xa,fa=angles.hard_frame(lo,phi,side);xb,fb=angles.hard_frame(hi,phi,side)
            r=angles.jproduct(angles.trans(fa),fb);v=angles.mv(angles.trans(fa),xb-xa)
        inc=angles.mv(F,v)
        if return_increments:increments.append(inc)
        X=X+inc;F=angles.jproduct(F,r)
        if full:xs.append(X);fs.append(F)
    if not full:return X[0],F[0],constraints
    result=np.stack(xs,axis=1),np.stack(fs,axis=1),constraints,edge
    if return_increments:return result+(np.stack(increments,axis=1),)
    return result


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
    h=m.ds[ix];u=((s-m.edges[ix])/h)[:,None,None];hh=h[:,None,None]
    X,F,_,edge,inc=propagate(m,q,p,return_increments=True)
    data=closed_jets(m,p,X,F,edge)
    xr,fr=angles.hard_frame(L,p,True);Q=angles.jproduct(fr,angles.trans(F[:,-1]))[:,None]
    dX=inc/m.ds[None,:,None,None]
    lead=angles.mv(Q,X[:,:-1]-X[:,-1:])+xr[:,None]-X[:,:-1]
    lo=m.edges[:-1];hi=m.edges[1:]
    # Integral of the quartic blend derivative over the exact cell. Unlike subtraction
    # of two nearly equal blend values, this remains a derivative-scaled quantity.
    gx,gw=np.polynomial.legendre.leggauss(3)
    G=lo[:,None]+m.ds[:,None]*(1+gx)/2
    slope=blend(G)[1]@(gw/2);tailw=blend(hi)[0]
    av=dX+tailw[None,:,None,None]*(angles.mv(Q,dX)-dX)+slope[None,:,None,None]*lead
    out=[]
    for j in range(3):
        fact=factorial(j);l=data[j][:,ix]*fact
        r=data[j][:,ix+1]*fact
        # Use velocity units before forming second differences in a very short guard cell.
        z=av[j,ix]*fact-l[1]-hh*l[2]/2
        d=r[1]-l[1]-hh*l[2];e=hh*(r[2]-l[2])
        c3=10*z-4*d+e/2;c4=-15*z+7*d-e;c5=6*z-3*d+e/2
        result=[l[0]+hh*u*(l[1]+u*(hh*l[2]/2+u*(c3+u*(c4+u*c5)))),
                l[1]+u*(hh*l[2]+u*(3*c3+u*(4*c4+u*5*c5))),
                l[2]+u*(6*c3+u*(12*c4+u*20*c5))/hh][:3-j]
        for d,v in enumerate(result):
            for i in np.flatnonzero((s<=EPS)|(s>=L-EPS)):v[i]=hard_derivatives(s[i],p,s[i]>=L-EPS,j)[d]
        out.append(result)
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
              hard_axis_position_error=float(offsets[np.flatnonzero(m.phi==np.pi/2)[0]]),hard_axis_frame_error=float(twists[np.flatnonzero(m.phi==np.pi/2)[0]]),
              raw_principal_limit=B,raw_principal_bound_applies_to_corrected_cartesian_surface=False,
              actual_metric='R924',original_positive_source_is_repaired_on_measured_compact_supports=True,located_repaired_characteristics=len(corrected().nodes),unresolved_characteristic_count=len(corrected().unresolved),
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

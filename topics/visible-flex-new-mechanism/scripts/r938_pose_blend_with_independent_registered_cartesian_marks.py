"""Spatial pose registration and independent Cartesian first-jet corrections with the same two hard collars."""
from functools import lru_cache
import numpy as np
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable
from r917_tilted_annulus_and_exact_three_connector_material import EXTENSION,RING_START
from r917_two_Enneper_fields_and_three_registered_shoulders import CompleteShoulders
import r938_periodic_spatial_pose_blend_and_cartesian_six_jets as pose

L,EPS=pose.L,pose.EPS
LABELS=pose.LABELS+[('cartesian_bubble',j,i,n) for j in range(3) for i in range(2) for n in range(4)]
VERSION='R938-positive-spatial-blend-and-independent-finite-Cartesian-mark-corrections-v1'
SCALE=.22


@lru_cache(maxsize=64)
def basis(skey,pkey):
    s=np.frombuffer(skey,dtype='<f8');p=np.frombuffer(pkey,dtype='<f8')
    x=np.clip((s-EPS)/(L-2*EPS),0,1);u=x*(1-x);v=1-2*x
    span=L-2*EPS;b=64*u**3
    bs=192*u**2*v/span;bss=384*(u*v**2-u**2)/span**2
    h=2*x-1;ds=2/span
    f=np.stack((np.column_stack((b,b*h)),np.column_stack((bs,bs*h+b*ds)),
                np.column_stack((bss,bss*h+2*bs*ds))))
    angle=np.stack((np.column_stack((np.ones(len(p)),np.cos(p),np.sin(p),np.cos(2*p))),
                    np.column_stack((np.zeros(len(p)),-np.sin(p),np.cos(p),-2*np.sin(2*p))),
                    np.column_stack((np.zeros(len(p)),-np.cos(p),-np.sin(p),-4*np.cos(2*p)))))
    return f,angle


def six(s,p,q,direction=None):
    q=np.asarray(q);raw=pose.six(s,p,q[:36],None if direction is None else np.asarray(direction)[:36])
    co=(q if direction is None else np.asarray(direction))[36:].reshape(3,2,4)
    f,g=basis(pose.columns(s),pose.columns(p))
    for j,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
        raw[j]+=SCALE*np.einsum('si,cij,pj->spc',f[a],co,g[b],optimize=True)
    return raw


def polar_increment(s,p,q):
    from r938_registered_darboux_shooting_and_true_enneper_frames import gram_radius
    if not EPS<s<L-EPS:raise ValueError('a movable interior mark is required')
    body=six(np.array([s]),np.array([p]),q)[:,0,0]
    D=gram_radius(np.array([s]))[0][0];J=np.stack((body[1],body[2]/D),axis=1)
    U,sing,Vt=np.linalg.svd(J,full_matrices=False)
    if not np.isfinite(sing).all() or min(sing)<1.e-9:raise ValueError('nonregular registered marker')
    want=U@Vt-J
    span=L-2*EPS;x=(s-EPS)/span;b=64*(x*(1-x))**3
    A=(span/(SCALE*b))*want[:,0];B=(D/(SCALE*b))*want[:,1]
    full=np.zeros(60);c=full[36:].reshape(3,2,4)
    c[:,0,0]=(.5-x)*A;c[:,1,0]=.5*A
    c[:,0,1]=-np.sin(p)*B;c[:,0,2]=np.cos(p)*B
    return full,dict(s=float(s),phi=float(p),singular_values=sing.tolist(),
                     predicted_residual_norm=float(np.max(abs(sing**2-1))),maximum_control=float(np.max(abs(c))))


class Atlas(pose.Atlas):
    def __init__(self,q):
        q=np.asarray(q,float);super().__init__(q[:36]);self.q=q.copy()
        self.raw=dict(self.raw,q=self.q)
    def six(self,s,p):return six(s,p,self.q)
    def derivative(self,d):
        class Variation:
            def six(_,s,p):return six(s,p,self.q,d)
        return Variation()


class World(pose.World):
    def cached(self,q):
        key=pose.columns(q)
        if key not in self.cache:self.cache[key]=Atlas(q)
        if len(self.cache)>30:self.cache.popitem(last=False)
        return self.cache[key]

    def material(self,t,p,a,shape=(),values=(),direction=(),da=0.,certification=None):
        if list(shape[:60])!=LABELS or len(shape)!=len(values) or len(shape)!=len(direction):
            raise ValueError('different 60-coordinate registered spatial family')
        t=np.asarray(t);p=np.asarray(p);clock=self.clock.at(variable(t[:,None],(1,0,0)))
        s=np.asarray(clock.value).reshape(-1)
        inside=(s>=float(EXTENSION))&(s<=float(RING_START))
        body=np.empty((6,len(t),len(p),3));col=np.zeros_like(body)
        meta=dict(shoulder_records={},shared_ring_normalization=[],native_inverse_residual=None,
                  minimum_native_C=None,minimum_native_H=None,original_target_must_be_read_separately=True)
        if np.any(~inside):
            others=CompleteShoulders.material(self,t[~inside],p,a,shape[60:],values[60:],direction[60:],da,certification)
            body[:,~inside]=others.pop('six');col[:,~inside]=others.pop('column');meta=others
        if np.any(inside):
            q=np.asarray(values[:60]);d=np.asarray(direction[:60]);at=self.cached(q)
            m=np.broadcast_to(clock.at(1,0),clock.value.shape).reshape(-1)[inside,None,None]
            mt=np.broadcast_to(clock.at(2,0),clock.value.shape).reshape(-1)[inside,None,None]
            def material_jet(at):
                y,ys,yp,yss,ysp,ypp=at.six(s[inside]-float(EXTENSION),p)
                return np.stack((y,m*ys,yp,m*m*yss+mt*ys,m*ysp,ypp))
            body[:,inside]=material_jet(at)
            if np.any(d):col[:,inside]=material_jet(at.derivative(d))
            meta['shoulder_records']['spatial_pose_and_mark_correction']=dict(control=aid(q),raw_frame=at.info)
        return dict(six=body,column=col,**meta)


class Candidate(pose.Candidate):
    def __init__(self,*args):
        super().__init__(*args);old=self.world;self.world=World.__new__(World)
        self.world.__dict__.update(vars(old));self.names=LABELS+self.names[36:];self.endpoint_column=338+len(self.names)
        self.port_id=[VERSION,self.port_id,self.names]

    def exact_known_pairs(self,q,insertion):
        x=self.split(q)[-1][:60]
        return dict(family=VERSION,insertion=float(insertion),actual_first_bridge_control=aid(x),
                    hard_collar_position_six_analytical=True,sampled_only=True,raw_frame=self.world.cached(x).info,
                    complete_continuous_shell=False)

"""One finite raw positive-axis frame and a variable positive spatial right-pose blend on the fixed R924 material."""
from collections import OrderedDict
from functools import lru_cache
from math import comb,factorial
import numpy as np
from scipy.special import beta,betainc
from r938_true_positive_ray_and_two_complete_period_codazzi_prefixes import (
    Model,propagate,angular_operands,columns,physical_source,screw,radial)
from r938_registered_darboux_shooting_and_true_enneper_frames import L,EPS,hard_pose,hat
from r938_periodic_darboux_whole_first_bridge_and_physical_six import hard_derivatives
import r938_infinite_harmonic_curvatures_and_direct_cartesian_material_angles as angles
import r938_integrated_polar_codazzi_with_two_endpoint_moments as single

VERSION='R938-full-positive-axis-direct-angular-connection-and-actual-spatial-blend-v1'
LABELS=[('positive_beta_pose_blend',i,j) for i in range(1,7) for j in range(6)]


@lru_cache(maxsize=1)
def model():
    source,_=physical_source()
    return Model(72,48),np.zeros(36),source


def prod(a,b):return angles.jproduct(a,b,np.multiply)


@lru_cache(maxsize=14)
def bank(key):
    phi=np.frombuffer(key,dtype='<f8');m,q,_=model()
    X,F,C,edge=propagate(m,q,phi);e=m.edges;h=m.ds
    chart=angular_operands(m.gauss,phi,q).reshape(3,3,len(h),2,len(phi))
    c=.5+np.sqrt(3)/3
    lo=c*chart[:,:,:,0]+(1-c)*chart[:,:,:,1];hi=(1-c)*chart[:,:,:,0]+c*chart[:,:,:,1]
    r1,v1=screw(lo[:,0],lo[:,1],h/2);_,v2=screw(hi[:,0],hi[:,1],h/2)
    vel=angles.mv(F[:,:-1],v1+angles.mv(r1,v2))/h[None,:,None,None]
    # Exact hard transfers rather than midpoint approximations were used in propagate.
    for i in np.flatnonzero((e[1:]<=EPS)|(e[:-1]>=L-EPS)):
        right=e[i]>=L-EPS;pa,fa=angles.hard_frame(e[i],phi,right);pb,_=angles.hard_frame(e[i+1],phi,right)
        vel[:,i]=angles.mv(F[:,i],angles.mv(angles.trans(fa),pb-pa))/h[i]
    YR,FR=angles.hard_frame(L,phi,True)
    Q=angles.jproduct(FR,angles.trans(F[:,-1]));M=Q.copy();M[0]-=np.eye(3)
    D,U=radial(columns(e))[:2]
    omega=edge[0,1];angular=edge[0,2]
    expected=hat(np.stack((D[:,None]*angular,-D[:,None]*omega,np.broadcast_to(U[:,None],omega.shape)),axis=-1))
    z=np.swapaxes(F[0],-1,-2)@F[1]-expected
    cc=X[1]-D[:,None,None]*F[0,...,1]
    conorm=np.linalg.norm(z,ord=2,axis=(-1,-2));cdiff=np.linalg.norm(cc,axis=-1)
    qdiff=np.linalg.norm(Q[0]-np.eye(3),ord=2,axis=(-1,-2))
    gauge=Q[1]+FR[0]@z[-1]@np.swapaxes(F[0,-1],-1,-2)
    report=dict(maximum_raw_angle_connection=float(conorm.max()),end_angular_connection=float(conorm[-1].max()),
                maximum_raw_angular_column=float(cdiff.max()),end_angular_column=float(cdiff[-1].max()),
                maximum_right_rotation=float(qdiff.max()),maximum_right_translation=float(np.linalg.norm(YR[0]-X[0,-1],axis=-1).max()),
                actual_Q_phi_identity_roundoff=float(np.abs(gauge).max()),sampled_angles=phi.tolist())
    vx=F[...,0];acc=angles.scl(edge[:,0],F[...,2],1)
    return np.stack((X,vx,acc),axis=1),vel,M,YR,X[:,-1],report,C,F


@lru_cache(maxsize=40)
def mesh_data(skey,pkey):
    s=np.frombuffer(skey,dtype='<f8');p=np.frombuffer(pkey,dtype='<f8');m=model()[0]
    if np.any((s< -5e-14)|(s>L+5e-14)):raise ValueError('invalid hard collar coordinate')
    s=np.clip(s,0,L);e=m.edges
    ix=np.clip(np.searchsorted(e,s,side='right')-1,0,len(e)-2);h=m.ds[ix][:,None,None];u=(s-e[ix])[:,None,None]/h
    data,step,M,YR,XL,_,_,_=bank(pkey);out=[];dis=[]
    # Evaluate powers about the local start, using the actual SE(3) translation velocity.
    for j in range(3):
        fact=factorial(j);lm=data[j][:,ix]*fact;rm=data[j][:,ix+1]*fact
        z=step[j,ix]*fact-lm[1]-.5*h*lm[2];d=rm[1]-lm[1]-h*lm[2];acc=h*(rm[2]-lm[2])
        a=10*z-4*d+acc/2;b=-15*z+7*d-acc;c=6*z-3*d+acc/2
        out.append([lm[0]+h*u*(lm[1]+u*(h*lm[2]/2+u*(a+u*(b+u*c)))),
                    lm[1]+u*(h*lm[2]+u*(3*a+u*(4*b+u*5*c))),
                    lm[2]+u*(6*a+u*(12*b+u*20*c))/h])
    for j in range(3):
        xx=np.stack([out[i][j]/factorial(i) for i in range(3)])
        if j==0:dd=YR[:,None]-XL[:,None]+angles.mv(M[:,None],xx-XL[:,None])
        else:dd=angles.mv(M[:,None],xx)
        dis.append(dd)
    raw=np.stack((out[0][0],out[0][1],out[1][0],out[0][2],out[1][1],out[2][0]))
    delta=np.stack((dis[0][0],dis[1][0],dis[0][1],dis[2][0],dis[1][1],2*dis[0][2]))
    hard=np.flatnonzero((s<=EPS)|(s>=L-EPS));known=np.zeros_like(raw[:,hard])
    for i,k in enumerate(hard):
        src=[hard_derivatives(s[k],p,s[k]>=L-EPS,j) for j in range(3)]
        known[:,i]=[src[0][0],src[0][1],src[1][0],src[0][2],src[1][1],src[2][0]]
    return raw,delta,hard,known


@lru_cache(maxsize=64)
def beta_data(skey,pkey):
    s=np.frombuffer(skey,dtype='<f8');p=np.frombuffer(pkey,dtype='<f8')
    span=L-2*EPS;x=np.clip((s-EPS)/span,0,1);v=1-x;i=np.arange(7);bb=beta(i+3,9-i)
    weights=30*np.array([comb(6,int(c)) for c in i])*bb
    w=np.column_stack([betainc(j+3,9-j,x) for j in i])
    ws=x[:,None]**(i+2)*v[:,None]**(8-i)/(span*bb)
    wss=((i+2)*x[:,None]**(i+1)*v[:,None]**(8-i)-(8-i)*x[:,None]**(i+2)*v[:,None]**(7-i))/(span**2*bb)
    ws[(s<=EPS)|(s>=L-EPS)]=0.;wss[(s<=EPS)|(s>=L-EPS)]=0.
    def angles_at(j):
        return np.array([np.ones_like(p) if j==0 else np.zeros_like(p),
                         np.cos(p+j*np.pi/2),np.sin(p+j*np.pi/2),
                         2**j*np.cos(2*p+j*np.pi/2),2**j*np.sin(2*p+j*np.pi/2),3**j*np.cos(3*p+j*np.pi/2)])/factorial(j)
    return (w,ws,wss),np.stack([angles_at(j) for j in range(3)]),weights


def weights(q,s,p,direction=None):
    mat,modes,base=beta_data(columns(s),columns(p))
    coeff=np.vstack((np.zeros(6),q.reshape(6,6)))
    V=coeff@modes;v=np.exp(V[0]-np.max(V[0],axis=0)[None,:])*base[:,None]
    ej=np.stack((v,v*V[1],v*(V[2]+V[1]**2/2)))
    total=ej.sum(axis=1,keepdims=True);i0=1/total[0];i1=-total[1]*i0**2
    W=prod(ej,np.stack((i0,i1,-i0*(total[1]*i1+total[2]*i0))))
    if direction is not None:
        d=np.vstack((np.zeros(6),np.asarray(direction).reshape(6,6)))@modes
        W=prod(W,d-prod(W,d).sum(axis=1,keepdims=True))
    y,ys,yss=mat
    return np.stack((y@W[0],ys@W[0],y@W[1],yss@W[0],ys@W[1],2*y@W[2]))


def six(s,p,q,direction=None):
    s=np.asarray(s,float);p=np.asarray(p,float)
    raw,delta,hard,known=mesh_data(columns(s),columns(p))
    w,ws,wp,wss,wsp,wpp=weights(q,s,p,direction)[...,None]
    d,ds,dp,dss,dsp,dpp=delta
    out=np.stack((w*d,ws*d+w*ds,wp*d+w*dp,wss*d+2*ws*ds+w*dss,
                  wsp*d+wp*ds+ws*dp+w*dsp,wpp*d+2*wp*dp+w*dpp))
    if direction is None:out+=raw;out[:,hard]=known
    else:out[:,hard]=0.
    return out


class Atlas:
    def __init__(self,q,sign=1,nr=36,na=40):
        self.q=np.asarray(q,float);self.model=m=model()[0];self.edges=m.edges
        data,_,_,_,_,rec,C,F=bank(columns(m.phi))
        source=np.concatenate((np.diff(C[:,:,:2],axis=0)/m.ds[:,None,None],C[1:,:,2:3]),axis=2)
        self.raw=dict(q=self.q,phi=m.phi,radial=m.edges,raw_position=data[0,0],raw_frame=F[0],curvature_equations=source)
        self.info=rec
    def six(self,s,p):return six(s,p,self.q)
    def derivative(self,d):
        class Variation:
            def six(_,s,p):return six(s,p,self.q,d)
        return Variation()


class World(single.World):
    def cached(self,q):
        key=columns(q)
        if key not in self.cache:self.cache[key]=Atlas(q)
        if len(self.cache)>30:self.cache.popitem(last=False)
        return self.cache[key]
    def material(self,t,p,a,shape=(),values=(),direction=(),da=0.,certification=None):
        if list(shape[:36])!=LABELS:raise ValueError('different spatial pose-blend basis')
        return super().material(t,p,a,single.LABELS+list(shape[36:]),values,direction,da,certification)


class Candidate(single.Candidate):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs);last=self.world;self.world=World.__new__(World)
        self.world.__dict__.update(vars(last));self.names=LABELS+self.names[36:];self.port_id=[VERSION,self.port_id,self.names]
    def pack(self,*args):
        q=super().pack(*args);q[338:374]=0.;return q

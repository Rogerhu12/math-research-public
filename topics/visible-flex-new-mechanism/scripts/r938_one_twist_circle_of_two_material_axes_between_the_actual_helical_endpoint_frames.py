"""Fit all two-axis quarter-turn interpolants between the actual polar endpoint frames."""
from math import comb
import numpy as np
from scipy.spatial.transform import Rotation
from r938_positive_rational_time_controls_and_fourteen_degree_relative_grams_of_the_full_helical_sphere import W,weights


def complete(T):
    left,_,right=np.linalg.svd(T,full_matrices=False)
    Q=left@right
    return np.concatenate((Q,np.cross(Q[:,0],Q[:,1])[:,None]),axis=1)

def skew(x):
    a,b,c=x.T;z=np.zeros(len(x))
    return np.stack((z,-c,b,c,z,-a,-b,a,z),axis=1).reshape(-1,3,3)

def apply_quat(c,v,T):
    cross=np.cross(v[:,None],T)
    return T+2*np.cross(v[:,None],cross)+2*c[:,None,None]*cross

def best_angle(coeff):
    # Real floating root proposals for the exact quartic, plus the original five observations.
    a,b,c,d=coeff
    poly=np.array([-b+2*d,-2*a+8*c,-12*d,-2*a-8*c,b+2*d])
    scale=np.max(abs(poly))
    if scale==0:return 0.
    poly=poly/scale
    roots=np.roots(np.trim_zeros(poly,'f'))
    candidates=[np.pi,*np.arange(5)*2*np.pi/5]
    candidates.extend(2*np.arctan(v.real) for v in roots if abs(v.imag)<=2.e-8*(1+abs(v.real)))
    t=np.asarray(candidates);score=a*np.cos(t)+b*np.sin(t)+c*np.cos(2*t)+d*np.sin(2*t)
    return float(t[int(np.argmax(score))])

def interpolate(T,at):
    # T has eight rational tangent controls at the observed material points.
    L=complete(T[0]);R=complete(T[-1]);co=Rotation.from_matrix(R.swapaxes(1,2)@L).as_quat()
    co[co[:,3]<0]*=-1
    v=co[:,:3];c=co[:,3];mag=np.linalg.norm(v,axis=1)
    direction=np.divide(v,mag[:,None],out=np.zeros_like(v),where=mag[:,None]>0)
    direction[mag==0]=[0.,0.,1.]
    ref=np.eye(3)[np.argmin(abs(direction),axis=1)]
    x=np.cross(direction,ref);x/=np.linalg.norm(x,axis=1)[:,None]
    y=np.cross(direction,x);axial=mag/(1+c);rad=np.sqrt(2*c/(1+c))
    left=L[:,:2]
    observed=[np.tensordot(weights(float(s)),T,axes=(0,0)) for s in at]
    def axes(angle):
        a=axial[:,None]*direction+rad[:,None]*(np.cos(angle)[:,None]*x+np.sin(angle)[:,None]*y)
        b=v-c[:,None]*a-np.cross(a,v)
        return a,b
    def score(a,b,vv):
        out=np.zeros(len(c))
        for s,t in zip(at,observed,strict=True):
            rat=1+s*s
            sc=(1-(1-2*c)*s*s)/rat
            vec=(s*(1-s)*(a+b)+2*s*s*vv)/rat
            out+=np.einsum('nij,nij->n',apply_quat(sc,vec,left),t)
        return out
    samples=2*np.pi*np.arange(5)/5
    scores=np.stack([score(*axes(np.full(len(c),h)),v) for h in samples])
    modes=2*np.stack((np.cos(samples),np.sin(samples),np.cos(2*samples),np.sin(2*samples)))@scores/5
    chosen=np.array([best_angle(row) for row in modes.T]);a,b=axes(chosen)
    # Both lifts of an exact half turn are allowed. Near-half turns retain their actual c>0.
    half=c==0.;first_score=score(a,b,v);other=score(-a,-b,-v)
    turn=half&(other>first_score);a[turn]*=-1;b[turn]*=-1
    I=np.broadcast_to(np.eye(3),(len(a),3,3))
    A=skew(a);B=skew(b);Sa=2*a[:,:,None]*a[:,None,:]-I;Sb=2*b[:,:,None]*b[:,None,:]-I
    mats=[I,2*(A+B),Sa+Sb+4*(A@B),2*(A@Sb+Sa@B),Sa@Sb]
    k=np.array([[comb(i,j)/comb(7,j) if j<=i else 0. for j in range(5)] for i in range(8)])
    base=np.stack([left@M.swapaxes(1,2) for M in mats])
    target=np.tensordot(k,base,axes=(1,0))/W.astype(float)[:,None,None,None]
    check=max(float(np.max(abs(target[0]-L[:,:2]))),float(np.max(abs(target[-1]-R[:,:2]))))
    return target,dict(max_numerical_endpoint_frame_discrepancy=check,
                       min_axis_dot=float(np.min(np.sum(a*b,axis=1))),max_axis_dot=float(np.max(np.sum(a*b,axis=1))),
                       zero_rotation=int(np.count_nonzero(mag==0)),half_turn_second_lift=int(np.count_nonzero(turn)),
                       gain_over_five_angle_grid=float(np.max(np.maximum(first_score,np.where(half,other,-np.inf))-scores.max(axis=0))))

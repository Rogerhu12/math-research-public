"""Physical derivatives of the updated center primitive, the clearance fraction and the same free Cartesian shell."""
import numpy as np
from r935_a_polynomial_bishop_center_with_positive_inner_transverse_stretch import evaluate
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor


def load_pose(t):
    return t**3*(10-15*t+6*t*t)


class State:
    def __init__(self,c,model,p,pose,t,order=None):
        q=value(p,t);dt=load_pose(t);axes=pose[:12].reshape(4,3);fraction=pose[12]
        if t==0 or not np.any(axes):self.X=c.X.copy()
        else:self.X=evaluate(c.X,model,dt*axes,fraction)
        self.X+=q[0]*c.V+c.P@q[1:].reshape(-1,3)
        self.labels=c.labels;self.L=c.L;self.weights=c.weights
        if order is None:return
        self.V=c.V*t**order
        self.base=c.P.shape[2];self.npose=pose.size
        extra=[]
        for j in range(pose.size):
            if dt:
                new=pose.astype(complex);new.flat[j]+=1j*1e-26
                d=evaluate(c.X,model,dt*new[:12].reshape(4,3),new[12]).imag*1e26
            else:d=np.zeros_like(c.X)
            extra.append(d)
        self.P=np.concatenate([t**order*c.P]+extra,axis=2)
        self.dim=1+3*self.P.shape[2]

    def reduce(self,row):
        off=1+3*self.base
        tail=row[...,off:].reshape(row.shape[:-1]+(self.npose,3,3))
        return np.concatenate((row[...,:off],np.trace(tail,axis1=-2,axis2=-1)),axis=-1)

    def six(self,q):return self.X


def read(grid,model,p,pose,times,cfg,order=None,whole_D=None):
    C,B,R=grid
    def chart(c,t):return State(c,model,p,pose,t,order)
    ends=[chart(c,1.) for c in (C,B)]
    if order is None:
        wit=anchor(*ends,R,None,cfg,False)
    else:
        wit,dD,r,J=anchor(*ends,R,None,cfg,True)
        dD=ends[0].reduce(dD);J=ends[0].reduce(J)
        H=J.T@J;rhs=-J.T@r
    tau=.1*wit['D'] if whole_D is None else np.nextafter(float(whole_D/10),np.inf)
    phases=[];loss=[]
    for t in times:
        for i,c in enumerate((C,B)):
            s=ends[i] if t==1. else chart(c,t)
            if order is None:o=physical(s,None,tau,cfg)
            else:
                o,r,J,rt=physical(s,None,tau,cfg,True)
                J=s.reduce(J)+.1*rt[:,None]*dD
                H+=J.T@J;rhs-=J.T@r
            if o['closest_distinct_sample']<1e-10:raise ValueError('two distinct sampled labels coincide')
            o.update(leg=i,load=t);phases.append(o)
            loss.append(np.log1p(o['eta'])+.32*np.log1p(o['rms'])+cfg['curvature_weight']*max(0.,o['curvature_ratio']-1.)
                        +cfg['ball_weight']*max(0.,-o['ball_gap']))
    score=max(loss)+.24*np.mean(loss)+cfg['amplitude_weight']*max(0.,.3-wit['material_ratio_to_observed_D'])
    ans=dict(anchor=wit,tau=tau,phases=phases,score=float(score),
       metrics=[max(y['eta'] for y in phases),max(y['curvature_ratio'] for y in phases),
                min(y['ball_gap'] for y in phases),wit['material_ratio_to_observed_D']])
    return ans if order is None else (ans,H,rhs)

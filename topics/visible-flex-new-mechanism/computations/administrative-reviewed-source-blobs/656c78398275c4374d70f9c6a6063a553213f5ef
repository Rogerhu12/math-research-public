"""Positive material-dependent time denominator on the entire projective sphere, with actual spatial two-jets."""
import numpy as np
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor


def product(a,b):
    """Multiply a scalar two-jet by any spatial vector or array of scalar two-jets."""
    a=a.reshape(a.shape+(1,)*(b.ndim-2))
    c=np.empty_like(b)
    c[:,0]=a[:,0]*b[:,0]
    for j in (1,2):
        c[:,j]=a[:,j]*b[:,0]+a[:,0]*b[:,j]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        c[:,k]=a[:,k]*b[:,0]+a[:,i]*b[:,j]+a[:,j]*b[:,i]+a[:,0]*b[:,k]
    return c


def clock_jet(chart):
    n=chart.labels
    e=np.eye(3)[np.argmin(abs(n),axis=1)]
    e-=n*np.sum(e*n,axis=1)[:,None];e/=np.linalg.norm(e,axis=1)[:,None]
    z=n[:,2];v=np.cross(n,e)
    return np.column_stack((3.+z,e[:,2],v[:,2],-z,0*z,-z))/4


def denominator(chart,t):
    H=clock_jet(chart);q=(-3*t*(1-t))*H;q[:,0]+=1.
    h=q[:,0]
    s=q.copy();s[:,0]=1./h
    s[:,1:3]=-q[:,1:3]/h[:,None]**2
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        s[:,k]=2*q[:,i]*q[:,j]/h**3-q[:,k]/h**2
    return s


def spatial(c,q):
    return q[0]*c.V+c.P@q[1:].reshape(-1,3)


def power_six(c,parent,A,B,order):
    H=clock_jet(c);one=np.zeros_like(H);one[:,0]=1.
    inv=[one];zero=one*0
    for j in range(1,order+1):
        inv.append(3*product(H,inv[j-1]-(inv[j-2] if j>1 else zero)))
    old=[spatial(c,q) for q in parent];old[0]+=c.X
    delta=[spatial(c,a)+product(H,spatial(c,b)) for a,b in zip(A,B,strict=True)]
    if np.any(A[0]) or np.any(B[0]) or np.any(parent[0]):
        raise ValueError('the physical middle must give exactly the frozen tensor')
    actual=[old[n]+sum((product(inv[n-i],delta[i]) for i in range(n+1)),start=np.zeros_like(c.X)) for n in range(order+1)]
    return old,delta,actual,H


class FullChart:
    def __init__(self,c,parent,A,B,t,linear=False):
        H=clock_jet(c);q=denominator(c,t);hq=product(H,q)
        self.X=c.six(value(parent,t))+product(q,spatial(c,value(A,t)))+product(hq,spatial(c,value(B,t)))
        self.L=c.L;self.labels=c.labels;self.weights=c.weights
        if linear:
            self.m=c.P.shape[2]
            self.V=np.zeros_like(c.V)
            self.P=np.concatenate((product(q,c.P),product(q,c.V),product(hq,c.P),product(hq,c.V)),axis=2)
            self.dim=1+3*self.P.shape[2]

    def six(self,unused):
        return self.X

    def derivative(self,J,ix):
        # Three diagonal entries in the auxiliary Cartesian basis represent
        # the one original Jacobi vector, in each of the two numerators.
        out=[]
        for side in range(2):
            jump=1+3*side*(self.m+3)
            z=J[...,jump:jump+3*self.m]
            start=jump+3*self.m
            v=J[...,start]+J[...,start+4]+J[...,start+8]
            out.append(np.concatenate((v[...,None],z),axis=-1)[...,ix])
        return np.concatenate(out,axis=-1)


def observation(ch,parent,A,B,times,cfg,ix=None,degree=None):
    C,Bc,R=ch
    last=[FullChart(c,parent,A,B,1.,ix is not None) for c in (C,Bc)]
    if ix is None:
        ax=anchor(*last,R,None,cfg,False)
    else:
        ax,dD,rr,J=anchor(*last,R,None,cfg,True)
        dD=last[0].derivative(dD,ix)
        Hmat=np.zeros((2*len(ix),2*len(ix)));rhs=np.zeros(2*len(ix))
        if len(rr):
            J=last[0].derivative(J,ix)
            Hmat+=J.T@J;rhs-=J.T@rr
    tau=.1*ax['D'];rows=[];loss=[]
    for t in times:
        for side,c in enumerate((C,Bc)):
            ct=FullChart(c,parent,A,B,t,ix is not None)
            if ix is None:o=physical(ct,None,tau,cfg)
            else:
                o,r,J,rad=physical(ct,None,tau,cfg,True)
                M=t**degree*ct.derivative(J,ix)+.1*rad[:,None]*dD
                Hmat+=M.T@M;rhs-=M.T@r
            if o['closest_distinct_sample']<1.e-10:
                raise ValueError('a distinct material pair numerically collides')
            o.update(physical_leg=side,meridian_load=float(t));rows.append(o)
            loss.append(np.log1p(o['eta'])+.36*np.log1p(o['rms'])+cfg['curvature_weight']*max(0.,o['curvature_ratio']-1.)
                   +cfg['ball_weight']*max(0.,-o['ball_gap']))
    score=max(loss)+.22*np.mean(loss)+cfg['amplitude_weight']*max(0.,cfg['goal_fraction']-ax['material_ratio_to_observed_D'])
    obs=dict(score=score,anchor=ax,radius=tau,phases=rows)
    return obs if ix is None else (obs,Hmat,rhs)

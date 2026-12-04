"""Differentiate physical shoulder-band capacity and remove the total area variation from the Cartesian field."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.special import expit
from scipy.optimize import brentq
from scipy.linalg import solve
import r938_enclose_the_whole_cartesian_interpolation_while_solving_one_target_area_on_the_two_rim_annulus as pencil
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as bound


def integrate(shape, reserve, metric, opt, derivatives):
    """Midpoint proxy for point availability. Final certification uses complete interval cells instead."""
    nrad, nang=opt['capacity_layout'];Y=shape.X;L=float(Y.L)
    ends=np.concatenate([a+(b-a)*np.arange(nrad)/nrad for a,b in zip(Y.x[:-1],Y.x[1:],strict=True)]+[np.array([1.])])
    dx=np.diff(ends);x=(ends[:-1]+ends[1:])/2
    u=(np.arange(nang)+.5)*np.pi/(2*nang);dt=L*dx;w=dt[:,None]*2*np.pi/nang
    P,T,U=Y.field(x,u)[:3];J=np.cross(U,T);A=np.linalg.norm(J,axis=-1);N=J/A[...,None]
    if np.min(A)<1e-9:raise ArithmeticError('Collapsed world in the area proxy')
    h=np.linalg.norm(T,axis=-1);Tunit=T/h[...,None]
    rem=np.cumsum((dt[:,None]*h)[::-1],axis=0)[::-1]-.5*dt[:,None]*h
    boundary=Y.field([0.],np.arange(768)*2*np.pi/768)[0,0]
    d,i=cKDTree(boundary).query(P);direction=(P-boundary[i])/np.maximum(1e-14,d)[...,None]
    cost_u=np.cross(T,N);cost_t=np.cross(N,U)
    gl,gw=np.polynomial.legendre.leggauss(30)
    def target(fr):
        xx=fr*(1+gl)/2
        return [float(fr*L/2*gw@np.sqrt(metric.A(xx))),
                float(fr*np.pi*L*gw@np.sqrt(metric.A(xx)*metric.Q(xx)))]
    length,area=target(1);targets=[[length,area]]+[target(f) for f in opt['bands']]
    rows=[];val=[];tau=opt['capacity_transition']
    if derivatives:
        R=shape.R(x);Rt=shape.R(x,nu=1)/L;extra=reserve.field(x,u)[:3]
    for no,(s,tar) in enumerate(targets):
        pbar=np.zeros_like(P);extra_t=np.zeros_like(T)
        if no:
            g=expit((s-d)/tau);v=expit((rem-length+s)/tau);accept=g*v
            pbar=-(w*A*accept*(1-g)/tau)[...,None]*direction
            rem_adjoint=w*A*accept*(1-v)/tau
            extra_t=(dt[:,None]*(np.cumsum(rem_adjoint,axis=0)-.5*rem_adjoint))[...,None]*Tunit
        else:accept=np.ones_like(A)
        val.append(float(np.sum(w*A*accept)))
        if not derivatives:continue
        q=(w*accept)[...,None];tbar=q*cost_t+extra_t;ubar=q*cost_u
        current=[]
        for xyz,k,j in shape.terms:
            trig=np.sin if xyz==1 else np.cos
            hphi=trig(k*u);dphi=k*trig(k*u+np.pi/2)
            current.append(float(R[:,j]@(pbar[...,xyz]@hphi+ubar[...,xyz]@dphi)+Rt[:,j]@(tbar[...,xyz]@hphi)))
        current.append(float(np.sum(pbar*extra[0]+tbar*extra[1]+ubar*extra[2])))
        rows.append(current)
    return np.array(val),np.array([r[1] for r in targets]),np.array(rows)


class Columns:
    def __init__(self,space,reserve,registered=None):
        self.base=registered if registered is not None else space
        self.extra=reserve;self.reg=registered
    def columns(self,x,u,idx):
        yield from self.base.columns(x,u,idx)
        W=self.reg.field(self.extra) if self.reg is not None else self.extra.field(x,u)
        yield W.reshape(6,-1,3)[:,idx]


def direction(systems,capacity,paths,op,weights):
    value,target,C=capacity;reserve=C[0,-1]
    if abs(reserve)<op['minimum_reserve_derivative']:raise ValueError('Area reserve is tangent at this state')
    a=C[0,:-1]/reserve
    tangent=lambda J:J[:,:-1]-J[:,-1,None]*a[None,:]
    n=len(a);M=np.eye(n)*op['direction_ridge'];v=np.zeros(n);trust=[]
    counts=[]
    def add(J,f,weight,floor):
        if len(f)==0:return
        S=max(floor,float(np.max(abs(f))));D=tangent(J)/S;rr=f/S
        M[:]+=weight*(D.T@D)/len(f);v[:]-=weight*(D.T@rr)/len(f)
    for H,f,kind,T in systems:
        for k in range(11):
            take=kind==k
            add(H[take],f[take],op['family_weights'][k]*weights[0],op['family_floors'][k])
        T=tangent(T);M+=op['trust_regularizer']*T.T@T/len(T);trust.append(T)
        counts.append(np.bincount(kind,minlength=11).tolist())
    cut=value[1:]<target[1:]+op['capacity_buffer']
    add(C[1:][cut],(value[1:]-target[1:]-op['capacity_buffer'])[cut],weights[1],.03)
    path_J, path_gap=paths
    add(path_J,path_gap,weights[2],.025)
    c=solve(M,v,assume_a='pos');maximum=max(float(np.max(abs(T@c))) for T in trust)
    c*=min(1.,1/max(1e-15,maximum));coef=np.r_[c,-a@c]
    return coef,dict(counts=counts,reserve_derivative=float(reserve),reserve_coefficient=float(coef[-1]),
                     projected_area_slope=float(C[0]@coef),physical_trust_before_scaling=maximum,
                     band_prediction=(C[1:]@coef).tolist(),path_prediction=(path_J@coef).tolist())


def close_area(raw,reserve,goal,order,nangle,radius):
    neighbor=bound.Position(raw.x,raw.L,raw.nodes+reserve.nodes)
    A=pencil.Area(raw,neighbor,order,nangle)
    low,high=A.value(-radius)-goal,A.value(radius)-goal
    if low*high>0:return None,dict(bracket=[-radius,radius],residuals=[low,high])
    s=float(brentq(lambda s:A.value(s)-goal,-radius,radius,xtol=4e-14))
    Z=bound.Position(raw.x,raw.L,raw.nodes+s*reserve.nodes)
    return Z,dict(bracket=[-radius,radius],residuals=[low,high],correction=s,final_residual=A.value(s)-goal)

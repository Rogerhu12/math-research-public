"""One finite C2 angular arclength chart, including the implicit radial derivatives of its length root."""
import numpy as np
from scipy.interpolate import CubicSpline,BPoly
from scipy.optimize import brentq
from r938_bound_the_center_and_ray_of_each_closed_mirror_latitude_before_angular_registration import Q


def dot(a,b):
    return np.sum(a*b,axis=-1)


def primitive(t,y):
    z=np.zeros(y.shape[1:]);q=CubicSpline(t,y,axis=0,bc_type=((1,z),(1,z)))
    return q,q.antiderivative()


class Station:
    def __init__(self,model,s,grid,width,bulge,port):
        self.m,self.s,self.width,self.bulge=model,s,width,bulge
        self.grid=t=grid
        C,H,O,_=model.fields(s,t,width,bulge,port)
        # A uniform cubic spline with flat-end derivatives has exactly the composite
        # trapezoid integral. Positive weights ensure the finite length remains convex.
        self.target_p,self.target_i=primitive(t,O.T)
        weights=np.ones(len(t))/(len(t)-1);weights[[0,-1]]*=.5
        goal=O@weights
        def length(a):
            return float(weights@np.linalg.norm(C[0,1]+a*H[0,1],axis=-1))
        lo=length(0.)-goal[0]
        if lo>=0:raise ValueError(f'center length exceeds target by {lo:.12g} at {s:.12g}')
        hi=1.
        while hi<128 and length(hi)<goal[0]:hi*=2
        if length(hi)<goal[0]:raise ValueError('The ray failed to reach the target length')
        # Exact hard rims have a=1. Force this known value at either original port.
        a=1. if s==0. or s==model.L else brentq(lambda z:length(z)-goal[0],0.,hi,xtol=2e-14,rtol=2e-14)
        J=C+a*H;v=J[0,1];speed=np.linalg.norm(v,axis=-1)
        if speed.min()<1.e-9:raise ValueError('Preliminary quarter lost angular regularity')
        e=v/speed[:,None];fa=float(weights@dot(e,H[0,1]))
        if fa<=1.e-10:raise ValueError('Length derivative lost its positive root bound')
        a1=(goal[1]-weights@dot(e,J[1,1]))/fa
        vs=J[1,1]+a1*H[0,1];n1=dot(e,vs)
        n2=dot(e,J[2,1]+2*a1*H[1,1])+(dot(vs,vs)-n1**2)/speed
        a2=(goal[2]-weights@n2)/fa
        n2+=a2*dot(e,H[0,1])
        self.p,self.i=primitive(t,np.stack((speed,n1,n2),axis=1))
        self.positive=min(float(np.min(BPoly.from_power_basis(x).c[:,:,0])) for x in (self.p,self.target_p))
        if self.positive<=0:raise ValueError('The interpolating spatial or material speed lost monotonicity')
        self.a,self.a1,self.a2=a,a1,a2
        self.nodes=self.i(t)[:,0]
        self.report=dict(center_margin=float(-lo),root=float(a),root_derivative=fa,root_radial=[float(a1),float(a2)],
                         velocity_Bernstein_minimum=self.positive,physical_velocity_projection=float(np.min((v[:,1]-v[:,0])/np.sqrt(2))),
                         integrated_length_error=float(abs(length(a)-goal[0])),material_quarter_length=float(goal[0]))

    def evaluate(self,material):
        t=np.clip(material,0.,1.);O=self.target_i(t);W=self.target_p(t);endpoint=(t==0)|(t==1)
        ix=np.clip(np.searchsorted(self.nodes,O[:,0],side='right')-1,0,len(self.nodes)-2)
        lo=self.grid[ix].copy();hi=self.grid[ix+1].copy()
        for k in range(42):
            x=(lo+hi)/2;left=self.i(x)[:,0]<O[:,0];lo=np.where(left,x,lo);hi=np.where(left,hi,x)
        x=np.where(endpoint,t,(lo+hi)/2)
        # The two cumulative densities coincide as radial two-jets on a hard port.
        if self.s==0 or self.s==self.m.L:x=t.copy()
        B=self.i(x);F=self.p(x);v=F[:,0];vp=self.p(x,nu=1)[:,0]
        xt=W[:,0]/v;xs=(O[:,1]-B[:,1])/v
        xss=(O[:,2]-B[:,2]-2*F[:,1]*xs-vp*xs**2)/v
        xst=(W[:,1]-(F[:,1]+vp*xs)*xt)/v
        xtt=(self.target_p(t,nu=1)[:,0]-vp*xt**2)/v
        C,H,_,_=self.m.fields(self.s,x,self.width,self.bulge)
        Y=C+self.a*H
        Y[2]+=2*self.a1*H[1]+self.a2*H[0];Y[1]+=self.a1*H[0]
        T=Y[1,0]+xs[:,None]*Y[0,1];U=xt[:,None]*Y[0,1]
        A=Y[2,0]+2*xs[:,None]*Y[1,1]+xs[:,None]**2*Y[0,2]+xss[:,None]*Y[0,1]
        M=xt[:,None]*(Y[1,1]+xs[:,None]*Y[0,2])+xst[:,None]*Y[0,1]
        E=xt[:,None]**2*Y[0,2]+xtt[:,None]*Y[0,1]
        data=np.stack((Y[0,0],T,U/Q,A,M/Q,E/Q**2))
        real=np.linalg.norm(Y[0,1],axis=-1)
        return data,dict(inverse_integrated_gap=float(np.max(abs(B[:,0]-O[:,0]))),
                         physical_to_interpolated_speed_error=float(np.max(abs(real/v-1))),
                         material_positive_lower=float(xt.min()))

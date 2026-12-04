"""Find actual short paths with two free rim endpoints and enclose selected competitors on the finite world."""
from fractions import Fraction as F
from math import comb
import numpy as np
from scipy.optimize import minimize
from flint import arb
import r938_enclose_the_area_and_radial_occupancy_of_a_complete_wide_world_before_any_material_relabeling as capacity
from r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants import up


class Paths:
    def __init__(self,Y,breaks,order):
        self.Y=Y;self.L=float(Y.L)
        self.breaks=np.unique(np.r_[0,[np.argmin(abs(Y.x-v)) for v in breaks],len(Y.x)-1]).astype(int)
        self.grid=Y.x[self.breaks];gx,gw=np.polynomial.legendre.leggauss(order)
        dx=np.diff(Y.x);x=(Y.x[:-1,None]+dx[:,None]*(gx+1)/2).ravel()
        self.weight=(dx[:,None]*gw/2).ravel();self.x=x
        i=np.minimum(len(self.grid)-2,np.searchsorted(self.grid,x,side='right')-1)
        width=self.grid[i+1]-self.grid[i];f=(x-self.grid[i])/width
        self.R=np.zeros((len(x),len(self.grid)));self.Rp=self.R.copy()
        h=np.arange(len(x));self.R[h,i]=1-f;self.R[h,i+1]=f;self.Rp[h,i]=-1/width;self.Rp[h,i+1]=1/width
        self.P=Y.re(x)+1j*Y.im(x);self.T=Y.re(x,nu=1)+1j*Y.im(x,nu=1);self.k=Y.modes
    def read(self,a,keep=False):
        u=self.R@a;du=self.Rp@a;w=np.exp(1j*u[:,None]*self.k)
        value=lambda c,ord:np.einsum('xkd,xk->xd',c,w*(1j*self.k)**ord,optimize=True).real
        xu=value(self.P,1);vel=value(self.T,0)+du[:,None]*xu
        h=np.linalg.norm(vel,axis=1)
        if min(h)<1e-10:raise ArithmeticError('Singular admissible path')
        e=vel/h[:,None];turn=value(self.T,1)+du[:,None]*value(self.P,2)
        if keep:return u,du,e
        grad=self.R.T@(self.weight*np.sum(e*turn,axis=1))+self.Rp.T@(self.weight*np.sum(e*xu,axis=1))
        return float(self.weight@h),grad
    def locate(self,starts,iterations):
        found=[]
        for start,swing in starts:
            a=start+swing*np.sin(np.pi*self.grid)
            r=minimize(self.read,a,jac=True,method='L-BFGS-B',bounds=[(-np.pi,2*np.pi)]*len(a),
                options={'maxiter':iterations,'ftol':2e-13,'gtol':1e-8,'maxls':25})
            found.append(dict(initial=[start,swing],length=float(r.fun),angle=r.x.tolist(),iterations=int(r.nit),
                              converged=bool(r.success),gradient=float(np.max(abs(r.jac)))))
        return sorted(found,key=lambda v:v['length'])
    def slopes(self,space,a,reserve):
        u,du,e=self.read(a,True);R=space.R(self.x);Rx=space.R(self.x,nu=1);out=[]
        for d,k,j in space.terms:
            trig=np.sin if d==1 else np.cos
            dv=Rx[:,j]*trig(k*u)+du*R[:,j]*k*trig(k*u+np.pi/2)
            out.append(float(self.weight@(e[:,d]*dv)))
        re=reserve.re(self.x)+1j*reserve.im(self.x);rr=reserve.re(self.x,nu=1)+1j*reserve.im(self.x,nu=1)
        w=np.exp(1j*np.outer(u,self.k));vel=np.einsum('xkd,xk->xd',rr+du[:,None,None]*re*(1j*self.k[None,:,None]),w).real
        return np.array(out),float(self.weight@np.sum(vel*e,axis=1))


def length_upper(P,breaks,angles,subdiv):
    if subdiv<1 or subdiv>256 or subdiv&(subdiv-1):raise ValueError('Dyadic subcells of degree five expected')
    knots=list(map(F,P.x));q=list(map(F,angles));n=len(P.modes);C=P.C;e=P.error
    if n>1024:raise ValueError('Unverified phase recurrence length')
    h=np.diff(P.x);cm=max(1.,float(np.max(abs(C))))
    V=5*np.diff(C,axis=0)/h[None,:,None,None]
    A=20*np.diff(C,n=2,axis=0)/h[None,:,None,None]**2
    ev=up(12*(e+4e-15*cm)/min(h));ea=up(105*(e+6e-15*cm)/min(h)**2)
    mrr=capacity.coefficient_bound(A,0,ea);mru=capacity.coefficient_bound(V,1,ev);muu=capacity.coefficient_bound(C,2,e)
    # At each vertex the dyadic local fraction has denominator at most 256.
    # Its five Bernstein powers and binomial integers are exact in binary64.
    t=np.arange(subdiv+1)/subdiv
    B=np.array([comb(5,j)*(1-t)**(5-j)*t**j for j in range(6)]).T
    total=0.;poly=0.;max_derivative=0.
    for i,(l,r) in enumerate(zip(knots[:-1],knots[1:],strict=True)):
        j=min(len(breaks)-2,np.searchsorted(breaks,i,side='right')-1)
        slope=(q[j+1]-q[j])/(knots[breaks[j+1]]-knots[breaks[j]])
        begin=q[j]+slope*(l-knots[breaks[j]]);span=slope*(r-l)
        values=[]
        for m in range(subdiv+1):
            angle=begin+span*F(m,subdiv);z=arb(angle.numerator)/angle.denominator
            ca,sa=z.cos(),z.sin();c=float(ca.mid());s=float(sa.mid())
            if not (abs(ca-c)<2e-15 and abs(sa-s)<2e-15):raise ArithmeticError('Unresolved phase')
            values.append(complex(c,s))
        phase=np.ones((len(t),n),complex)
        if n>1:phase[:,1]=values
        for k in range(2,n):phase[:,k]=phase[:,k-1]*phase[:,1]
        coef=np.einsum('va,akd->vkd',B,C[:,i],optimize=True)
        x=np.einsum('vkd,vk->vd',coef,phase,optimize=True).real
        # For <=1024 recurrences, each unit-product incurs <1e-14, including
        # the directed initial complex error; summation/interpolation incur <1e-12.
        amp=float(np.sum(abs(C[:,i].real)+abs(C[:,i].imag),axis=1).max())
        err=up(2*(2*n*e+2e-11*(amp+1)))
        dx=up(float((r-l)/subdiv));slope_up=up(float(abs(slope)))
        M=up((mrr[i]+2*slope_up*mru[i]+slope_up**2*muu[i])*(1+2e-13)+1e-250)
        d=up(np.linalg.norm(np.diff(x,axis=0),axis=1)*(1+2e-13)+2*err+1e-250)
        # Var(curve') <= M^2 dx^2/12 follows by integrating the squared
        # two-point Lipschitz bound; Jensen then gives the full arc upper.
        inc=np.sqrt(d*d+(M*dx**2)**2/12)
        total+=float(np.sum(inc));poly+=float(np.sum(d));max_derivative=max(max_derivative,float(M))
    return dict(upper=up(total*(1+4e-12)+1e-200),polygon_upper=up(poly*(1+4e-12)+1e-200),
                subcells=(len(knots)-1)*subdiv,maximum_coordinate_acceleration_bound=max_derivative)

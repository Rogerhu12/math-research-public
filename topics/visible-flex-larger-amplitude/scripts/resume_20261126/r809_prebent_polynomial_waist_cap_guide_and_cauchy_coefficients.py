#!/usr/bin/env python3
"""R809. Full pre-bent guide, literal new target metric and signed cap-side fifth-order coefficient."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq
from r742_tilted_disk_two_jets import J
import r808_balanced_two_caps_and_whole_graph as balanced
from r808_balanced_two_caps_and_whole_graph import material, Z, L, XR, ramp, ramp_prime, cast, ref

EPSILON=2.**-32

def preload(s):
    e,p,ep,pp=balanced.clocks(s); r=ramp((s-.345)/.03); dr=ramp_prime((s-.345)/.03)/.03
    return EPSILON*(1-e-r+2*p),EPSILON*(-ep-dr+2*pp)

def angles(s,sign,phi,amplitude):
    s=np.asarray(s,float);t=np.clip(np.minimum(s,L-s),0,Z);side=np.where(s<=Z,1.,-1.)
    e,p,ep,pp=balanced.clocks(t);b,db=preload(t)
    a=amplitude if sign>0 else 0.
    return side*(b-phi*e+a*p),np.where((s<0)|(s>L),0.,db-phi*ep+a*pp)

class Profile(balanced.Profile):
    def __init__(self,sign,phi,amplitude,m,n,Y0,x,g,w):
        self.sign=sign;self.x=x
        def data(s):
            b,k=angles(s,sign,phi,amplitude)
            return np.stack((np.cos(b),np.sin(b)),axis=-1),k[...,None]*np.stack((-np.sin(b),np.cos(b)),axis=-1)
        t,h=data(x);dx=np.diff(x);q=x[:-1,None]+dx[:,None]*(g+1)/2
        dp=dx[:,None]*np.einsum('ijk,j->ik',data(q)[0],w)/2
        initial=np.array([np.dot(m,[XR,sign*Y0]),np.dot(n,[XR,sign*Y0])]);pos=np.vstack((initial,initial+np.cumsum(dp,axis=0)))
        self.sp=BPoly.from_derivatives(x,list(zip(pos,t,h)));self.ends=np.stack((pos[[0,-1]],t[[0,-1]]))
        self.minimum_graph_derivative=float(np.min(self.sp.derivative().c[...,0]))
        if self.minimum_graph_derivative<=0:raise ArithmeticError('nonmonotone material abscissa in finite profile')

class Guide(balanced.Guide):
    def __init__(self,phase,order):
        self.phase=phase;self.order=order;self.Y0=material.end(order)[0];self.phi=.28*material.smooth(phase/.9)
        phi=self.phi;self.m=np.array([-np.cos(phi),np.sin(phi)]);self.n=np.array([np.sin(phi),np.cos(phi)])
        self.Q=np.array([[np.cos(2*phi),np.sin(2*phi),0.],[-np.sin(2*phi),np.cos(2*phi),0.],[0.,0.,1.]])
        extra=.345+.03*np.array([0.,.01,.99,1.]);cuts=np.sort(np.r_[balanced.cut_axis(order),extra,L-extra]);x=cuts[np.r_[True,np.diff(cuts)>2e-14]]
        g,w=material.rule(order);half=x[x<=Z];dx=np.diff(half);z=half[:-1,None]+dx[:,None]*(g+1)/2
        p=balanced.clocks(z)[1];b=preload(z)[0]
        def eq(a):
            # Stable trigonometric difference even at a much smaller departure than the preload.
            return np.sum(dx*((2*np.sin(.5*a*p)*np.sin(b+.5*a*p))@w))-4*self.Y0*np.sin(phi)
        self.A=brentq(eq,0.,1.23,xtol=5e-15) if phase else 0.
        self.profiles={sg:Profile(sg,phi,self.A,self.m,self.n,self.Y0,x,g,w) for sg in (-1,1)}
        chords=[pr.ends[0,1,0]-pr.ends[0,0,0] for pr in self.profiles.values()]
        self.d=np.r_[(sum(chords)/2-L*np.cos(phi))*self.m,0.]
    def physical(self,x,y,z):
        s=XR-x;v=(y+self.Y0)/(2*self.Y0);lower,upper=self.profiles[-1],self.profiles[1]
        def projection(pr):return balanced.unary(s,*[k[...,0] for k in pr.values(s.v)])
        a=projection(lower);a=a+v*(projection(upper)-a);d=lower.graph(a);d=d+v*(upper.graph(a)-d)
        return self.m[0]*a+self.n[0]*d,self.m[1]*a+self.n[1]*d,z
    def relative_moved_pose(self):
        d0=self.d if self.phase==0 else initial(self.order).d
        return self.Q,self.d-self.Q@d0

@lru_cache(maxsize=6)
def initial(order):return Guide(0.,order)

def target_metric(chart,s,u,order):
    s,u=np.broadcast_arrays(np.asarray(s,float),np.asarray(u,float));sh=s.shape
    x,y,z=[cast(v,(s.size,)) for v in ref(chart,J(s.ravel(),s=1.),J(u.ravel(),a=1.),order)]
    v=angles(XR-x.v,1,0.,0.)[0];dy_dx=-np.sin(v)
    rows=[np.stack((j.s,j.a),axis=-1) for j in (x,y,z)];X,Y,Z0=rows
    def product(a,b):return a[:,:,None]*b[:,None,:]
    return (product(X,X)+product(Y,Y)+product(Z0,Z0)+dy_dx[:,None,None]*(product(X,Y)+product(Y,X))).reshape(sh+(2,2))

def terminal_coefficients(section_s,sign,phase,order):
    s=np.asarray(section_s,float).ravel();o=order;g=Guide(phase,o)
    (x,nx),(z,nz)=material.section(J(s,s=1.),o);d=material.mer(J(np.array([material.L0])),o)[1].v[0]
    xx=x+d*nx;zz=z+d*nz;edge=XR-xx.v;xb=xx.s/np.hypot(xx.s,zz.s)
    b0,db0=angles(edge,sign,0.,0.);b,db=angles(edge,sign,g.phi,g.A)
    L0=db0*xb**2;Lt=db*xb**2;sel=(L0!=0)&(Lt!=0);sine,cosine=np.sin(g.phi+b),np.cos(g.phi+b)
    tangent=np.column_stack((cosine,-sine,0*s));normal=np.column_stack((sine,cosine,0*s))
    T=-np.sin(b0)[:,None]*tangent;B=np.full((len(s),3),np.nan)
    B[sel]=T[sel]+((L0[sel]/Lt[sel])*np.cos(b0[sel]))[:,None]*normal[sel]
    c=2.5/(material.RHO*material.E**3)
    return {'material_s':s,'nonzero_angular_curvatures':sel,'initial_L':L0,'phase_L':Lt,
        'signed_gauss_determinant_w3':-4*sign*c*L0*np.cos(b0), 'spatial_w5_correction':(-sign*c/5)*B,
        'outward_projected_planar_normal':-np.column_stack((nx.v,nz.v))}

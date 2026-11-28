#!/usr/bin/env python3
"""A common macroscopic SE(3) on both entire x-cylindrical caps of the polynomial-waist sphere."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq
import r808_polynomial_waist_and_macroscopic_ports as material
from r742_tilted_disk_two_jets import J, unary, gather

Z, XC, MAXIMUM = 1.18, 0., .56
L, XR, XL = 2*Z, XC+Z, XC-Z
Y = np.array([0., 1., 0.])
ORIGIN = np.array([XC, 0., 0.])

def ramp(x):
    v=np.clip(x,0.,1.)
    return np.where(v<=.01,.01*material.prim(100*v)/.99,
        np.where(v>=.99,1-.01*material.prim(100*(1-v))/.99,(v-.005)/.99))

def ramp_prime(x):return material.smooth(100*np.minimum(x,1-x))/.99

def clocks(x):
    e=1-ramp(x/.08); ep=-ramp_prime(x/.08)/.08
    def lobe(start):
        a,b=(x-start)/.25,(start+.55-x)/.25
        return ramp(a)*ramp(b),(ramp_prime(a)*ramp(b)-ramp(a)*ramp_prime(b))/.25
    f,fp=lobe(.08); g,gp=lobe(.63)
    return e,g-f,ep,gp-fp

def cast(j, shape):
    return J(*(np.broadcast_to(v, shape) for v in j.parts()))

def jet_spline(values, j):
    return unary(j, *values)

def cut_axis(order):
    knots = {0., Z}
    for start, span in ((0.,.08),(.08,.25),(.38,.25),(.63,.25),(.93,.25)):
        knots.update(start+span*np.array([0.,.01,.99,1.]))
    cuts = sorted(knots)
    bins = np.concatenate([np.linspace(a,b,max(2, int(np.ceil((b-a)*order*2)))+1)[:-1]
        for a,b in zip(cuts,cuts[1:]) if b-a>1e-13]+[np.array([Z])])
    return np.r_[bins, L-bins[-2::-1]]

class Profile:
    def __init__(self, sign, phi, amplitude, m, n, Y0, x, gauss, weights):
        self.sign = sign
        self.x = x
        def derivatives(s):
            side = np.where(s<=Z, 1., -1.)
            e,p,ep,pp = clocks(np.minimum(s,L-s))
            B = side*(-phi*e+amplitude*p)
            db = -phi*ep+amplitude*pp
            return np.stack((np.cos(B),np.sin(B)),axis=-1), db[...,None]*np.stack((-np.sin(B),np.cos(B)),axis=-1)
        tangent, accel = derivatives(x)
        dx = np.diff(x)
        g = x[:-1,None]+dx[:,None]*(gauss+1)/2
        inc = dx[:,None]*np.einsum('ijk,j->ik',derivatives(g)[0],weights)/2
        initial = np.array([np.dot(m,[XR,sign*Y0]), np.dot(n,[XR,sign*Y0])])
        p = np.vstack((initial,initial+np.cumsum(inc,axis=0)))
        self.sp = BPoly.from_derivatives(x, list(zip(p,tangent,accel)))
        self.ends = np.stack((p[[0,-1]],tangent[[0,-1]]))
        self.minimum_graph_derivative = float(np.min(self.sp.derivative().c[...,0]))
        if self.minimum_graph_derivative <= 0:
            raise ArithmeticError('actual interpolated projected cap profile stopped being a graph')
    def values(self,s):
        t = np.clip(s,0,L); ds = s-t
        v,d,h = [self.sp(t,i) for i in range(3)]
        return v+ds[...,None]*d, d, np.where((ds==0)[...,None],h,0.)
    def graph(self, a):
        z = a.v
        v,d = self.ends
        low = z<=v[0,0]; high=z>=v[1,0]
        s=np.interp(z,self.sp(self.x)[:,0],self.x)
        lo=np.zeros_like(s); hi=np.full_like(s,L)
        for _ in range(9):
            v0,t,h=self.values(s); f=v0[...,0]-z
            lo=np.where(f<0,s,lo); hi=np.where(f>0,s,hi)
            trial=s-f/t[...,0]; s=np.where((trial>=lo)&(trial<=hi),trial,(lo+hi)/2)
        mask=(~low)&(~high)&(np.abs(self.values(s)[0][...,0]-z)>3.e-13)
        if np.any(mask):
            aa,bb=lo[mask],hi[mask]
            for _ in range(53):
                mid=(aa+bb)/2; left=self.values(mid)[0][...,0]<z[mask]
                aa=np.where(left,mid,aa); bb=np.where(left,bb,mid)
            s[mask]=(aa+bb)/2
        s=np.where(low,(z-v[0,0])/d[0,0],np.where(high,L+(z-v[1,0])/d[1,0],s))
        v0,t,h=self.values(s); slope=t[...,1]/t[...,0]
        return unary(a,v0[...,1],slope,(h[...,1]-slope*h[...,0])/t[...,0]**2)

class Guide:
    def __init__(self,phase,order):
        self.phase=phase; self.order=order; self.Y0=material.end(order)[0]
        theta=MAXIMUM*material.smooth(phase/.9); phi=theta/2
        self.m=np.array([-np.cos(phi),np.sin(phi)]); self.n=np.array([np.sin(phi),np.cos(phi)])
        self.Q=np.array([[np.cos(theta),np.sin(theta),0.],[-np.sin(theta),np.cos(theta),0.],[0.,0.,1.]])
        x=cut_axis(order); g,w=material.rule(order); half=x[x<=Z]; h=np.diff(half)
        s=half[:-1,None]+h[:,None]*(g+1)/2; p=clocks(s)[1]
        def loss(A):return np.sum(h*((2*np.sin(.5*A*p)**2)@w))-4*self.Y0*np.sin(phi)
        self.A=brentq(loss,0.,1.23,xtol=5e-15) if theta else 0.
        self.profiles={sg:Profile(sg,phi,self.A if sg>0 else 0.,self.m,self.n,self.Y0,x,g,w) for sg in (-1,1)}
        lens=[a.ends[0,1,0]-a.ends[0,0,0] for a in self.profiles.values()]
        self.d=np.r_[(sum(lens)/2-L*np.cos(phi))*self.m,0.]
        self.closure=[]
        for sg,pr in self.profiles.items():
            vv,tt=pr.ends[:,1,:]; pos=np.r_[vv[0]*self.m+vv[1]*self.n,0.]
            target=ORIGIN+self.Q@(np.array([XL,sg*self.Y0,0.])-ORIGIN)+self.d
            tangent=np.r_[tt[0]*self.m+tt[1]*self.n,0.]; rot=np.column_stack((-tangent,np.cross([0,0,1.],-tangent),[0,0,1.]))
            self.closure.append({'sign':sg,'position_error':(pos-target).tolist(),'frame_error_frobenius':float(np.linalg.norm(rot-self.Q)), 'minimum_projected_spline_speed_hull':pr.minimum_graph_derivative})
    def physical(self,x,y,z):
        if not self.phase:return (x,y,z)
        v=(y+self.Y0)/(2*self.Y0); s=XR-x
        def coordinate(p):return unary(s,*[k[...,0] for k in p.values(s.v)])
        lower,upper=self.profiles[-1],self.profiles[1]; m=coordinate(lower); m=m+v*(coordinate(upper)-m)
        f=lower.graph(m); n=f+v*(upper.graph(m)-f)
        return self.m[0]*m+self.n[0]*n,self.m[1]*m+self.n[1]*n,z
    def field(self,ch,s,u):
        return evaluate(self,ch,s,u)

def ref(ch,s,u,order):
    if ch.startswith('normal'):
        sg=1 if ch.endswith('+') else -1
        (x,nx),(z,nz)=material.section(s,order); Y0,d=material.end(order)
        return x+(d+u)*nx,sg*Y0+0*s,z+(d+u)*nz
    return material.ref(ch,s,u,order)

def evaluate(guide,ch,s,u):
    s,u=np.broadcast_arrays(np.asarray(s,float),np.asarray(u,float)); sh=s.shape
    j=J(s.ravel(),s=1.); k=J(u.ravel(),a=1.)
    P=[cast(v,j.v.shape) for v in ref(ch,j,k,guide.order)]
    return gather(guide.physical(*P),s.size).reshape(sh+(6,3))

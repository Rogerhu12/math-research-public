#!/usr/bin/env python3
"""R804. Two entire planar developments referred to a real preloaded closed sphere; shared SE(3) targets."""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from scipy.special import betainc
import r802_broad_concave_sphere_and_finite_cap_guide as base
from r742_tilted_disk_two_jets import J,gather

W=.18
RAMP=.03
PRE=2.**-17
YV=np.array([0.,1.,0.])
def fan(p):
    return betainc(16,16,np.clip((p+W)/RAMP,0,1))*betainc(16,16,np.clip((W-p)/RAMP,0,1))
def gate(p,n):
    nodes=np.linspace(-.139,.139,n);h=.26/(n-1)
    x=(np.asarray(p)[...,None]-nodes)/h
    return np.maximum(0.,1-x*x)**4
def e(p):
    return np.stack((np.cos(p),np.zeros_like(p),np.sin(p)),axis=-1)
def v(p):
    return np.stack((-np.sin(p),np.zeros_like(p),np.cos(p)),axis=-1)
def clock(ph):
    return base.smooth(ph/.90)
def axis(ph):
    return Rotation.from_rotvec(np.asarray([1.386*clock(ph),0.,0.])).as_matrix()
def terms(p,word,n):
    # a is uniformly integrable so all material preimages remain off the regression curve.
    modes=gate(p,n)
    k=PRE*fan(p)+modes@word[:n]
    raw=modes@word[n:];a=.265*np.tanh(raw)
    return k,a

class Cap:
    def __init__(self,word,n,o):
        self.n=n;self.word=np.array(word);self.o=o
        I=np.stack((e(W),v(W),YV));start=np.vstack((I,np.zeros((2,3)))).ravel()
        def rhs(phi,z):
            E,V,N,C,c=z.reshape(5,3);k,a=terms(phi,word,n)
            return np.r_[V,-E+k*N,-k*V,a*E,a*e(phi)]
        cuts=np.unique(np.clip(np.r_[-W,-W+RAMP,W-RAMP,W,
                     (np.linspace(-.139,.139,n)[:,None]+.26/(n-1)*np.array([-1.,0.,1.])).ravel()],-W,W))[::-1]
        xx=[];dd=[];state=start
        for f,g in zip(cuts,cuts[1:]):
            nodes=np.linspace(f,g,max(3,int(np.ceil((f-g)*o*2/W)))+1)
            r=solve_ivp(rhs,(f,g),state,t_eval=nodes,method='DOP853',atol=1e-13,rtol=1.e-12)
            if not r.success:raise ArithmeticError(r.message)
            for t,z in zip(nodes[:-1],r.y.T[:-1]):xx.append(t);dd.append([z,rhs(t,z)])
            state=r.y[:,-1]
        xx.append(-W);dd.append([state,rhs(-W,state)]);self.sp=BPoly.from_derivatives(xx[::-1],dd[::-1])
        E,V,N,C,c=state.reshape(5,3);self.R=np.stack((E,V,N),axis=1)@np.stack((e(-W),v(-W),YV))
        self.q=C-self.R@c;self.c=c
    def vals(self,p):
        flat=p.ravel();state=self.sp(np.clip(flat,-W,W)).reshape(-1,5,3)
        high=flat>=W;low=flat<=-W
        if np.any(high):
            state[high,0,:]=e(flat[high]);state[high,1,:]=v(flat[high]);state[high,2,:]=YV
            state[high,3:,:]=0.
        if np.any(low):
            state[low,0,:]=e(flat[low])@self.R.T;state[low,1,:]=v(flat[low])@self.R.T;state[low,2,:]=self.R@YV
            state[low,4,:]=self.c;state[low,3,:]=self.q+self.R@self.c
        return state
    def physical(self,x,z):
        P=np.stack((x.v+base.C,0*x.v,z.v),axis=-1);p0=np.arctan2(z.v,x.v+base.C);p=p0.copy()
        # Monotone signed perpendicular residual in the actual root neighborhood |p-p0|<.17.
        for it in range(7):
            state=self.vals(p);D=P-state[:,4];b=np.sum(D*v(p),axis=1);ell=np.sum(D*e(p),axis=1)
            p=p+b/ell
        state=self.vals(p);D=P-state[:,4];res=np.sum(D*v(p),axis=1)
        bad=np.abs(res)>2e-12
        if np.any(bad):
            lo=p0[bad]-.19;hi=p0[bad]+.19
            for it in range(50):
                mid=(lo+hi)/2;d=P[bad]-self.vals(mid)[:,4]
                m=np.sum(d*v(mid),axis=1)>0
                lo=np.where(m,mid,lo);hi=np.where(m,hi,mid)
            p[bad]=(lo+hi)/2;state=self.vals(p);D=P-state[:,4]
        er=e(p);et=v(p);ell=np.sum(D*er,axis=1);k=terms(p,self.word,self.n)[0]
        E,V,N,H=state[:,0],state[:,1],state[:,2],state[:,3]
        G=H+ell[:,None]*E;G[:,0]-=base.C
        gx=E*er[:,0,None]+V*et[:,0,None];gz=E*er[:,2,None]+V*et[:,2,None]
        U=et[:,0]*x.s+et[:,2]*z.s;Vv=et[:,0]*x.a+et[:,2]*z.a
        def first(dx,dz):return gx*dx[:,None]+gz*dz[:,None]
        kn=N*(k/ell)[:,None]
        rows=[G,first(x.s,z.s),first(x.a,z.a),first(x.ss,z.ss)+kn*(U*U)[:,None],
              first(x.sa,z.sa)+kn*(U*Vv)[:,None],first(x.aa,z.aa)+kn*(Vv*Vv)[:,None]]
        return [J(*[v[:,j] for v in rows]) for j in range(3)]
@lru_cache(maxsize=24)
def pre(n,o):return Cap(np.zeros(2*n),n,o)

def endpoint(cap,sg,ph):
    old=pre(cap.n,cap.o);R=axis(ph);Y=base.end(cap.o)[0]
    return np.r_[Rotation.from_matrix(cap.R@(R@old.R).T).as_rotvec(),
                 cap.q-R@old.q-sg*Y*((R-np.eye(3))@YV)]
def probe(cap,sign,ph):
    p=np.linspace(-W,W,9*cap.n+17)
    data=cap.vals(p);rot=data[:,0];tr=rot-e(p)@cap.R.T
    return {'rotation':cap.R.tolist(),'translation_about_O':cap.q.tolist(),
            'terminal_relative_SE3':endpoint(cap,sign,ph).tolist(),'sampled_rotation_axis_span':np.linalg.svd(rot,compute_uv=False).tolist(),
            'sampled_regression_translation_span':np.linalg.svd(tr,compute_uv=False).tolist()}
class Sphere:
    def __init__(self,plus,minus):self.plus=plus;self.minus=minus;self.o=plus.o
    def field(self,ch,s,u):
        s,u=np.broadcast_arrays(s,u);sh=s.shape;j=J(s.ravel(),s=1.);v=J(u.ravel(),a=1.)
        X,Y,Z=base.ref(ch,j,v,self.o)
        # Arbitrary Cartesian cap coordinates have some constant jet components.
        def cast(z):return J(*(np.broadcast_to(q,s.ravel().shape) for q in z.parts()))
        X,Y,Z=map(cast,(X,Y,Z));a=self.plus.physical(X,Z);b=self.minus.physical(X,Z)
        w=.5*(1+Y/base.end(self.o)[0])
        return gather([w*(p-q)+q+(Y if j==1 else 0.) for j,(p,q) in enumerate(zip(a,b))],s.size).reshape(sh+(6,3))

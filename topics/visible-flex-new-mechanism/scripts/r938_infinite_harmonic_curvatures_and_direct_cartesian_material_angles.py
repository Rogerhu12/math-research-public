"""Direct rational periodic curvature and direct Cartesian angular jets at every requested material angle."""
from collections import OrderedDict
from functools import lru_cache
from math import comb,factorial
from pathlib import Path
import hashlib
import json

import numpy as np
import r938_lifted_ray_axis_and_correctly_oriented_material_arrays as lift
import r938_integrated_polar_codazzi_with_two_endpoint_moments as single
from r938_registered_darboux_shooting_and_true_enneper_frames import L,EPS,gram_radius,hard,SCALE,hat
from r938_periodic_darboux_whole_first_bridge_and_physical_six import hard_derivatives,blend,angular

VERSION='R938-infinite-periodic-Poisson-curvatures-and-direct-Cartesian-end-jet-shell-v1'
DIMS=37
# Their distinct poles prevent cancellation of the planted r=3/5 tail by the variable terms.
POLES=[(.60,np.pi/11,2,0,.035)]+[
    (.32 if j==0 else .44,(2*k+1)*np.pi/7,j,25+j*6+k,.065) for j in range(2) for k in range(6)]


def mul(a,b):
    return np.stack([sum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a))])


def tail_jets(phi,r,offset):
    """Ordinary derivatives through order four of (1-cos(y))² times the Poisson kernel."""
    y=phi-lift.ANGLE
    cos=np.stack([np.cos(y+k*np.pi/2)/factorial(k) for k in range(5)])
    c2=np.stack([np.cos(y-offset+k*np.pi/2)/factorial(k) for k in range(5)])
    z=-cos;z[0]+=1.;den=-2*r*c2;den[0]+=1+r*r
    inv=np.zeros_like(den);inv[0]=1/den[0]
    for k in range(1,5):inv[k]=-sum(den[j]*inv[k-j] for j in range(1,k+1))/den[0]
    out=(1-r*r)*mul(mul(z,z),inv)
    return out*np.asarray([factorial(i) for i in range(5)])[:,None]


@lru_cache(maxsize=6)
def table_tail(edges):
    e=np.array(edges);s=np.unique(np.r_[e,(e[:-1]+e[1:])/2]);x,w=np.polynomial.legendre.leggauss(12)
    half=np.diff(s)/2;p2=s[:-1,None]+half[:,None]*(1+x);ws=half[:,None]*w;p=p2.ravel();ds=ws.ravel()
    D,U,*_=gram_radius(p);d,u,*_=gram_radius(s)
    hh=np.r_[np.cumsum(np.sum(ws/D.reshape(p2.shape)**2,axis=1)[::-1])[::-1],0.]
    part=(s[1:,None]-p2)/2;sub=p2[:,:,None]+part[:,:,None]*(1+x)
    d2=gram_radius(sub.ravel())[0].reshape(sub.shape)
    H=(hh[1:,None]+part*np.sum(w/d2**2,axis=2)).ravel()
    def basis(t,d,u,H):
        f=np.stack((d,u,d*H),axis=1)
        win=lift.turn((t-.09)/.12)[0]*lift.turn((L-.09-t)/.12)[0]
        return f,win[:,None]*f,lift.profiles(t,8)[0][:,[2,5,3]]
    f,wf,v=basis(p,D,U,H);_,wn,vn=basis(s,d,u,hh)
    alpha=np.linalg.solve((f.T*ds)@wf,(f.T*ds)@v)
    v=v-wf@alpha;vn=vn-wn@alpha
    def integral(y):
        pieces=(y.reshape(len(s)-1,len(x),3)*ws[:,:,None]).sum(axis=1)
        return np.vstack([np.zeros((1,3)),np.cumsum(pieces,axis=0)])
    I=integral(D[:,None]*v);J=integral(U[:,None]*v);H1=integral((D*H)[:,None]*v)
    debt=float(np.max(abs((f.T*ds)@v)))
    if not np.isfinite(debt) or debt>1.e-8:raise ArithmeticError('analytic tail terminal moments: '+str(debt))
    return np.stack((vn,I/d[:,None]**2,J/d[:,None],(H1-hh[:,None]*I)/d[:,None])),debt


@lru_cache(maxsize=16)
def angular_ops(edges,key,pbytes,ord):
    phi=np.frombuffer(pbytes,dtype='<f8');arr=lift.transfer(edges);en=np.array(edges)
    s=en if key=='edge' else (en[:-1]+en[1:])/2
    ix=np.searchsorted(arr.nodes,s);nf=np.arange(lift.FREQ+1)
    phase=np.exp(1j*np.outer(nf,phi))*(1j*nf[:,None])**ord;phase[1:]*=2
    op=np.einsum('bsnc,np->bspc',arr.values[:,ix],phase,optimize=True).real
    v=table_tail(edges)[0][:,ix]
    for r,o,j,col,amp in POLES:
        g=tail_jets(phi,r,o)
        op[0,:,:,col]+=amp*v[0,:,j,None]*g[ord]
        op[1,:,:,col]+=amp*v[1,:,j,None]*g[ord+1]
        op[2,:,:,col]+=amp*(v[2,:,j,None]*g[ord]+v[3,:,j,None]*g[ord+2])
    hard_pts=np.flatnonzero((s<=EPS)|(s>=L-EPS))
    for i in hard_pts:
        right=s[i]>=L-EPS;rad=hard(s[i],right)
        mag=2/((SCALE if right else 1.)*(1+rad*rad)**2)
        c=2**ord*np.cos(2*phi+ord*np.pi/2);t=2**ord*np.sin(2*phi+ord*np.pi/2)
        op[:,i]=0.;op[:,i,:,0]=np.stack((mag*c,-mag*t,-mag*c))
    return op


def jproduct(a,b,func=np.matmul):
    return np.stack((func(a[0],b[0]),func(a[1],b[0])+func(a[0],b[1]),
               func(a[2],b[0])+func(a[1],b[1])+func(a[0],b[2])))


def scl(s,a,n):return jproduct(s.reshape(s.shape+(1,)*n),a,np.multiply)
def cross(a,b):return jproduct(a,b,np.cross)
def mv(a,b):return jproduct(a,b,lambda m,v:np.einsum('...ij,...j->...i',m,v))
def trans(a):return a.swapaxes(-1,-2)


def sine_jet(z,n):
    """Normalized angular Taylor coefficients, holomorphic also in the shape controls."""
    t=z[0];mask=abs(t)<=1.;f=np.empty_like(t);d=f.copy();dd=f.copy()
    cf=np.array([(-1.)**j/factorial(2*j+n) for j in range(14)])
    for i,out in ((0,f),(1,d),(2,dd)):
        out[mask]=np.polynomial.polynomial.polyval(t[mask],np.polynomial.polynomial.polyder(cf,i))
    b=t[~mask];x=np.sqrt(b);sf=np.sin(x)/x;gf=2*np.sin(x/2)**2/b;jf=(1-sf)/b
    fp=(np.cos(x)-sf)/(2*b);gp=(sf-2*gf)/(2*b);jp=(gf-3*jf)/(2*b)
    f[~mask],d[~mask],dd[~mask]=((sf,fp,-sf/(4*b)-3*fp/(2*b)),(gf,gp,(fp-4*gp)/(2*b)),
                         (jf,jp,(gp-5*jp)/(2*b)))[n-1]
    return np.stack((f,d*z[1],d*z[2]+.5*dd*z[1]**2))


def hard_frame(s,phi,side):
    zz=np.stack([hard_derivatives(s,phi,side,j)/factorial(j) for j in range(4)])
    p=zz[:3,0];t=zz[:3,1];D=gram_radius(np.array([s]))[0][0]
    b=zz[1:,0]*np.arange(1,4)[:,None,None]/D
    return p,np.stack((t,b,cross(t,b)),axis=-1)


class Model(lift.Model):
    def operators(self,key,phi,j=0):
        return angular_ops(tuple(self.edges),key,np.ascontiguousarray(phi,dtype='<f8').tobytes(),j)
    def fields_at(self,q,key,phi,j):
        op=self.operators(key,phi,j)
        return np.einsum('bspc,c->bsp',op,np.r_[1.,q],optimize=True)
    def fields(self,q,key):
        k,o,a=self.fields_at(q,key,self.phi,0);t=(k+a)/2;v=np.hypot((k-a)/2,o)
        return k,o,a,t+v,t-v
    def field(self,q):
        y,t,tt,X,F,C=super().field(q)
        k,o,*_=self.fields(q,'center')
        kp,op,_=self.fields_at(q,'center',self.phi,1)
        C[:,:,0]+=op-angular(o);C[:,:,1]+=angular(k)-kp
        return y,t,tt,X,F,C


def direct_jets(m,q,phi):
    phi=np.asarray(phi,float);edges=m.edges
    angular_values=np.stack([m.fields_at(q,'center',phi,j)/factorial(j) for j in range(3)])
    k,o=angular_values[:,0],angular_values[:,1];ds=m.ds[None,:,None]
    twist=np.stack((o,-k,np.zeros_like(k)),axis=-1)*ds[:,:,:,None]
    S=hat(twist);S2=jproduct(S,S)
    norm=jproduct(twist,twist,np.multiply).sum(axis=-1)
    f,g,j=[sine_jet(norm,n) for n in (1,2,3)]
    R=scl(f,S,2)+scl(g,S2,2);R[0]+=np.eye(3)
    v=scl(g,S[...,0],1)+scl(j,S2[...,0],1);v[0,...,0]+=1.;v*=ds[:,:,:,None]
    x,F=hard_frame(0.,phi,False);xs=[x];fs=[F];xr,Fr=hard_frame(L,phi,True)
    for i,(lo,hi) in enumerate(zip(edges[:-1],edges[1:],strict=True)):
        r=R[:,i];u=v[:,i]
        if hi<=EPS or lo>=L-EPS:
            side=lo>=L-EPS;xa,fa=hard_frame(lo,phi,side);xb,fb=hard_frame(hi,phi,side)
            r=jproduct(trans(fa),fb);u=mv(trans(fa),xb-xa)
        x=x+mv(F,u);F=jproduct(F,r);xs.append(x);fs.append(F)
    X=np.stack(xs,axis=1);Fs=np.stack(fs,axis=1);Q=jproduct(Fr,trans(F))
    Q=Q[:,None];dr=mv(Q,X-X[:,-1:])+xr[:,None]-X
    T=Fs[...,0];N=Fs[...,2]
    ke=np.stack([m.fields_at(q,'edge',phi,j)[0]/factorial(j) for j in range(3)])
    Ts=scl(ke,N,1);dT=mv(Q,T)-T;dTs=mv(Q,Ts)-Ts
    w,wp,wpp=[x[None,:,None,None] for x in blend(edges)]
    out=np.stack((X+w*dr,T+wp*dr+w*dT,Ts+wpp*dr+2*wp*dT+w*dTs),axis=1)
    for i,t in enumerate(edges):
        if t<=EPS or t>=L-EPS:
            for j in range(3):out[j,:,i]=hard_derivatives(t,phi,t>=L-EPS,j)/factorial(j)
    return out


def registered_surface(m,q,s,p):
    s=np.asarray(s,float);p=np.asarray(p,float)
    if not np.isfinite(s).all() or not np.isfinite(p).all() or np.any((s< -5.e-14)|(s>L+5.e-14)):
        raise ValueError('invalid registered surface labels')
    s=np.clip(s,0,L);ix=np.clip(np.searchsorted(m.edges,s,side='right')-1,0,len(m.edges)-2)
    h=m.edges[ix+1]-m.edges[ix];u=(s-m.edges[ix])/h;hh=h[:,None,None];data=direct_jets(m,q,p)
    out=[]
    for j in range(3):
        v=data[j]*factorial(j);l,r=v[:,ix],v[:,ix+1]
        c=np.stack((l[0],l[0]+hh*l[1]/5,l[0]+2*hh*l[1]/5+hh**2*l[2]/20,
                   r[0]-2*hh*r[1]/5+hh**2*r[2]/20,r[0]-hh*r[1]/5,r[0]),axis=1);a=[]
        for d in range(3-j):
            n=5-d;w=np.stack([comb(n,i)*u**i*(1-u)**(n-i) for i in range(n+1)],axis=1)
            v=np.einsum('si,sipc->spc',w,c,optimize=True)
            for i in np.flatnonzero((s<=EPS)|(s>=L-EPS)):v[i]=hard_derivatives(s[i],p,s[i]>=L-EPS,j)[d]
            a.append(v)
            if d<2-j:c=n*np.diff(c,axis=1)/hh[:,None]
        out.append(a)
    return np.stack((out[0][0],out[0][1],out[1][0],out[0][2],out[1][1],out[2][0]))


class Atlas:
    def __init__(self,q,sign=1,nr=36,na=40):
        self.q=np.asarray(q,float).copy();self.model=m=Model(6,1,nr,na,sign);self.edges=m.edges
        _,_,_,X,F,C=m.field(self.q)
        self.raw=dict(q=self.q,phi=m.phi,radial=m.edges,raw_position=X,raw_frame=F,curvature_equations=C)
        self.info=dict(m.table.details,tail_terminal_three_moment_debit=table_tail(tuple(m.edges))[1],
                  peak_raw_endpoint_position=float(np.max(np.linalg.norm(X[-1]-m.p1,axis=1))),
                  peak_raw_endpoint_frame=float(np.max(np.linalg.norm(F[-1]-m.f1,axis=(1,2)))),
                  maximum_codazzi_gauss_samples=np.max(abs(C),axis=(0,1)).tolist(),angular_truncation_of_cartesian_position=False,
                  exact_continuous_isometry=False)
        self.cache=OrderedDict()
    def six(self,s,p):
        key=(np.ascontiguousarray(s,dtype='<f8').tobytes(),np.ascontiguousarray(p,dtype='<f8').tobytes())
        if key not in self.cache:
            self.cache[key]=registered_surface(self.model,self.q,s,p)
            if len(self.cache)>18:self.cache.popitem(last=False)
        return self.cache[key]
    def derivative(self,d):
        parent=self
        class Variation:
            def six(self,s,p):
                # The transfer, three hard lifts, and true angular jets are holomorphic in the real shape coefficients.
                return registered_surface(parent.model,parent.q+1j*2.**-65*np.asarray(d),s,p).imag/2.**-65
        return Variation()


class World(lift.World):
    def cached(self,q):
        key=np.asarray(q,dtype='<f8').tobytes()
        if key in self.cache:
            self.cache.move_to_end(key);return self.cache[key]
        at=Atlas(q);self.cache[key]=at
        if len(self.cache)>32:self.cache.popitem(last=False)
        return at


class Candidate(lift.Candidate):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs);old=self.world
        self.world=World.__new__(World);self.world.__dict__.update(vars(old));self.port_id=[VERSION,self.port_id,POLES]

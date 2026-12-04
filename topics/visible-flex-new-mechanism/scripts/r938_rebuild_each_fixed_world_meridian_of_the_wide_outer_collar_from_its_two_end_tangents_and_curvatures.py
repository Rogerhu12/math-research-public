"""Fully spatial meridian targets in chord coordinates, retaining both actual end two-jets."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq


@lru_cache(maxsize=12)
def quadrature(n):
    x,w=np.polynomial.legendre.leggauss(n)
    return (x+1)/2,w/2


def plane(v,phi):
    return np.stack((v[...,0]*np.cos(phi)+v[...,1]*np.sin(phi),v[...,2]),axis=-1)


def left(v):
    return np.stack((-v[...,1],v[...,0]),axis=-1)


def dot(a,b):
    return np.sum(a*b,axis=-1)


def split(c,t):
    a=[c[0]];b=[c[-1]]
    while len(c)>1:
        c=(1-t)*c[:-1]+t*c[1:]
        a.append(c[0]);b.append(c[-1])
    return np.stack(a),np.stack(b[::-1])


class Meridian:
    def __init__(self,ends,lam,template,width,op):
        self.lam=lam;self.op=op
        P,V,H=ends;self.P=P;ch=P[1]-P[0];self.c=np.linalg.norm(ch)
        speed=np.linalg.norm(V,axis=-1)
        if self.c<1e-7 or speed.min()<1e-7:raise ValueError('Degenerate chord or end speed')
        self.t=ch/self.c;self.n=left(self.t);T=V/speed[:,None]
        self.end_cos=dot(T,self.t);q=dot(T,self.n)
        self.end_curve=dot(left(T),H)/speed**2
        if self.end_cos.min()<=op['end_cos_floor']:raise ValueError('End tangent fails the forward chord graph')
        # Each polynomial coefficient has the form A + w B with B nonnegative.
        k=self.c*self.end_curve
        if template=='quartic':
            c=np.array([q[0],q[0]+k[0]/3,q[1]-k[1]/3,q[1]])
            c=np.r_[c[0],[(i*c[i-1]+(4-i)*c[i])/4 for i in range(1,4)],c[-1]]
            c[2]=0;v=np.zeros(5);v[2]=1
            coeff=np.stack((c,v),axis=-1)[:,None,:];br=np.array([0.,1.])
        elif template=='end_ramps':
            if not 0<width<.5:raise ValueError('Nonoverlapping end ramps required')
            one=np.array([0.,1.])
            lo=np.array([[q[0],0],[q[0]+width*k[0]/3,0],one,one]);hi=np.array([one,one,[q[1]-width*k[1]/3,0],[q[1],0]])
            coeff=np.stack((lo,np.tile(one,(4,1)),hi),axis=1);br=np.array([0.,width,1-width,1.])
        else:raise ValueError('Unknown meridian template')
        self.poly=BPoly(coeff,br)
        roots=[]
        for j in range(len(br)-1):
            pieces=[coeff[:,j,:]]
            for _ in range(3):pieces=[v for p in pieces for v in split(p,.5)]
            roots.extend(pieces)
        l,u=-64.,64.;lim=op['q_limit']
        for c,b in np.concatenate(roots,axis=0):
            if b<0:raise ArithmeticError('Signed angular bracket')
            if b>0:l=max(l,(-lim-c)/b);u=min(u,(lim-c)/b)
            elif abs(c)>lim:raise ValueError('An end control leaves the permitted turning interval')
        if l>=u:raise ValueError('No admissible turning parameter interval')
        self.breaks=np.unique(np.r_[br,np.linspace(0.,1.,op['integration_panels']+1)])
        self.nodes,self.weights=quadrature(op['gauss_order'])
        def full(v):return self.partial(self.breaks[:-1],self.breaks[1:],v).sum()
        fl,fu=full(l),full(u)
        if fl>0 or fu<0:raise ValueError('The two signed closing integrals do not bracket zero')
        self.weight=brentq(full,l,u,xtol=2.e-14,rtol=5.e-15)
        self.prefix=np.r_[0.,np.cumsum(self.partial(self.breaks[:-1],self.breaks[1:],self.weight))]
        self.closure=float(abs(self.prefix[-1])*self.c)
        mesh=np.unique(np.r_[self.breaks,np.linspace(0.,1.,op['height_samples'])])
        sample=self.at(mesh)
        self.eta_floor=float(sample[3].min());self.minimum_r=float(sample[0][:,0].min())
        if self.minimum_r<=0 or self.eta_floor<=op['height_floor']:raise ValueError('Sampled chord image loses radius or monotone height')
        self.world_curvature=float(abs(sample[2]).max())
        self.end_residual=float(np.max(abs(sample[2][[0,-1]]-self.end_curve)))

    def partial(self,a,b,w):
        x=a[:,None]+(b-a)[:,None]*self.nodes
        qr=self.poly(x);q=qr[...,0]+w*qr[...,1]
        if np.max(abs(q))>=1:raise ValueError('Chord angle reached a vertical tangent')
        return (b-a)*np.sum(self.weights*q/np.sqrt(1-q*q),axis=1)

    def at(self,x):
        x=np.asarray(x);i=np.clip(np.searchsorted(self.breaks,x,side='right')-1,0,len(self.prefix)-2)
        h=self.prefix[i]+self.partial(self.breaks[i],x,self.weight)
        P=self.P[0]+self.c*(x[:,None]*self.t+h[:,None]*self.n)
        c=self.poly(x);d=self.poly(x,nu=1);w=self.weight;q=c[:,0]+w*c[:,1]
        sig=np.sqrt(1-q*q);T=sig[:,None]*self.t+q[:,None]*self.n
        k=(d[:,0]+w*d[:,1])/self.c;r,z=P.T
        if r.min()<=0:raise ValueError('Nonpositive chord radius')
        grad=np.stack((-self.lam*z/r**(self.lam+1),r**(-self.lam)),axis=1)
        v=dot(grad,T)
        return P,T,k,v

    def radial_three(self,E):
        eta,eta_a,eta_aa=E;lam=self.lam
        endpoints=self.P[:,1]*self.P[:,0]**(-lam)
        if endpoints[1]<=endpoints[0] or np.min(eta)<endpoints[0]-2e-10 or np.max(eta)>endpoints[1]+2e-10:
            raise ValueError('Original height register leaves the two-end interval')
        x=np.clip((eta-endpoints[0])/(endpoints[1]-endpoints[0]),0.,1.);up=np.ones_like(x);lo=np.zeros_like(x)
        for j in range(35):
            P,T,k,v=self.at(x);r,z=P.T
            y=z/r**lam;res=y-eta
            if np.max(abs(res))<1e-12:break
            if np.min(v)<=0:raise ValueError('Monotone height failed during inversion')
            done=abs(res)<2.e-13
            up=np.where(res>0,x,up);lo=np.where(res<0,x,lo)
            xn=x-res*dot(T,self.t)/(self.c*v)
            x=np.where(done,x,np.where((lo<xn)&(xn<up),xn,(lo+up)/2))
        P,T,k,v=self.at(x);r,z=P.T;err=float(np.max(abs(z/r**lam-eta)))
        if err>2.e-10 or v.min()<=0:raise ValueError('Physical height inverse did not converge')
        n=left(T);rE=T[:,0]/v
        second=lam*(lam+1)*z*T[:,0]**2/r**(lam+2)-2*lam*T[:,0]*T[:,1]/r**(lam+1)
        En=-lam*z*n[:,0]/r**(lam+1)+n[:,1]*r**(-lam)
        rEE=k*n[:,0]/v**2-T[:,0]*(second+k*En)/v**3
        return np.stack((r,rE*eta_a,rEE*eta_a**2+rE*eta_aa)),err


def targets(surface,z,x,u,interval,spec,op):
    low,high=interval
    if not 0<=low<high<=1:raise ValueError('Invalid physical collar interval')
    W,_=surface.fields(np.asarray([low,high]),u,z,True)
    P=np.stack([plane(W[j],u) for j in (0,1,3)])
    _,A=surface.fields(x,u,z,True);r=A['radius'][[0,1,3]].copy();E=A['eta'][[0,1,3]]
    out=r.copy();inside=(x>=low)&(x<=high);valid=np.zeros(len(u),bool);rows=[];failures={}
    for j,phi in enumerate(u):
        try:
            curve=Meridian(P[:,:,j],surface.lam,spec['template'],spec.get('width',0.),op)
            rr,err=curve.radial_three(E[:,inside,j])
            out[:,inside,j]=rr;valid[j]=True
            rows.append(dict(phi=float(phi),weight=curve.weight,position_closure=curve.closure,inverse_residual=err,
                planar_curvature=curve.world_curvature,end_curvatures=curve.end_curve.tolist(),end_error=curve.end_residual,
                min_height_arclength_speed=curve.eta_floor,min_radius=curve.minimum_r))
        except (ValueError,ArithmeticError,RuntimeError) as error:
            key=str(error);failures[key]=failures.get(key,0)+1
    return out,r,A,valid,dict(interval=list(interval),template=spec,valid_angular_generators=int(valid.sum()),total_angles=len(u),failures=failures,
                              successful_rows=rows)

"""Bend whole horizontal sections with an integrated half-angle polynomial and evaluate one spatial two-jet."""
from fractions import Fraction as F
from math import comb
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import lsq_linear
from scipy.stats import qmc
import r938_tilt_a_whole_nonround_registered_polar_cap_about_its_true_pole_and_bend_the_full_annulus_by_global_ambient_diffeomorphisms as previous

def product(x,y):
    p=len(x)-1;q=len(y)-1
    return [sum(x[i]*y[k-i]*comb(p,i)*comb(q,k-i) for i in range(max(0,k-q),min(k,p)+1))/comb(p+q,k)
            for k in range(p+q+1)]

def add(x,y,sign=1):
    n=max(len(x),len(y))
    return [i+sign*j for i,j in zip(product(x,[1]*(n-len(x)+1)),product(y,[1]*(n-len(y)+1)))]

def primitive(x,width):
    out=[0*x[0]]
    for v in x:out.append(out[-1]+width*v/len(x))
    return out

def minimum_controls(x,depth):
    if depth==0 or min(x)>0:return min(x)
    left=[x[0]];right=[x[-1]]
    while len(x)>1:
        x=[(p+q)/2 for p,q in zip(x,x[1:])]
        left.append(x[0]);right.append(x[-1])
    return min(minimum_controls(left,depth-1),minimum_controls(right[::-1],depth-1))

def evaluate(co,z,l,r,order=0):
    spline=BPoly(np.asarray(co,dtype=float)[:,None],[l,r])
    return spline(np.clip(z,l,r),nu=order)

class Beam:
    def __init__(self,raw,speed,opts):
        self.raw=np.asarray(raw);self.speed=np.asarray(speed)
        self.l,self.r=opts['z_interval'];self.width=opts['horizontal_strip']
        self.g,self.d,self.n,self.e,self.p=self.parameters(float)
        self.ch=primitive(product(self.d,[2*x for x in self.g]),self.r-self.l)
        self.cv=primitive(product(self.d,add([1.],product(self.g,self.g),-1)),self.r-self.l)
        self.rotation=np.stack([self.turn(b,self.g[-1]) for b in np.eye(3)],axis=1)
        self.translation=self.e*(self.p+self.ch[-1])+np.array([0.,0.,self.l+self.cv[-1]])-self.rotation@(self.p*self.e+np.array([0.,0.,self.r]))

    def parameters(self,cast):
        c=list(map(cast,self.raw));h=c[0];n=[(1-h*h)/(1+h*h),2*h/(1+h*h),cast(0)]
        e=[n[1],-n[0],cast(0)]
        g=[cast(0)]*3+c[2:6]+[c[1]]*3
        d=[cast(1)]*3+list(map(cast,self.speed))+[1/(1+c[1]**2)]*3
        return g,d,np.asarray(n),np.asarray(e),c[6]

    def turn(self,x,g):
        g=np.asarray(g);q=1+g*g;co=(1-g*g)/q;si=2*g/q
        return co[...,None]*x+si[...,None]*np.cross(self.n,x)+(1-co)[...,None]*np.sum(self.n*x,axis=-1)[...,None]*self.n

    def signs(self,exact=False):
        cast=(lambda v:F(float(v))) if exact else float
        g,d,_,_,_=self.parameters(cast);one=[cast(1)];g2=product(g,g)
        q=add(one,g2);width=cast(self.r)-cast(self.l)
        gp=[(len(g)-1)*(y-x)/width for x,y in zip(g,g[1:])]
        numer=product(d,product(q,q));base=product(g2,q)
        vals=[]
        for t in [-cast(self.width),cast(self.width)]:
            m=add(numer,[-2*t*v for v in gp])
            vals.extend((minimum_controls(add(m,base,-1),3),minimum_controls(add(q,product(g2,m),-1),3)))
        return [float(v) for v in vals]

    def hard(self,x,n):
        return x@self.rotation.T+self.translation,n@self.rotation.T

    def field(self,w):
        x=w[0];z=x[...,2];h=x.copy();h[...,2]=0;h-=self.p*self.e
        g=evaluate(self.g,z,self.l,self.r);dg=evaluate(self.g,z,self.l,self.r,1);ddg=evaluate(self.g,z,self.l,self.r,2)
        d=evaluate(self.d,z,self.l,self.r);dp=evaluate(self.d,z,self.l,self.r,1)
        q=1+g*g;rate=2*dg/q;drate=2*ddg/q-4*g*dg*dg/q**2
        t=np.sum(h*self.e,axis=-1);m=d*q-rate*t;mz=dp*q+2*d*g*dg-drate*t
        after=np.maximum(z-self.r,0.);below=np.minimum(z-self.l,0.)
        cs=self.p+evaluate(self.ch,z,self.l,self.r)+after*2*self.g[-1]/(1+self.g[-1]**2)
        cz=self.l+evaluate(self.cv,z,self.l,self.r)+below+after*(1-self.g[-1]**2)/(1+self.g[-1]**2)
        center=cs[...,None]*self.e;center[...,2]=cz
        out=[center+self.turn(h,g)]
        for i in (1,2):
            u=w[i].copy();u[...,2]*=m;out.append(self.turn(u,g))
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            u=w[k].copy();zi=w[i,...,2];zj=w[j,...,2]
            u+=(m*rate*zi*zj)[...,None]*self.e
            ti=np.sum(w[i]*self.e,axis=-1);tj=np.sum(w[j]*self.e,axis=-1)
            u[...,2]=m*w[k,...,2]+mz*zi*zj-rate*(ti*zj+tj*zi)
            out.append(self.turn(u,g))
        return np.stack(out)

    def strict_rigid(self):
        g,d,n,e,p=self.parameters(lambda v:F(float(v)));span=F(self.r)-F(self.l)
        h=primitive(product(d,[2*v for v in g]),span)[-1]
        z=primitive(product(d,add([F(1)],product(g,g),-1)),span)[-1]
        k=g[-1];co=(1-k*k)/(1+k*k);si=2*k/(1+k*k)
        eye=np.array([[F(i==j) for j in range(3)] for i in range(3)],dtype=object)
        skew=np.array([[0,0,n[1]],[0,0,-n[0]],[-n[1],n[0],0]],dtype=object)
        R=co*eye+si*skew+(1-co)*np.outer(n,n)
        end=(p+h)*e+np.array([0,0,F(self.l)+z],dtype=object)
        return R,end-R@(p*e+np.array([0,0,F(self.r)],dtype=object))

def envelope(obj,lower,orig,cap,pose,shift,phase,M):
    reg=previous.registered;a=reg.a
    rr,translation=obj.strict_rigid()
    R=[[a(v) for v in row] for row in rr];mv=[a(v) for v in translation]
    yaw=a(float(pose[0]));co,si=yaw.cos(),yaw.sin()
    def old(v):return [co*v[0]-si*v[1],si*v[0]+co*v[1],v[2]]
    def turn(v):return [reg.gate.dot(row,v) for row in R]
    def position(v):
        x=old([b+a(float(c)) for b,c in zip(v,shift)])
        return [b+c for b,c in zip(turn([v+a(float(w)) for v,w in zip(x,pose[1:4])]),mv)]
    moved=[(position(x),turn(old(n))) for x,n in orig]
    H=position([a(0),a(0),a(float(cap[1]))])[2]
    return (*reg.registered_envelope(lower,moved,cap,[0.]*4,[0.]*3,phase,1.,M),H)

def local_targets(U,P,df):
    # The existing orthonormal material frame gives I_h + m^2 v v^T exactly.
    h=U[:,:,:2]@np.swapaxes(U[:,:,:2],1,2);v=U[:,:,2];v2=(v*v).sum(axis=1)
    parallel=np.einsum('ni,nij,nj->n',v,h,v)
    target=np.sqrt(np.clip((v2-parallel)/np.maximum(v2*v2,1e-20),.35**2,2.7**2))
    # A pre-existing boundary potential fixed on both rims supplies an independent condition.
    b=P[:,:,:2]@np.swapaxes(P[:,:,:2],1,2)-df[:,:,None]*df[:,None,:]
    z=P[:,:,2];length=(z*z).sum(axis=1);direction=z/np.sqrt(np.maximum(length[:,None],1e-20));normal=direction[:,::-1].copy();normal[:,0]*=-1
    pp=np.einsum('ni,nij,nj->n',normal,b,normal);nn=np.einsum('ni,nij,nj->n',direction,b,direction)
    pn=np.einsum('ni,nij,nj->n',normal,b,direction)
    floor=np.sqrt(np.maximum(0.,(pn*pn/np.maximum(pp,1e-18)-nn)/np.maximum(length,1e-18)))
    return target,np.minimum(v2,.99),np.clip(floor,0.,2.7),(pp>1e-9)&(length>1e-9)

def fit(raw,W,U,P,df,opts,importance):
    test=Beam(raw,[0.]*4,opts);z=W[0,...,2].ravel();lo,hi=opts['z_interval']
    g=evaluate(test.g,z,lo,hi);gp=evaluate(test.g,z,lo,hi,1)
    t=(W[0].reshape(-1,3)@test.e-test.p)
    offset=evaluate(test.d,z,lo,hi)*(1+g*g)-2*gp*t/(1+g*g)
    basis=BPoly(np.eye(10)[:,None,:],[lo,hi])(np.clip(z,lo,hi))[:,3:7]*(1+g*g)[:,None]
    target,weights,floor,valid=local_targets(U,P,df)
    w=weights/np.sqrt(len(z));p=importance*valid*np.maximum(.1,np.minimum(floor,1.6))/np.sqrt(len(z))
    system=np.vstack((basis*w[:,None],basis*p[:,None],.055*np.eye(4),.12*np.diff(np.eye(4),axis=0)))
    y=np.r_[w*(target-offset),p*(np.maximum(floor,1.)-offset),np.ones(4)*.055,np.zeros(3)]
    speed=lsq_linear(system,y,bounds=opts['speed_box']).x
    return Beam(raw,speed,opts)

def candidates(opts):
    s=qmc.Sobol(8,scramble=True,seed=opts['seed']).random_base2(opts['power'])
    for row in s:
        t=(row[1]*2-1)*opts['heading'];b=(row[2]*2-1)*opts['middle'];
        c=(row[3]*2-1)*opts['middle'];profile=t*np.array([.12,.34,.66,.88])+np.array([b,.6*b+.25*c,.25*b+.6*c,c])
        yield np.r_[np.tan((row[0]-.5)*np.pi),t,profile,(row[4]*2-1)*opts['pivot_offset']],.1+1.55*row[5]

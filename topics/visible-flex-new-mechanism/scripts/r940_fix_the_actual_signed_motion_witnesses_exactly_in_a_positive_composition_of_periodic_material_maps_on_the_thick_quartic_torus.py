"""Registered periodic material coordinate increments with exact point constraints and a global Lipschitz certificate."""
from fractions import Fraction as Q
from math import factorial
import numpy as np

class Anchors:
    def __init__(self,marks):
        self.z=np.unique(np.mod(marks,1.),axis=0)
        z=[[Q.from_float(float(x)) for x in point] for point in self.z]
        def md(x,y):return min(abs(x-y),1-abs(x-y))
        upper=min([Q(1,16)]+[max(md(a,b) for a,b in zip(p,q))/3 for i,p in enumerate(z) for q in z[i+1:]])
        self.rq=Q(1)
        while self.rq>upper:self.rq/=2
        self.r=float(self.rq)
        assert self.r>0
        self.rational=z
    def bump(self,z):
        delta=np.mod(z[:,None,:]-self.z[None]+.5,1.)-.5
        u=np.maximum(0.,1.-(delta*delta).sum(2)/self.r**2)
        return u**3,-6*u[:,:,None]**2*delta/self.r**2
    def extra_points(self,offset,n=12):
        angles=2*np.pi*(np.arange(n)+offset)/n
        directions=np.stack([np.cos(angles),np.sin(angles)],1)
        return np.concatenate([self.z]+[(self.z[:,None]+r*self.r*directions[None]).reshape(-1,2)%1 for r in (.25,.55,.80)])

def basis_fields(z,b,anchors=None):
    a=2*np.pi*(z@b.wave.T);den=1+(b.wave*b.wave).sum(1);v=np.exp(1j*a)/den
    P=np.c_[np.ones(len(z)),v.real,v.imag];d=[]
    for k in (0,1):
        p=v*(2j*np.pi*b.wave[:,k]);d.append(np.c_[np.zeros(len(z)),p.real,p.imag])
    D=np.stack(d,axis=1)
    if anchors is not None:
        v0,_=basis_fields(anchors.z,b);chi,dchi=anchors.bump(z)
        P-=chi@v0
        D-=np.einsum('pad,ak->pdk',dchi,v0)
    return P,D

def clock(t,nt):
    u=np.clip(t*(nt-1),0,nt-1);i=min(int(np.floor(u)),nt-2);a=u-i
    return [(j,v) for j,v in ((i,1-a),(i+1,a)) if v>0]

def increment(z,J,t,C,b,anchors,scale):
    p,d=basis_fields(z,b);a=np.zeros_like(z);g=np.zeros_like(J);pc=dc=None
    for k,w in clock(t,len(C)):
        if k==0 or k==len(C)-1:
            if pc is None:pc,dc=basis_fields(z,b,anchors)
            u,v=pc,dc
        else:u,v=p,d
        a+=w*(u@C[k].T);g+=w*np.einsum('pjk,ik->pij',v,C[k])
    return (z+scale*a)%1.,(np.eye(2)+scale*g)@J

def gram(w,z,J):
    W=w.jets(z,False);T=np.stack([W[1,0],W[0,1]],1)
    U=J.swapaxes(1,2)@T
    return U@U.swapaxes(1,2)

def ray_rows(w,z,e,b,anchors):
    W=w.jets(z,False);T=np.stack([W[1,0],W[0,1]],1);H=np.stack([2*W[2,0],W[1,1],W[1,1],2*W[0,2]],1).reshape(-1,2,2,3)
    u=np.einsum('pa,pai->pi',e,T);h=np.einsum('pa,pabi,pi->pb',e,H,u);v=np.einsum('pi,pbi->pb',u,T)
    f,df=basis_fields(z,b,anchors);de=np.einsum('pa,pak->pk',e,df)
    return 2*(h[:,:,None]*f[:,None,:]+v[:,:,None]*de[:,None,:]).reshape(len(z),-1)

# A fixed rational interval of radius 2e-15 encloses sin/cos of the reduced argument.
# Reduction to a nearest quarter-turn makes the Taylor argument <=π/4.
def sine_cos_rational(turn):
    k=int(4*turn+Q(1,2)) if turn>=0 else -int(-4*turn+Q(1,2))
    u=2*Q(3141592653589793,10**15)*(turn-Q(k,4))
    ss=sum((-1)**j*u**(2*j+1)/factorial(2*j+1) for j in range(11))
    cc=sum((-1)**j*u**(2*j)/factorial(2*j) for j in range(12))
    return [(ss,cc),(cc,-ss),(-ss,-cc),(-cc,ss)][k%4]

class ChartCertificate:
    def __init__(self,anchor,b):
        self.anchor=anchor;wave=[list(map(int,k)) for k in b.wave];n=len(wave)
        self.den=[1+i*i+j*j for i,j in wave]
        self.der=[Q(0)]+2*[Q(44,7)*(abs(i)+abs(j))/d for (i,j),d in zip(wave,self.den)]
        self.errors=[Q(0)]+2*[Q(2,10**15)/d for d in self.den]
        self.P=[]
        for x,y in anchor.rational:
            trig=[sine_cos_rational((i*x+j*y)%1) for i,j in wave]
            self.P.append([Q(1)]+[c/d for (s,c),d in zip(trig,self.den)]+[s/d for (s,c),d in zip(trig,self.den)])
    def bound(self,C):
        costs=[]
        for k,block in enumerate(C):
            c=[[Q.from_float(float(y)) for y in row] for row in block]
            v=sum(abs(y)*d for row in c for y,d in zip(row,self.der))
            if k in (0,len(C)-1):
                err=sum(abs(y)*d for row in c for y,d in zip(row,self.errors))
                h=max(sum(abs(sum(y*e for y,e in zip(row,p))) for row in c) for p in self.P)+err
                v+=6*h/self.anchor.rq
            costs.append(v)
        return max(costs)

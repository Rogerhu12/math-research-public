"""A directed curvature, ball and common Q-flow support check in a regular polar frame on the closed sphere."""
import argparse,hashlib,importlib,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
g=importlib.import_module('199e704e_normal_closed_sphere_gram');t=g.t;k=g.k
def elevate(A,d):
    n=len(A)-1
    return np.array([sum(A[j]*Q(math.comb(n,j)*math.comb(d-n,i-j),math.comb(d,i)) for j in range(max(0,i-d+n),min(n,i)+1)) for i in range(d+1)])
def combine(A,B):
    d=max(len(A),len(B))-1;return elevate(A,d)+elevate(B,d)
def factor(A,h,j):
    for _ in range(j):
        if A[0].any():raise ValueError('missing exact polar cancellation')
        n=len(A)-1;A=np.stack([n*A[i+1]/((i+1)*h) for i in range(n)])
    return A
def sample(a,co,si,K,delta):
    z=np.asarray(a,dtype=np.float64);z[:,1:-1]*=2
    w=z[...,0].transpose(0,2,1);v=z[...,1].transpose(0,2,1);norm=2+np.ceil(np.sum(abs(z),axis=(1,3)).max());normd=2+np.ceil(np.sum(abs(z)*K[None,:,None,None],axis=(1,3)).max());t2=2+np.ceil(np.sum(abs(z)*(K*K)[None,:,None,None],axis=(1,3)).max())
    A=w@co-v@si;A1=-(w*K)@si-(v*K)@co;E=t.up(norm*2e-12+t.up(delta*t.up(abs(A1)+normd*2e-12))+t.up(delta*delta*t2*.51))
    l=t.dn(A-E).min(0);h=t.up(A+E).max(0);return [(l[i],h[i]) for i in range(3)]
def run(a):
    world=a.world;sha=hashlib.sha256(world.read_bytes()).hexdigest()
    if sha!=a.sha:raise ValueError('world identity')
    d=np.load(world);disk=a.patch=='disk';H=d['disk_jet' if disk else 'waist_center_jet'];D=d['disk_radial' if disk else 'meridional'];edges=list(map(Q,D));K=np.arange(H.shape[2]);end=g.seam(d);N=a.angles
    if not(1024<=N<=32768 and N&(N-1)==0 and len(K)<=513):raise ValueError('angle budget')
    co,si=k.certified_angles(N,np.array([1]));i=K[:,None]*np.arange(N)%N;co=co[0][i];si=si[0][i];delta=t.up(3.141592653589794/N)
    C=(t.dn(3.64),t.up(3.64));R=(t.dn(1.3625),t.up(1.3625));tau=(t.dn(.2735),t.up(.2735));six=(1/16,1/16);bad=[];mins=np.full(8,np.inf);leaves=0
    def core(bank,lo,hi,masks,depth):
        nonlocal leaves,mins
        values=[sample(A,co,si,K,delta) for A in bank];x,v,u,ss,sm,mm=values
        if disk and lo:
            # Only the mixed and angular angular-frame entries have polar denominators.
            inv=(np.nextafter(float(1/hi),-np.inf),np.nextafter(float(1/lo),np.inf));inv2=t.sq(inv)
            for ix in (2,4,5):
                sc=inv if ix==2 else inv2
                if masks[ix]:values[ix]=[t.mul(c,sc) for c in values[ix]]
            x,v,u,ss,sm,mm=values
        n=t.cross(v,u);n=n if disk else [t.neg(u0) for u0 in n];L=t.root(t.norm(n));cl=t.mul(C,L);E=t.mul(cl,t.norm(v));G=t.mul(cl,t.norm(u));F=t.mul(cl,t.dot(v,u));a0=t.dot(n,ss);b=t.dot(n,sm);c=t.dot(n,mm)
        qdot=t.add(t.mul(six,t.mul(x[0],n[0])),t.add(t.mul(x[1],n[1]),t.mul(x[2],n[2])));den=t.add(t.mul(six,t.sq(n[0])),t.add(t.sq(n[1]),t.sq(n[2])))
        rows=[L,t.add(E,a0),t.sub(t.mul(t.add(E,a0),t.add(G,c)),t.sq(t.add(F,b))),t.sub(E,a0),t.sub(t.mul(t.sub(E,a0),t.sub(G,c)),t.sq(t.sub(F,b))),t.sub(t.sq(R),t.norm(x)),qdot,t.sub(t.mul(qdot,L),t.mul(tau,den))]
        row=np.array([np.min(z[0]) for z in rows])
        if np.isfinite(row).all() and row.min()>0:mins=np.minimum(mins,row);leaves+=1;return True
        if depth>=a.depth:return False
        mid=(lo+hi)/2;l=[k.restrict(A,Q(0),Q(1,2)) for A in bank];r=[k.restrict(A,Q(1,2),Q(1)) for A in bank]
        return core(l,lo,mid,masks,depth+1) and core(r,mid,hi,masks,depth+1)
    for i0 in range(a.start,min(a.end,len(edges)-1)):
        lo,hi=edges[i0:i0+2];h=hi-lo;J=g.jet(H[i0:i0+2])
        if not disk and i0==len(edges)-2:J[1]=end
        P,V=k.controls(*J,h);U=t.deriv(P,K);U2=t.deriv(U,K);M=t.deriv(V,K);S=4*(V[1:]-V[:-1])/h;masks=[False]*6
        if disk:
            r=np.array([lo,hi]);M=combine(g.mul(M,r),-U);U2=combine(U2,g.mul(V,r))
            if not lo:U=factor(U,h,1);M=factor(M,h,2);U2=factor(U2,h,2)
            else:masks[2]=masks[4]=masks[5]=True
        if not core([P,V,U,S,M,U2],lo,hi,masks,0):bad.append(i0)
        if i0%100==0:print(json.dumps(dict(index=i0,undecided=len(bad),minima=mins.tolist())),flush=True)
    print(json.dumps(dict(sha=sha,patch=a.patch,start=a.start,end=min(a.end,len(edges)-1),leaves=leaves,unresolved=bad,minima=mins.tolist())),flush=True)
    if not leaves or bad:raise ArithmeticError('nonpositive or missing geometry rows')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('world',type=Path);p.add_argument('sha');p.add_argument('patch',choices=('disk','shoulder'));p.add_argument('--angles',type=int,default=2048);p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int,default=1000000);p.add_argument('--depth',type=int,default=4);run(p.parse_args())

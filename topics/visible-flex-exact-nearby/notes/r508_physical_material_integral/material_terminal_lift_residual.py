"""Directed zero-trace residual for specified polynomial endpoint lifts."""
import argparse
import json
import math
import struct
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import solve
from material_terminal_design import Meridian
from r508_material_scalar import Ball,EPS

def choose(n,k):return math.comb(n,k)
def plus(a,b):return Ball(a.c+b.c, a.r+b.r+(np.abs(a.c)+np.abs(b.c)+a.r+b.r)*EPS+1e-260)
def matvec(A,x):
    c=A.c@x.c
    n=len(x.c);total=np.abs(A.c)@x.mag()+np.broadcast_to(A.r,A.c.shape)@x.mag()
    radius=np.abs(A.c)@np.broadcast_to(x.r,x.c.shape)+np.broadcast_to(A.r,A.c.shape)@x.mag()
    return Ball(c,(radius+total*((n+8)*EPS))*(1+(n+8)*EPS)+1e-250)

def restrict(a,l,r,L,R):
    def split(z,t):
        left=[];right=[]
        while len(z)>1:
            left.append(z[0]);right.append(z[-1])
            z=[x*(1-t)+y*t for x,y in zip(z,z[1:])]
        return left+z,z+right[::-1]
    left=a if r==R else split(a,(Ball(r)-L)/(Ball(R)-L))[0]
    return left if l==L else split(left,(Ball(l)-L)/(Ball(r)-L))[1]

def elevate(a):
    n=len(a);out=[a[0]]
    for k in range(1,n):out.append((a[k-1]*k+a[k]*(n-k))/n)
    return out+[a[-1]]

def product(a,b):
    p,q=len(a)-1,len(b)-1
    out=[]
    for k in range(p+q+1):
        z=Ball(np.zeros_like(b[0].c))
        for i in range(max(0,k-q),min(p,k)+1):
            z=plus(z,matvec(a[i],b[k-i])*(choose(p,i)*choose(q,k-i))/choose(p+q,k))
        out.append(z)
    return out

def lift_basis(x,p):
    val=np.array([choose(p,j)*x**j*(1-x)**(p-j) for j in range(p+1)])
    m=np.array([choose(p-1,j)*x**j*(1-x)**(p-1-j) for j in range(p)])
    return val,p*(np.r_[0.,m]-np.r_[m,0.])

def read(path):
    result=[]
    with open(path,'rb') as f:
        if f.read(10)!=b'MTERM001\x08\x04':raise ValueError('bank format')
        while h:=f.read(80):
            l,r,*e=struct.unpack('<10d',h)
            s=np.zeros((4,4,709))
            for k in range(32):
                n=struct.unpack('<H',f.read(2))[0]
                if k<16:s[k//4,k%4,:n]=np.frombuffer(f.read(8*n),'<f8')
                else:f.seek(8*n,1)
            if result and result[-1][1]!=l:raise ValueError('gap in input')
            result.append((l,r,e,s))
    return result

class Energy(Meridian):
    def matrices(self,c):
        d,s,x,v=c
        row=lambda b,k:Ball(b.c[k],b.r[k] if np.ndim(b.r) else b.r)
        mass=lambda b:(row(b,self.diff)+row(b,self.add))*.5
        S=(row(s,self.add)+row(s,self.diff)*self.sign)*(-1.5*self.j)
        X=(row(x,self.diff)-row(x,self.add))*(4.5*self.i*self.j)+mass(v)
        return mass(d),S,X

def design(cells,E,p,left,right,all_traces=False,with_schur=False):
    L,R=cells[0][0],cells[-1][1];n=E.m+1
    k=np.zeros(((p+1)*n,(p+1)*n))
    nodes,weights=leggauss(p+3)
    for l,r,e,s in cells:
        for y,w in zip(nodes,weights):
            v,d=lift_basis(((l-L)+(.5+.5*y)*(r-l))/(R-L),p)
            d=d/(R-L)
            D,S,X=E.matrices([Ball(q@np.array([1.,y,y*y,y*y*y])) for q in s.transpose(0,2,1)])
            for i in range(p+1):
                for j in range(p+1):
                    k[n*i:n*(i+1),n*j:n*(j+1)]+=w*(r-l)*.5*(D.c*d[i]*d[j]+S.c*d[i]*v[j]+S.c.T*v[i]*d[j]+X.c*v[i]*v[j])
    if all_traces:
        z=np.zeros((p+1,n,2*n))
        z[0,:,:n]=np.diag(1/E.sqrtT);z[-1,:,n:]=np.diag(1/E.sqrtT)
    else:
        z=np.zeros((p+1,n));z[0,left]=1 if left==0 else np.sqrt(2.)
        if right>=0:z[-1,right]=1 if right==0 else np.sqrt(2.)
    z[1:-1]=solve(k[n:-n,n:-n],-k[n:-n,:n]@z[0]-k[n:-n,-n:]@z[-1],assume_a='sym').reshape(z[1:-1].shape)
    trial=[Ball(y.copy()) for y in z]
    if with_schur:
        if not all_traces:raise ValueError('complete traces required')
        zz=z.reshape(((p+1)*n,2*n));S=-np.vstack((k[:n]@zz,k[-n:]@zz))/np.tile(E.sqrtT,2)[:,None]
        return trial,(S+S.T)*.5
    return trial

def norm(a):return float(np.sqrt(np.sum(a.mag()**2))*(1+(np.size(a.c)+10)*EPS)+1e-185)
def extension(cells,U):
    p=len(U)-1;m=len(U[0].c)-1
    h=(Ball(cells[-1][1])-cells[0][0]).mag()
    if cells[0][0]<1/1024 or cells[-1][1]>11.96:raise ValueError('exterior comparison lift would leave the annulus')
    freq=3*np.arange(m+1);weight=np.where(freq,.5,1.)
    def energy(a,j):
        return float(np.sum(weight*(1+freq**2 if j else 1)*a.mag()**2)*(1+(m+20)*EPS)+1e-180)
    deriv=[(U[i+1]-U[i])*p/(Ball(cells[-1][1])-cells[0][0]) for i in range(p)]
    interior=h*(sum(energy(z,1) for z in U)/(p+1)+sum(energy(z,0) for z in deriv)/p)
    # Linear continuation to zero over a dyadic length at either end.
    t=1/1024
    outside=sum(energy(z,0)/t+t*energy(z,1)/3 for z in (U[0],U[-1]))
    return ((interior+outside)*(1+60*EPS))**.5*(1+8*EPS)


def measured(cells,E,U,local=None,calibration=None,pieces=None):
    p=len(U)-1;n=E.m+1
    L,R=cells[0][0],cells[-1][1];T=Ball(R)-L
    du=[(U[j+1]-U[j])*p/T for j in range(p)];carry=Ball(np.zeros_like(U[0].c));prior=0.
    records=[];mean=Ball(np.zeros_like(U[0].c));freq=3*np.arange(n);modelprior=0.;modelcost=0.
    if U[0].c.ndim==2:freq=freq[:,None]
    part_index=-1;end=L
    for l,r,e,s in cells:
        if pieces is not None and l==end:
            part_index+=1;start,end,U=pieces[part_index]
            if start!=l:raise ValueError('disconnected frozen trial')
            du=[(U[j+1]-U[j])*p/(Ball(end)-start) for j in range(p)]
        if local is not None:e=[(x+y)*(1+10*EPS) for x,y in zip(e,local(l,r))]
        L0,R0=(L,R) if pieces is None else (start,end)
        if not L0<=l<r<=R0:raise ValueError('bank straddles trial member')
        h=Ball(r)-l;v=restrict(U,l,r,L0,R0);d=restrict(du,l,r,L0,R0)
        matrices=[]
        for i in range(4):
            s0,s1,s2,s3=[Ball(s[:,i1,:]) for i1 in range(4)]
            a=(s0-s1+s2-s3,s0-s1/3-s2/3+s3,s0+s1/3-s2/3-s3,s0+s1+s2+s3)[i]
            matrices.append(E.matrices([a.at(j) for j in range(4)]))
        M,C,X=map(list,zip(*matrices))
        dc=product(M,d);cv=product(C,v)
        F=[plus(a,b) for a,b in zip(elevate(dc),cv)]
        ct=[Ball(a.c.T,np.broadcast_to(a.r,a.c.shape).T) for a in C]
        cd=product(ct,d);xv=product(X,v)
        G=[plus(a,b) for a,b in zip(elevate(cd),xv)]
        primitive=[carry]
        for g in G:primitive.append(plus(primitive[-1],g*h/len(G)))
        carry=primitive[-1]
        y=[a-b for a,b in zip(elevate(F),primitive)]
        for w in y:mean=plus(mean,w*h/(len(y)*T))
        dv=max(map(norm,d));av=max(norm(a*freq) for a in v);vv=max(map(norm,v))
        ef=(e[0]*dv+e[1]*av)*(1+100*EPS)
        eg=(3*E.m*e[1]*dv+3*E.m*e[2]*av+e[3]*vv)*(1+100*EPS)
        prior=(prior+h.mag()*eg)*(1+10*EPS)
        records.append((h,y,ef+prior))
        if calibration is not None:
            irr=calibration(l,r);ef0=irr[0]*dv+irr[1]*av;eg0=3*E.m*(irr[1]*dv+irr[2]*av)+irr[3]*vv
            modelprior=(modelprior+h.mag()*eg0)*(1+40*EPS)+1e-160
            modelcost+=h.mag()*(ef0+modelprior)**2*(1+40*EPS)
    base=pert=0.;k=0
    for h,y,error in records:
        # Jensen gives a directed upper for the exact Bernstein mass Gram.
        center=Ball(mean.c)
        base+=h.mag()*sum(norm(w-center)**2 for w in y)/len(y)
        pert+=h.mag()*error**2;k+=len(y)
    fee=1+(k+64)*EPS
    # Raw cos coefficient l2 for z' is at most sqrt(2) times the material norm.
    values=((2*base)**.5*fee,(2*pert)**.5*fee)
    if calibration is not None:return (*values,(2*modelcost)**.5*fee+1e-160)
    return values

def coercivity(path,m):
    rows=list(map(json.loads,Path(path).read_text().splitlines()))
    mus=rows.pop(0);v=max(x[2] for x in rows)
    h=Ball(rows[-1][1])-rows[0][0];pi=3.14159265358979
    ret=0.
    for i,mu in enumerate(mus):
        if any(x[3+i] is None for x in rows):continue
        rho=min(x[3+i] for x in rows)
        # Both angular multipliers have the complete analytic alias fee.
        fee=1e-18
        val=(Ball(mu)-fee)-(max(-rho,0.)+fee)*(3*m*h/pi)*(3*m*h/pi)-(v+fee)*(h/pi)*(h/pi)
        ret=max(ret,float(val.c-val.r))
    return ret

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('bank',type=Path);a.add_argument('cones',type=Path)
    a.add_argument('--degree',type=int,default=4);a.add_argument('--m',type=int,default=354)
    a.add_argument('--left',type=int,default=354);a.add_argument('--right',type=int,default=-1)
    a.add_argument('--local',type=Path);a.add_argument('--all-traces',action='store_true')
    a.add_argument('--batch',type=int,default=24)
    a.add_argument('--from-trace',type=int,default=0);a.add_argument('--until-trace',type=int)
    a.add_argument('--checkpoint',type=Path)
    z=a.parse_args();cells=read(z.bank);E=Energy(z.m)
    if z.all_traces and not z.local:raise ValueError('all-trace evaluation expects the locked coefficient table')
    if z.local:
        import hashlib
        stream=z.local.read_bytes()
        if hashlib.sha256(stream).hexdigest()!='eb2144198e18b67149e8bc52e410aaf0a75a6e78c39e7145d53ba30f1aeb7fa0':raise ValueError('incorrect locked local coefficients')
        table=[json.loads(x) for x in stream.splitlines()]
        def local(l,r):
            rr=[row for row in table if row[1]>l and row[0]<r]
            return [max(row[2+j] for row in rr) for j in range(4)]
        L,R=cells[0][0],cells[-1][1];h=(Ball(R)-L).mag();t=h/3.14159265358979
        DD,DS,DG,DV=local(L,R);omega=3*z.m*t
        d=coercivity(z.cones,z.m)-(DD+2*DS*omega+DG*omega**2+DV*t**2)*(1+100*EPS)-1e-13
        if d<=0:raise ValueError('locked local zero-end coercivity lost')
        U=design(cells,E,z.degree,z.left,z.right,z.all_traces)
        if z.all_traces:
            sqerr=0.;sqa=0.;sqb=0.
            end=2*(z.m+1) if z.until_trace is None else z.until_trace
            if not 0<=z.from_trace<end<=2*(z.m+1) or z.batch<=0:raise ValueError('invalid trace interval')
            for i in range(z.from_trace,end,z.batch):
                stop=min(i+z.batch,end)
                block=[Ball(u.c[:,i:stop]) for u in U]
                a0,b0=measured(cells,E,block,local);sqerr+=(a0+b0)**2;sqa+=a0*a0;sqb+=b0*b0
                if z.checkpoint:
                    with z.checkpoint.open('a') as f:print(json.dumps([i,stop,a0,b0,d]),file=f,flush=True)
            print(json.dumps(dict(m=z.m,degree=z.degree,left=L,right=R,traceInterval=[z.from_trace,end],traceCount=end-z.from_trace,
                residualCenterFrobenius=sqa**.5*(1+1e-11),residualRadiiFrobenius=sqb**.5*(1+1e-11),
                lockedDirichletCoercivity=d,scaledEndpointFormExcess=sqerr/d*(1+1e-10))));raise SystemExit(0)
        a0,b0=measured(cells,E,U,local)
        print(json.dumps(dict(m=z.m,degree=z.degree,left=L,right=R,angularTrace=z.left,opposite=z.right,
            residualCenter=a0,residualRadii=b0,lockedDirichletCoercivity=d,lockedEndpointFormExcess=(a0+b0)**2/d*(1+1e-11))));raise SystemExit(0)
    U=design(cells,E,z.degree,z.left,z.right);a,b=measured(cells,E,U)
    d=coercivity(z.cones,z.m)
    if not d>0:raise ValueError('zero-end gap not established')
    h=(Ball(cells[-1][1])-cells[0][0]).mag()
    J=(1+(1+(3*z.m)**2)*(h/3.14159265358979)**2)**.5*(1+20*EPS)
    energy=extension(cells,U)
    transfer=4.5e-6
    dnew=(d-transfer*J**2)*(1-50*EPS)
    nnew=(a+b+transfer*J*energy)*(1+50*EPS)
    if dnew<=0:raise ValueError('locked local Dirichlet transfer failed')
    print(json.dumps(dict(degree=z.degree,l=cells[0][0],r=cells[-1][1],m=z.m,
        left=z.left,right=z.right,frozenCenterResidual=a,coefficientResidual=b,
        zeroEndCoercivity=d,endpointEnergyExcess=(a+b)**2/d*(1+1e-12),
        comparisonExtensionH1=energy,lockedDerivativeLower=dnew,
        lockedEndpointEnergyExcess=nnew**2/dnew*(1+1e-12))))

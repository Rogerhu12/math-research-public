"""Sample a complete B cap and test an arclength-preserving map to a round hemisphere."""
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline, BPoly
from scipy.integrate import simpson

import coupled as source


def positions(side, grid, angular_count, mats, layers, time):
    k = source.yk if side else source.xk
    coeffs = (source.V0 if side else source.U0)[2 if time else 0, -1 if time else 0].copy()
    if not side:
        b, c = source.seam
        tail = source.V0[2 if time else 0,-1 if time else 0,-1].copy()
        coeffs[-1, 0] = tail[0]
        coeffs[-1, 1] = b * tail[1]
        coeffs[-1, 2] = c * tail[1] + b*b * tail[2]
    native = BPoly.from_derivatives(k, coeffs)
    maxmode = 210
    raw = np.zeros((2, len(grid), maxmode, 3))
    for degree in (0, 1):
        raw[degree, :, :26] = native(grid, nu=degree)

    for (h, m), f in source.spectral_position(side, time, mats).items():
        d = f.derivative()
        for i, x in enumerate(grid):
            q = source.q(x)
            raw[0, i, m, h] += float(f(q))
            raw[1, i, m, h] += float(d(q))

    for entry in layers:
        knots, L, val = source.shape(side, *entry)
        knots = [float(x) for x in knots]
        spline = BSpline([knots[0]]*5 + knots + [knots[-1]]*5,
                         np.array(val, dtype=float), 5)
        for degree in [0, 1]:
            field = spline(grid, nu=degree)
            for h in range(3):
                m = 2*np.arange(L)+(h != 2)
                raw[degree, :, :, h][:, m] += field[:, h*L:(h+1)*L]

    m = np.arange(maxmode)
    q = np.linspace(0., np.pi/2, angular_count)
    cos, sin = np.cos(m[:, None]*q), np.sin(m[:, None]*q)
    velocity, angular, position = [], [], []
    for h in range(3):
        table = sin if h == 1 else cos
        deriv = cos if h == 1 else -sin
        velocity.append(raw[1,:,:,h] @ table)
        angular.append(raw[0,:,:,h] @ (m[:,None]*deriv))
        position.append(raw[0,:,:,h] @ table)
    dr,dq,p = map(lambda x: np.stack(x,axis=2), (velocity, angular, position))
    return p, dr, dq


import os
from scipy.linalg import null_space, cho_factor, cho_solve, eigh


def coordinate(side,x):
    a,b=source.seam
    R=source.yk[-1]; X=source.xk[-1]
    total=R-a*X
    if side:return 1-x/total,np.full(len(x),-1/total)
    z=x-X
    width=min(X/8,.04*abs(a)/(abs(b)+1e-12))
    v=z/width;cut=np.maximum(0,1-v*v)
    lift=.5*b*z*z*cut**4
    deriv=b*z*cut**4-4*b*z*z*v*cut**3/width
    rho=R+a*z+lift
    assert np.max(a+deriv)<0
    return 1-rho/total,-(a+deriv)/total


def physical(nr,nq,time,source_data):
    mats,layers=source_data
    parts=[]
    for side,K in enumerate((source.xk,source.yk)):
        raw=(np.arange(nr)+.5)*K[-1]/nr
        if side:raw=raw[::-1]
        P,X,Y=positions(side,raw,nq,mats,layers,time)
        d,dd=coordinate(side,raw)
        X/=dd[:,None,None]
        weight=np.broadcast_to((np.abs(dd)*K[-1]/nr)[:,None],X.shape[:2]).copy()
        weight[:,[0,-1]]*=.5
        parts.append((d,P,X,Y,weight))
    d,P,X,Y,weight=[np.concatenate(col) for col in zip(*parts)]
    nx=np.linalg.norm(X,axis=2); e=X/nx[:,:,None]
    k=np.sum(X*Y,axis=2)/nx**2
    Z=Y-k[:,:,None]*X
    ny=np.linalg.norm(Z,axis=2);f=Z/ny[:,:,None]
    area=weight*nx*ny
    area/=area.sum()
    return dict(d=d,P=P,X=X,Y=Y,nx=nx,ny=ny,k=k,e=e,f=f,area=area,
                q=np.linspace(0,np.pi/2,nq))


class Space:
    def __init__(self,nr,modes,odd):
        knots=np.concatenate([np.zeros(5),np.linspace(0,1,nr+1),np.ones(5)])
        nb=len(knots)-6
        self.B=BSpline(knots,np.eye(nb),5)
        self.spec=[];start=0
        for h in range(3):
            for j in range(modes):
                m=2*j+(h!=2)
                waist=[0,2] if ((h!=2)==odd) else [1]
                tip=([1] if m==0 else [0,2] if m==1 else [0,1] if m==2 else [0,1,2])
                rows=np.array([self.B(0.,nu=v) for v in waist]+[self.B(1.,nu=v) for v in tip])
                rows/=np.linalg.norm(rows,axis=1)[:,None]
                N=null_space(rows)
                stop=start+N.shape[1]
                self.spec.append((h,m,N,slice(start,stop)))
                start=stop
        self.size=start

    def clock(self,h,angle,radial,theta,deriv=0):
        row=np.zeros(self.size)
        for b,m,N,sg in self.spec:
            if b!=h:continue
            trig=np.sin(m*theta) if h==1 else np.cos(m*theta)
            row[sg]=trig*(self.B(radial,nu=deriv)@N) if angle is None else (m==angle)*(self.B(radial,nu=deriv)@N)
        return row

    def fields(self,data):
        d,q=data['d'],data['q']
        B=self.B(d);D=self.B(d,nu=1)
        for h,m,N,sg in self.spec:
            a=m*q
            trig=np.sin(a) if h==1 else np.cos(a)
            ang=m*(np.cos(a) if h==1 else -np.sin(a))
            v=(D@N)[:,None,:]*trig[None,:,None]
            w=(B@N)[:,None,:]*ang[None,:,None]
            yield h,sg,v/data['nx'][:,:,None],(w-data['k'][:,:,None]*v)/data['ny'][:,:,None]

    def linear(self,data):
        shape=data['nx'].shape
        A=np.zeros((*shape,3,self.size))
        for h,sg,u,v in self.fields(data):
            e=data['e'][:,:,h,None];f=data['f'][:,:,h,None]
            A[:,:,0,sg]=2*e*u
            A[:,:,1,sg]=np.sqrt(2)*(f*u+e*v)
            A[:,:,2,sg]=2*f*v
        return A

    def apply(self,data,w):
        u=np.zeros_like(data['X']);v=np.zeros_like(u)
        for h,sg,a,b in self.fields(data):
            u[:,:,h]+=a@w[sg]
            v[:,:,h]+=b@w[sg]
        return u,v


def factor(A,data):
    weighted=(A*np.sqrt(data['area'])[:,:,None,None]).reshape(-1,A.shape[-1])
    mat=weighted.T@weighted
    ridge=1e-12*(1+np.diag(mat))
    mat.flat[::len(mat)+1]+=ridge
    return cho_factor(mat)


def pinned(factorisation,L):
    W=cho_solve(factorisation,L.T)
    schur=np.linalg.inv(L@W)
    return W@schur


def tensor(data,U,V):
    e,f=data['e'],data['f']
    dot=lambda x,y:np.sum(x*y,axis=2)
    lin=np.stack([2*dot(e,U),np.sqrt(2)*(dot(e,V)+dot(f,U)),2*dot(f,V)],axis=2)
    quad=np.stack([dot(U,U),np.sqrt(2)*dot(U,V),dot(V,V)],axis=2)
    return lin,quad


def report(g,data):
    a,b,c=np.moveaxis(g,2,0)
    price=(abs(a+c)+np.hypot(a-c,np.sqrt(2)*b))/2
    return [float(price.max()),float(np.sqrt(np.sum(price**2*data['area'])))]


def solve(time,nrad,modes):
    data=(source.load_inputs(),source.raw_layers()[int(time)])
    train=physical(45+2*nrad,4*modes+3,time,data)
    val=physical(68+3*nrad,7*modes+7,time,data)
    odd=Space(nrad,modes,True);even=Space(nrad,modes,False)
    A=odd.linear(train);Cf=factor(A,train)
    L=np.stack([odd.clock(2,2*j,0,0) for j in range(modes)])
    W=pinned(Cf,L)[:,1:]
    trial=A@W
    E=np.einsum('xyri,xyrj,xy->ij',trial,trial,train['area'])
    costs,vectors=eigh((E+E.T)/2)
    del A,trial,Cf
    A=even.linear(train);Cf=factor(A,train)
    xmark=even.clock(0,None,0,0)
    adjust=pinned(Cf,xmark[None,:])[:,0]
    result=[]
    for mode in range(min(3,modes-1)):
        u=W@vectors[:,mode]
        angles=np.linspace(0,np.pi/2,257)
        rate=np.array([odd.clock(2,None,0,x)@u for x in angles])
        u/=np.ptp(rate)
        Ut,Vt=odd.apply(train,u)
        Uv,Vv=odd.apply(val,u)
        gl,gq=tensor(val,Uv,Vv);l0,q0=tensor(train,Ut,Vt)
        rhs=-np.einsum('xyrj,xyr,xy->j',A,q0,train['area'])
        free=cho_solve(Cf,rhs)
        stages=[]
        for drift in [-.35,0.,float(xmark@free)]:
            w=free+adjust*(drift-xmark@free)
            Xv,Yv=even.apply(val,w)
            ll,qq=tensor(val,Xv,Yv)
            positive=report(ll+gq,val)
            record=[]
            for h in [.002,.01,.04,.12]:
                gp=tensor(val,h*Uv+h*h*Xv,h*Vv+h*h*Yv)
                gm=tensor(val,-h*Uv+h*h*Xv,-h*Vv+h*h*Yv)
                record.append([h,max(report(gp[0]+gp[1],val)[0],report(gm[0]+gm[1],val)[0])])
            stages.append(dict(drift=drift,second=positive,whole=record))
        result.append(dict(index=mode,quadratic_cost=float(costs[mode]),range=float(np.ptp(rate)),
                           first=report(gl,val),second_unrelaxed=report(gq,val),stages=stages))
    rec=dict(time=time,radial=nrad,modes=modes,unknowns=[odd.size,even.size],sampling=[list(train['nx'].shape),list(val['nx'].shape)],solutions=result)
    print('FULL_B_SPACE_BEND',json.dumps(rec),flush=True)
    Path('B-full-space-bend.json').write_text(json.dumps(rec,indent=2))


if __name__=='__main__':
    solve(float(os.environ['BT']),int(os.environ['NR']),int(os.environ['M']))

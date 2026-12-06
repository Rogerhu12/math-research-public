"""Prescribe material Gram and principal curvatures at physical centers by finitely supported ambient two-jets."""
from fractions import Fraction
from math import isqrt
import numpy as np


def spectral_power(a,power):
    values,vectors=np.linalg.eigh((a+a.T)/2)
    if np.min(values)<=0:raise ValueError('A requested tangent stretch is not positive')
    return (vectors*values**power)@vectors.T


def prescribe(center,tangents,normal,second_form,target_metric,bend_limit,radius):
    """Return a tangent frame, positive target stretch and two signed curvature forms."""
    t=tangents[0]/np.linalg.norm(tangents[0])
    v=np.cross(normal,t);v/=np.linalg.norm(v)
    basis=np.column_stack((t,v));P=basis.T@tangents.T;inv=np.linalg.inv(P)
    K=inv.T@second_form@inv;K=(K+K.T)/2
    k,V=np.linalg.eigh(K);desired=(V*np.clip(k,-bend_limit,bend_limit))@V.T
    B=inv.T@target_metric@inv;S=spectral_power(B,.5)
    return dict(center=np.asarray(center),normal=np.asarray(normal),basis=basis,stretch=S,
                old_K=K,new_K=desired,radius=radius)


def physical_layers(sites,alpha,steps):
    """Interpolate the curvature target and telescope the positive stretch through every step."""
    layers=[]
    for j in range(steps):
        coeff=[]
        for d in sites:
            k=d['old_K'];dk=d['new_K']-k;Q=d['basis']
            T=spectral_power(d['stretch'],alpha/steps)
            before=k+(alpha*j/steps)*dk;after=k+(alpha*(j+1)/steps)*dk
            L=Q@(T-np.eye(2))@Q.T;B=Q@(before-T@after@T)@Q.T
            coeff.append((d['center'],float(d['radius']),d['normal'],(L+L.T)/2,(B+B.T)/2))
        layers.append(coeff)
    return layers


def rational_norm_upper(values):
    a=sum(Fraction(float(x))**2 for x in np.ravel(values))
    if not a:return Fraction(0)
    den=1<<64;k=isqrt(a.numerator*den**2//a.denominator)
    return Fraction(k+(k*k*a.denominator<a.numerator*den**2),den)


def speed(layer):
    centers=[[Fraction(float(u)) for u in c] for c,_,_,_,_ in layer]
    R=[Fraction(float(r)) for _,r,_,_,_ in layer]
    weights=[rational_norm_upper(L)+Fraction(3,16)*r*rational_norm_upper(N)*rational_norm_upper(B)
             for r,(_,_,N,L,B) in zip(R,layer)]
    links=[]
    for i,c in enumerate(centers):
        adjacent=set()
        for j,d in enumerate(centers):
            if i==j:continue
            sq=sum((x-y)**2 for x,y in zip(c,d))
            if sq<max(R[i],R[j])**2:raise ValueError('A second ball contains a prescribed center')
            if sq<=(R[i]+R[j])**2:adjacent.add(j)
        links.append(adjacent)
    def best(nodes,used,value):
        left=sum(weights[i] for i in nodes)
        for k,i in enumerate(nodes):
            if used+left<=value:break
            nxt=used+weights[i];value=max(value,nxt)
            value=best([j for j in nodes[k+1:] if j in links[i]],nxt,value)
            left-=weights[i]
        return value
    return Fraction(1)-best(sorted(range(len(layer)),key=lambda i:weights[i],reverse=True),Fraction(0),Fraction(0))


def apply(W,N,layer):
    X=W[0];Y=W.copy();J=np.broadcast_to(np.eye(3),(len(X),3,3)).copy();used=np.zeros(len(X),bool)
    for c,r,n,L,B in layer:
        ix=np.flatnonzero(np.einsum('nd,nd->n',X-c,X-c)<r*r)
        if not len(ix):continue
        used[ix]=True;d=X[ix]-c
        w=np.maximum(0,1-np.einsum('nd,nd->n',d,d)/(r*r));g=(-10*w**4/(r*r))[:,None]*d
        Hess=(80*w**3/r**4)[:,None,None]*(d[:,:,None]*d[:,None,:])-(10*w**4/(r*r))[:,None,None]*np.eye(3)
        q=d@B.T;v=d@L.T+.5*np.sum(d*q,axis=1)[:,None]*n
        D=L[None,:,:]+n[None,:,None]*q[:,None,:]
        A=(w**5)[:,None,None]*D+v[:,:,None]*g[:,None,:];J[ix]+=A
        Y[0,ix]+=(w**5)[:,None]*v
        for k in (1,2):Y[k,ix]+=np.einsum('nij,nj->ni',A,W[k,ix])
        for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
            t,u=W[i,ix],W[j,ix];dt=np.einsum('nij,nj->ni',D,t);du=np.einsum('nij,nj->ni',D,u)
            H=(w**5*np.einsum('ni,ij,nj->n',t,B,u))[:,None]*n
            H+=np.sum(g*t,axis=1)[:,None]*du+np.sum(g*u,axis=1)[:,None]*dt
            H+=np.einsum('ni,nij,nj->n',t,Hess,u)[:,None]*v
            Y[k,ix]+=H+np.einsum('nij,nj->ni',A,W[k,ix])
    nnew=N.copy()
    if used.any():
        correct=np.linalg.solve(J[used].transpose(0,2,1),N[used,:,None])[:,:,0]
        nnew[used]=correct/np.linalg.norm(correct,axis=1)[:,None]
    return Y,nnew


def store_steps(path,steps,index,time):
    centers=np.array([v[0] for v in steps[0]]);radii=np.array([v[1] for v in steps[0]]);normals=np.array([v[2] for v in steps[0]])
    np.savez_compressed(path,center=centers,radius=radii,normal=normals,
        matrix=np.array([[v[3] for v in row] for row in steps]),hessian=np.array([[v[4] for v in row] for row in steps]),
        index=index,time=time,lower_speed=[str(speed(row)) for row in steps])


def read_steps(path):
    with np.load(path) as a:
        return [list(zip(a['center'],a['radius'],a['normal'],L,B)) for L,B in zip(a['matrix'],a['hessian'])]

"""Registered period-one harmonic trials on both genuine analytic images.

The two scalar area-normalizing and reach-normalizing factors drop out in
the normalized conductivity. World Gaussian changes and nonlinear shape
changes are included. Each returned periodic trial has exactly the stated
periods. The quadrature and energy comparisons in this first pass are numerical.
"""
import json
import math
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy import sparse, linalg
from scipy.sparse.linalg import splu
from flint import ctx
import r940_bound_the_similarity_invariant_material_gram_distortion_at_both_displacement_witnesses_of_the_continuously_thick_torus as registered

dom=registered.dom
first=registered.first

def numbers(a):
    return np.asarray(a, dtype=float)

def bernstein(x,n):
    return np.stack([math.comb(n,i)*x**i*(1-x)**(n-i) for i in range(n+1)],axis=1)

def raw(mp,p):
    net=mp.under
    dims=np.asarray(net.data.shape[:2])
    loc=p*dims
    ind=np.floor(loc).astype(int)
    loc-=ind
    poly=net.data[ind[:,0]%dims[0],ind[:,1]%dims[1]].astype(float)/net.denom
    results=[]
    for dx,dy in ((0,0),(1,0),(0,1)):
        subset=np.diff(np.diff(poly,n=dx,axis=1),n=dy,axis=2)
        results.append(np.einsum('ni,nj,nijk->nk',bernstein(loc[:,0],5-dx),bernstein(loc[:,1],5-dy),subset)*(5*dims[0])**dx*(5*dims[1])**dy)
    return np.stack(results,axis=1)

def gaussian(W,centers,inverse,linear):
    out=W@linear.T
    for center,b,M in centers:
        diff=W[:,0]-center
        weight=np.exp(-inverse*np.einsum('ni,ni->n',diff,diff)/2)
        value=diff@M.T+b
        slope=-inverse*np.einsum('ni,nji->nj',diff,W[:,1:])
        out[:,0]+=weight[:,None]*value
        out[:,1:]+=weight[:,None,None]*(W[:,1:]@M.T+slope[:,:,None]*value[:,None,:])
    return out

def pieces(mp):
    one=[(numbers(c),numbers(b),np.eye(3)*float(m)) for c,b,m in mp.under.one]
    two=[(numbers(c),numbers(b),numbers(m)) for c,b,m in mp.under.two]
    last=[(numbers(c),numbers(n),float(ck),float(mp.inv[i%2])) for i,(c,n,ck) in enumerate(zip(mp.p,mp.n,mp.c)) if float(ck)!=0]
    return one,two,last

def physical(mp,src,p):
    one,two,last=src
    W=gaussian(raw(mp,p),one,float(mp.u1),numbers(mp.under.Aworld))
    T=gaussian(W,two,float(mp.u2),np.eye(3))*float(mp.s)
    Z=T@numbers(mp.lin).T
    for center,n,k,inverse in last:
        d=T[:,0]-center
        g=np.exp(-inverse*np.einsum('ni,ni->n',d,d)/2)
        tangent=d-(d@n)[:,None]*n
        f=np.einsum('ni,ni->n',tangent,tangent)/2
        Z[:,0]+=((k*g*f)[:,None]*n)
        dot=np.einsum('ni,nji->nj',tangent-(inverse*f)[:,None]*d,T[:,1:])
        Z[:,1:]+=(k*g)[:,None,None]*dot[:,:,None]*n
    return Z

def grid(n,m,offset):
    x=(np.arange(n)+offset[0])/n
    y=(np.arange(m)+offset[1])/m
    return np.stack(np.meshgrid(x,y,indexing='ij'),axis=-1).reshape(-1,2)

def conductivity(mp,src,p):
    blocks=[]
    for q in np.array_split(p, (len(p)+1535)//1536):
        T=physical(mp,src,q)[:,1:]
        G=T@T.swapaxes(1,2)
        J=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
        blocks.append(np.column_stack([G[:,1,1],-G[:,0,1],G[:,0,0]])/J[:,None])
    return np.concatenate(blocks)

def weights(x,n):
    z=x*n
    k=np.floor(z).astype(int)
    t=z-k
    b=[];d=[]
    offsets=np.arange(-2,4)
    for o in offsets:
        h=3-o
        b.append(sum((-1)**j*math.comb(6,j)*(t+h-j)**5 for j in range(h+1))/120)
        d.append(n*sum((-1)**j*math.comb(6,j)*(t+h-j)**4 for j in range(h+1))/24)
    return (k[:,None]+offsets)%n,np.stack(b,axis=1),np.stack(d,axis=1)

def derivative_matrices(p,n,m):
    i,a,ax=weights(p[:,0],n)
    j,b,by=weights(p[:,1],m)
    ind=(i[:,:,None]*m+j[:,None,:]).reshape(-1).astype(np.int32)
    ptr=36*np.arange(len(p)+1,dtype=np.int32)
    def csr(u,v):
        return sparse.csr_matrix(((u[:,:,None]*v[:,None,:]).ravel(),ind,ptr),shape=(len(p),n*m))
    return csr(ax,b),csr(a,by)

def solve(C,p,n,m):
    X,Y=derivative_matrices(p,n,m)
    D=X.T@(X.multiply(C[:,0,None])+Y.multiply(C[:,1,None]))+Y.T@(X.multiply(C[:,1,None])+Y.multiply(C[:,2,None]))
    b=X.T@C[:,:2]+Y.T@C[:,1:]
    P=np.zeros((n*m,2))
    P[1:]=splu(D[1:,1:].tocsc()).solve(-b[1:])
    return (P-P.mean(axis=0)).reshape(n,m,2)

def energy(C,p,P):
    if len(C)!=len(p):raise ValueError("conductivity and trial quadrature use different point sets")
    rows=[]
    for idx in np.array_split(np.arange(len(p)),(len(p)+7999)//8000):
        X,Y=derivative_matrices(p[idx],*P.shape[:2])
        f=X@P.reshape(-1,2)+[1,0]; g=Y@P.reshape(-1,2)+[0,1]
        co=C[idx]
        rows.append(f.T@(co[:,0,None]*f+co[:,1,None]*g)+g.T@(co[:,1,None]*f+co[:,2,None]*g))
    v=sum(rows)/len(p)
    return (v+v.T)/2

def main():
    tic=time.monotonic();ctx.prec=135
    w=first.driver.World()
    z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    levels=[(18,12,113,67),(36,20,181,97),(60,32,263,139)]
    test=grid(353,181,(.319,.731))
    records=[];out={};ends=[]
    for t in (0,1):
        mp=dom.Map(w,z['controls'],z['labels'],Fraction(t))
        mats=pieces(mp);Ctest=conductivity(mp,mats,test)
        qt=(Fraction(193,2003),Fraction(421,2053))
        numer=physical(mp,mats,np.array([[float(x) for x in qt]]))[0]
        exact=numbers(mp.true_six(qt)[:3])
        check=float(np.max(abs(numer-exact)))
        if check>2e-9:raise ArithmeticError(('native analytic physical source mismatch',t,check))
        for n,m,gx,gy in levels:
            p=grid(gx,gy,(.173,.269));C=conductivity(mp,mats,p)
            P=solve(C,p,n,m);V=energy(Ctest,test,P);Vtrain=energy(C,p,P)
            rec=dict(time=t,dof=n*m-1,spline=[n,m],train=[gx,gy],held=[353,181],V=V.tolist(),trial_det=float(np.linalg.det(V)),quadrature_change=float(np.max(abs(V-Vtrain))),check=check)
            records.append(rec);print('ACTUAL PERIODIC TRIAL ENERGIES',json.dumps(rec),flush=True)
            out['p_'+str(t)+'_'+str(n)]=P
        ends.append(V)
    D0,D1=map(np.linalg.det,ends)
    high,basis=linalg.eigh(ends[1]/D1,ends[0]);rev,rbasis=linalg.eigh(ends[0]/D0,ends[1])
    ratio=max(high[-1],rev[-1])
    summary=dict(max_ratio_approx=float(ratio),common_epsilon_lower_candidate=float((ratio-1)/(ratio+1)),endpoint_matrices=[v.tolist() for v in ends],directions=[basis[:,-1].tolist(),rbasis[:,-1].tolist()],seconds=time.monotonic()-tic,quadrature_certified=False)
    np.savez_compressed('two-periodic-quintic-harmonic-trials-on-both-corrected-thick-torus-images.npz',**out)
    Path('both-complete-marked-hodge-energy-matrices-on-the-scaled-thick-torus.json').write_text(json.dumps(dict(summary=summary,levels=records)))
    print('RESULT '+json.dumps(summary,separators=(',',':')),flush=True)
if __name__=='__main__':main()

"""Evaluate Stokes trial pairs without an interior registration of the return disks.

Each test function is a polynomial of stereographic directions of its own
physical surface. Only the preserved material boundary pairs the two poses.
"""
import os
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.chebyshev import chebvander
from numpy.polynomial.legendre import leggauss
from scipy.special import ellipeinc
from scipy.linalg import eigh, svd

from r940_sample_the_complete_corridor_trimmed_initial_body_and_two_short_spindle_receivers import build

V=1.025
PARAM=(1.,.83,.66)


def nodes(n,lo,hi):
    t,w=leggauss(n)
    return (hi+lo+(hi-lo)*t)/2,w*(hi-lo)/2


def S(v):
    return np.arccos((-.157+.29*np.abs(np.sin(v)))/np.cos(v))


def spindle(a,s,v):
    ang=s/a
    B=a*np.cos(v); Bv=-a*np.sin(v)
    Z=ellipeinc(v,a*a)
    Zv=np.sqrt(1-(a*np.sin(v))**2)
    X=np.column_stack((B*np.cos(ang),B*np.sin(ang),Z))
    Xs=np.column_stack((-B/a*np.sin(ang),B/a*np.cos(ang),0*s))
    Xv=np.column_stack((Bv*np.cos(ang),Bv*np.sin(ang),Zv))
    return X,Xs,Xv


def rays(a,n):
    w_az,q_az=nodes(2*n,0.,1.)
    v,qv=nodes(n,0.,V)
    B=a*np.cos(v); Z=ellipeinc(v,a*a)
    mag=np.hypot(B,Z)
    z=Z/mag
    dz=B*(B*np.sqrt(1-(a*np.sin(v))**2)+a*Z*np.sin(v))/mag**3
    edge=S(v)/a
    top=ellipeinc(V,a*a)/np.hypot(a*np.cos(V),ellipeinc(V,a*a))
    zcap,capweights=nodes(n,top,1.)
    bands=[(z*sign,edge,qv*dz) for sign in [1,-1]]
    bands.extend((zcap*sign,0*zcap,capweights) for sign in [1,-1])
    terms=[];weights=[]
    for z,edge,zw in bands:
        span=2*(np.pi-edge)
        phi=edge[:,None]+span[:,None]*w_az
        h=np.sqrt(1-z*z)
        terms.append(np.column_stack(((h[:,None]*np.cos(phi)).ravel(),(h[:,None]*np.sin(phi)).ravel(),
                                      np.broadcast_to(z[:,None],phi.shape).ravel())))
        weights.append(((zw*span)[:,None]*q_az).ravel())
    return np.vstack(terms),np.concatenate(weights)


def basis(n,degree):
    den=1-n[:,0]
    y=n[:,1]/den;z=n[:,2]/den
    # One stereographic chart covers each complementary disk.
    scale=1.85
    Y=chebvander(y/scale,degree); Z=chebvander(z/scale,degree)
    dY=np.zeros_like(Y);dZ=np.zeros_like(Z)
    dY[:,1]=1/scale;dZ[:,1]=1/scale
    for j in range(1,degree):
        dY[:,j+1]=2*(Y[:,j]/scale+(y/scale)*dY[:,j])-dY[:,j-1]
        dZ[:,j+1]=2*(Z[:,j]/scale+(z/scale)*dZ[:,j])-dZ[:,j-1]
    indices=[(i,k-i) for k in range(1,degree+1) for i in range(k+1)]
    i,j=np.array(indices).T
    val=Y[:,i]*Z[:,j];py=dY[:,i]*Z[:,j];pz=Y[:,i]*dZ[:,j]
    grad=np.stack(((y[:,None]*py+z[:,None]*pz)/den[:,None],py/den[:,None],pz/den[:,None]),axis=1)
    grad-=n[:,:,None]*np.einsum('ni,nib->nb',n,grad)[:,None,:]
    return val,grad


def boundary_jets(a,n):
    pieces=[]
    for side in [-1,1]:
        # Bottom from west to east; top from east to west.
        s,w=nodes(n,-S(V),S(V));v=np.full(n,side*V)
        X,Xs,Xv=spindle(a,s,v)
        pieces.append((X,(-side)*Xs,w))
    for side in [-1,1]:
        for lo,hi in [(-V,0.),(0.,V)]:
            v,w=nodes(n,lo,hi)
            width=S(v)
            derivative=-(.29*np.sign(v)-.157*np.sin(v))/(np.cos(v)**2*np.sin(width))
            X,Xs,Xv=spindle(a,side*width,v)
            pieces.append((X,side*(Xv+side*derivative[:,None]*Xs),w))
    X=np.vstack([p[0] for p in pieces]);dx=np.vstack([p[1] for p in pieces])
    weight=np.concatenate([p[2] for p in pieces])
    rad=np.linalg.norm(X,axis=1);n=X/rad[:,None]
    dn=(dx-n*np.sum(n*dx,axis=1)[:,None])/rad[:,None]
    return n,dn,weight


def observations(objects,degree,n):
    energy=[];traces=[]
    for a,obj in zip(PARAM,objects):
        directions,weights=rays(a,n)
        total=None;lo=1.
        for j in range(0,len(weights),600):
            d=directions[j:j+600];w=weights[j:j+600]
            X,N=obj.surface(d)[:2]
            c=np.sum(d*N,axis=1)
            lo=min(lo,c.min())
            if c.min()<=0:
                raise ArithmeticError('physical normal is not transverse')
            val,grad=basis(d,degree)
            tangent=grad-N[:,:,None]*np.einsum('ni,nib->nb',N,grad)[:,None,:]
            matrix=(tangent*np.sqrt(w/c)[:,None,None]).reshape(-1,tangent.shape[-1])
            piece=matrix.T@matrix
            total=piece if total is None else total+piece
        energy.append(total)
        r,dn,w=boundary_jets(a,2*n)
        values,grad=basis(r,degree)
        traces.append((values,w[:,None]*np.einsum('ni,nib->nb',dn,grad)))
        print('WORLD_TEST_QUADRATURE',n,a,float(lo),float(weights.sum()),flush=True)
    return energy,traces


def factors(E):
    s,O=eigh(E)
    use=s>1.e-10*s[-1]
    return O[:,use]/np.sqrt(s[use])


def main():
    n=int(os.environ.get('POINTS','56'))
    degree=int(os.environ.get('DEGREE','9'))
    objects=build(int(os.environ.get('CENTERS','36000')))
    training,B=observations(objects,degree,n)
    held,H=observations(objects,degree,n+29)
    rows=[];vectors={}
    for k in [2,4,6,degree]:
        m=(k+1)*(k+2)//2-1
        for i,j in [(0,1),(0,2),(1,2)]:
            A=factors(training[i][:m,:m]);C=factors(training[j][:m,:m])
            P=B[i][0][:,:m].T@B[j][1][:,:m]
            U,s,Vt=svd(A.T@P@C,full_matrices=False)
            x=A@U[:,0];y=C@Vt[0]
            Q=H[i][0][:,:m].T@H[j][1][:,:m]
            Qrev=H[j][0][:,:m].T@H[i][1][:,:m]
            e0=x@held[i][:m,:m]@x;e1=y@held[j][:m,:m]@y
            signal=x@Q@y
            price=signal**2/(e0*e1)
            row=dict(degree=k,poses=[i,j],signal=float(signal),energies=[float(e0),float(e1)],
                     fit=float(max(0.,(s[0]**2-1)/(s[0]**2+1))),
                     held=float(max(0.,(price-1)/(price+1))),closure=float(x@(Q+Qrev.T)@y),
                     coefficient_max=float(max(abs(x).max(),abs(y).max())))
            key=f'{k}_{i}_{j}'
            vectors[key+'_first']=x;vectors[key+'_second']=y
            rows.append(row)
            print('WORLD_STOKES',json.dumps(row),flush=True)
    Path('world-stokes.json').write_text(json.dumps(rows,indent=2))
    np.savez_compressed('world-stokes.npz',**vectors)

if __name__=='__main__':
    main()

#!/usr/bin/env python3
"""Material-invariant tests on the physical bridge's actual D3 sector.

Both of the existing frozen-field grids are consumed directly. The radial port
traces stay pointwise fixed, and both reflection-axis sides must map to
themselves as sets. No symmetry of the supplied physical metric is required.
Quadrature is observed on finite grids and is not an interval certificate.
"""
import numpy as np
from scipy.linalg import eigh


def weights(t):
    t=np.asarray(t)
    if len(t)<2 or np.any(np.diff(t)<=0):
        raise ValueError('Need a strictly ordered complete integration grid')
    h=np.diff(t)
    return .5*np.r_[h[0],h[1:]+h[:-1],h[-1]]


def reference(H,W,modes):
    dim=2*modes+1
    G=np.zeros((dim,dim))
    G[0,0]=W/H
    k=np.arange(1,modes+1)*np.pi/W
    for j,a in enumerate(k):
        z=a*H
        den=-np.expm1(-2*z)
        d=(1+np.exp(-2*z))/den
        off=-2*np.exp(-z)/den
        G[2*j+1:2*j+3,2*j+1:2*j+3]=W*a*.5*np.array([[d,off],[off,d]])
    return k,G


def harmonic_derivatives(x,H,k,co,si):
    kH=k*H;den=-np.expm1(-2*kH)
    # Ratios of exponentials stay bounded also for high boundary modes.
    l=np.exp(-k*x);r=np.exp(-k*(H-x))
    val_l=l*(-np.expm1(-2*k*(H-x)))/den
    val_r=r*(-np.expm1(-2*k*x))/den
    dx_l=-k*l*(1+np.exp(-2*k*(H-x)))/den
    dx_r=k*r*(1+np.exp(-2*k*x))/den
    nx=co.shape[0]
    X=np.empty((nx,1+2*len(k)));U=np.empty_like(X)
    X[:,0]=1/H;U[:,0]=0
    X[:,1::2]=co*dx_l;X[:,2::2]=co*dx_r
    U[:,1::2]=-si*(k*val_l);U[:,2::2]=-si*(k*val_r)
    return X,U


def integrate(t,u,V,U,g,L,modes):
    t=np.asarray(t);u=np.asarray(u);V=np.asarray(V);U=np.asarray(U);g=np.asarray(g)
    if t[0]!=0 or t[-1]!=1 or u[0]!=0 or abs(u[-1]-np.pi/3)>1e-12:
        raise ValueError('The two ports and both material reflection axes must be included')
    if V.shape!=U.shape or V.shape!=(len(t),len(u),3) or g.shape!=(len(t),2):
        raise ValueError('Physical jet or frozen radial target shape differs')
    dt=weights(t)*L;du=weights(u);W=u[-1]-u[0]
    a=np.sqrt(g[:,0]/g[:,1])
    x=np.r_[0.,np.cumsum(.5*(a[1:]+a[:-1])*np.diff(t)*L)]
    wx=weights(x);H=x[-1]
    k,G=reference(H,W,modes)
    co=np.cos(u[:,None]*k);si=np.sin(u[:,None]*k)
    A=G.copy();B=G.copy()
    area0=np.dot(dt,np.sqrt(g[:,0]*g[:,1]))*W
    area_delta=0.
    edges=np.zeros(2)
    edge0=np.dot(dt,np.sqrt(g[:,0]))
    ratio_error=0.
    for i in range(len(t)):
        v,w=V[i],U[i]
        ss=np.einsum('uc,uc->u',v,v);su=np.einsum('uc,uc->u',v,w)
        uu=np.einsum('uc,uc->u',w,w)
        root=np.linalg.norm(np.cross(v,w),axis=1)
        if root.min()<=0:
            raise ValueError('Degenerate physical surface')
        area_delta+=dt[i]*np.dot(du,root-np.sqrt(g[i,0]*g[i,1]))
        edges+=dt[i]*(np.sqrt(ss[[0,-1]])-np.sqrt(g[i,0]))
        # Conductivity sqrt(det h)h^{-1} in x,u coordinates, det=1.
        dxx=a[i]*uu/root;dxu=-su/root;duu=ss/(a[i]*root)
        ratio_error=max(ratio_error,float(np.max(abs(dxx*duu-dxu*dxu-1))))
        X,Y=harmonic_derivatives(x[i],H,k,co,si)
        wq=(wx[i]*du)[:,None]
        cross=X.T@(wq*dxu[:,None]*Y)
        xx=(dxx-1)[:,None];yy=(duu-1)[:,None]
        A+=X.T@(wq*xx*X)+Y.T@(wq*yy*Y)+cross+cross.T
        B+=X.T@(wq*yy*X)+Y.T@(wq*xx*Y)-cross-cross.T
    def witness(M):
        val,c=eigh((M+M.T)/2,G,subset_by_index=[0,0])
        lam=float(val[0]);z=c[:,0];ids=np.argsort(-abs(z))[:4]
        return dict(ratio=lam,trace_indices=ids.tolist(),trace_values=z[ids].tolist())
    primal=witness(A);dual=witness(B)
    r=min(1.,primal['ratio'],dual['ratio'])
    if r<=0:
        raise ArithmeticError('Numerical energy bracket lost positivity')
    q=min(1.,A[0,0]/G[0,0],B[0,0]/G[0,0])
    lengths=(1+edges/edge0)**2
    free_metric_axis=(lengths.max()-lengths.min())/(lengths.max()+lengths.min())
    return dict(radial=len(t),angles=len(u),modes=modes,conformal_length=float(H),
                any_rotational_metric_axis_epsilon_lower_observed=float(free_metric_axis),
                area_ratio=float(1+area_delta/area0),
                meridian_length_ratios=(1+edges/edge0).tolist(),
                scalar_capacity_interval=[float(G[0,0]/B[0,0]),float(A[0,0]/G[0,0])],
                dirichlet_smallest=primal,dual_smallest=dual,
                dtn_epsilon_lower_observed=float((1-r*r)/(1+r*r)),
                capacity_epsilon_lower_observed=float((1-q*q)/(1+q*q)),
                area_epsilon_lower_observed=float(abs(area_delta/area0)),
                axis_epsilon_lower_observed=float(np.max(abs((1+edges/edge0)**2-1))),
                determinant_identity_error=ratio_error)


def stage_diagnostic(proj,stage,x,modes):
    if not 1<=modes<=36 or stage.frozen is None:
        raise ValueError('Need a fixed physical bridge and one to 36 trace frequencies')
    planar=proj.module('3f95_r262_planar_axis_length')
    fixtures=planar.self_test()
    reports=[]
    for model,g in zip((stage.train,stage.common),stage.fixed):
        P,V,U=[v.reshape(*model.shape,3) for v in model.jets(x,[(0,0),(1,0),(0,1)])]
        row=integrate(model.t,model.u,V,U,g,float(proj.D[3]),modes)
        row['planar_port_length']=planar.endpoints(P,V,model.t,g,float(proj.D[3]),.113)
        reports.append(row)
    return dict(planar_fixture=fixtures,physical_coefficient_sha=proj.design.arrsha(x),
                source_grids=[stage.train_grid,stage.common_grid],measurements=reports,
                sector='closed [0,pi/3], radial edges fixed pointwise, angular sides setwise',
                grid_and_quadrature_certified=False)


def self_test():
    t=np.linspace(0,1,73);u=np.linspace(0,np.pi/3,97)
    shape=(len(t),len(u),3)
    V=np.zeros(shape);U=V.copy()
    V[...,0]=1.02;U[...,1]=.99
    g=np.ones((len(t),2))
    o=integrate(t,u,V,U,g,.81,6)
    expected=(1.02/.99)**2
    e=(expected-1)/(expected+1)
    tests=[abs(o['area_ratio']-1.02*.99),
           abs(o['axis_epsilon_lower_observed']-(1.02**2-1.)),
           abs(o['capacity_epsilon_lower_observed']-e),
           *[abs(x-.99/1.02) for x in o['scalar_capacity_interval']]]
    if max(tests)>1e-12:
        raise ArithmeticError(('Nonconformal flat rectangle comparison failed',tests))
    flat=integrate(t,u,V/1.02,U/.99,g,.81,6)
    if flat['dtn_epsilon_lower_observed']>1e-12:
        raise ArithmeticError('Identity metric misclassified by a trace port mode')
    return dict(anisotropic_scalar_capacity_floor=float(e),area_ratio=o['area_ratio'],
                axial_epsilon_lower=o['axis_epsilon_lower_observed'],maximum_fixture_error=max(tests))

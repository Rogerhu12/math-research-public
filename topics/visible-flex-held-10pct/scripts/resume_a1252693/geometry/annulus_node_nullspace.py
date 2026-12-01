"""Solve the original annular Lobatto Jacobian with node nullspaces of [F_y F_v]; no F_v inversion."""
import numpy as np
from scipy.linalg import qr,solve_triangular

from annulus_lobatto import R,W,physical,interpolated


def free_coordinates(matrix,rhs):
    """Orthonormal kernel and a particular solution for all original row constraints."""
    if not np.isfinite(matrix).all() or not np.isfinite(rhs).all():raise FloatingPointError('Nonfinite local equations')
    size=np.max(abs(matrix),axis=1)
    if np.any(size==0) or not np.isfinite(size).all():raise np.linalg.LinAlgError('Zero local equation row')
    A=matrix/size[:,None];b=rhs/size[:,None]
    Q,T,piv=qr(A.T,mode='full',pivoting=True,check_finite=False)
    k=len(matrix);diagonal=abs(np.diag(T[:k]))
    if not np.isfinite(diagonal).all() or np.min(diagonal)==0:raise np.linalg.LinAlgError('Local row block lost rank')
    particular=Q[:,:k]@solve_triangular(T[:k].T,b[piv],lower=True,check_finite=False)
    return Q[:,k:],particular,float(diagonal.min()/diagonal.max())


def correction(model,t,state,scale,parameter_rhs=False,diagnostics=None,*,outer_directions=None,interior_directions=None,residual_offset=None):
    """Return the genuine Newton step and optional fixed-system physical parameter derivatives.

    outer_directions are columns of absolute physical outer heights. interior_directions
    returns columns of minus the additional parameter derivative of the original
    node/midpoint equations. residual_offset is reserved for a declared residual
    homotopy and must be zero at any accepted original field.
    """
    y,v=np.split(state,2,axis=1);n,k=y.shape;m=model.M
    if parameter_rhs and outer_directions is not None:raise ValueError('Choose one parameter RHS interface')
    extra=np.asarray(model.H)[:,None] if parameter_rhs else np.empty((m,0)) if outer_directions is None else np.asarray(outer_directions)
    assert extra.ndim==2 and extra.shape[0]==m and np.isfinite(extra).all();q=1+extra.shape[1]
    off=np.zeros((n,2*k)) if residual_offset is None else np.asarray(residual_offset).reshape(n,2*k)
    assert np.isfinite(off).all()
    assert k==2*m+1 and np.all(np.diff(t)>0)
    model.scale=scale;bc=model.bc(y[0],y[-1])-off[-1,k:];jl,jr=model.bc_jac(y[0],y[-1])
    assert not np.any(jl[:m]) and not np.any(jr[m:])
    h=np.diff(t);mid=(t[:-1]+t[1:])/2;ym,vm=interpolated(y,v,h,.5)
    Z=np.empty((n,2*k,k));p=np.empty((n,2*k,q));node_ratio=1.
    for i in range(0,n,16):
        sl=slice(i,min(i+16,n));f,_,fy,fv=physical(model,t[sl],y[sl],v[sl],True)
        forcing=interior_directions(t[sl],y[sl],v[sl]) if interior_directions is not None else None
        for j in range(len(f)):
            rhs=np.zeros((k,q));rhs[:,0]=f[j]-off[i+j,:k]
            if forcing is not None:rhs[:,1:]=forcing[j]
            Z[i+j],p[i+j],r=free_coordinates(np.hstack((fy[j],fv[j])),rhs);node_ratio=min(node_ratio,r)
    # xi_i in R^k are local node coordinates. The original endpoint rows only see their y part.
    co=np.empty((n,k,m));pt=np.empty((n,k,q));trans=np.empty((n-1,m,m));src=np.empty((n-1,m,q))
    left=np.zeros((k-m,q));left[:,0]=bc[m:];left-=jl[m:]@p[0,:k]
    co[0],pt[0],radial_ratio=free_coordinates(jl[m:]@Z[0,:k],left)
    for i in range(0,n-1,16):
        end=min(i+16,n-1);sl=slice(i,end)
        f,_,fy,fv=physical(model,mid[sl],ym[sl],vm[sl],True)
        hh=h[sl,None,None]
        L=np.concatenate((fy/2-1.5*fv/hh,hh*fy/8-fv/4),axis=2)
        U=np.concatenate((fy/2+1.5*fv/hh,-hh*fy/8-fv/4),axis=2)
        left=L@Z[sl];right=U@Z[i+1:end+1]
        b=-(L@p[sl]+U@p[i+1:end+1]);b[:,:,0]+=f-off[sl,k:]
        if interior_directions is not None:b[:,:,1:]+=interior_directions(mid[sl],ym[sl],vm[sl])
        for s in range(i,end):
            a=s-i
            A=left[a]@co[s];rhs=b[a]-left[a]@pt[s]
            orth,T,piv=qr(A,mode='full',pivoting=True,check_finite=False)
            diag=abs(np.diag(T[:m]));ratio=float(np.min(diag)/np.max(diag)) if np.max(diag)>0 else 0.
            if ratio==0 or not np.isfinite(ratio):raise np.linalg.LinAlgError('Radial propagation lost rank')
            radial_ratio=min(radial_ratio,ratio)
            out=orth.T@np.hstack((rhs,right[a]))
            co[s+1],pt[s+1],r=free_coordinates(out[m:,q:],out[m:,:q]);radial_ratio=min(radial_ratio,r)
            op=out[:m,q:]
            back=solve_triangular(T[:m],np.hstack((out[:m,:q]-op@pt[s+1],op@co[s+1])),check_finite=False)
            src[s,piv,:]=back[:,:q];trans[s,piv,:]=back[:,q:]
    last=np.zeros((m,q));last[:,0]=bc[:m]
    last[:,1:]=extra/(R*W)
    outer=jr[:m]@Z[-1,:k]
    fcoord=np.linalg.solve(outer@co[-1],last-jr[:m]@p[-1,:k]-outer@pt[-1])
    result=np.empty((n,2*k,q))
    for i in range(n-1,-1,-1):
        result[i]=p[i]+Z[i]@(pt[i]+co[i]@fcoord)
        if i:fcoord=src[i-1]-trans[i-1]@fcoord
    if not np.isfinite(result).all():raise FloatingPointError('Nonfinite recovered physical correction')
    if diagnostics is not None:
        diagnostics.update(node_min_scaled_qr_diagonal_ratio=node_ratio,radial_min_qr_diagonal_ratio=radial_ratio)
        diagnostics.update(check_rows(model,t,state,result,scale,outer_directions=extra,interior_directions=interior_directions,residual_offset=off))
    if parameter_rhs:return result[:,:,0],result[:,:,1]
    return result if outer_directions is not None else result[:,:,0]


def check_rows(model,t,state,direction,scale,*,outer_directions=None,interior_directions=None,residual_offset=None):
    """Independent replay through the original, unscaled node, midpoint and boundary Jacobians."""
    y,v=np.split(state,2,axis=1);k=y.shape[1];m=model.M;h=np.diff(t)
    model.scale=scale;bc=model.bc(y[0],y[-1]);jl,jr=model.bc_jac(y[0],y[-1])
    if not np.isfinite(direction).all():raise FloatingPointError('Nonfinite check direction')
    if direction.ndim==2:direction=direction[:,:,None]
    z,zd=direction[:,:k],direction[:,k:];q=z.shape[-1]
    extra=(model.H[:,None] if q==2 else np.empty((m,0))) if outer_directions is None else np.asarray(outer_directions)
    assert extra.shape==(m,q-1)
    off=np.zeros((len(t),2*k)) if residual_offset is None else np.asarray(residual_offset).reshape(len(t),2*k)
    bc=bc-off[-1,k:]
    ym,vm=interpolated(y,v,h,.5);all_abs={};all_rel={};all_norm={}
    for name,at,yy,vv,mid in [('node',t,y,v,False),('midpoint',(t[:-1]+t[1:])/2,ym,vm,True)]:
        ma=mr=mm=0.
        for start in range(0,len(at),16):
            end=min(start+16,len(at));sl=slice(start,end)
            f,_,fy,fv=physical(model,at[sl],yy[sl],vv[sl],True)
            b=np.zeros((len(f),k,q));b[:,:,0]=f-off[sl,k:] if mid else f-off[sl,:k]
            if interior_directions is not None:b[:,:,1:]=interior_directions(at[sl],yy[sl],vv[sl])
            if mid:
                hh=h[sl,None,None];l=z[sl];r=z[start+1:end+1];vl=zd[sl];vr=zd[start+1:end+1]
                # Keep all four contributions distinct, so the backward denominator
                # reflects the original unscaled midpoint equation.
                A=fy/2-1.5*fv/hh;B=fy/2+1.5*fv/hh;C=hh*fy/8-fv/4;D=-hh*fy/8-fv/4
                val=A@l+B@r+C@vl+D@vr
                mag=abs(A)@abs(l)+abs(B)@abs(r)+abs(C)@abs(vl)+abs(D)@abs(vr)
            else:
                val=fy@z[sl]+fv@zd[sl];mag=abs(fy)@abs(z[sl])+abs(fv)@abs(zd[sl])
            if not all(np.isfinite(obj).all() for obj in (val,mag,b)):raise FloatingPointError('Nonfinite residual recheck')
            err=abs(val-b);ma=max(ma,float(np.max(err)))
            mr=max(mr,float(np.max(err/np.maximum(mag+abs(b),1e-300))))
            mm=max(mm,float(np.max(mag+abs(b))))
        all_abs[name]=ma;all_rel[name]=mr;all_norm[name]=ma/max(mm,1e-300)
    b=np.zeros((k,q));b[:,0]=bc
    b[:m,1:]=extra/(R*W)
    v0=jl@z[0]+jr@z[-1];assert np.isfinite(v0).all() and np.isfinite(b).all()
    err=abs(v0-b);all_abs['boundary']=float(np.max(err))
    all_rel['boundary']=float(np.max(err/np.maximum(abs(jl)@abs(z[0])+abs(jr)@abs(z[-1])+abs(b),1e-300)))
    all_norm['boundary']=all_abs['boundary']/max(float(np.max(abs(jl)@abs(z[0])+abs(jr)@abs(z[-1])+abs(b))),1e-300)
    return dict(original_absolute=all_abs,original_componentwise_backward=all_rel,original_blockwise_backward=all_norm)

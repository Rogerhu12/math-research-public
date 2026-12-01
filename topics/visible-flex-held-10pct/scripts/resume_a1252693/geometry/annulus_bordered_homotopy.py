"""Border the original full-node Lobatto radial elimination by its residual-homotopy parameter and one phase row."""
import numpy as np
from scipy.linalg import qr,solve_triangular

from annulus_lobatto import physical,interpolated
from annulus_node_nullspace import free_coordinates


def step(model,t,state,tau,base,phase_row=None,phase_tau=0.,phase_residual=0.):
    """Return a true extended tangent (no phase) or augmented Newton correction; F=target at tau=1."""
    n=len(t);m=model.M;k=2*m+1;y,v=np.split(state,2,axis=1);h=np.diff(t)
    assert base.shape==state.shape==(n,2*k)
    if phase_row is not None:assert phase_row.shape==state.shape and np.isfinite(phase_row).all()
    ym,vm=interpolated(y,v,h,.5);mid=(t[:-1]+t[1:])/2
    I=np.array([1-tau,1.]);jl,jr=model.bc_jac(y[0],y[-1])
    assert not np.any(jl[:m]) and not np.any(jr[m:])
    bc=model.bc(y[0],y[-1])
    # Each particular array has two columns: corrected base residual R,
    # and the minus-homotopy source -F(X0) multiplying d(tau).
    bj=-base[-1,k:,None]*I;bj[:,0]+=bc
    Z=np.empty((n,2*k,k));p=np.empty((n,2*k,2));node_min=1.
    for i in range(0,n,12):
        sl=slice(i,min(n,i+12));f,_,fy,fv=physical(model,t[sl],y[sl],v[sl],True)
        for j in range(len(f)):
            rhs=-base[i+j,:k,None]*I;rhs[:,0]+=f[j]
            Z[i+j],p[i+j],d=free_coordinates(np.hstack((fy[j],fv[j])),rhs);node_min=min(node_min,d)
    co=np.empty((n,k,m));pt=np.empty((n,k,2));back=np.empty((n-1,m,m));shift=np.empty((n-1,m,2))
    co[0],pt[0],rmin=free_coordinates(jl[m:]@Z[0,:k],bj[m:]-jl[m:]@p[0,:k])
    for i in range(0,n-1,12):
        end=min(n-1,i+12);sl=slice(i,end)
        f,_,fy,fv=physical(model,mid[sl],ym[sl],vm[sl],True);d=h[sl,None,None]
        L=np.concatenate((fy/2-1.5*fv/d,d*fy/8-fv/4),axis=2)
        U=np.concatenate((fy/2+1.5*fv/d,-d*fy/8-fv/4),axis=2)
        left=L@Z[sl];right=U@Z[i+1:end+1]
        b=-(L@p[sl]+U@p[i+1:end+1])-base[sl,k:,None]*I;b[:,:,0]+=f
        for j in range(i,end):
            a=j-i;A=left[a]@co[j];rhs=b[a]-left[a]@pt[j]
            orth,tr,piv=qr(A,mode='full',pivoting=True,check_finite=False)
            diag=abs(np.diag(tr[:m]));ratio=diag.min()/diag.max() if diag.max()>0 else 0.
            if not np.isfinite(ratio) or ratio<=0:raise np.linalg.LinAlgError('Internal radial rank loss')
            rmin=min(rmin,float(ratio));vec=orth.T@np.hstack((rhs,right[a]))
            co[j+1],pt[j+1],r=free_coordinates(vec[m:,2:],vec[m:,:2]);rmin=min(rmin,r)
            bb=vec[:m,2:];zz=solve_triangular(tr[:m],np.hstack((vec[:m,:2]-bb@pt[j+1],bb@co[j+1])),check_finite=False)
            shift[j,piv]=zz[:,:2];back[j,piv]=zz[:,2:]
    # At a simple parameter fold A alone may be singular. Only the all-row
    # reduced [A | -q] enters the nullspace/correction; A is never inverted.
    U=jr[:m]@Z[-1,:k];right=bj[:m]-jr[:m]@p[-1,:k]-U@pt[-1]
    border=np.column_stack((U@co[-1],-right[:,1]));rhs=right[:,0]
    if phase_row is None:
        scales=np.max(abs(border),axis=1);assert (scales>0).all()
        _,sv,vh=np.linalg.svd(border/scales[:,None],full_matrices=True)
        if sv[-1]<1e-15*sv[0]:raise np.linalg.LinAlgError('Extended endpoint lost row rank')
        sol=vh[-1];base_coeff=0.;border_cond=sv[-1]/sv[0]
    else:
        carry=np.zeros(m);s0=np.zeros(2)
        for i in range(n):
            row=phase_row[i];loc=row@Z[i]
            carry+=loc@co[i];s0+=row@p[i]+loc@pt[i]
            if i<n-1:
                s0+=carry@shift[i];carry=-carry@back[i]
        matrix=np.vstack((border,np.r_[carry,s0[1]+phase_tau]));rhs=np.r_[rhs,phase_residual-s0[0]]
        scale=np.max(abs(matrix),axis=1)
        if np.min(scale)<=0 or not np.isfinite(scale).all():raise np.linalg.LinAlgError('Augmented border has empty row')
        mat=matrix/scale[:,None];sol=np.linalg.solve(mat,rhs/scale)
        vals=np.linalg.svd(mat,compute_uv=False);border_cond=vals[-1]/vals[0];base_coeff=1.
    c=sol[:m];dt=float(sol[-1]);weight=np.array([base_coeff,dt]);direction=np.empty_like(state)
    for i in range(n-1,-1,-1):
        direction[i]=p[i]@weight+Z[i]@(pt[i]@weight+co[i]@c)
        if i:c=shift[i-1]@weight-back[i-1]@c
    if not np.isfinite(direction).all() or not np.isfinite(dt):raise FloatingPointError('Nonfinite recovered augmented direction')
    # Reinsert into the unscaled, original Jacobian at every node/midpoint.
    z,zp=np.split(direction,2,axis=1);zm,zmp=interpolated(z,zp,h,.5)
    audit={}
    for name,ts,u,up,du,dup,B in (('node',t,y,v,z,zp,base[:,:k]),('midpoint',mid,ym,vm,zm,zmp,base[:-1,k:])):
        absolute=0.;maximum=0.
        for i in range(0,len(ts),12):
            sl=slice(i,i+12);f,_,fy,fv=physical(model,ts[sl],u[sl],up[sl],True)
            a=fy@du[sl,:,None];b=fv@dup[sl,:,None];load=B[sl]*dt;target=base_coeff*(f-(1-tau)*B[sl])
            err=a[:,:,0]+b[:,:,0]+load-target
            # For the midpoint row work with the original four Hermite blocks;
            # divided ni interpolants can cancel at small radial spacing.
            if name=='midpoint':
                d=h[sl,None,None];J0=fy/2-1.5*fv/d;J1=fy/2+1.5*fv/d
                K0=d*fy/8-fv/4;K1=-d*fy/8-fv/4;end=min(len(ts),i+12);su=slice(i,end);sn=slice(i+1,end+1)
                magn=(abs(J0)@abs(z[su,:,None])+abs(J1)@abs(z[sn,:,None])+abs(K0)@abs(zp[su,:,None])+abs(K1)@abs(zp[sn,:,None]))[:,:,0]
            else:magn=(abs(fy)@abs(du[sl,:,None])+abs(fv)@abs(dup[sl,:,None]))[:,:,0]
            assert np.isfinite(err).all()
            absolute=max(absolute,float(np.max(abs(err))));maximum=max(maximum,float(np.max(magn+abs(load)+abs(target))))
        audit[name]=[absolute,absolute/max(maximum,1e-300)]
    l=jl@z[0];r=jr@z[-1];load=base[-1,k:]*dt;target=base_coeff*(bc-(1-tau)*base[-1,k:])
    err=float(max(abs(l+r+load-target)));den=float(max((abs(jl)@abs(z[0]))+(abs(jr)@abs(z[-1]))+abs(load)+abs(target)))
    audit['boundary']=[err,err/max(den,1e-300)]
    if phase_row is not None:
        e=float(abs(np.sum(phase_row*direction)+phase_tau*dt-phase_residual))
        den=float(abs(phase_row*direction).sum()+abs(phase_tau*dt)+abs(phase_residual));audit['phase']=[e,e/max(den,1e-300)]
    if max(b[1] for b in audit.values())>3e-8:raise ArithmeticError(f'Unscaled augmented-row replay failed {audit}')
    return direction,dt,dict(original_variational_blocks=audit,node_qr_min=node_min,radial_qr_min=rmin,extended_border_condition_ratio=float(border_cond))

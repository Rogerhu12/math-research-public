"""Exact elimination of the nodal radial derivatives in the original forced Hermite annulus."""
import numpy as np
from scipy.linalg import qr,solve_triangular
from annulus_lobatto import physical,interpolated
from annulus_node_nullspace import free_coordinates

CHUNK=12


def graph(model,t,y,tau,b):
    """Solve F_node(y,v)=(1-tau)b pointwise in the original sampled angular equations."""
    m=model.M
    v=np.empty_like(y);node_error=0.;domain=1.
    for i in range(0,len(t),CHUNK):
        sl=slice(i,i+CHUNK);ys=y[sl];bs=b[sl]
        # F is affine in v. Reproduce the original p_x matrix without building F_y.
        p=ys[:,m:]@model.co
        r,w,A=model.background(t[sl])
        S=1+p+(1+w[:,None]**2)*(ys[:,:m]@model.dtt[1:])
        block=np.einsum('ij,sj,kj->sik',model.project,S,model.co,optimize=True)
        f0,_=physical(model,t[sl],ys,np.zeros_like(ys))
        rhs=(1-tau)*bs-f0
        v[sl,:m]=rhs[:,:m]
        v[sl,m:]=np.linalg.solve(block,rhs[:,m:,None])[:,:,0]
        f,guard=physical(model,t[sl],ys,v[sl])
        domain=min(domain,guard[1]);node_error=max(node_error,float(np.max(abs(f-(1-tau)*bs))))
    if not np.isfinite(v).all() or not np.isfinite(node_error) or node_error>5e-11:raise FloatingPointError('Original node graph reinsertion failed')
    return v,node_error,domain


def graph_jacobian(model,t,y,v,b):
    _,_,fy,fv=physical(model,t,y,v,True)
    m=model.M
    load=np.concatenate((-fy,-b[:,:,None]),axis=2)
    G=load.copy()
    G[:,m:]=np.linalg.solve(fv[:,m:,m:],load[:,m:])
    return G[:,:,:-1],G[:,:,-1]


def system(model,t,y,tau,B):
    k=y.shape[1];v,node,domain=graph(model,t,y,tau,B[:,:k])
    ym,vm=interpolated(y,v,np.diff(t),.5);mid=(t[:-1]+t[1:])/2
    f,guard=physical(model,mid,ym,vm);bc=model.bc(y[0],y[-1])
    reduced=np.vstack((f,bc))-(1-tau)*B[:,k:]
    return v,reduced,min(guard[1],domain),node


def blocks(model,t,y,v,tau,B,phase):
    k=y.shape[1];n=len(y);h=np.diff(t);mid=(t[:-1]+t[1:])/2
    ym,vm=interpolated(y,v,h,.5)
    for i in range(0,n-1,CHUNK):
        end=min(n-1,i+CHUNK);both=slice(i,end+1);sl=slice(i,end)
        V,vt=graph_jacobian(model,t[both],y[both],v[both],B[both,:k])
        d=h[sl,None,None]
        f,_,fy,fv=physical(model,mid[sl],ym[sl],vm[sl],True)
        L0=fy/2-1.5*fv/d;U0=fy/2+1.5*fv/d
        L1=d*fy/8-fv/4;U1=-d*fy/8-fv/4
        left=L0+L1@V[:-1];right=U0+U1@V[1:]
        g=B[sl,k:]+(L1@vt[:-1,:,None]+U1@vt[1:,:,None])[:,:,0]
        rhs=np.stack((f-(1-tau)*B[sl,k:],-g),axis=2)
        if phase is None:cov=cv_tau=None
        else:
            cov=phase[both,:k]+(phase[both,None,k:]@V)[:,0,:]
            cv_tau=np.sum(phase[both,k:]*vt,axis=1)
        yield i,end,left,right,rhs,cov,cv_tau


def step(model,t,y,v,tau,B,phase=None,phase_tau=0.,phase_residual=0.):
    """Propagate K-state blocks; recover both derivative directions from the nodal graph."""
    n,k=y.shape;m=model.M;jl,jr=model.bc_jac(y[0],y[-1]);bc=model.bc(y[0],y[-1]);base=B[-1,k:]
    assert k==2*m+1 and not np.any(jl[:m]) and not np.any(jr[m:])
    # Orthonormal radial frames act in the fixed modal input coordinates.
    freq=2.*np.arange(1,m+1);units=np.r_[1/freq**2,1.,1/freq]
    jls=jl*units[None,:];jrs=jr*units[None,:]
    bj=np.column_stack((bc-(1-tau)*base,-base))
    co=np.empty((n,k,m));pt=np.empty((n,k,2));back=np.empty((n-1,m,m));shift=np.empty((n-1,m,2))
    co[0],pt[0],radial=free_coordinates(jls[m:],bj[m:])
    carry=np.zeros(m);s0=np.zeros(2);phase_pull=0.
    for i,end,left,right,rhs,cov,ct in blocks(model,t,y,v,tau,B,phase):
        left*=units[None,None,:];right*=units[None,None,:]
        if cov is not None:cov*=units[None,:]
        for j in range(i,end):
            a=j-i;A=left[a]@co[j];r=rhs[a]-left[a]@pt[j]
            orth,T,piv=qr(A,mode='full',pivoting=True,check_finite=False)
            diag=abs(np.diag(T[:m]));ratio=diag.min()/diag.max() if diag.max()>0 else 0.
            if not np.isfinite(ratio) or ratio<=0:raise np.linalg.LinAlgError('Reduced radial row rank failure')
            agg=orth.T@np.hstack((r,right[a]))
            co[j+1],pt[j+1],d=free_coordinates(agg[m:,2:],agg[m:,:2]);radial=min(radial,ratio,d)
            op=agg[:m,2:];zz=solve_triangular(T[:m],np.hstack((agg[:m,:2]-op@pt[j+1],op@co[j+1])),check_finite=False)
            shift[j,piv]=zz[:,:2];back[j,piv]=zz[:,2:]
            if phase is not None:
                carry+=cov[a]@co[j];s0+=cov[a]@pt[j]+carry@shift[j]
                carry=-carry@back[j];phase_pull+=ct[a]
        if phase is not None and end==n-1:
            carry+=cov[-1]@co[-1];s0+=cov[-1]@pt[-1];phase_pull+=ct[-1]
    rhs=bj[:m]-jrs[:m]@pt[-1]
    border=np.column_stack((jrs[:m]@co[-1],-rhs[:,1]));target=rhs[:,0]
    if phase is not None:
        border=np.vstack((border,np.r_[carry,s0[1]+phase_pull+phase_tau]));target=np.r_[target,phase_residual-s0[0]]
    rs=np.max(abs(border),axis=1)
    if np.min(rs)<=0:raise np.linalg.LinAlgError('Empty endpoint or phase row')
    mat=border/rs[:,None]
    if phase is None:
        _,s,vh=np.linalg.svd(mat,full_matrices=True)
        if s[-1]<=1e-15*s[0]:raise np.linalg.LinAlgError('Reduced extended endpoint rank failure')
        sol=vh[-1];base_coeff=0.
    else:
        s=np.linalg.svd(mat,compute_uv=False);sol=np.linalg.solve(mat,target/rs);base_coeff=1.
    dt=float(sol[-1]);w=np.array([base_coeff,dt]);c=sol[:-1];z=np.empty_like(y)
    for i in range(n-1,-1,-1):
        z[i]=units*(pt[i]@w+co[i]@c)
        if i:c=shift[i-1]@w-back[i-1]@c
    zp=np.empty_like(y)
    for i in range(0,n,CHUNK):
        sl=slice(i,i+CHUNK);V,vt=graph_jacobian(model,t[sl],y[sl],v[sl],B[sl,:k])
        zp[sl]=(V@z[sl,:,None])[:,:,0]+vt*dt
    audit=original_direction(model,t,y,v,z,zp,tau,B,dt,base_coeff)
    full=np.column_stack((z,zp))
    if phase is not None:
        p=float(np.sum(phase*full)+phase_tau*dt-phase_residual)
        den=float(np.sum(abs(phase*full))+abs(phase_tau*dt)+abs(phase_residual))
        audit['phase']=[abs(p),abs(p)/max(den,1e-300)]
    if max(b[1] for b in audit.values())>3e-8:raise ArithmeticError(f'Original augmented differential replay failed {audit}')
    return full,dt,dict(original_variational_blocks=audit,reduced_radial_qr_min=float(radial),extended_border_condition_ratio=float(s[-1]/s[0]))


def original_direction(model,t,y,v,z,zp,tau,B,dt,base_coeff):
    h=np.diff(t);k=y.shape[1];ym,vm=interpolated(y,v,h,.5);zm,zmp=interpolated(z,zp,h,.5)
    audit={}
    for name,ts,u,up,du,dup,b in (('node',t,y,v,z,zp,B[:,:k]),('midpoint',(t[:-1]+t[1:])/2,ym,vm,zm,zmp,B[:-1,k:])):
        peak=0.;scale=0.
        for i in range(0,len(ts),CHUNK):
            end=min(len(ts),i+CHUNK);sl=slice(i,end)
            f,_,fy,fv=physical(model,ts[sl],u[sl],up[sl],True)
            target=base_coeff*(f-(1-tau)*b[sl]);load=b[sl]*dt
            err=(fy@du[sl,:,None]+fv@dup[sl,:,None])[:,:,0]+load-target
            if name=='midpoint':
                d=h[sl,None,None];sr=slice(i+1,end+1)
                mag=(abs(fy/2-1.5*fv/d)@abs(z[sl,:,None])+abs(fy/2+1.5*fv/d)@abs(z[sr,:,None])+
                     abs(d*fy/8-fv/4)@abs(zp[sl,:,None])+abs(-d*fy/8-fv/4)@abs(zp[sr,:,None]))[:,:,0]
            else:mag=(abs(fy)@abs(du[sl,:,None])+abs(fv)@abs(dup[sl,:,None]))[:,:,0]
            peak=max(peak,float(np.max(abs(err))));scale=max(scale,float(np.max(mag+abs(load)+abs(target))))
        audit[name]=[peak,peak/max(scale,1e-300)]
    jl,jr=model.bc_jac(y[0],y[-1]);tar=base_coeff*(model.bc(y[0],y[-1])-(1-tau)*B[-1,k:]);load=B[-1,k:]*dt
    err=float(max(abs(jl@z[0]+jr@z[-1]+load-tar)));den=float(max(abs(jl)@abs(z[0])+abs(jr)@abs(z[-1])+abs(load)+abs(tar)))
    audit['boundary']=[err,err/max(den,1e-300)]
    if not np.isfinite(np.asarray(list(audit.values()))).all():raise FloatingPointError('Nonfinite original differential replay')
    return audit

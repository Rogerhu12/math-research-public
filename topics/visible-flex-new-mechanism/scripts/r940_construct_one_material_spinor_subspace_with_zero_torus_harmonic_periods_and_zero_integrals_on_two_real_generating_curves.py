"""Quadratic spatial period forms of a biquintic torus and material spinors."""
import numpy as np
from scipy.linalg import eigh
import r940_solve_the_material_quaternionic_dirac_equation_and_its_density_and_world_period_sensitivities_on_a_closed_torus as spin

def moments(count,degree,freq):
    freq=np.asarray(freq,dtype=float)
    z=-2j*np.pi*freq/count
    falling=np.empty((len(z),degree+1),complex)
    for j in range(degree+1):
        a=np.ones(len(z),complex)/(degree+1)
        val=a.copy()
        for m in range(1,70):
            a*=z/m*(j+m)/(degree+1+m)
            val+=a
        falling[:,j]=val
    phase=np.exp(-2j*np.pi*freq[:,None]*np.arange(count)/count)
    return phase[:,:,None]*falling[:,None,:]/count


def matrices(basis,P,den,k,m,sx=17,sy=5):
    nx,ny=P.shape[:2];P=P.astype(float)/den
    ix=np.arange(-2*k,2*k+1);iy=np.arange(-2*m,2*m+1)
    a=moments(nx,5,ix);b=moments(ny,5,iy)
    F=np.einsum('xia,ijabd,yjb->xyd',a,P,b,optimize=True)
    # True curve integrals use the fixed material grid curves x=17/nx and y=5/ny.
    X=np.einsum('xia,iad->xd',a,P[:,sy,:,0],optimize=True)
    Y=np.einsum('yjb,jbd->yd',b,P[sx,:,0,:],optimize=True)
    gx=np.arange(4*k+3)/(4*k+3);gy=np.arange(4*m+3)/(4*m+3)
    mx,my=np.meshgrid(gx,gy,indexing='ij')
    xx=np.stack((mx.ravel(),my.ravel()),axis=1)
    B=basis.evaluate(xx)[0]
    ex=np.exp(2j*np.pi*gx[:,None]*ix)
    ey=np.exp(2j*np.pi*gy[:,None]*iy)
    U=np.einsum('ax,by,xyd->abd',ex,ey,2j*np.pi*ix[:,None,None]*F,optimize=True).real
    V=np.einsum('ax,by,xyd->abd',ex,ey,2j*np.pi*iy[None,:,None]*F,optimize=True).real
    bx=basis.evaluate(np.column_stack((gx,np.full(len(gx),sy/ny))))[0]
    by=basis.evaluate(np.column_stack((np.full(len(gy),sx/nx),gy)))[0]
    xp=(ex@(2j*np.pi*ix[:,None]*X)).real
    yp=(ey@(2j*np.pi*iy[:,None]*Y)).real
    mats=[]
    left=np.eye(4);xyz=np.eye(4)[1:]
    for b0,t in [(B,U.reshape(-1,3)),(B,V.reshape(-1,3)),(bx,xp),(by,yp)]:
        z=np.einsum('na,nd,nb->dab',b0,t,b0,optimize=True)/len(t)
        prod=spin.mul(spin.mul(spin.conj(left)[:,None,None],xyz[None,:,None]),left[None,None])
        out=np.einsum('sabd,aij->disjb',prod[...,1:],z,optimize=True)
        mats.extend(out.reshape(3,4*basis.size,4*basis.size))
    Q=np.asarray(mats)
    return (Q+Q.swapaxes(1,2))/2


def projection_kernel(U,controls):
    rows=U.T
    cross=np.einsum('lij,jk->lki',controls,U,optimize=True).reshape(-1,len(U))
    A=np.vstack((rows,cross))
    z=np.linalg.norm(A,axis=1)
    A=A[z>1e-11]/z[z>1e-11,None]
    _,s,vh=np.linalg.svd(A,full_matrices=False)
    return vh[s>1e-10*s[0]]


def extend(U,goal,Q):
    B=projection_kernel(U,Q)
    def project(x):return x-(x@B.T)@B
    v=project(goal);start=np.linalg.norm(v)
    if start<1e-7:return U,dict(accepted=False,reason='no independent projected goal')
    v/=start
    steps=[]
    for it in range(40):
        g=np.einsum('lij,j->li',Q,v,optimize=True)
        f=g@v
        if np.max(abs(f))<1.5e-12:break
        J=np.vstack([2*project(g),v]);rhs=np.r_[-f,0.]
        step=np.linalg.lstsq(J,rhs,rcond=1e-11)[0]
        accepted=False
        for scale in (1.,.5,.25,.125,.0625,.03125):
            w=project(v+scale*step);w/=np.linalg.norm(w)
            r=np.einsum('i,lij,j->l',w,Q,w,optimize=True)
            if np.linalg.norm(r)<np.linalg.norm(f)*(1-1e-8):
                v=w;steps.append(float(np.max(abs(r))));accepted=True;break
        if not accepted:break
    err=float(np.max(abs(np.einsum('i,lij,j->l',v,Q,v,optimize=True))))
    if err>1e-9:return U,dict(accepted=False,reason='new quadratic self terms',error=err,steps=steps)
    result=np.column_stack((U,v))
    return result,dict(accepted=True,projected_start=float(start),self_residual=err,
        overlap=float(v@goal),steps=steps,rank_linear=int(len(B)))


def compatible_space(Q,physical):
    # Largest physical coefficient directions first, keeping q(t=0)=1.
    u=physical[0].ravel();u=u/np.linalg.norm(u);U=u[:,None]
    R=physical.reshape(len(physical),-1);R=R-(R@U)@U.T
    _,s,vh=np.linalg.svd(R,full_matrices=False)
    done=[]
    for a,v in zip(s,vh):
        if a<1e-8:continue
        U,log=extend(U,v,Q);done.append(log)
    return U,done


def simultaneous_root_probe(Q,U):
    # q(0)=1 stays exact. All other columns move in a single affine space.
    n,d=U.shape;rows=[];res=[]
    for l in range(len(Q)):
        J=Q[l]@U
        for i in range(d):
            for j in range(max(1,i),d):
                v=np.zeros((d-1,n))
                if i:v[i-1]+=J[:,j]
                if j:v[j-1]+=J[:,i]
                rows.append(v.ravel());res.append(float(U[:,i]@J[:,j]))
    A=np.asarray(rows);res=np.asarray(res)
    full_gram=A@A.T
    ls=float(eigh(full_gram,eigvals_only=True,subset_by_index=[0,0])[0]);Kraw=float(np.linalg.norm(Q.ravel()))
    raw=dict(s=float(np.sqrt(max(0.,ls))),gamma=float(np.linalg.norm(res)),K=Kraw,
        lhs=float(4*Kraw*np.linalg.norm(res)),squared_s=ls)
    h=np.linalg.norm(A,axis=1);h=np.maximum(1e-13,h)
    A=A/h[:,None];res=res/h
    gram=A@A.T
    val,V=eigh(gram)
    keep=val>1e-15*val[-1];rank=int(np.sum(keep))
    result=dict(euclidean_root=raw,rows=len(A),variables=A.shape[1],rank=rank,
        row_norms=[float(h.min()),float(h.max())],scaled_initial_defect=float(np.max(abs(res))),
        gram_extremes=[float(val[0]),float(val[-1])])
    if rank!=len(A):return result
    B=A.T@((V/val[None,:])@V.T)
    I=np.max(np.sum(abs(A@B-np.eye(len(A))),axis=1))
    C=np.max(np.linalg.norm(np.sum(abs(B),axis=1).reshape(d-1,n),axis=1))
    norm=np.linalg.norm(Q.reshape(len(Q),-1),axis=1).max()
    K=norm*C*C/h.min();r=2*result['scaled_initial_defect']
    result.update(identity_defect=float(I),inverse_block_bound=float(C),trial_radius=float(r),
        quadrics_coefficient=float(K),contraction_estimate=float(I+2*K*r))
    return result

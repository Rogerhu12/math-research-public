"""A joint Cartesian time-dependent step on the fixed material and both oriented contact orders."""
import numpy as np
from scipy.sparse import csr_matrix,vstack,diags
from scipy.sparse.linalg import lsmr
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import dot,norm

from r938_an_independent_upper_rigid_motion_inside_the_full_shoulder import time_basis

def step(work,q,times,tau,reg,trust,hot,paths,hard_tau):
    rows=[];rhs=[];classes={};nvar=work[0].nvar+2
    def add(name,D,v,weight,t):
        v=np.atleast_1d(v);D=np.asarray(D).reshape(len(v),nvar*3)
        A=np.concatenate([w*D for w in time_basis(t)],axis=1)
        if not np.isfinite(A).all() or not np.isfinite(v).all():raise ArithmeticError('nonfinite '+name)
        rows.append(csr_matrix(A*weight));rhs.append(v*weight);classes[name]=classes.get(name,0)+len(v)
    for mesh in work:
        for t in times:
            r,a=mesh.sample(q,t,tau);Y,n,G,dirs,lam,F,curv,balls,P,ns=a
            b=mesh.b;T,V,A,M,C=np.moveaxis(Y[:,1:],1,0);free=np.flatnonzero(np.any(b[:,0]!=0,axis=1))
            def joint(idx,terms):
                v=np.zeros((len(idx),nvar,3))
                rr,tr=mesh.pose_columns[t]
                for k,w in terms.items():
                    v[:,:-2]+=b[idx,k,:,None]*w[:,None,:]
                    v[:,-2]+=np.einsum("nki,ni->nk",rr[idx,k],w)
                    v[:,-1]+=tr[idx,k,None]*w
                return v
            dual=np.linalg.solve(G,Y[:,1:3])
            for j in range(2):
                err=lam[:,j]-1.;ii=free[np.argsort(-abs(err[free]))[:hot]]
                for ids,weight in ((ii,1.7/np.sqrt(len(ii))),(free,1./np.sqrt(len(free)))):
                    m=dirs[ids,0,j];a=dirs[ids,1,j];vv=m[:,None]*T[ids]+a[:,None]*V[ids]
                    add('relative metric eigenvalue',joint(ids,{1:2*m[:,None]*vv,2:2*a[:,None]*vv}),err[ids],weight,t)
                small=free[np.argsort(lam[free,j])[:hot]]
                sm=np.sqrt(lam[small,j])
                m=dirs[small,0,j];a=dirs[small,1,j];vv=(m[:,None]*T[small]+a[:,None]*V[small])/sm[:,None]
                add('actual least stretch',joint(small,{1:m[:,None]*vv,2:a[:,None]*vv}),np.minimum(sm-.65,0),2./np.sqrt(len(sm)),t)
                ids=free[np.argsort(-abs(curv[free,j]))[:hot]]
                bend=curv[ids,j];sel=abs(bend)*tau>.90;ids=ids[sel]
                if not len(ids):continue
                bend=curv[ids,j];m=F[ids,0,j];a=F[ids,1,j];nn=n[ids]
                h=m[:,None]**2*A[ids]+2*(m*a)[:,None]*M[ids]+a[:,None]**2*C[ids]
                vv=m[:,None]*T[ids]+a[:,None]*V[ids]
                J=joint(ids,{1:-dot(h,dual[ids,0])[:,None]*nn-2*(bend*m)[:,None]*vv,
                    2:-dot(h,dual[ids,1])[:,None]*nn-2*(bend*a)[:,None]*vv,
                    3:m[:,None]**2*nn,4:2*(m*a)[:,None]*nn,5:a[:,None]**2*nn})
                add('signed normalized principal curvature',J/bend[:,None,None],
                    np.log(np.maximum(abs(bend)*tau,1.e-12)),2.2/np.sqrt(len(ids)),t)
            contact=[];gap=[]
            for score,i,j,sg in balls:
                if score<=.90:continue
                d=P[j]-P[i];rr=d@d
                if rr<=0:continue
                # At the active worst branch differentiate log(2 tau |n.d| / |d|^2).
                v=ns[i]/(ns[i]@d)-2*d/rr
                J=mesh.covector(t,j,0,v)-mesh.covector(t,i,0,v)
                if i<len(b):
                    J-=mesh.covector(t,i,1,ns[i])*(d@dual[i,0])/(ns[i]@d)
                    J-=mesh.covector(t,i,2,ns[i])*(d@dual[i,1])/(ns[i]@d)
                elif i==len(b):
                    J[-2]+=(mesh.pole_differentials[t]@d)/(ns[i]@d)
                if np.any(J):
                    contact.append(J);gap.append(np.log(score))
            if gap:add('both signed source normal balls',np.array(contact),gap,2.4/np.sqrt(len(gap)),t)
            # D0 is fixed. There is no derivative of the separately held initial shell.
            ids=free
            add('spatial second derivative regularization',joint(ids,{3:np.tile([0.,0.,1.],(len(ids),1))}),
                np.zeros(len(ids)),.014/np.sqrt(len(ids)),t)
    for t in times:
        base,_=paths.read(t,q,hard_tau);eps=2.**-17
        labels=np.unravel_index(np.argsort(-base.ravel())[:hot],base.shape)
        if np.max(base[labels])>-.01:
            J=np.zeros((len(labels[0]),nvar,3))
            for j in range(6):
                dz=np.zeros_like(q);dz[0,-2+j//3,j%3]=eps/t
                yp=paths.read(t,q+dz,hard_tau)[0];ym=paths.read(t,q-dz,hard_tau)[0]
                J[:,-2+j//3,j%3]=((yp-ym)/(2*eps))[labels]
            add('registered end path and opposite-center shortfall',J,np.maximum(base[labels],0.),8./np.sqrt(len(J)),t)
    A=vstack(rows,format='csr');v=np.concatenate(rhs)
    scale=1/np.maximum(.1,np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()+reg*reg))
    mat=vstack((A.multiply(scale),diags(reg*scale)),format='csr')
    ret=lsmr(mat,-np.r_[v,np.zeros(len(scale))],atol=2.e-7,btol=2.e-7,maxiter=240)
    dz=(ret[0]*scale).reshape(q.shape);dz/=max(1.,np.max(abs(dz))/trust)
    return dz,dict(row_classes=classes,rows=int(A.shape[0]),columns=int(A.shape[1]),nnz=int(A.nnz),iterations=int(ret[2]))

"""Solve all boundary columns and one specified distributed RHS in one balanced original-row QR."""
from hashlib import sha256
from contextlib import nullcontext
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.linalg import qr, get_lapack_funcs, solve, solve_triangular
from scipy.integrate import _bvp

from paged_collocation import construct


def blocks(obj,x,y,p,mid,boundary):
    h=np.diff(x);n,k=obj.n,obj.M
    for start in range(0,len(h),16):
        stop=min(start+16,len(h));cell=slice(start,stop);node=slice(start,stop+1)
        jf,pf=obj.fun_jac(x[node],y[:,node],p)
        jm,pm=obj.fun_jac(x[cell]+h[cell]/2,mid[:,cell],p)
        mat=construct(n,stop-start+1,k,None,None,h[cell],jf,jm,pf,pm.copy(),*boundary)
        if start==0:
            ix,jx=_bvp.compute_jac_indices(n,stop+1,k)
            ref=_bvp.construct_global_jac(n,stop+1,k,ix,jx,h[cell],jf,jm,pf,pm,*boundary)
            if (mat!=ref).nnz:
                raise ArithmeticError('Different original SciPy Jacobian blocks')
        yield start,mat.data[:(stop-start)*n*(2*n+k)].reshape(stop-start,n,2*n+k)


def solve_columns(block_factory,boundary,rhs,distributed,directory,*,persistent=False):
    """RHS for the distributed columns is propagated through the same orthogonal transformations."""
    n=boundary[0].shape[1];k=boundary[2].shape[1];cells=len(distributed);unknowns=2*n+k
    bdy=np.column_stack(boundary); nr=rhs.shape[1]; bulk=distributed.shape[-1]
    if len(rhs)!=n+k or nr<bulk or distributed.shape[:2]!=(cells,n):
        raise ValueError('Invalid original boundary/interval dimensions')
    ormqr=get_lapack_funcs('ormqr',dtype=np.float64); work=None
    triangular=np.triu_indices(n)
    def merge(L,R):
        nonlocal work
        a,m,lf=L; mm,b,rt=R
        if m!=mm:
            raise ArithmeticError('Nonneighboring physical interval')
        interior=np.asfortranarray(np.vstack((lf[:,n:2*n],rt[:,:n])))
        (hh,tau),upper,pivot=qr(interior,mode='raw',pivoting=True,overwrite_a=True,check_finite=False)
        if not np.all(np.isfinite(upper)) or np.any(np.diag(upper)==0):
            raise ArithmeticError('Singular original radial interval blocks')
        outer=np.zeros((2*n,unknowns+bulk),order='F')
        outer[:n,:n],outer[n:,n:2*n]=lf[:,:n],rt[:,n:2*n]
        outer[:n,2*n:],outer[n:,2*n:]=lf[:,2*n:],rt[:,2*n:]
        if work is None:
            work=int(ormqr('L','T',hh,tau,outer,-1)[1][0])
        transformed,_,status=ormqr('L','T',hh,tau,outer,work,overwrite_c=True)
        if status:
            raise ArithmeticError('LAPACK orthogonal transform failed')
        path=root/f'{m}.npz'
        # The frozen metric has zero global-parameter columns in its differential
        # equations. They are still checked at every merge and in the full row audit.
        C=transformed[:n,2*n:unknowns]
        arrays=dict(upper=upper[triangular],pivot=pivot,top=transformed[:n,:2*n],
                    border=C if np.any(C) else np.empty((n,0)),d=transformed[:n,unknowns:])
        if path.exists():
            with np.load(path,allow_pickle=False) as prior:
                if not all(np.array_equal(prior[key],value) for key,value in arrays.items()):
                    raise ArithmeticError('Recalled sealed pair differs from this original matrix or distributed RHS')
        else:
            with path.open('wb') as fp:
                np.savez_compressed(fp,**arrays)
        records.append((a,m,b,path))
        return a,b,transformed[n:].copy()
    context=nullcontext(directory) if persistent else TemporaryDirectory(dir=directory)
    with context as temp:
        root=Path(temp);records=[];stack=[];signature=sha256();maximum=np.max(np.sum(abs(bdy),axis=1))
        root.mkdir(parents=True,exist_ok=True)
        tag=sha256(bdy.tobytes()+rhs.tobytes()+distributed.tobytes()).hexdigest()
        receipt=root/'reduced.npz'
        if receipt.exists():
            with np.load(receipt) as data:
                if data['tag'].item()!=tag:raise ValueError('Different endpoint or distributed original RHS')
                final=data['final'];maximum=data['maximum'].item();signed=data['signature'].item()
                records=[(int(l),int(m),int(r),root/f'{m}.npz') for l,m,r in data['records']]
        else:
            for start,chunk in block_factory():
                signature.update(np.ascontiguousarray(chunk).tobytes());maximum=max(maximum,np.max(np.sum(abs(chunk),axis=2)))
                for j,rows in enumerate(chunk,start):
                    edge=(j,j+1,np.column_stack((rows,distributed[j])))
                    while stack and stack[-1][1]-stack[-1][0]==edge[1]-edge[0]:
                        edge=merge(stack.pop(),edge)
                    stack.append(edge)
            while len(stack)>1:
                R=stack.pop();stack[-1]=merge(stack[-1],R)
            lo,hi,final=stack[0]
            if lo!=0 or hi!=cells or len(records)!=cells-1:
                raise ArithmeticError('Incomplete balanced radial factor')
            signed=signature.hexdigest()
            np.savez(receipt,tag=tag,signature=signed,maximum=maximum,final=final,records=np.array([v[:3] for v in records]))
        print('STREAM-QR reduced',cells,n,nr,signed,flush=True)
        reduced=np.vstack((final[:,:unknowns],bdy))
        B=np.vstack((np.zeros((n,nr)),rhs))
        if bulk:
            B[:n,-bulk:]=final[:,unknowns:]
        rows=np.max(abs(reduced),axis=1);cols=np.max(abs(reduced/rows[:,None]),axis=0)
        sol=solve(reduced/rows[:,None]/cols[None,:],B/rows[:,None],assume_a='gen',check_finite=False)/cols[:,None]
        states=np.lib.format.open_memmap(root/'directions.npy',mode='w+',dtype=float,shape=(cells+1,n,nr))
        states[0],states[-1],control=sol[:n],sol[n:2*n],sol[2*n:]
        for l,m,r,path in reversed(records):
            with np.load(path,allow_pickle=False) as z:
                vals=-z['top']@np.vstack((states[l],states[r]))
                if z['border'].shape[1]: vals-=z['border']@control
                if bulk: vals[:,-bulk:]+=z['d']
                upper=np.zeros((n,n));upper[triangular]=z['upper']
                states[m,z['pivot']]=solve_triangular(upper,vals,check_finite=False)
        states.flush();print('STREAM-QR recovered all physical directions',flush=True)
        errors=np.max(abs(bdy@np.vstack((states[0],states[-1],control))-rhs),axis=0)
        audit_signature=sha256();solmax=np.max(abs(control),axis=0)
        for i,chunk in block_factory():
            stop=i+len(chunk);audit_signature.update(np.ascontiguousarray(chunk).tobytes())
            defect=(chunk[:,:,:n]@states[i:stop]+chunk[:,:,n:2*n]@states[i+1:stop+1]+chunk[:,:,2*n:]@control)
            if bulk: defect[:,:,-bulk:]-=distributed[i:stop]
            errors=np.maximum(errors,np.max(abs(defect),axis=(0,1)))
            solmax=np.maximum(solmax,np.max(abs(states[i:stop+1]),axis=(0,1)))
        if audit_signature.hexdigest()!=signed:
            raise ArithmeticError('The verification pass changed the original matrix')
        rhsmax=np.max(abs(rhs),axis=0)
        if bulk: rhsmax[-bulk:]=np.maximum(rhsmax[-bulk:],np.max(abs(distributed),axis=(0,1)))
        backward=errors/(rhsmax+maximum*solmax)
        endpoint=states[-1].copy(); del states
        print('STREAM-QR verified original physical rows',float(max(backward)),flush=True)
    return endpoint,control,errors,backward,signed

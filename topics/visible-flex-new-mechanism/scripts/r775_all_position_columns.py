"""Every derivative column of the two-field position, with streamed original-row Householder factors."""
import hashlib
import os

import numpy as np
from scipy.linalg import qr

import r775_same_position_primitive as primitive


def factor_inputs(data, y):
    if data.ndim!=2 or len(y)!=len(data) or not np.isfinite(data).all():
        raise ArithmeticError('invalid full R775 scalar rows')
    return np.column_stack((data,y))


def small_qr(matrix):
    # mode='r' may return m rows including zeros; retain the whole mathematical R.
    out=qr(matrix,mode='r',overwrite_a=True,check_finite=False)[0]
    return np.ascontiguousarray(out[:min(matrix.shape)])


def residual_only(sample,jets):
    n=sample['source']
    T=jets[2]/n['h'][...,None]
    W=(jets[1]-n['a'][...,None]*T)/n['b'][...,None]
    dot=lambda a,b:np.einsum('ijk,ijk->ij',a,b)
    g=np.stack((dot(W,W)-1.,dot(W,T),dot(T,T)-1.),axis=2)
    pos=(jets[0]-n['ref'][0])[primitive.forced_mask(sample)]
    return np.r_[g.ravel(),(pos/.05).ravel()]


def signed_variation(node,sample,degree,q,column):
    z=q.astype(complex);z[column]+=1.e-24j
    jets,_=primitive.evaluate(node,sample,degree,z,False)
    return np.imag(residual_only(sample,jets))*1.e24


def full(paid,key,node,sample,degree,q,raw,base,gram_state,column_block=6):
    n=len(q);m=len(raw)
    binds=key+[m,n,column_block]
    final=binds+['complete']
    if paid.filename('r775_full_small_SVD',final).is_file():
        return paid.get('r775_full_small_SVD',final,None)
    rowblock=max(768,n)
    parts=[(i,min(i+rowblock,m)) for i in range(0,m,rowblock)]
    columns=[(i,min(i+column_block,n)) for i in range(0,n,column_block)]
    # Store each uncompressed read-only numerical matrix once. Later leaves memory-map its own rows.
    def locate(kind,k):
        return paid.filename(kind,k).is_file()
    def filehash(path):
        h=hashlib.sha256()
        with path.open('rb') as source:
            for part in iter(lambda:source.read(2**20),b''):
                h.update(part)
        return h.hexdigest()
    declared=[]
    scales=[]
    for left,right in columns:
        ck=binds+[left,right]
        dest=paid.root/'jacobians'/paid.filename('r775_true_column_batch',ck).with_suffix('.npy').name
        def make_columns():
            direction=np.zeros((n,right-left))
            direction[left:right]=np.eye(right-left)
            v,_=primitive.evaluate(node,sample,degree,q,False,base,direction)
            J=primitive.gram_columns(sample,v,gram_state)
            if J.shape!=(m,right-left) or not np.isfinite(J).all():
                raise ArithmeticError('incomplete R775 analytical Jacobian columns')
            dest.parent.mkdir(exist_ok=True)
            temp=dest.with_suffix('.writing')
            with temp.open('wb') as f:
                np.save(f,J,allow_pickle=False)
            os.replace(temp,dest)
            return dict(file=str(dest.relative_to(paid.root)),size=dest.stat().st_size,
                        sha256=filehash(dest),norm=np.linalg.norm(J,axis=0))
        info=paid.get('r775_true_column_batch',ck,make_columns)
        if not dest.is_file() or dest.stat().st_size!=info['size'] or filehash(dest)!=info['sha256']:
            raise ValueError('retained R775 all-column matrix bytes differ')
        jmat=np.load(dest,mmap_mode='r',allow_pickle=False);declared.append(jmat)
        scales.extend(info['norm'])
        for j in (0,n//3,2*n//3,n-1):
            if left<=j<right:
                r=paid.get('r775_independent_signed_column',binds+[j],
                           lambda j=j:signed_variation(node,sample,degree,q,j))
                discrepancy=float(np.max(abs(r-jmat[:,j-left]))/max(1.,np.max(abs(r))))
                if discrepancy>3.e-9:
                    raise ArithmeticError('R775 exact position Jacobian disagrees with its signed variation')
    # Report and retain every zero singular direction, including genuine zero columns.
    scale=1./np.maximum(np.asarray(scales),1.e-15)
    leaves=[]
    for lo,hi in parts:
        k=binds+[lo,hi]
        if not locate('r775_raw_and_scaled_householder',k):
            block=np.column_stack([matrix[lo:hi] for matrix in declared])
            paid.get('r775_raw_and_scaled_householder',k,lambda:dict(
                raw=small_qr(factor_inputs(block,raw[lo:hi])),
                scaled=small_qr(factor_inputs(block*scale,raw[lo:hi]))))
        leaves.append(('r775_raw_and_scaled_householder',k,lo,hi))
    while len(leaves)>1:
        new=[]
        for i in range(0,len(leaves),2):
            if i+1==len(leaves):
                new.append(leaves[i]);continue
            a,b=leaves[i:i+2]
            k=binds+[a[2],a[3],b[3]]
            if not locate('r775_householder_merge',k):
                x=paid.get(a[0],a[1],None);y=paid.get(b[0],b[1],None)
                paid.get('r775_householder_merge',k,lambda:dict(
                    raw=small_qr(np.vstack((x['raw'],y['raw']))),
                    scaled=small_qr(np.vstack((x['scaled'],y['scaled'])))))
            new.append(('r775_householder_merge',k,a[2],b[3]))
        leaves=new
    root=paid.get(leaves[0][0],leaves[0][1],None)
    def pack():
        ans=dict(scale=scale,rows=m,columns=n,column_blocks=len(columns),original_row_blocks=len(parts))
        for name,R in root.items():
            U,s,Vt=np.linalg.svd(R[:,:n],full_matrices=False)
            ans[name]=dict(U=U,s=s,Vt=Vt,projected=U.T@R[:,n],augmented_R=R)
        return ans
    return paid.get('r775_full_small_SVD',final,pack)

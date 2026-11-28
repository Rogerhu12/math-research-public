"""Consume the actual R760 QR intervals, including its imported R750 subtrees, on identical scalar rows."""
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack

import r742_native_tsqr as original_qr


def unpack(raw):
    return csr_matrix((raw['data'],raw['indices'],raw['indptr']),shape=raw['shape'])


def obj(J):
    return {k:getattr(J,k) for k in ('data','indices','indptr','shape')}


def exact_cover(candidate,old,rhs,old_rhs,intervals):
    """The original factor order has already been restored in all four operands."""
    prefix=(candidate[:,:old.shape[1]]-old).tocsr();prefix.eliminate_zeros()
    tail=candidate[:,old.shape[1]:].tocsr();tail.eliminate_zeros()
    bad=(np.diff(prefix.indptr)!=0)|(np.diff(tail.indptr)!=0)|(rhs!=old_rhs)
    c=np.r_[0,np.cumsum(bad,dtype=np.int64)]
    entries=[]
    for kind,part in intervals:
        if kind=='tsqr_merge':lo,_,hi=part
        else:lo,hi=part
        if not (0<=lo<hi<=len(rhs)):raise ValueError('original R760 factor outside actual residual rows')
        if c[lo]==c[hi]:entries.append((lo,hi,kind,part))
    entries.sort(key=lambda e:(e[0],-e[1],e[2]))
    chosen=[];end=0
    for lo,hi,kind,part in entries:
        if lo>=end:
            chosen.append((lo,hi,kind,part));end=hi
    return dict(intervals=chosen,identical_scalar_rows=int(sum(~bad)),
                covered_scalar_rows=sum(hi-lo for lo,hi,_,_ in chosen))


def factor(raw,residual,key,oldraw,old_response,permutation,paid,identity,stage):
    if paid.filename('tsqr_svd',key+['complete']).is_file():
        return stage('tsqr_svd',['complete'],None)
    J=unpack(raw);r=np.asarray(residual,float).ravel();data=paid.r760
    oldkey=raw['R760_operator_key']
    avail=data.householders.get(data.engine.plain(oldkey),[])
    if not avail or not data.has('tsqr_scale',oldkey+['columns']) or not data.has('full_sparse_jacobian',oldkey):
        return original_qr.tsqr_factor(raw,r,identity,stage)
    original=unpack(oldraw);o=np.asarray(old_response,float).ravel()
    if J.shape[0]!=len(r) or len(r)<len(o) or original.shape[0]!=len(o):
        raise ValueError('mismatched full R760/R765 positions and native curl rows')
    old_count=len(o)
    perm=np.asarray(permutation,dtype=int)
    if not np.array_equal(np.sort(perm),np.arange(old_count)):raise ValueError('invalid original scalar-row permutation')
    old=original[perm];o=o[perm];perm=np.r_[perm,np.arange(old_count,len(r))]
    candidate=J[perm];r=r[perm]
    plan=stage('r765_exact_R760_QR_cover',['scalar_rows'],
               lambda:exact_cover(candidate[:old_count],old,r[:old_count],o,avail))
    if not plan['intervals']:return original_qr.tsqr_factor(raw,np.asarray(residual).ravel(),identity,stage)
    old_bound=paid.import_r760('tsqr_scale',oldkey+['columns'])['bound']
    m,n=candidate.shape;nold=old.shape[1]
    if old_bound.shape!=(nold,) or len(r)%3:raise ValueError('incorrect original normalization or column scales')
    pieces=[];bs=[];cursor=0;N=m//3
    for lo,hi,kind,sub in plan['intervals']:
        if lo>cursor:
            pieces.append(candidate[cursor:lo]);bs.append(r[cursor:lo])
        def transplant(kind=kind,sub=sub):
            R=paid.import_r760(kind,oldkey+sub)
            if R.shape[1]!=nold+1:raise ValueError('original R760 triangular factor uses different physical columns')
            return dict(left=R[:,:nold]*(np.sqrt(old_count//3)*old_bound),rhs=R[:,-1]*np.sqrt(old_count//3))
        x=stage('r765_transferred_actual_R760_R',[int(lo),int(hi)],transplant)
        pieces.append(hstack((csr_matrix(x['left']),csr_matrix((len(x['rhs']),n-nold))),format='csr'))
        bs.append(x['rhs']);cursor=hi
    if cursor<m:pieces.append(candidate[cursor:]);bs.append(r[cursor:])
    A=vstack(pieces,format='csr');b=np.concatenate(bs)
    extra=(-len(b))%3
    if extra:
        A=vstack((A,csr_matrix((extra,n))),format='csr');b=np.r_[b,np.zeros(extra)]
    scale=np.sqrt(len(b)/m)
    compressed={**raw,**obj(A*scale)};b=b*scale
    def outer(kind,part,fn):
        if kind!='tsqr_svd' or part!=['complete']:return stage(kind,part,fn)
        def finish():
            out=fn()
            saved=dict(out['raw'])
            saved.update(original_householder_factor_input=saved['shape'],shape=list(J.shape),
                         input_native_rows=m,covered_original_scalar_rows=plan['covered_scalar_rows'],
                         exact_unchanged_R760_scalar_rows=plan['identical_scalar_rows'],
                         actual_original_R760_intervals=plan['intervals'],
                         accepted_old_prefix_columns=nold,actual_normalization_samples=N,
                         original_actual_CSR={k:identity(raw[k]) for k in ('data','indices','indptr')},
                         equivalent_compressed_scalar_rows=len(b),singular_values_removed=0)
            threshold=np.finfo(float).eps*max(m,n)
            saved.update(rank_only_relative_resolution=threshold,
                scaled_rank_above_diagnostic_resolution=int(np.sum(out['s']>out['s'][0]*threshold)),
                raw_rank_above_diagnostic_resolution=int(np.sum(out['raw_svd_s']>out['raw_svd_s'][0]*threshold)))
            out['raw']=saved
            return out
        return stage(kind,part,finish)
    return original_qr.tsqr_factor(compressed,b,identity,outer)

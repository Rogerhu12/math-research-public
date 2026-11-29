"""Complete-row parent/child ranks and signed derivatives of exactly the reported field."""
import numpy as np
from scipy.sparse import csr_matrix

import r796_complete_sparse_position_operator as tree
import r805_whole_paired_gram_derivative as sparse
import r811_eight_marked_length_roots as chart
from r821_true_material_closure_and_implicit_columns import ClosureUnavailable
from r856_closed_rational_radial_primitive import KNOTS


def whole_rank(mat,ph,d,purpose,ref,q):
    b,z=mat.rings.split(d,q)
    g=mat.raw.field(ph,d,purpose,ref)[1]['source']
    reading=mat.reading(ph,d,purpose,ref,q)
    p=mat.p;key=[ph,d,mat.level,purpose,ref,mat.array_id(q)]
    n=len(q);parent_n=len(b)
    complete='r856_all_raw_parent_and_augmented_singular_values_at_same_state'
    if p.filename(complete,key).is_file():
        return p.get(complete,key,None)
    cover=np.zeros(len(reading['raw']),np.int16)
    pred=np.empty(len(cover))
    v=np.cos(.731*(np.arange(n)+.21))
    v[:-1]/=np.linalg.norm(v[:-1])
    v[-1]=1.
    v/=np.linalg.norm(v)
    leaves=[]
    for lo in range(0,len(g['ell']),6):
        for ls in range(0,len(g['sigma']),55):
            cuts=[lo,min(lo+6,len(g['ell'])),ls,min(ls+55,len(g['sigma']))]
            sk=key+cuts
            job='r856_complete_original_row_QR_leaf_or_identical_R850_leaf'
            if p.filename(job,sk).is_file():
                obs=p.get(job,sk,None)
            else:
                data=mat.tile(ph,d,purpose,ref,q,reading,cuts)
                J=sparse.from_csr(data)
                orig=mat.original
                donor_key=[ph,d,mat.level,purpose,ref,mat.array_id(b)]+cuts
                unchanged=not np.any((g['ell'][lo:cuts[1]]>KNOTS[0])&(g['ell'][lo:cuts[1]]<KNOTS[-1]))
                # An active-area tile can also be literally identical when t=0 and
                # the new column is 0 there. The full native row order is unchanged.
                unchanged=unchanged or (z[0]==0. and n-1 not in data['columns'])
                parent_kind='r850_true_all_column_Householder_leaf'
                same=unchanged and orig.p.filename(parent_kind,donor_key).is_file()
                paid_leaf=orig.p.get(parent_kind,donor_key,None) if same else None
                def factor_leaf():
                    leaf=tree.leaf(data) if paid_leaf is None else paid_leaf
                    return dict(**leaf,inherited_R850_QR=bool(same),rows=data['rows'],
                                projected_direction=np.asarray(J@v[data['columns']]).ravel())
                obs=p.get(job,sk,factor_leaf)
            cover[obs['rows']]+=1
            pred[obs['rows']]=obs['projected_direction']
            i=len(leaves)
            leaves.append((i,i+1,job,sk))
    if np.any(cover!=1):
        raise ValueError('Physical rows are not an exact partition')
    while len(leaves)>1:
        nex=[]
        for i in range(0,len(leaves),2):
            a=leaves[i]
            if i+1==len(leaves):
                nex.append(a);continue
            bnd=leaves[i+1];sk=key+[a[0],a[1],bnd[1]]
            tag='r856_exact_all_column_householder_merge'
            if not p.filename(tag,sk).is_file():
                left=p.get(a[2],a[3],None);right=p.get(bnd[2],bnd[3],None)
                p.get(tag,sk,lambda:tree.combine(left,right))
            nex.append((a[0],bnd[1],tag,sk))
        leaves=nex
    root=p.get(leaves[0][2],leaves[0][3],None)
    tag='r856_full_augmented_raw_and_scaled_spectra'
    full=p.get(tag,key,lambda:tree.finalize(root,n))
    oldkey=[ph,d,mat.level,purpose,ref,mat.array_id(b)]
    oldtag='r850_full_original_and_every_positive_registered_coordinate_spectrum'
    original=mat.original.p
    inherited=original.get(oldtag,oldkey,None) if z[0]==0. and original.filename(oldtag,oldkey).is_file() else None
    if inherited is not None and inherited.get('available',False):
        old_s=np.asarray(inherited['raw_s'])
        old_source='identical_original_R850_full_spectrum'
    else:
        old_s=p.get('r856_complete_parent_control_submatrix_in_same_active_field',key,
                    lambda:np.linalg.svd(full['augmented_R'][:,:parent_n],compute_uv=False))
        old_source='parent_columns_of_same_complete_R'
    if len(old_s)!=parent_n or len(full['raw_s'])!=n:
        raise ArithmeticError('Incomplete physical singular directions')
    tests=[]
    for eps in (2.e-6,1.e-6):
        sk=key+[eps]
        tag='r856_signed_all_control_derivative_in_every_actual_row'
        if p.filename(tag,sk).is_file():
            tests.append(p.get(tag,sk,None));continue
        try:
            minus=mat.reading(ph,d,purpose,ref,q-eps*v)['raw']
            plus=mat.reading(ph,d,purpose,ref,q+eps*v)['raw']
        except (chart.BranchUnavailable,ClosureUnavailable) as err:
            error=str(err);tests.append(p.get(tag,sk,lambda:dict(ok=False,error=error)));continue
        def check():
            fd=(plus-minus)/(2*eps)
            difference=np.max(abs(fd-pred))/max(1.,np.max(abs(fd)),np.max(abs(pred)))
            return dict(ok=bool(difference<=5.e-5),relative=difference,
                        direction=v,minus=minus,plus=plus,central=fd,analytic=pred)
        tests.append(p.get(tag,sk,check))
    def finish():
        scale=max(float(old_s[0]),float(full['raw_s'][0]))
        tol=np.finfo(float).eps*max(n,len(cover))*scale
        raw_rank=int(np.count_nonzero(old_s>tol))
        child_rank=int(np.count_nonzero(full['raw_s']>tol))
        return dict(parent_size=parent_n,augmented_size=n,rows=len(cover),raw_parent_s=old_s,
                    raw_child_s=full['raw_s'],common_threshold=tol,rank_parent=raw_rank,rank_augmented=child_rank,
                    measured_rank_gain=child_rank-raw_rank,original_spectrum_source=old_source,
                    derivative_checked=all(t['ok'] for t in tests),continuous_rank_certificate=False)
    return p.get(complete,key,finish)

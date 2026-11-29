"""Complete original Gram rows on both physical halves, plus five literal position columns."""
import numpy as np
from scipy.sparse import csr_matrix, hstack, vstack

import r775_same_position_primitive as gram
import r796_complete_sparse_position_operator as old
import r802_registered_position_and_all_six as position


def measure(sample,spec,degree,q,extra,identical=None):
    blocks=[];details=[]
    for side in (1,-1):
        if identical is not None:
            oldhalf=identical[0 if side==1 else 1] if isinstance(identical,tuple) else identical
            v,t=oldhalf['raw'],oldhalf['stats']
        elif side==-1 and not np.any(q[-2:]):
            v,t=blocks[0],details[0]
        else:
            jets=position.evaluate(sample,spec,degree,q,extra,side,False)
            v,t=gram.gram(sample,jets)
        blocks.append(v);details.append(t)
    raw=np.concatenate(blocks)
    if not np.isfinite(raw).all():
        raise ArithmeticError('nonfinite two-half R802 physical rows')
    return dict(raw=raw,halves=details,one_length=len(blocks[0]),
                rms=float(np.sqrt(np.mean(raw*raw))),
                metric=max(v['full_Gram_max'] for v in details),
                position=max(v['position_max'] for v in details),
                component=np.maximum(*[v['Gram_component_maxima'] for v in details]),
                maximum=max(max(v['full_Gram_max'],v['position_max']/.05) for v in details))


def columns_for_extra(local,extra,side,stats,lo,hi,left,right):
    block=extra[:3,lo:hi,left:right].copy()
    block[...,3:]*=side
    t={name:stats[name][lo:hi,left:right] for name in ('T','W','fixed')}
    return csr_matrix(gram.gram_columns(local,block,t))


def coo_embed(a,columns,global_count):
    t=a.tocoo()
    return csr_matrix((t.data,(t.row,np.asarray(columns,int)[t.col])),shape=(a.shape[0],global_count))


def tile(sample,spec,degree,q,key,extra,vals,cuts,parent_record=None):
    lo,hi,left,right=cuts
    n=len(q);p=n-position.EXTRA
    local=old.tile_source(sample,lo,hi,left,right)
    rows=[];parts=[];ys=[];offset=vals['one_length'];ids=[]
    oldstats=None
    for i,side in enumerate((1,-1)):
        t=vals['halves'][i];y=vals['raw'][i*offset:(i+1)*offset]
        if parent_record is not None:
            q0=parent_record
            if q0['total_columns']!=p:
                raise ValueError('R802 donor column labels or original grid differ')
        elif i==1 and not np.any(q[-2:]):
            q0=oldstats
        else:
            q0=old.local_grads(sample,spec,degree,key,y,t,*cuts)
        if i==0:
            oldstats=q0
        J=csr_matrix((q0['data'],q0['indices'],q0['indptr']),shape=q0['shape'])
        rr=q0['rows']
        if parent_record is not None and (not np.array_equal(q0['y'],y[rr]) or np.any(q[p:])):
            raise ValueError('original R796 finite rows do not equal this embedded zero-extension')
        added=columns_for_extra(local,extra,side,t,lo,hi,left,right)
        shape=hstack((coo_embed(J,q0['columns'],p),added),format='csr')
        if not np.isfinite(shape.data).all():
            raise ArithmeticError('nonfinite full R802 Cartesian derivative')
        rows.append(rr+i*offset);parts.append(shape);ys.append(y[rr]);ids.append(q0['columns'])
    joint=vstack(parts,format='csr')
    active=np.unique(joint.indices)
    val=joint[:,active]
    return dict(columns=active,total_columns=n,rows=np.concatenate(rows),shape=val.shape,
                indptr=val.indptr,indices=val.indices,data=val.data,y=np.concatenate(ys),
                original_R796_columns_reused=p if parent_record is not None else 0)


def directional(tile_record,sample,spec,degree,q,extra,cuts):
    lo,hi,left,right=cuts
    local=old.tile_source(sample,lo,hi,left,right)
    eig=extra[:,lo:hi,left:right]
    d=np.cos(.713*np.arange(1,len(q)+1))+.01
    d/=np.linalg.norm(d)
    # Direct differentiation of the full same-position map, with every
    # coefficient active and each half using its own moving-centre sign.
    tested=q.astype(complex)+1.e-24j*d
    pair=[]
    for side in (1,-1):
        j=position.evaluate(local,spec,degree,tested,eig,side,False)
        g=local['source'];t=j[2]/g['h'][...,None];w=(j[1]-g['a'][...,None]*t)/g['b'][...,None]
        dot=lambda a,b:np.einsum('ijk,ijk->ij',a,b)
        rows=np.stack((dot(w,w)-1.,dot(t,w),dot(t,t)-1.),axis=-1)
        pair.append(np.r_[rows.ravel(),((j[0]-g['ref'][0])[gram.forced_mask(local)]/.05).ravel()])
    rec=tile_record
    mat=csr_matrix((rec['data'],rec['indices'],rec['indptr']),shape=rec['shape'])
    predicted=mat@d[rec['columns']];actual=np.concatenate(pair).imag*1.e24
    err=float(np.max(abs(predicted-actual))/max(1.,float(np.max(abs(actual)))))
    if err>3.e-10:
        raise ArithmeticError('two-half all-direction derivative failed')
    return dict(direction=d,actual=actual,predicted=predicted,relative_max=err)


def factor(paid,key,sample,spec,degree,q,extra,vals,engine,donor,eligible):
    n=len(q);p=n-position.EXTRA;nr,ns=sample['source']['h'].shape
    step_r,step_s=6,55
    base=key+[len(vals['raw']),n,step_r,step_s]
    final='r802_full_all_directions_two_half_spectrum'
    if paid.filename(final,base).exists():
        return paid.get(final,base,None)
    oldbase=key[:-1]+[engine.array_id(q[:p]),vals['one_length'],p,step_r,step_s]
    E,S=sample['source']['ell'],sample['source']['sigma'];mid=spec['mid']
    erows=[int(np.argmin(abs(E-x))) for x in (.205,.3735,.44)]
    scolumns=[int(np.argmin(abs(S-mid-x))) for x in (-.04,.04)]
    ranges=[];cover=np.zeros(len(vals['raw']),np.uint8)
    for lo in range(0,nr,step_r):
        for left in range(0,ns,step_s):
            hi=min(nr,lo+step_r);right=min(ns,left+step_s);cuts=[lo,hi,left,right]
            k=base+cuts
            def make():
                parent=donor.maybe('r796_full_physical_row_tile',oldbase+cuts) if eligible else None
                return tile(sample,spec,degree,q,key[-1],extra,vals,cuts,parent)
            data=paid.get('r802_complete_Cartesian_two_half_tile',k,make)
            cover[data['rows']]+=1
            idx=len(ranges)
            if (idx in (0,7) or (lo<=nr//2<hi and left<=ns//2<right) or (hi==nr and right==ns)
                    or (any(lo<=i<hi for i in erows) and any(left<=j<right for j in scolumns))):
                paid.get('r802_two_real_halves_all_column_direction',k,
                         lambda:directional(data,sample,spec,degree,q,extra,cuts))
            leaf='r802_two_half_householder_leaf'
            paid.get(leaf,k,lambda:old.leaf(data))
            ranges.append((idx,idx+1,leaf,k))
    if np.any(cover!=1):
        raise ArithmeticError('original signed Gram or forced position row lost or repeated')
    while len(ranges)>1:
        joined=[]
        for i in range(0,len(ranges),2):
            a=ranges[i]
            if i+1==len(ranges):
                joined.append(a);continue
            b=ranges[i+1];ident=base+[a[0],a[1],b[1]]
            kind='r802_two_half_whole_subtree'
            if not paid.filename(kind,ident).exists():
                x=paid.get(a[2],a[3],None);y=paid.get(b[2],b[3],None)
                paid.get(kind,ident,lambda:old.combine(x,y))
            joined.append((a[0],b[1],kind,ident))
        ranges=joined
    root=paid.get(ranges[0][2],ranges[0][3],None)
    return paid.get(final,base,lambda:old.finalize(root,n))

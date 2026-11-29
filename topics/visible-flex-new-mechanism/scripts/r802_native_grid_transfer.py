"""Exact material subsets for the old R796 labels and the two new validation strips."""
import numpy as np

import r775_true_annulus_data as native
import r775_same_position_primitive as gram
import r796_true_material_and_full_shell as old_geometry
import r796_complete_cartesian_position as old_position
import r802_whole_material_qualification as geometry


class ReadThrough:
    def __init__(self,paid,donor):
        self.p,self.donor=paid,donor

    def get(self,kind,key,compute):
        value=self.donor.maybe(kind,key)
        if value is not None:
            return value
        return self.p.get('r802_original_quantity_'+kind,key,compute)


def kept(old,new):
    ids=np.searchsorted(new,old)
    if np.any(ids>=len(new)) or not np.array_equal(new[ids],old):
        raise ValueError('R802 original source labels were removed or rounded')
    return ids


def layers(paid,reader,build,phase,degree,level,purpose,specs,engine):
    sig=[engine.array_id(x['knots']) for x in specs]
    labels=[degree,level,purpose,sig]
    oe,os=reader.get('r796_complete_physical_material_labels',labels,
                     lambda:old_geometry.grid(build,degree,level,purpose,specs))
    if purpose=='train':
        e,s=oe,os
    else:
        e,s=paid.get('r802_independent_extended_physical_labels',labels,
                     lambda:geometry.additional_grid(build,degree,level,purpose,specs,(oe,os)))
    ie,js=kept(oe,e),kept(os,s)
    ne=np.setdiff1d(np.arange(len(e)),ie);ns=np.setdiff1d(np.arange(len(s)),js)
    pieces=[(ie,js),(ne,np.arange(len(s))),(ie,ns)]
    data=dict(ell=e,sigma=s,perimeter=build.ring.length)
    for k in ('sleeve_weight','sleeve_weight_s','sleeve_weight_ss'):
        data[k]=np.empty(len(s))
    for k in ('h','a','b'):
        data[k]=np.empty((len(e),len(s)))
    for k in ('ref','source'):
        data[k]=np.empty((6,len(e),len(s),3))
    for i,j in pieces:
        if not len(i) or not len(j):
            continue
        E,S=e[i],s[j];key=[engine.array_id(E),engine.array_id(S)]
        # These exact rectangles are independently charged. The old full
        # rectangle is an identity hit, even inside a larger validation grid.
        layer=reader.get('r796_fixed_source_complete_orthogonal_metric',key,
                         lambda:native.fixed_layer(build,E,S))
        ref=reader.get('r796_actual_two_hard_component_reference',[phase,*key],
                       lambda:native.native(build,phase,E,S,layer)['ref'])
        for k in ('sleeve_weight','sleeve_weight_s','sleeve_weight_ss'):
            data[k][j]=layer[k]
        ix=np.ix_(i,j)
        for k in ('h','a','b'):
            data[k][ix]=layer[k]
        for k,v in (('ref',ref),('source',layer['source'])):
            data[k][:,i[:,None],j[None,:],:]=v
    return dict(source=data),pieces


def sub(sample,i,j):
    g=sample['source'];h=dict(perimeter=g['perimeter'],ell=g['ell'][i],sigma=g['sigma'][j])
    for k in ('sleeve_weight','sleeve_weight_s','sleeve_weight_ss'):
        h[k]=g[k][j]
    for k in ('h','a','b'):
        h[k]=g[k][np.ix_(i,j)]
    h['ref']=g['ref'][:,i[:,None],j[None,:],:]
    return dict(source=h)


def base_rows(parent_record,sample,spec,degree,q,pieces,evaluator=None):
    """Scatter paid raw rows on the exact original grid and compute the disjoint remainder."""
    if ('full_Gram_max' in parent_record['stats'] and len(pieces[0][0])==len(sample['source']['ell'])
            and len(pieces[0][1])==len(sample['source']['sigma'])):
        return parent_record
    h=sample['source']['h'];shape=(*h.shape,3)
    G=np.empty(shape);T=np.empty(shape);W=np.empty(shape);pos=np.zeros(shape)
    mask=gram.forced_mask(sample)
    for k,(i,j) in enumerate(pieces):
        if not len(i) or not len(j):
            continue
        ix=np.ix_(i,j)
        if k==0:
            row=parent_record
        else:
            tile=sub(sample,i,j)
            jets=old_position.evaluate(tile,spec,degree,q,False) if evaluator is None else evaluator(tile,i,j)
            raw,st=gram.gram(tile,jets)
            row=dict(raw=raw,stats=st)
        vals=row['raw'];st=row['stats'];n=3*len(i)*len(j)
        if not np.array_equal(mask[ix],st['fixed']):
            raise ArithmeticError('forced native label set changed during old row transfer')
        T[ix]=st['T'];W[ix]=st['W'];G[ix]=vals[:n].reshape(len(i),len(j),3)
        off=np.zeros((len(i),len(j),3));off[st['fixed']]=vals[n:].reshape(-1,3);pos[ix]=off
    y=np.r_[G.ravel(),pos[mask].ravel()]
    E=np.stack((G[...,0],G[...,1],G[...,1],G[...,2]),axis=-1).reshape((*h.shape,2,2))
    stats=dict(T=T,W=W,fixed=mask,full_Gram_max=float(np.max(abs(np.linalg.eigvalsh(E)))),
               Gram_component_maxima=np.max(abs(G),axis=(0,1)),position_max=float(.05*abs(pos[mask]).max(initial=0.)),
               rms=float(np.sqrt(np.mean(y*y))))
    return dict(raw=y,stats=stats)


def original_degrees(q,degree,half):
    """Original Cartesian coordinates of exactly the same point, including a coarse zero extension."""
    yield degree,np.asarray(q)
    if degree==5:
        n=old_position.count(3,half)
        if not np.any(q[n:]):
            yield 3,np.asarray(q[:n])
    else:
        n=old_position.count(5,half)
        yield 5,np.r_[q,np.zeros(n-len(q))]


def overlapping_record(record,oe,os,sample,spec,degree,q,evaluator=None):
    """Retain old Gram and T,W on exact shared material labels even across nested degrees."""
    e,s=sample['source']['ell'],sample['source']['sigma']
    _,i0,i=np.intersect1d(oe,e,assume_unique=True,return_indices=True)
    _,j0,j=np.intersect1d(os,s,assume_unique=True,return_indices=True)
    if not len(i) or not len(j):
        return None
    idx=np.ix_(i0,j0);st=record['stats'];oldmask=st['fixed']
    h=(len(oe),len(os),3);nr=np.prod(h)
    G=record['raw'][:nr].reshape(h)[idx]
    pos=np.zeros(h);pos[oldmask]=record['raw'][nr:].reshape(-1,3)
    mask=oldmask[idx];rv=np.r_[G.ravel(),pos[idx][mask].ravel()]
    # Only the field information required by base_rows is inherited. All
    # extrema and r.m.s. are calculated anew on the genuine output grid.
    partial=dict(raw=rv,stats=dict(T=st['T'][idx],W=st['W'][idx],fixed=mask))
    ne=np.setdiff1d(np.arange(len(e)),i);ns=np.setdiff1d(np.arange(len(s)),j)
    return base_rows(partial,sample,spec,degree,q,[(i,j),(ne,np.arange(len(s))),(i,ns)],evaluator)

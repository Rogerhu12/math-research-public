"""R811. Every row of the actual amended position and every old or new parameter.

At tau=0 the native R805 coefficient columns (including already paid blocks
of an unfinished parent matrix) are read unchanged. Only the new retraction
column is appended. Off that subspace the changed derivative is paid.
"""
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack

import r775_same_position_primitive as gram
import r796_complete_sparse_position_operator as tree
import r802_two_half_gram_operator as pair
import r805_complete_angular_position as position
import r805_exact_cartesian_column_inheritance as inherit
import r805_whole_paired_gram_derivative as original
import r811_eight_marked_length_roots as roots


def key(job,ph,d,purpose,ref,q):
    return [ph,d,job.level,purpose,ref,job.array_id(q)]


def reading(job,ph,d,purpose,ref,q):
    k=key(job,ph,d,purpose,ref,q)
    name='r811_full_three_Gram_and_forced_positions'
    if job.p.filename(name,k).is_file():return job.p.get(name,k,None)
    old=job.raw.reading(ph,d,purpose,ref,q[:-1])
    t=q[-1]
    if t==0.:return old
    spec,sample,ext=job.raw.field(ph,d,purpose,ref);g=sample['source']
    table=job.rings.table(ph,d,ref,q[:-1])
    if not table['regular']:raise roots.BranchUnavailable(table['error'])
    def measure():
        blocks=[];n=3*g['h'].size;L=old['one_length']
        for j,side in enumerate((1,-1)):
            state=old['halves'][j];mask=state['fixed']
            D=job.rings.displacement(ph,d,ref,q[:-1],g['ell'],g['sigma'],side,False)
            dt=D[2]/g['h'][...,None];dw=(D[1]-g['a'][...,None]*dt)/g['b'][...,None]
            T=state['T']+t*dt;W=state['W']+t*dw
            G=np.stack((roots.vdot(W,W)-1.,roots.vdot(W,T),roots.vdot(T,T)-1.),axis=-1)
            ev=abs((G[...,0]+G[...,2])/2.)+np.hypot((G[...,0]-G[...,2])/2.,G[...,1])
            offset=old['raw'][j*L+n:(j+1)*L]+(t/.05)*D[0,mask].ravel()
            raw=np.r_[G.ravel(),offset]
            st=dict(T=T,W=W,fixed=mask,full_Gram_max=float(ev.max()),
                    Gram_component_maxima=abs(G).max(axis=(0,1)),
                    position_max=float(.05*abs(offset).max(initial=0.)),rms=float(np.sqrt(np.mean(raw*raw))))
            blocks.append(dict(raw=raw,stats=st))
        return pair.measure(sample,spec,d,q,ext,tuple(blocks))
    return job.p.get(name,k,measure)


def parent_tile(job,k,sample,spec,d,q,extra,base,cuts):
    ph,_,_,purpose,ref,_=k
    full=k+[len(base['raw']),len(q),6,55]
    name='r805_all_original_and_unrestricted_material_jacobian_rows'
    if job.p.filename(name,full+cuts).is_file():return job.p.get(name,full+cuts,None)
    g=sample['source'];be,_,_=position.split(q,d,g['perimeter']/2.)
    be=be.copy();be[-2:]=0.
    even=job.raw.inherited_reading(ph,d,purpose,ref,be);b0=be.copy();b0[-5:]=0.
    source=job.raw.inherited_reading(ph,d,purpose,ref,b0) if np.any(be[-5:]) else even
    parents=inherit.providers(job.raw,ph,d,purpose,ref,b0[:-5])
    evenq=position.from_previous(be,d,g['perimeter']/2.)
    hk=[ph,d,job.level,job.array_id(evenq),job.array_id(g['ell']),job.array_id(g['sigma']),len(q)-len(be)+2]
    if purpose!='train' or ref!=1:hk=['independent grid',purpose,ref]+hk
    return original.join_tile(job.raw,sample,spec,d,q,extra,base,even,source,parents,full,cuts,hk)


def tile(job,k,sample,spec,d,q,extra,base,cuts,oldbase):
    tag='r811_original_material_rows_complete_augmented_block';pk=k+cuts
    if job.p.filename(tag,pk).is_file():return job.p.get(tag,pk,None)
    ph,_,_,purpose,ref,_=k;lo,hi,left,right=cuts
    ii=np.arange(lo,hi);jj=np.arange(left,right);sub=position.cut(sample,ii,jj)
    g=sub['source'];xp=extra[:,ii[:,None],jj[None,:]]
    halves=[{nm:st[nm][np.ix_(ii,jj)] for nm in ('T','W','fixed')} for st in base['halves']]
    ids=inherit.rowids(*sample['source']['h'].shape,np.flatnonzero(base['halves'][0]['fixed']),
                       ii,jj,halves[0]['fixed'])
    rids=np.r_[ids,ids+base['one_length']];y=base['raw'][rids]
    n=len(q);pieces=[];columns=[]
    if q[-1]==0.:
        parent=parent_tile(job,key(job,ph,d,purpose,ref,q[:-1]),sample,spec,d,q[:-1],extra,oldbase,cuts)
        if not np.array_equal(parent['rows'],rids) or not np.array_equal(parent['y'],y):
            raise ValueError('Native R805 residual rows differ at the purported exact zero embedding.')
        pieces.append(original.from_csr(parent));columns.extend(parent['columns'])
        first=n-1
    else:first=0
    for a in range(first,n,16):
        b=min(a+16,n);subkey=pk+[a,b]
        def compute():
            blocks=[]
            for st,side in zip(halves,(1,-1),strict=True):
                cols=job.rings.jet_columns(ph,d,ref,q,sub,spec,xp,side,a,b,False)
                blocks.append(csr_matrix(gram.gram_columns(sub,cols,st)))
            J=vstack(blocks,format='csr');active=np.unique(J.indices);v=J[:,active]
            return dict(columns=a+active,shape=v.shape,data=v.data,indices=v.indices,indptr=v.indptr)
        z=job.p.get('r811_full_material_column_range',subkey,compute)
        pieces.append(original.from_csr(z));columns.extend(z['columns'])
    def complete():
        J=hstack(pieces,format='csr')
        if J.shape!=(len(rids),len(columns)) or not np.isfinite(J.data).all() or len(set(columns))!=len(columns):
            raise ValueError('Incomplete current R811 two-half row ordering or nonfinite column.')
        return dict(columns=np.asarray(columns,int),total_columns=n,rows=rids,y=y,shape=J.shape,
                    data=J.data,indices=J.indices,indptr=J.indptr,
                    exact_original_q_columns_embedded=(n-1 if first==n-1 else 0))
    return job.p.get(tag,pk,complete)


def full_direction(job,k,q,records,nrows):
    name='r811_two_scale_complete_physical_direction';ph,d,_,purpose,ref,_=k
    if job.p.filename(name,k).is_file():return job.p.get(name,k,None)
    n=len(q);v=np.cos(.817*(.37+np.arange(n)))+.017
    v/=np.linalg.norm(v)
    expect=job.p.get('r811_full_analytic_direction_at_all_material_rows',k,
                     lambda:assemble_direction(job,records,nrows,v))
    results=[]
    for eps in (2.e-6,1.e-6):
        sides=[]
        for sign in (-1.,1.):
            x=q+sign*eps*v
            try:
                obs=reading(job,ph,d,purpose,ref,x)
                sides.append(obs['raw'])
            except roots.BranchUnavailable as exc:
                return job.p.get(name,k,lambda:dict(available=False,error=str(exc),actual_x=x,
                                 base=q,direction=v,step=eps,sign=sign))
        fd=(sides[1]-sides[0])/(2*eps)
        err=float(np.max(abs(fd-expect))/max(1.,float(np.max(abs(expect)))))
        results.append(job.p.get('r811_literal_two_sided_full_direction_at_step',k+[eps],
                   lambda:dict(actual=fd,analytic=expect,step=eps,relative_error=err,
                               minus=job.array_id(q-eps*v),plus=job.array_id(q+eps*v))))
    return job.p.get(name,k,lambda:dict(available=max(z['relative_error'] for z in results)<=5.e-5,
                        direction=v,checks=[r['relative_error'] for r in results],threshold=5.e-5))


def assemble_direction(job,records,nrows,v):
    out=np.empty(nrows)
    for k in records:
        rec=job.p.get('r811_original_material_rows_complete_augmented_block',k,None)
        out[rec['rows']]=original.from_csr(rec)@v[rec['columns']]
    return out


def factor(job,ph,d,purpose,ref,q,base):
    k=key(job,ph,d,purpose,ref,q);n=len(q);nr=len(base['raw'])
    name='r811_full_untruncated_Householder_and_two_spectra'
    if job.p.filename(name,k).is_file():return job.p.get(name,k,None)
    spec,smp,extra=job.raw.field(ph,d,purpose,ref)
    g=smp['source'];cover=np.zeros(nr,np.uint8);parts=[];records=[]
    old=job.raw.reading(ph,d,purpose,ref,q[:-1]) if q[-1]==0. else None
    for lo in range(0,len(g['ell']),6):
        for left in range(0,len(g['sigma']),55):
            cuts=[lo,min(lo+6,len(g['ell'])),left,min(left+55,len(g['sigma']))]
            pk=k+cuts;rec=tile(job,k,smp,spec,d,q,extra,base,cuts,old)
            cover[rec['rows']]+=1
            h='r811_current_complete_material_Householder_leaf'
            job.p.get(h,pk,lambda:tree.leaf(rec))
            j=len(parts);parts.append((j,j+1,h,pk));records.append(pk)
    if np.any(cover!=1):raise ArithmeticError('Missing or duplicate R811 original Gram or forced position row.')
    check=full_direction(job,k,q,records,nr)
    if not check['available']:return dict(available=False,actual_direction_check=check)
    while len(parts)>1:
        nex=[]
        for i in range(0,len(parts),2):
            a=parts[i]
            if i+1==len(parts):nex.append(a);continue
            b=parts[i+1];pk=k+[a[0],a[1],b[1]];h='r811_current_complete_material_Householder_merge'
            if not job.p.filename(h,pk).is_file():
                av=job.p.get(a[2],a[3],None);bv=job.p.get(b[2],b[3],None)
                job.p.get(h,pk,lambda:tree.combine(av,bv))
            nex.append((a[0],b[1],h,pk))
        parts=nex
    R=job.p.get(parts[0][2],parts[0][3],None)
    return job.p.get(name,k,lambda:dict(available=True,**tree.finalize(R,n)))

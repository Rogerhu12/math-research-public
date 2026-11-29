"""Complete coupled two-half R805 derivatives, including immutable original material rows."""
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack

import r775_same_position_primitive as gram
import r796_complete_sparse_position_operator as tree
import r802_two_half_gram_operator as old
import r805_complete_angular_position as position
import r805_exact_cartesian_column_inheritance as inheritance
import r805_signed_full_odd_second_variation as signed


def from_csr(rec):return csr_matrix((rec['data'],rec['indices'],rec['indptr']),shape=rec['shape'])


def states(g,base,jets):
    dt=jets[2]/g['h'][...,None];dw=(jets[1]-g['a'][...,None]*dt)/g['b'][...,None]
    vals=[];details=[];mask=base['halves'][0]['fixed']
    n=3*mask.size
    for sign in (1,-1):
        T=base['halves'][0]['T']+sign*dt;W=base['halves'][0]['W']+sign*dw
        dot=lambda a,b:np.einsum('ijk,ijk->ij',a,b)
        G=np.stack((dot(W,W)-1.,dot(W,T),dot(T,T)-1.),axis=2)
        eig=np.linalg.eigvalsh(np.stack((G[...,0],G[...,1],G[...,1],G[...,2]),axis=-1).reshape((*mask.shape,2,2)))
        pos=base['raw'][n:base['one_length']]+sign*jets[0][mask].ravel()/.05
        rows=np.r_[G.ravel(),pos];vals.append(rows)
        details.append(dict(T=T,W=W,fixed=mask,full_Gram_max=float(np.max(abs(eig))),
                            Gram_component_maxima=np.max(abs(G),axis=(0,1)),position_max=float(.05*abs(pos).max(initial=0.)),
                            rms=float(np.sqrt(np.mean(rows*rows)))))
    raw=np.concatenate(vals)
    if not np.isfinite(raw).all():raise ArithmeticError('Nonfinite actual odd material field.')
    return dict(raw=raw,halves=details,one_length=len(vals[0]),rms=float(np.sqrt(np.mean(raw*raw))),
                metric=max(v['full_Gram_max'] for v in details),position=max(v['position_max'] for v in details),
                component=np.maximum(*[v['Gram_component_maxima'] for v in details]),
                maximum=max(max(v['full_Gram_max'],v['position_max']/.05) for v in details))


def slice_stats(st,i,j):return {k:st[k][np.ix_(i,j)] for k in ('T','W','fixed')}


def delta_stats(a,b,scale=1.):
    return dict(T=scale*(a['T']-b['T']),W=scale*(a['W']-b['W']),fixed=a['fixed'])


def join_tile(job,sample,spec,d,q,extra,base,even,original,providers,key,cuts,hessian_key):
    lo,hi,left,right=cuts;i=np.arange(lo,hi);j=np.arange(left,right)
    sub=position.cut(sample,i,j);g=sub['source'];x=extra[:,i[:,None],j[None,:]]
    half=g['perimeter']/2.;p=position.old.parent.count(d,half)
    n=len(q);nr,ns=sample['source']['h'].shape
    parent,_,_=position.split(q,d,half)
    origkey=key[:5]+[job.array_id(parent[:-5]),job.array_id(g['ell']),job.array_id(g['sigma'])]
    native=job.p.get('r805_exact_original_Cartesian_block_with_partial_full_label_inheritance',origkey,
                     lambda:inheritance.base_tile(job,providers,sample,spec,d,original['halves'][0],cuts))
    origin=slice_stats(original['halves'][0],i,j);evenst=slice_stats(even['halves'][0],i,j)
    actual=[slice_stats(v,i,j) for v in base['halves']]
    oddsize=n-p-3
    ids,axes,jet=signed.packed_directions(job,sub,d,x)
    prior='r805_all_supported_odd_quadratic_products'
    prior_key=hessian_key+cuts
    if job.p.filename(prior,prior_key).is_file():
        raw=job.p.get(prior,prior_key,None)
        if not np.array_equal(ids,raw['ids']):raise ArithmeticError('Wrong material support in retained odd Jacobian.')
        LE=from_csr(raw)
    elif len(ids):
        LE=csr_matrix(signed.linear_rows(g,jet,axes,evenst)[0])
    else:
        LE=csr_matrix((native['shape'][0],0))
    J0=from_csr(native)
    G=len(i)*len(j)*3
    def halves():
        out=[];ys=[];rs=[]
        for side,st in zip((1,-1),actual,strict=True):
            delta=delta_stats(st,origin)
            if np.any(delta['T']) or np.any(delta['W']):
                E=J0+inheritance.selected(sub,spec,d,delta,0,p,False)
            else:E=J0
            E=hstack((E,csr_matrix(gram.gram_columns(sub,x[:3,...,:3],st))),format='csr')
            delta=delta_stats(st,evenst)
            if len(ids) and (np.any(delta['T']) or np.any(delta['W'])):
                L=LE+csr_matrix(signed.linear_rows(g,jet,axes,delta,False)[0])
            else:L=LE
            if side<0:L=-L
            out.append(hstack((E,old.coo_embed(L,ids,oddsize)),format='csr'))
            f=np.flatnonzero(base['halves'][0]['fixed'])
            rr=inheritance.rowids(nr,ns,f,i,j,st['fixed'])
            if side<0:rr=rr+base['one_length']
            rs.append(rr);ys.append(base['raw'][rr])
        joint=vstack(out,format='csr');active=np.unique(joint.indices);J=joint[:,active]
        if not np.isfinite(J.data).all():raise ArithmeticError('Nonfinite complete R805 operator tile.')
        return dict(columns=active,total_columns=n,rows=np.concatenate(rs),shape=J.shape,data=J.data,
                    indices=J.indices,indptr=J.indptr,y=np.concatenate(ys),
                    inherited_native_prefix=native['original_paid_prefix_by_real_material_point'])
    return job.p.get('r805_all_original_and_unrestricted_material_jacobian_rows',key+cuts,halves)


def direction(sub,spec,d,q,x,rec):
    st=sub['source']
    v=np.sin(np.arange(len(q))*.717+.413)+.01;v/=np.linalg.norm(v)
    qp=np.asarray(q,complex)+1.e-24j*v
    rows=[]
    for sign in (1,-1):
        jet=position.evaluate(sub,spec,d,qp,x,sign,False)
        T=jet[2]/st['h'][...,None];W=(jet[1]-st['a'][...,None]*T)/st['b'][...,None]
        dot=lambda a,b:np.einsum('ijk,ijk->ij',a,b)
        G=np.stack((dot(W,W)-1.,dot(W,T),dot(T,T)-1.),axis=2)
        rows.append(np.r_[G.ravel(),((jet[0]-st['ref'][0])[gram.forced_mask(sub)]/.05).ravel()])
    check=np.concatenate(rows).imag*1.e24;Jv=from_csr(rec)@v[rec['columns']]
    err=float(np.max(abs(check-Jv))/max(1.,float(np.max(abs(check)))))
    if err>3.e-10:raise ArithmeticError('New complete material derivative differs from the literal position.')
    return dict(direction=v,actual=check,analytic=Jv,error=err)


def factor(job,key,sample,spec,d,q,extra,base):
    n=len(q);g=sample['source'];e,s=g['ell'],g['sigma'];step_r,step_s=6,55
    full=key+[len(base['raw']),n,step_r,step_s];name='r805_full_untruncated_signed_material_jacobian_spectra'
    if job.p.filename(name,full).is_file():return job.p.get(name,full,None)
    phase,_,_,purpose,ref,_=key
    b,a,c=position.split(q,d,g['perimeter']/2.);be=b.copy();be[-2:]=0.
    even=job.inherited_reading(phase,d,purpose,ref,be);b0=be.copy();b0[-5:]=0.
    original=job.inherited_reading(phase,d,purpose,ref,b0) if np.any(be[-5:]) else even
    parents=inheritance.providers(job,phase,d,purpose,ref,b0[:-5])
    evenq=position.from_previous(be,d,g['perimeter']/2.)
    hkey=[phase,d,job.level,job.array_id(evenq),job.array_id(e),job.array_id(s),len(q)-len(b)+2]
    if purpose!='train' or ref!=1:hkey=['independent grid',purpose,ref]+hkey
    erows=[int(np.argmin(abs(e-x))) for x in (.15,.205,.3735,.44)]
    cols=[int(np.argmin(abs(s-spec['mid']-x))) for x in (-.04,.04)]
    ranges=[];cover=np.zeros(len(base['raw']),np.uint8)
    for lo in range(0,len(e),step_r):
        for left in range(0,len(s),step_s):
            hi=min(len(e),lo+step_r);right=min(len(s),left+step_s)
            cuts=[lo,hi,left,right];k=full+cuts
            tile='r805_all_original_and_unrestricted_material_jacobian_rows'
            data=(job.p.get(tile,k,None) if job.p.filename(tile,k).is_file() else
                  join_tile(job,sample,spec,d,q,extra,base,even,original,parents,full,cuts,hkey))
            cover[data['rows']]+=1
            rid=len(ranges)
            if rid in (0,7) or (hi==len(e) and right==len(s)) or (
                    any(lo<=a<hi for a in erows) and any(left<=b<right for b in cols)):
                def signed_check():
                    i=np.arange(lo,hi);j=np.arange(left,right)
                    return direction(position.cut(sample,i,j),spec,d,q,extra[:,i[:,None],j[None,:]],data)
                job.p.get('r805_actual_all_coordinate_positions_two_sides_independent_direction',k,signed_check)
            leaf='r805_entire_new_two_half_householder_leaf';job.p.get(leaf,k,lambda:tree.leaf(data))
            ranges.append((rid,rid+1,leaf,k))
    if np.any(cover!=1):raise ArithmeticError('Duplicated or absent real Gram or forced row.')
    while len(ranges)>1:
        nxt=[]
        for i in range(0,len(ranges),2):
            a=ranges[i]
            if i+1==len(ranges):nxt.append(a);continue
            b=ranges[i+1];k=full+[a[0],a[1],b[1]];kind='r805_new_two_half_augmented_householder_merge'
            if not job.p.filename(kind,k).is_file():
                x=job.p.get(a[2],a[3],None);y=job.p.get(b[2],b[3],None)
                job.p.get(kind,k,lambda:tree.combine(x,y))
            nxt.append((a[0],b[1],kind,k))
        ranges=nxt
    root=job.p.get(ranges[0][2],ranges[0][3],None)
    return job.p.get(name,full,lambda:tree.finalize(root,n))

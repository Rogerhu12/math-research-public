"""All original three Gram and forced-position rows with exact local-column Householder reductions."""
import numpy as np
from scipy.linalg import qr
from scipy.sparse import csr_matrix

import r775_periodic_material_controls as scalar
import r775_same_position_primitive as gram
import r796_complete_cartesian_position as position
import r796_darboux_position_lift as lift


def tile_source(sample,lo,hi,left,right):
    g=sample['source'];e=slice(lo,hi);s=slice(left,right)
    out={k:g[k][s] for k in ('sigma','sleeve_weight','sleeve_weight_s','sleeve_weight_ss')}
    out.update(ell=g['ell'][e],perimeter=g['perimeter'],ref=g['ref'][:,e,s])
    out.update({k:g[k][e,s] for k in ('h','a','b')})
    return dict(source=out)


def local_grads(sample,spec,degree,qid,values,stats,lo,hi,left,right):
    local=tile_source(sample,lo,hi,left,right);g=local['source'];e=slice(lo,hi);s=slice(left,right)
    labels,rad,ang,masks=scalar.separable(g,degree);axes=position.angular_axes(g['sigma'],g['perimeter'])
    n=position.count(degree,g['perimeter']/2)
    nr,ns=g['h'].shape;nrad,nang=sample['source']['h'].shape
    ind=np.arange(lo,hi)[:,None]*nang+np.arange(left,right)[None,:]
    gidx=(3*ind[...,None]+np.arange(3)).ravel()
    mask=stats['fixed'][e,s]
    # Map forced rows to their original order; no row is silently absorbed into a zero weight.
    fixed_flat=np.flatnonzero(stats['fixed'])
    fidx=3*(nrad*nang+np.searchsorted(fixed_flat,ind[mask]))[:,None]+np.arange(3)
    orig=np.r_[gidx,fidx.ravel()]
    T,W=stats['T'][e,s],stats['W'][e,s]
    packed=[];ids=[]
    def push(i,P,Pell,Ps):
        dT=Ps/g['h'][...,None]
        dW=(Pell-g['a'][...,None]*dT)/g['b'][...,None]
        dot=lambda a,b:np.einsum('ijk,ijk->ij',a,b)
        G=np.stack((2*dot(W,dW),dot(T,dW)+dot(W,dT),2*dot(T,dT)),axis=2)
        v=np.r_[G.ravel(),P[mask].ravel()/.05]
        if np.any(v):
            packed.append(v);ids.append(i)
    core=lift.six_columns(spec,g['ell'],g['sigma'])
    for i in range(3):push(i,core[0,...,i],core[1,...,i],core[2,...,i])
    for k,(r,a) in enumerate(labels):
        u,ud,_=rad[r];v,vd,_=ang[a]
        uv=u[:,None]*v[None,:]
        value=uv*masks[0]
        ell=(ud[:,None]*v[None,:])*masks[0]+uv*masks[1]
        sigma=(u[:,None]*vd[None,:])*masks[0]+uv*masks[2]
        if not(np.any(value) or np.any(ell) or np.any(sigma)):continue
        for i,(ax,axs,_) in enumerate(axes):
            P=value[...,None]*ax[None,:,:]
            push(3+k*3+i,P,ell[...,None]*ax[None,:,:],sigma[...,None]*ax[None,:,:]+value[...,None]*axs[None,:,:])
    cols=np.asarray(ids,int)
    matrix=np.column_stack(packed) if len(ids) else np.zeros((len(orig),0))
    J=csr_matrix(matrix)
    y=values[orig]
    if not np.isfinite(J.data).all() or not np.isfinite(y).all():raise ArithmeticError('nonfinite physical rows')
    return dict(columns=cols,total_columns=n,rows=orig,shape=J.shape,indptr=J.indptr,
                indices=J.indices,data=J.data,y=y,q=qid)


def triangular(matrix):
    r=qr(matrix,mode='r',overwrite_a=True,check_finite=False)[0]
    return np.ascontiguousarray(r[:min(matrix.shape)])


def leaf(data):
    J=csr_matrix((data['data'],data['indices'],data['indptr']),shape=data['shape'])
    a=np.column_stack((J.toarray(),data['y']))
    return dict(columns=data['columns'],R=triangular(a),nrows=len(data['rows']))


def combine(a,b):
    cols=np.union1d(a['columns'],b['columns'])
    start=len(a['R']);joint=np.zeros((start+len(b['R']),len(cols)+1))
    for rows,z in ((slice(0,start),a),(slice(start,None),b)):
        joint[rows,np.searchsorted(cols,z['columns'])]=z['R'][:,:-1]
        joint[rows,-1]=z['R'][:,-1]
    return dict(columns=cols,R=triangular(joint),nrows=a['nrows']+b['nrows'])


def finalize(root,n):
    R=np.zeros((max(n,len(root['R'])),n+1))
    R[:len(root['R']),root['columns']]=root['R'][:,:-1]
    R[:len(root['R']),n]=root['R'][:,-1]
    J,y=R[:,:n],R[:,n]
    norm=np.linalg.norm(J,axis=0)
    inv=1./np.maximum(norm,max(1.e-16,float(norm.max())*1.e-12))
    U,s,Vt=np.linalg.svd(J*inv,full_matrices=False)
    ru,rs,rv=np.linalg.svd(J,full_matrices=False)
    if len(s)!=n or len(rs)!=n:raise ArithmeticError('missing a true complete spectral direction')
    return dict(full_spectrum=s,full_Vt=Vt,projected=U.T@y,scale=inv,
                raw_s=rs,raw_Vt=rv,raw_spectrum_left=ru,raw_rhs=ru.T@y,
                scaled_left=U,augmented_R=R,rows=root['nrows'],columns=n)


def signed_check(sub,spec,degree,q,columns,native_rows):
    def residual(jets):
        source=sub['source'];T=jets[2]/source['h'][...,None]
        W=(jets[1]-source['a'][...,None]*T)/source['b'][...,None]
        dot=lambda a,b:np.einsum('ijk,ijk->ij',a,b)
        G=np.stack((dot(W,W)-1.,dot(W,T),dot(T,T)-1.),axis=2)
        return np.r_[G.ravel(),((jets[0]-source['ref'][0])[gram.forced_mask(sub)]/.05).ravel()]
    data=csr_matrix((native_rows['data'],native_rows['indices'],native_rows['indptr']),shape=native_rows['shape'])
    vals=[];actual=[];analytic=[]
    for i in columns:
        new=q.astype(complex);new[i]+=1.e-24j
        other=residual(position.evaluate(sub,spec,degree,new,False)).imag*1.e24
        idx=np.flatnonzero(native_rows['columns']==i)
        target=data[:,idx[0]].toarray().ravel() if len(idx) else np.zeros_like(other)
        actual.append(other);analytic.append(target)
        vals.append(float(np.max(abs(other-target))/max(1.,np.max(abs(other)))))
    if max(vals)>3.e-10:raise ArithmeticError('independent complex endpoint/metric derivative disagrees')
    return dict(actual_columns=columns,error=vals,complex_step_rows=np.asarray(actual),analytic_rows=np.asarray(analytic),
                true_column_max=[float(np.max(abs(x))) for x in actual],
                radial_labels=sub['source']['ell'],material_angle_labels=sub['source']['sigma'])


def factor(paid,key,sample,spec,degree,q,values,stats):
    n=len(q);nr,ns=sample['source']['h'].shape;step_r,step_s=6,55
    base=key+[len(values),n,step_r,step_s]
    if paid.filename('r796_full_complete_spectrum',base).exists():
        return paid.get('r796_full_complete_spectrum',base,None)
    ranges=[];rowcover=np.zeros(len(values),np.uint8)
    declared=(0,1,2,3,n//3,n-1)
    E,S=sample['source']['ell'],sample['source']['sigma'];mid=spec['mid']
    ie=int(np.argmin(abs(E-.3735)))
    active={int(np.argmin(abs(S-(mid+sg*.04)))) for sg in (-1.,1.)}
    if not .105<E[ie]<.642 or len(active)!=2 or any(abs(abs(S[j]-mid)-.04)>.020 for j in active):
        raise ValueError('independent Darboux check requires both active signed U labels and the open radial core')
    for lo in range(0,nr,step_r):
        for left in range(0,ns,step_s):
            hi=min(nr,lo+step_r);right=min(ns,left+step_s);cuts=[lo,hi,left,right]
            k=base+cuts;rid=len(ranges)
            data=paid.get('r796_full_physical_row_tile',k,
                          lambda:local_grads(sample,spec,degree,key[-1],values,stats,*cuts))
            rowcover[data['rows']]+=1
            if (rid in (0,7) or (lo<=nr//2<hi and left<=ns//2<right) or (hi==nr and right==ns)
                    or (lo<=ie<hi and any(left<=j<right for j in active))):
                sub=tile_source(sample,*cuts)
                paid.get('r796_actual_signed_column_check',k,lambda:signed_check(sub,spec,degree,q,declared,data))
            paid.get('r796_exact_local_orthogonal_factor',k,lambda:leaf(data))
            ranges.append((rid,rid+1,'r796_exact_local_orthogonal_factor',k))
    if np.any(rowcover!=1):raise ArithmeticError('all original Gram/forced rows must occur exactly once')
    while len(ranges)>1:
        nxt=[]
        for i in range(0,len(ranges),2):
            a=ranges[i]
            if i+1==len(ranges):nxt.append(a);continue
            b=ranges[i+1];union=base+[a[0],a[1],b[1]]
            kind='r796_true_orthogonal_merge'
            if not paid.filename(kind,union).exists():
                aa=paid.get(a[2],a[3],None);bb=paid.get(b[2],b[3],None)
                paid.get(kind,union,lambda:combine(aa,bb))
            nxt.append((a[0],b[1],kind,union))
        ranges=nxt
    root=paid.get(ranges[0][2],ranges[0][3],None)
    return paid.get('r796_full_complete_spectrum',base,lambda:finalize(root,n))

"""Reuse full original R796 coefficient rows at their exact material labels and original q."""
import numpy as np
from scipy.sparse import csr_matrix

import r775_same_position_primitive as gram
import r796_complete_sparse_position_operator as old
import r802_native_grid_transfer as material
import r802_two_half_gram_operator as previous
import r805_complete_angular_position as position


def providers(job,phase,degree,purpose,ref,q):
    sig=[job.array_id(job.setup(phase,j)['knots']) for j in (1,2)]
    out=[]
    for d,x in material.original_degrees(q,degree,job.build.ring.length/2.):
        ident=job.array_id(x);key=[phase,d,job.level,purpose,ref,ident]
        labels=job.donor.maybe('r796_complete_physical_material_labels',[d,job.level,purpose,sig])
        val=job.donor.maybe('r796_three_Gram_and_true_forced_positions',key)
        if labels is None or val is None:continue
        e,s=labels
        out.append(dict(e=e,s=s,n=len(x),key=key+[len(val['raw']),len(x),6,55],
                        mask=val['stats']['fixed'],forced=np.flatnonzero(val['stats']['fixed'])))
    return out


def rowids(nr,ns,forced,i,j,mask):
    loc=i[:,None]*ns+j[None,:]
    G=(3*loc[...,None]+np.arange(3)).ravel()
    F=(3*(nr*ns+np.searchsorted(forced,loc[mask]))[:,None]+np.arange(3)).ravel()
    return np.r_[G,F]


def subset(sample,ir,js):
    return material.sub(sample,ir,js)


def selected(sample,spec,d,state,start,stop,position_rows):
    """All requested columns are evaluated exactly once on the unpaid cells."""
    g=sample['source'];labels,rad,ang,m=old.scalar.separable(g,d)
    p=position.old.parent.count(d,g['perimeter']/2.)
    nr,ns=g['h'].shape;mask=state['fixed']
    nrows=3*(nr*ns+np.count_nonzero(mask))
    columns=[];pack=[]
    def store(i,P,Pr,Ps):
        T=Ps/g['h'][...,None];W=(Pr-g['a'][...,None]*T)/g['b'][...,None]
        dot=lambda a,b:np.einsum('ijk,ijk->ij',a,b)
        J=np.stack((2*dot(state['W'],W),dot(state['T'],W)+dot(state['W'],T),2*dot(state['T'],T)),axis=2)
        pos=P[mask].ravel()/.05 if position_rows else np.zeros(3*np.count_nonzero(mask))
        v=np.r_[J.ravel(),pos]
        if np.any(v):columns.append(i);pack.append(v)
    if start<min(3,stop):
        core=old.lift.six_columns(spec,g['ell'],g['sigma'])
        for i in range(start,min(3,stop)):store(i,*core[:3,...,i])
    axes=position.old.parent.angular_axes(g['sigma'],g['perimeter'])
    for j in range(max(0,(start-3)//3),min(len(labels),(stop-1)//3)):
        r,a=labels[j];u,ud,_=rad[r];v,vd,_=ang[a]
        uv=u[:,None]*v[None,:]
        f=uv*m[0];fl=ud[:,None]*v[None,:]*m[0]+uv*m[1]
        fs=u[:,None]*vd[None,:]*m[0]+uv*m[2]
        if not (np.any(f) or np.any(fl) or np.any(fs)):continue
        for axis,(e,es,_) in enumerate(axes):
            k=3+3*j+axis
            if start<=k<stop:
                store(k,f[...,None]*e,fl[...,None]*e,fs[...,None]*e+f[...,None]*es)
    M=csr_matrix(np.column_stack(pack)) if pack else csr_matrix((nrows,0))
    return previous.coo_embed(M,columns,p)


def groups(bits):
    # Cells with the same paid-column prefix need only one source evaluation.
    grouped={}
    for i,row in enumerate(bits):
        ix=np.flatnonzero(row)
        if ix.size:grouped.setdefault(tuple(ix),[]).append(i)
    return [(np.asarray(i),np.asarray(j)) for j,i in grouped.items()]


def base_tile(job,providers,sample,spec,d,stats,cuts):
    lo,hi,left,right=cuts;i=np.arange(lo,hi);j=np.arange(left,right)
    local=subset(sample,i,j);g=local['source'];E,S=g['ell'],g['sigma'];nr,ns=len(E),len(S)
    p=position.old.parent.count(d,g['perimeter']/2.)
    ix=np.ix_(i,j)
    st={name:stats[name][ix] for name in ('T','W','fixed')};fm=st['fixed']
    fixed=np.flatnonzero(fm);nrows=3*(nr*ns+len(fixed))
    done=np.zeros((nr,ns),int)
    rows=[];cols=[];vals=[]
    def collect(M,target,low,high):
        B=M.tocoo();keep=(B.col>=low)&(B.col<high)
        rows.extend(target[B.row[keep]]);cols.extend(B.col[keep]);vals.extend(B.data[keep])
    for source in providers:
        oe,os=source['e'],source['s'];op=source['n'];cap=min(op,p)
        _,oi,ci=np.intersect1d(oe,E,assume_unique=True,return_indices=True)
        _,oj,cj=np.intersect1d(os,S,assume_unique=True,return_indices=True)
        for rblock in np.unique(oi//6):
            for sblock in np.unique(oj//55):
                ii=ci[oi//6==rblock];jj=cj[oj//55==sblock]
                if np.all(done[np.ix_(ii,jj)]>=cap):continue
                ri=oi[oi//6==rblock];sj=oj[oj//55==sblock]
                bounds=[6*int(rblock),min(6*int(rblock)+6,len(oe)),
                        55*int(sblock),min(55*int(sblock)+55,len(os))]
                rec=job.donor.maybe('r796_full_physical_row_tile',source['key']+bounds)
                if rec is None:continue
                if rec['total_columns']!=op:raise ValueError('Wrong original R796 coefficient count.')
                A=csr_matrix((rec['data'],rec['indices'],rec['indptr']),shape=rec['shape'])
                A=previous.coo_embed(A,rec['columns'],op)
                for low in np.unique(done[np.ix_(ii,jj)]):
                    if low>=cap:continue
                    for r,c in groups(done[np.ix_(ii,jj)]==low):
                        rr,cc=ii[r],jj[c];ro,co=ri[r],sj[c]
                        mask=fm[np.ix_(rr,cc)]
                        if not np.array_equal(mask,source['mask'][np.ix_(ro,co)]):
                            raise ArithmeticError('Different fixed original material labels.')
                        orig=rowids(len(oe),len(os),source['forced'],ro,co,mask)
                        rmap=np.searchsorted(rec['rows'],orig)
                        if not np.array_equal(rec['rows'][rmap],orig):raise ArithmeticError('Different paid original row order.')
                        target=rowids(nr,ns,fixed,rr,cc,mask)
                        collect(A[rmap],target,low,cap)
                        done[np.ix_(rr,cc)]=cap
    for low in np.unique(done):
        if low==p:continue
        for r,c in groups(done==low):
            kx=np.ix_(r,c);sub=subset(local,r,c)
            substate={name:st[name][kx] for name in st}
            target=rowids(nr,ns,fixed,r,c,substate['fixed'])
            unpaid=selected(sub,spec,d,substate,int(low),p,True)
            collect(unpaid,target,low,p)
    A=csr_matrix((vals,(rows,cols)),shape=(nrows,p))
    return dict(data=A.data,indices=A.indices,indptr=A.indptr,shape=A.shape,
                original_paid_prefix_by_real_material_point=done,original_coefficient_count=p,
                radial=E,sigma=S)

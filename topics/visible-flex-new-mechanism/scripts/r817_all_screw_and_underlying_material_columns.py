"""Every R817 Gram and forced-position Jacobian row, incrementally transported from its exact parent."""
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack
import r796_complete_sparse_position_operator as qr
import r805_complete_angular_position as angular
import r805_exact_cartesian_column_inheritance as inherit
import r805_whole_paired_gram_derivative as parent
import r811_three_gram_rows_and_nested_full_operator as marked
import r811_eight_marked_length_roots as charts
import r817_world_screw_and_all_position_jets as move
from r817_real_material_screw_observer import AXES


def tile_key(job,ph,d,purpose,ref,q):
    return [ph,d,job.level,purpose,ref,job.array_id(q)]


def increment_columns(J0,old_ids,corrections,n):
    """Scatter the original sparse labels before adding signed material increments."""
    base=parent.old.coo_embed(J0,old_ids,n)
    for ids,cor in corrections:
        if len(ids):base+=parent.old.coo_embed(cor,ids,n)
    base.eliminate_zeros();active=np.unique(base.indices)
    return base[:,active].tocsr(),active


def tile(job,ph,d,purpose,ref,q,vals,old,cuts):
    M=job.material;h=M.host;p,x,has_marked=M.parts(d,q);n=len(q)
    key=tile_key(job,ph,d,purpose,ref,q)+cuts;kind='r817_original_block_plus_all_true_material_increments'
    if job.p.filename(kind,key).is_file():return job.p.get(kind,key,None)
    native_key=marked.key(h,ph,d,purpose,ref,p)
    spec,sm,extra=M.raw.field(ph,d,purpose,ref);g=sm['source']
    if has_marked:
        old_parent=h.raw.reading(ph,d,purpose,ref,p[:-1]) if p[-1]==0. else None
        prev=marked.tile(h,native_key,sm,spec,d,p,extra,old,cuts,old_parent)
    else:
        prev=marked.parent_tile(h,native_key,sm,spec,d,p,extra,old,cuts)
    rec=parent.from_csr(prev);labels=prev['columns'];rs=prev['rows']
    if prev.get('total_columns',len(p))!=len(p) or not np.array_equal(prev['y'],old['raw'][rs]):
        raise ValueError('Different original material block or complete original columns.')
    lo,hi,left,right=cuts;i=np.arange(lo,hi);j=np.arange(left,right)
    sub=angular.cut(sm,i,j);sg=sub['source'];ww=(move.window(sg['ell'])[1][:,None]/sg['b'])
    if not np.any(ww):
        if not np.array_equal(prev['y'],vals['raw'][rs]) and not np.any((sg['ell']>move.LEFT)&(sg['ell']<move.RIGHT)):
            raise ValueError('Unchanged true material rows differ outside the moving open window.')
        return job.p.get(kind,key,lambda:dict(columns=labels,rows=rs,y=vals['raw'][rs],total_columns=n,
                 data=rec.data,shape=rec.shape,indices=rec.indices,indptr=rec.indptr,
                 old_columns=len(p),changed_material_rows=0))
    native=M.source(ph,d,purpose,ref,p,i,j,False);origin=M.origin(ph);ex=extra[:,i[:,None],j[None,:]]
    Omega=move.generator(x)[:3,:3];sides=[]
    expected=[]
    for hidx,side in enumerate((1,-1)):
        st=old['halves'][hidx];P=move.world(native[hidx],origin[1:],side)[0]
        D=ww[...,None,None]*move.K_columns(P,origin)
        W=st['W'][np.ix_(i,j)].copy();T=st['T'][np.ix_(i,j)].copy()
        if side==-1:W*=AXES;T*=AXES
        mask=st['fixed'][np.ix_(i,j)]
        if np.any(ww[mask]):raise ValueError('Screw derivative entered a forced position row.')
        U=D@x;sides.append((side,W,T,D,U,mask))
        rr=inherit.rowids(*g['h'].shape,np.flatnonzero(st['fixed']),i,j,mask)
        expected.append(rr+hidx*old['one_length'])
    if not np.array_equal(np.concatenate(expected),rs):raise ValueError('Different native half or material ordering.')
    old_changes=[]
    if np.any(x):
        for a in range(0,len(p),16):
            b=min(a+16,len(p));ak=key+[a,b]
            def change():
                parts=[]
                for side,W,T,D,U,mask in sides:
                    dP=M.base_columns(ph,d,ref,p,sub,spec,ex,side,a,b,False)
                    if side==-1:dP=dP*AXES[None,None,None,:,None]
                    dT=dP[2]/sg['h'][...,None,None]
                    dW=(dP[1]-sg['a'][...,None,None]*dT)/sg['b'][...,None,None]
                    dU=ww[...,None,None]*(Omega@dP[0]);dot=lambda a,b:np.einsum('rsi,rsic->rsc',a,b)
                    dr=2*dot(U,dW)+2*dot(W+U,dU);dc=dot(U,dT)+dot(T,dU)
                    val=np.stack((dr,dc,np.zeros_like(dr)),axis=2).reshape(-1,b-a)
                    parts.append(csr_matrix(np.vstack((val,np.zeros((3*np.count_nonzero(mask),b-a))))))
                J=vstack(parts,format='csr');active=np.unique(J.indices);J=J[:,active]
                return dict(columns=a+active,shape=J.shape,indices=J.indices,indptr=J.indptr,data=J.data)
            z=job.p.get('r817_only_changed_original_control_rows_inside_the_true_support',ak,change)
            old_changes.append((z['columns'],parent.from_csr(z)))
    def complete():
        J,cl=increment_columns(rec,labels,old_changes,len(p))
        pieces=[]
        for side,W,T,D,U,mask in sides:
            a=2*np.einsum('rsi,rsic->rsc',W+U,D);b=np.einsum('rsi,rsic->rsc',T,D)
            v=np.stack((a,b,np.zeros_like(a)),axis=2).reshape(-1,6)
            pieces.append(csr_matrix(np.vstack((v,np.zeros((3*np.count_nonzero(mask),6))))))
        extra=vstack(pieces,format='csr');active=np.unique(extra.indices)
        cols=np.r_[cl,len(p)+active];A=hstack((J,extra[:,active]),format='csr')
        if len(rs)!=A.shape[0] or not np.isfinite(A.data).all():raise ArithmeticError('Invalid augmented physical row block.')
        return dict(columns=cols,rows=rs,y=vals['raw'][rs],total_columns=n,shape=A.shape,data=A.data,
                    indices=A.indices,indptr=A.indptr,old_columns=len(p),changed_material_rows=int(np.count_nonzero(ww)))
    return job.p.get(kind,key,complete)


def factor(job,ph,d,purpose,ref,q,base):
    k=tile_key(job,ph,d,purpose,ref,q);nr=len(base['raw']);n=len(q)
    name='r817_complete_material_Householder_and_all_singular_directions'
    if job.p.filename(name,k).is_file():return job.p.get(name,k,None)
    M=job.material;p,x,marked_chart=M.parts(d,q);old=M.native_base(ph,d,purpose,ref,p)
    g=M.raw.field(ph,d,purpose,ref)[1]['source'];parts=[]
    covered=np.zeros(nr,np.uint8);v=np.sin(.83*(np.arange(n)+.31))+.013;v/=np.linalg.norm(v)
    analytic=np.empty(nr)
    for lo in range(0,len(g['ell']),6):
        for left in range(0,len(g['sigma']),55):
            cuts=[lo,min(lo+6,len(g['ell'])),left,min(left+55,len(g['sigma']))]
            sk=k+cuts;r=tile(job,ph,d,purpose,ref,q,base,old,cuts);covered[r['rows']]+=1
            dr=job.p.get('r817_true_complete_direction_on_its_material_range',sk,
                lambda:parent.from_csr(r)@v[r['columns']]);analytic[r['rows']]=dr
            h='r817_full_signed_material_QR_leaf';job.p.get(h,sk,lambda:qr.leaf(r))
            i=len(parts);parts.append((i,i+1,h,sk))
    if np.any(covered!=1):raise ArithmeticError('The assembled screw Gram operator missed or duplicated true material rows.')
    errs=[]
    for eps in (2.e-6,1.e-6):
        def check():
            try:lo,hi=(M.reading(ph,d,purpose,ref,q+sg*eps*v)['raw'] for sg in (-1.,1.))
            except charts.BranchUnavailable as exc:return dict(available=False,error=str(exc),step=eps)
            fd=(hi-lo)/(2*eps);err=float(np.max(abs(fd-analytic))/max(1.,np.max(abs(analytic))))
            return dict(available=err<=5.e-5,fd=fd,predicted=analytic,direction=v,relative=err,step=eps)
        chk=job.p.get('r817_two_scales_all_true_control_direction',k+[eps],check)
        errs.append(chk['available'])
    if not all(errs):return dict(available=False,failure='independent_full_material_direction')
    while len(parts)>1:
        ns=[]
        for i in range(0,len(parts),2):
            a=parts[i]
            if i+1==len(parts):ns.append(a);continue
            b=parts[i+1];h='r817_true_full_screw_material_QR_merge';sk=k+[a[0],a[1],b[1]]
            if not job.p.filename(h,sk).is_file():
                av=job.p.get(a[2],a[3],None);bv=job.p.get(b[2],b[3],None)
                job.p.get(h,sk,lambda:qr.combine(av,bv))
            ns.append((a[0],b[1],h,sk))
        parts=ns
    leaf=job.p.get(parts[0][2],parts[0][3],None)
    return job.p.get(name,k,lambda:dict(available=True,**qr.finalize(leaf,n)))

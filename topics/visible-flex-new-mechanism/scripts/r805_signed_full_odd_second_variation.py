"""The complete signed second variation in the angular-odd space at an even material position.

This operator only chooses finite symmetry-breaking trials. Ordinary complete
Jacobian TSQR, the three real grids and original physical gates remain separate.
"""
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix

import r775_same_position_primitive as gram
import r805_complete_angular_position as position


def odd_indices(degree,half):
    n,ntags=position.sizes(degree,half)
    # Last two old R802 columns, two exact compensators, all 3*ntags odd columns.
    return np.arange(n-2,n+2+3*ntags,dtype=int)


def tensor_atom(job,degree,local):
    g=local['source'];e,s=g['ell'],g['sigma']
    key=[degree,job.array_id(e),job.array_id(s)]
    def build():
        shape=(3*len(e)*len(s),0)
        columns=list(position.tensor_columns(g,degree,False))
        ids=np.asarray([i for i,_,_ in columns],int)
        axes=np.asarray([a for _,a,_ in columns],int)
        matrix=(csr_matrix(np.stack([v.ravel() for _,_,v in columns],axis=1))
                if len(columns) else csr_matrix(shape))
        return dict(ids=ids,axes=axes,shape=matrix.shape,data=matrix.data,
                    indices=matrix.indices,indptr=matrix.indptr)
    return job.p.get('r805_fixed_odd_tensor_first_jets_same_material',key,build)


def packed_directions(job,local,degree,extra):
    g=local['source'];dims=(3,len(g['ell']),len(g['sigma']))
    rec=tensor_atom(job,degree,local)
    m=csr_matrix((rec['data'],rec['indices'],rec['indptr']),shape=rec['shape'])
    raw=m.toarray().reshape((*dims,len(rec['ids'])))
    head=[]
    for j in range(4):
        world=(1,2,0,0)[j]
        v=extra[:3,:,:,world,3+j] if j<2 else g['compensating_axial'][:3,...,j-2]
        if np.any(v):head.append((j,world,v))
    ids=np.r_[np.asarray([i for i,_,_ in head],int),4+rec['ids']]
    axes=np.r_[np.asarray([i for _,i,_ in head],int),rec['axes']]
    if head:raw=np.concatenate((np.stack([v for _,_,v in head],axis=-1),raw),axis=-1)
    return ids,axes,raw


def linear_rows(g,raw,axes,state,forced_positions=True):
    n=len(axes)
    dT=raw[2]/g['h'][...,None]
    dW=(raw[1]-g['a'][...,None]*dT)/g['b'][...,None]
    T=state['T'][...,axes];W=state['W'][...,axes]
    L=np.stack((2*W*dW,T*dW+W*dT,2*T*dT),axis=2).reshape(-1,n)
    mask=state['fixed']
    pos=np.zeros((np.count_nonzero(mask),3,n))
    if forced_positions:
        for axis in range(3):
            ix=np.flatnonzero(axes==axis)
            if len(ix):pos[:,axis,ix]=raw[0][mask][:,ix]
    return np.vstack((L,pos.reshape(-1,n)/.05)),dW,dT


def quadratic_tile(directions,sample,stats,residual):
    """All products use actual Cartesian world directions and the original physical coframe."""
    g=sample['source'];nr,ns=g['h'].shape
    ids,param,rr=directions;n=len(ids)
    if not n:
        return dict(ids=ids,H=np.zeros((0,0)),column_mass=np.zeros(0),
                    shape=(len(residual.ravel())+3*np.count_nonzero(stats['fixed']),0),
                    data=np.array([]),indices=np.array([],int),
                    indptr=np.zeros(len(residual.ravel())+3*np.count_nonzero(stats['fixed'])+1,int))
    L,dW,dT=linear_rows(g,rr,param,stats)
    H=L.T@L
    G=np.asarray(residual).reshape(nr*ns,3)
    wt=dW.reshape(-1,n);tt=dT.reshape(-1,n)
    area=np.sum(wt*wt+tt*tt,axis=0)
    for a in range(3):
        inds=np.flatnonzero(param==a)
        if not len(inds):continue
        a1,b1=wt[:,inds],tt[:,inds]
        ab=a1.T@(G[:,1,None]*b1)
        H[np.ix_(inds,inds)]+=(2*a1.T@(G[:,0,None]*a1)+ab+ab.T+
                               2*b1.T@(G[:,2,None]*b1))
    L=csr_matrix(L)
    return dict(ids=ids,H=(H+H.T)/2.,column_mass=area,shape=L.shape,data=L.data,indices=L.indices,indptr=L.indptr)


def spectrum(job,phase,d,q,base):
    sample=job.field(phase,d,'train',1)[1]
    extra=job.field(phase,d,'train',1)[2]
    g=sample['source'];e=g['ell'];s=g['sigma']
    ids=odd_indices(d,g['perimeter']/2.);n=len(ids)
    if np.any(q[ids]):raise ValueError('R805 even-base quadratic requested at an odd field.')
    key=[phase,d,job.level,job.array_id(q),job.array_id(e),job.array_id(s),len(ids)]
    final='r805_complete_scaled_signed_odd_second_variation'
    if job.p.filename(final,key).is_file():return job.p.get(final,key,None)
    G=base['raw'][:3*len(e)*len(s)].reshape(len(e),len(s),3)
    info=base['halves'][0]
    if not np.array_equal(base['raw'][:base['one_length']],base['raw'][base['one_length']:]):
        raise ArithmeticError('The two actual halves do not have the same native even residual.')
    leaves=[]
    for i in range(0,len(e),6):
        a=np.arange(i,min(len(e),i+6))
        for j in range(0,len(s),55):
            b=np.arange(j,min(len(s),j+55));cut=[i,int(a[-1])+1,j,int(b[-1])+1]
            item='r805_all_supported_odd_quadratic_products'
            if not job.p.filename(item,key+cut).is_file():
                sub=position.cut(sample,a,b); ix=np.ix_(a,b)
                state={k:info[k][ix] for k in ('T','W','fixed')}
                dirs=packed_directions(job,sub,d,extra[:,a[:,None],b[None,:]])
                job.p.get(item,key+cut,lambda:quadratic_tile(dirs,sub,state,G[ix]))
            number=len(leaves)
            leaves.append((number,number+1,item,key+cut))
    def merge(a,b):
        active=np.union1d(a['ids'],b['ids'])
        H=np.zeros((len(active),len(active)));mass=np.zeros(len(active))
        for part in (a,b):
            idx=np.searchsorted(active,part['ids'])
            H[np.ix_(idx,idx)]+=part['H'];mass[idx]+=part['column_mass']
        return dict(ids=active,H=H,column_mass=mass)
    while len(leaves)>1:
        nxt=[]
        for j in range(0,len(leaves),2):
            a=leaves[j]
            if j+1==len(leaves):nxt.append(a);continue
            b=leaves[j+1];mk=key+[a[0],a[1],b[1]]
            item='r805_actual_signed_second_variation_merge'
            if not job.p.filename(item,mk).is_file():
                x=job.p.get(a[2],a[3],None);y=job.p.get(b[2],b[3],None)
                job.p.get(item,mk,lambda:merge(x,y))
            nxt.append((a[0],b[1],item,mk))
        leaves=nxt
    root=job.p.get(leaves[0][2],leaves[0][3],None)
    def end():
        H=np.zeros((n,n));H[np.ix_(root['ids'],root['ids'])]=root['H']
        mass=np.zeros(n);mass[root['ids']]=root['column_mass']
        inv=1./np.maximum(np.sqrt(mass),max(1.e-14,1.e-12*np.sqrt(mass.max())))
        signed=(inv[:,None]*H)*inv[None,:]
        vals,V=eigh(signed)
        return dict(H=H,scale=inv,signed_eigenvalues=vals,full_eigenvectors=V,
                    original_control_indices=ids,rows_one_half=base['one_length'],column_mass=mass)
    return job.p.get(final,key,end)


def line(sample,degree,extra,odd_direction,base):
    """The linear and quadratic coefficients in every *raw* residual row."""
    g=sample['source'];h=g['perimeter']/2.
    old,a,c=position.split(odd_direction,degree,h)
    if np.any(old[:-2]):raise ValueError('Quartic line includes a non-odd position coefficient.')
    v=position.odd_field(sample,degree,a,c,False)
    v+=np.einsum('erscj,j->ersc',extra[:3,...,3:],old[-2:],optimize=True)
    dt=v[2]/g['h'][...,None]
    dw=(v[1]-g['a'][...,None]*dt)/g['b'][...,None]
    st=base['halves'][0]
    dot=lambda x,y:np.einsum('ijk,ijk->ij',x,y)
    L=np.stack((2*dot(st['W'],dw),dot(st['T'],dw)+dot(st['W'],dt),2*dot(st['T'],dt)),axis=2)
    Q=np.stack((dot(dw,dw),dot(dw,dt),dot(dt,dt)),axis=2)
    fixed=v[0][st['fixed']].ravel()/.05
    L=np.r_[L.ravel(),fixed];Q=np.r_[Q.ravel(),np.zeros_like(fixed)]
    y=base['raw'][:base['one_length']]
    if len(Q)!=len(y):raise ArithmeticError('Incomplete original position and Gram rows.')
    return dict(L=L,Q=Q,a=float(L@L+2*y@Q),b=float(Q@Q),constant=float(y@y),rows=len(y))


def finite_trials(job,phase,d,q,values):
    """For the four smallest signed directions use exact quartics on all three native grids.

    The full eigensystem is preserved, including every nonnegative and zero
    direction. If the signed quadratic is nonnegative in exact arithmetic
    the complete fixed-even position has no odd-only finite descent on this
    training objective. Floating spectrum and grid readings are finite data.
    """
    if np.any(q[odd_indices(d,job.build.ring.length/2.)]):
        return []
    spec=spectrum(job,phase,d,q,values[0])
    ans=[];idx=spec['original_control_indices'];n=len(idx)
    cap=min(n,4)
    for k in range(cap):
        eig=spec['signed_eigenvalues'][k]
        if eig>=0.:continue
        vec=np.zeros_like(q)
        vec[idx]=spec['scale']*spec['full_eigenvectors'][:,k]
        size=np.linalg.norm(vec)
        if not np.isfinite(size) or size==0.:raise ArithmeticError('Invalid signed R805 eigenvector.')
        vec/=size
        # Even a centre-only negative eigenline may lower a distant trial's
        # objective. The next full solve still has every angular direction.
        data=[]
        for (purpose,ref),base in zip((('train',1),('validation',1),('validation',2)),values,strict=True):
            _,sample,extra=job.field(phase,d,purpose,ref)
            key=[phase,d,job.level,purpose,ref,job.array_id(q),job.array_id(vec)]
            data.append(job.p.get('r805_true_linear_and_quadratic_residual_vectors',key,
                                  lambda:line(sample,d,extra,vec,base)))
        h=spec['H'];lin=float(vec[idx]@(h@vec[idx]))
        if abs(lin-data[0]['a'])>3.e-9*max(1.,abs(lin),abs(data[0]['a']),float(data[0]['L']@data[0]['L'])):
            raise ArithmeticError('Signed full-space quadratic and the actual ray disagree.')
        if any(v['b']<=0. for v in data):continue
        # Find the exact candidates for minima of the maximum of three upward
        # quadratics in z=t^2: an individual stationary point, a pairwise
        # crossing, or the endpoint zero. All three are actual material grids.
        cc=np.asarray([[v[t]/v['rows'] for t in ('b','a','constant')] for v in data])
        zs={0.}
        for b,a,_ in cc:
            if a<0.:zs.add(float(-a/(2*b)))
        for i,j in ((0,1),(0,2),(1,2)):
            poly=np.trim_zeros(cc[i]-cc[j],'f')
            if len(poly)>1:
                for root in np.roots(poly):
                    if abs(root.imag)<=1.e-10*max(1.,abs(root.real)) and root.real>0.:
                        zs.add(float(root.real))
        def peak(z):return float(np.max(cc[:,2]+z*(cc[:,1]+z*cc[:,0])))
        z=min(zs,key=peak)
        if z<=0. or peak(z)>=peak(0.):continue
        # Opposite signs exchange entire material halves; one sign is enough
        # for the paired Gram, full physical shell and two opposite orientations.
        for shrink in (1.,.5):
            t=float(shrink*np.sqrt(z));candidate=q+t*vec
            ans.append((f'actual_odd_eigenline_{k}_{shrink}',candidate,dict(
                direction=k,t=t,z_candidates=sorted(zs),grids_quadratics=cc.tolist(),
                predicted_rms=np.sqrt(np.maximum(0.,cc[:,2]+t*t*(cc[:,1]+t*t*cc[:,0]))).tolist())))
    return ans

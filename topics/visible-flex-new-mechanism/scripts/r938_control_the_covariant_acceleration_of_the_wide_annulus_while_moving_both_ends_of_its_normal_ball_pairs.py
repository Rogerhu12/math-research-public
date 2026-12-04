"""Physical tangent and covariant acceleration bounds with both sides of each moving contact."""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import block_diag, csr_matrix, eye, hstack, kron, vstack
from scipy.spatial import cKDTree
import r938_fit_the_two_true_wide_meridian_collars_in_a_radius_field_with_separate_inward_and_outward_room as image

fit=image.fit
keys=('curvature','negative_ball','positive_ball','gram','phase')
dot=lambda a,b:np.sum(a*b,axis=-1)


def difference(knots,degree):
    n=len(knots)-degree-1
    rates=degree/(knots[degree+1:degree+n]-knots[1:n])
    if np.any(rates<=0):raise ValueError('Nonpositive spline derivative span')
    i=np.arange(n-1)
    return csr_matrix((np.r_[-rates,rates],(np.r_[i,i],np.r_[i,i+1])),shape=(n-1,n))


def restrictions(s):
    out=[]
    for basis,unit,clamped in ((s.rad,s.L,True),(s.ang,1.,False)):
        knots=basis.t
        I=eye(basis.c.shape[0],format='csr')
        if clamped:I=I[:,3:-3]
        first=difference(knots,3)@I/unit
        second=difference(knots[1:-1],2)@first/unit
        out.append([I,first,second])
    return [block_diag([kron(out[0][i],out[1][j],format='csr')]*2,format='csr')
            for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]


def directed_controls(s,dc,center=None):
    # Bounds on both complete signed control increments in physical a and y=sin(phi)^2.
    q=lambda v:Fraction.from_float(float(v))
    t=[q(v)*q(s.L) for v in s.rad.t];u=list(map(q,s.ang.t))
    def deriv(net,knots,degree,axis):
        n=net.shape[axis];rates=[degree/(knots[i+degree+1]-knots[i+1]) for i in range(n-1)]
        return np.diff(net,axis=axis)*np.array(rates,dtype=object).reshape((-1,1) if axis==0 else (1,-1))
    extrema=[]
    nets=dc.reshape(2,*s.shape)
    for index,z in enumerate(nets):
        net=np.full((s.shape[0]+6,s.shape[1]),Fraction(0),dtype=object)
        values=[q(v) for v in z.ravel()]
        if center is not None:
            origin=center.reshape(2,*s.shape)[index]
            values=[v-q(w) for v,w in zip(values,origin.ravel(),strict=True)]
        net[3:-3]=np.array(values,dtype=object).reshape(z.shape)
        da=deriv(net,t,3,0);du=deriv(net,u,3,1)
        terms=[net,da,du,deriv(da,t[1:-1],2,0),deriv(da,u,3,1),deriv(du,u[1:-1],2,1)]
        extrema.append([str(max(map(abs,a.ravel()))) for a in terms])
    return extrema


def frames(Y,J):
    P,T,U,A,H,D=Y
    n=J.shape[0];dP,dT,dU,dA,dH,dD=J.swapaxes(0,1)
    first=np.stack([T,U],axis=-1)
    G=first.swapaxes(-1,-2)@first
    C=np.linalg.inv(np.linalg.cholesky(G))
    N=np.cross(U,T);area=np.linalg.norm(N,axis=-1);N/=area[...,None]
    cr=np.cross(dU,T)+np.cross(U,dT)
    dN=(cr-dot(cr,N)[...,None]*N)/area[...,None]
    tangent=np.stack([dT,dU],axis=-2)
    norm_t=np.einsum('...ij,n...jc->n...ic',C,tangent,optimize=True)
    hess=[]
    for X,dX in ((A,dA),(H,dH),(D,dD)):
        gamma=np.linalg.solve(G,np.einsum('...ci,...c->...i',first,X)[...,None])[...,0]
        hess.append(dX-gamma[...,0,None]*dT-gamma[...,1,None]*dU)
    cov=np.stack([hess[0],hess[1],hess[1],hess[2]],axis=-2).reshape(n,*T.shape[:-1],2,2,3)
    norm_h=np.einsum('...ki,n...ijc,...lj->n...klc',C,cov,C,optimize=True)
    return N,dN,[dP,norm_t[...,0,:],norm_t[...,1,:],norm_h[...,0,0,:],norm_h[...,0,1,:],norm_h[...,1,1,:]]


def realized_trust(layout,before,after,limits):
    Y=layout.s.fields(layout.x,layout.u,before,True)[0]
    Z=layout.s.fields(layout.x,layout.u,after,True)[0]
    _,_,d=frames(Y,(Z-Y)[None])
    norms=[]
    for column,maximal in zip(d,limits,strict=True):
        v=np.linalg.norm(column[0],axis=-1);i,j=np.unravel_index(np.argmax(v),v.shape)
        norms.append(dict(maximum=float(v[i,j]),limit=float(maximal),ratio=float(v[i,j]/maximal),
                          site=[float(layout.x[i]),float(layout.u[j])]))
    return norms


def contacts(work,Y,J,N,dN,op):
    P,V=work.cloud(Y[0],N);tree=cKDTree(P);rank=J.shape[0];total=work.n
    def apply(A,idx):
        active=idx<8*total;out=np.zeros((rank,len(idx),3))
        ii=idx[active];out[:,active]=A.reshape(rank,total,3)[:,ii%total]*work.flips[ii//total]
        return out
    ix=np.arange(len(P));records=[];ranges=[]
    site_x=np.broadcast_to(work.x[:,None],(len(work.x),len(work.u))).ravel()
    at_rim=np.r_[np.tile((site_x==0)|(site_x==1),8),np.ones(len(P)-8*total,dtype=bool)]
    # Use one worst distinct target per source before selecting disjoint source regions.
    for sign in (-1,1):
        C=P+sign*V/work.B;_,nn=tree.query(C,k=12)
        i=np.broadcast_to(ix[:,None],nn.shape);ch=P[nn]-P[i]
        distances=np.linalg.norm(P[nn]-C[i],axis=-1)
        distances[(nn==i)|(dot(ch,ch)<1e-18)]=np.inf
        best=np.argmin(distances,axis=1);j=nn[ix,best];dst=distances[ix,best];valid=np.isfinite(dst)
        val=1-work.B*dst
        selected=[]
        for mask in (valid&at_rim,valid&~at_rim):
            ids=np.flatnonzero(mask)
            if not len(ids):continue
            # Reflections of the same physical source do not consume all working rows.
            order=ids[np.argsort(-val[ids],kind='stable')];used=set();keep=[]
            for k in order:
                key=(int(k)%total if k<8*total else int(k),int(j[k])%total if j[k]<8*total else int(j[k]))
                if key in used:continue
                used.add(key);keep.append(int(k))
                if len(keep)>=op['contacts_per_subset']:break
            selected.extend(keep)
            ii=keep[0];ranges.append(dict(sign=int(sign),hard_source=bool(at_rim[ii]),source=int(ii),target=int(j[ii]),penetration=float(val[ii]/work.B),
                                          source_x=float(site_x[ii%total]) if ii<8*total else None,target_x=float(site_x[j[ii]%total]) if j[ii]<8*total else None))
        i=np.array(selected,dtype=int);j=j[i];v=(P[j]-C[i])/np.maximum(dst[i,None],1e-14)
        move=apply(J[:,0],j)-apply(J[:,0],i)-sign*apply(dN,i)/work.B
        records.append(('negative_ball' if sign==-1 else 'positive_ball',val[i],-work.B*dot(move,v)))
    return records,ranges


def step(work,c,op,stage,checkpoint=None):
    s=work.s;n=s.n;rows=[];rhs=[];groups=[];arr=[];positions=[]
    def put(tag,value,jac):
        vec=value.ravel();m=csr_matrix(jac.reshape(n,-1).T);k=keys.index(tag)
        if not np.all(np.isfinite(vec)) or not np.all(np.isfinite(m.data)):raise ValueError('Nonfinite physical differential')
        rows.append(hstack((m,csr_matrix((-np.ones(len(vec)),(np.arange(len(vec)),np.full(len(vec),k))),shape=(len(vec),len(keys)))),format='csr'))
        rhs.append(-vec);groups.append((tag,vec))
    Y,J=s.with_derivatives(work.x,work.u,c,True)
    N,dN,physical=frames(Y,J)
    for key,v,a in fit.collar.signed_rows(work,Y,J,work.choose(Y)):
        if key=='curvature':put(key,v,a)
    pair,loc=contacts(work,Y,J,N,dN,op)
    for k,v,a in pair:put(k,v,a)
    limit=op['metric_tangent_and_hessian_trust'][stage]
    for i,q in enumerate(physical):
        mat=csr_matrix(q.reshape(n,-1).T)
        arr.append(mat)
        positions.append(float(limit[i])/np.sqrt(3))
    del J,physical,pair
    W,J=s.with_derivatives(work.x,work.u,c,False)
    for key,v,a in fit.collar.signed_rows(work,W,J,work.choose(W)):
        if key in ('gram','phase'):put(key,v,a)
    base=vstack(rows,format='csr');b=np.concatenate(rhs)
    dr=restrictions(s)
    for d,t in zip(dr,op['spline_derivative_trust'][stage],strict=True):arr.append(d);positions.append(t)
    trs=vstack(arr,format='csr');tl=np.concatenate([np.full(block.shape[0],limit) for block,limit in zip(arr,positions,strict=True)])
    tr=hstack((trs,csr_matrix((trs.shape[0],len(keys)))),format='csr')
    old=np.array([max(0.,max(float(np.max(v)) for name,v in groups if name==k)) for k in keys])
    weights=op['group_weights'][stage]/(1+old)
    objective=np.r_[np.full(n,op['net_coefficient_penalty']/n),weights];bounds=list(zip(-c,s.bound-c,strict=True))+[(0,None)]*len(keys)
    # The full model is retained. Working cuts are enriched with its actual worst rows,
    # and the returned proposal is rescaled against every spatial and spline trust row.
    selected=set();start=0
    for (_,v),h in zip(groups,rhs,strict=True):
        count=min(len(v),op['initial_rows_per_block']);ids=np.argsort(-v,kind='stable')[:count]
        selected.update((start+ids).tolist());start+=len(h)
    offset=sum(a.shape[0] for a in arr[:6])
    pos=set(range(offset,trs.shape[0]));neg=pos.copy();hist=[];best=None
    for _ in range(op['exchange_rounds']):
        i=np.array(sorted(selected),int);p=np.array(sorted(pos),int);m=np.array(sorted(neg),int)
        M=vstack((base[i],tr[p],-tr[m]),format='csr')
        bs=np.r_[b[i],tl[p],tl[m]]
        res=linprog(objective,A_ub=M,b_ub=bs,bounds=bounds,method='highs',options={'time_limit':op['lp_seconds']})
        item=dict(status=int(res.status),message=res.message,rows=len(bs));hist.append(item)
        if res.x is None or res.status!=0:
            if checkpoint is not None:checkpoint(len(hist)-1,item,None)
            break
        x=res.x;d=x[:n];val=base@x-b;eg=trs@d
        ratio=float(np.max(abs(eg)/tl));alpha=1/max(1.,ratio)
        actual=alpha*(base[:,:n]@d)-b
        start=0;peaks=np.zeros(len(keys))
        for (tag,v) in groups:
            peaks[keys.index(tag)]=max(peaks[keys.index(tag)],float(actual[start:start+len(v)].max()));start+=len(v)
        score=float(weights@peaks);item.update(full_epigraph_excess=float(val.max()),full_trust_ratio=ratio,postscale=alpha,
            postscaled_full_peaks=peaks.tolist(),postscaled_score=score)
        if best is None or score<best[0]:best=score,alpha*d
        if checkpoint is not None:checkpoint(len(hist)-1,item,alpha*d)
        def add(store,viol):
            ids=np.flatnonzero(viol>op['exchange_tol'])
            if len(ids):store.update(ids[np.argsort(-viol[ids],kind='stable')[:op['exchange_add']]].tolist())
        add(selected,val);add(pos,eg/tl-1);add(neg,-eg/tl-1)
        if max(val.max(),ratio-1)<=op['exchange_tol']:break
    report=dict(working_sites=work.n,full_geometric_rows=len(b),full_absolute_trust_rows=len(tl),keys=list(keys),initial=old.tolist(),
        contacts=loc,history=hist,orbit_and_covariant_limits=limit,spline_derivative_limits=op['spline_derivative_trust'][stage])
    if best is None:return None,report
    d=best[1]*(1-2e-12);limits=list(map(Fraction.from_float,map(float,op['spline_derivative_trust'][stage])))
    for attempt in range(3):
        bounds=directed_controls(s,d)
        excess=max(Fraction(v)/t for side in bounds for v,t in zip(side,limits,strict=True))
        if excess<=1:break
        d=d*float(1/excess)*(1-2e-14)
    else:raise ArithmeticError('Could not enforce the six exact spline derivative bounds')
    report['achieved_trust_ratio']=float(np.max(abs(trs@d)/tl));report['initial_score']=float(weights@old)
    report['exact_signed_spline_derivative_bounds']=bounds
    return d,report

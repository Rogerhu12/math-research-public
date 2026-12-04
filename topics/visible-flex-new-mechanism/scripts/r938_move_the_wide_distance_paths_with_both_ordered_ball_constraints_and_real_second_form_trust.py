"""Linearize the two principal curvatures, both endpoints of normal balls, and true physical path lengths."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r938_compare_translated_wide_rim_distances_and_vary_the_physical_lengths_of_their_registered_paths as paths
import r938_join_the_selected_wide_canal_directly_to_its_two_archived_open_hard_pieces as prev

def directions(field,relative,op):
    X,T,U,A,M,D=field;f,fs,fu,fss,fsu,fuu=relative
    N=prev.geom.unit(np.cross(U,T))
    tangent=np.stack((T,U),axis=-1);I=tangent.transpose(0,2,1)@tangent
    C=np.linalg.inv(np.linalg.cholesky(I));dual=tangent@np.linalg.inv(I)
    nu=paths.dots(X,N)
    dN=-nu[:,None,None]*(dual[:,:,0,None]*fs[:,None,:]+dual[:,:,1,None]*fu[:,None,:])
    cur=np.stack((-paths.dots(N,A),-paths.dots(N,M),-paths.dots(N,M),-paths.dots(N,D)),axis=-1).reshape(-1,2,2)
    vals,vec=np.linalg.eigh(C@cur@C.transpose(0,2,1));unit=C.transpose(0,2,1)@vec
    curvature=[]
    for j in (0,1):
        a,b=unit[:,:,j].T
        V=a[:,None]*T+b[:,None]*U;W=a[:,None]**2*A+2*(a*b)[:,None]*M+b[:,None]**2*D
        grad=fs*a[:,None]+fu*b[:,None];hess=fss*a[:,None]**2+2*fsu*(a*b)[:,None]+fuu*b[:,None]**2
        deriv=-vals[:,j,None]*(f+2*paths.dots(X,V)[:,None]*grad)-nu[:,None]*hess-np.einsum('nia,ni->na',dN,W)
        curvature.append(deriv)
    keep=np.max(abs(fss)+abs(fuu)+abs(fsu),axis=1)>1e-14
    # The covariant Hessian and unit gradient bounds are constraints on each
    # full proposed displacement. Several basis functions can act at the same point.
    G=np.einsum('nki,njk->nji',dual,np.stack((A,M,D),axis=1))
    hs=fss-G[:,0,0,None]*fs-G[:,0,1,None]*fu
    hm=fsu-G[:,1,0,None]*fs-G[:,1,1,None]*fu
    hu=fuu-G[:,2,0,None]*fs-G[:,2,1,None]*fu
    r0,r1=C[:,0],C[:,1]
    def h(a,b):
        return (a[:,0]*b[:,0])[:,None]*hs+(a[:,0]*b[:,1]+a[:,1]*b[:,0])[:,None]*hm+(a[:,1]*b[:,1])[:,None]*hu
    trust=[(f[keep],op['shape_trust'][0])]
    for v in [r0,r1]:trust.append(((v[:,0,None]*fs+v[:,1,None]*fu)[keep],op['shape_trust'][1]))
    for a,b in [(r0,r0),(r0,r1),(r1,r1)]:trust.append((h(a,b)[keep],op['shape_trust'][2]))
    return N,dN,vals,curvature,trust,keep

def contacts(X,N,f,dN,hard,r,maxpairs):
    points=np.r_[X,hard[0]];normals=np.r_[N,hard[1]];flip=np.array([1.,1.,-1.]);n=len(points);m=len(X)
    P=np.r_[points,points*flip];V=np.r_[normals,normals*flip];tree=cKDTree(P);rows=[];base=[]
    moving=np.max(abs(f),axis=1)>0
    for sign in (-1,1):
        _,hit=tree.query(P+sign*r*V,k=6)
        il=np.repeat(np.arange(len(P)),6);jr=hit.ravel()
        im,jm=il%n,jr%n
        active=((im<m)&moving[np.minimum(im,m-1)])|((jm<m)&moving[np.minimum(jm,m-1)])
        il,jr=il[active],jr[active];delta=P[jr]-P[il];dist=paths.dots(delta,delta)
        good=dist>1e-8;il,jr,delta,dist=il[good],jr[good],delta[good],dist[good]
        margin=(dist-2*sign*r*paths.dots(V[il],delta))/dist
        choices=np.argsort(margin);used=set()
        for z in choices:
            i,j=int(il[z]),int(jr[z]);key=(i%n,j%n,(i>=n)==(j>=n))
            if key in used:continue
            used.add(key);a,b=key[:2];v=2*(delta[z]-sign*r*V[i])
            der=np.zeros(f.shape[1])
            if b<m:der+=(v@P[j])*f[b]
            if a<m:
                der-=(v@P[i])*f[a]
                normal=dN[a]*(flip[:,None] if i>=n else 1.)
                der-=2*sign*r*(delta[z]@normal)
            rows.append(-der/dist[z]);base.append(float(margin[z]))
            if len(used)>=maxpairs:break
    return rows,base

def step(data,groups,fixed,field,B,c,hard,op,skip,trade):
    # A group represents the same material angular offset at different longitudes.
    ng=len(fixed);n=len(c);width=n+ng+1
    scaled,rel=paths.shape(field,B,c);N,dN,k,dk,trust,keep=directions(scaled,rel,op)
    rows=[];bounds=[]
    def add(v,r,group=None,slack=0.):
        a=np.zeros((len(r),width));a[:,:n]=v
        if group is not None:a[:,n+group[0]]=group[1]
        a[:,-1]=slack;rows.append(a);bounds.extend(r)
    for gap,seq in enumerate(groups):
        for j in seq:
            ell,der=paths.length(data[j],c,True)
            add(der[None,:]/fixed[gap],[-ell/fixed[gap]],(gap,-1.),-1.)
            add(-der[None,:]/fixed[gap],[ell/fixed[gap]],(gap,1.),-1.)
    limit=1/op['design_reach']-op['shape_curvature_reserve']
    for j in (0,1):
        for sign in (-1,1):
            idx=keep&(sign*k[:,j]>limit-op['curvature_active_band'])
            if idx.any():add(sign*dk[j][idx],np.maximum(limit-sign*k[idx,j],0.))
    pos=scaled[0];rr=paths.norm(pos);idx=keep&(rr>op['outer_radius_budget']-.24)
    if idx.any():add(rr[idx,None]*rel[0,idx],op['outer_radius_budget']-rr[idx])
    for q,bnd in trust:
        keep_rows=np.arange(0,len(q),skip)
        mat=q[keep_rows]
        add(mat,np.full(len(mat),bnd*trade));add(-mat,np.full(len(mat),bnd*trade))
    bp,margin=contacts(pos,N,rel[0],dN,hard,op['design_reach'],op['moving_pairs'])
    if bp:add(np.stack(bp),np.maximum(margin,0.))
    lp=linprog(np.r_[np.zeros(n+ng),1.],A_ub=np.concatenate(rows),b_ub=bounds,
        bounds=[(-op['max_increment']*trade,op['max_increment']*trade)]*n+[(1.,3.)]*ng+[(0,None)],method='highs',
        options={'primal_feasibility_tolerance':2e-8,'dual_feasibility_tolerance':2e-8})
    rec=dict(status=int(lp.status),message=lp.message,working_rows=len(bounds),active_oriented_ball_rows=len(bp))
    if not lp.success:return None,rec
    rec.update(epigraph=float(lp.fun),group_centers=(lp.x[n:n+ng]*fixed).tolist(),largest_change=float(max(abs(lp.x[:n]))))
    return lp.x[:n],rec

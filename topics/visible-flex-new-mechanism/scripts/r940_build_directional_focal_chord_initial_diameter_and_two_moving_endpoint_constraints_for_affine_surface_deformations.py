"""Focal and rolling-ball constraints that allow real contractions and a free initial shape."""
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
import clarabel
import r940_solve_the_full_marked_torus_relative_matrix_inequalities_in_phasewise_world_affinities_with_a_physical_reach_and_procrustes_certificate as aff


def two_endpoint_lower(A,B,weights):
    w=weights/weights.sum()
    a=A-w@A;b=B-w@B
    Sa=a.T@(w[:,None]*a);Sb=b.T@(w[:,None]*b);C=a.T@(w[:,None]*b)
    U,s,V=np.linalg.svd(C,full_matrices=False)
    root=np.hypot(s,1e-9*max(1.,s.max()))
    S=(U*root)@U.T
    return Sa-S,Sb-(V.T*(s*s/root))@V


def geometry_rows(W,r,normalized,quota=12):
    """Locate physical features on an actual world field and return their local data.

    Positions and derivatives in W already include the true current registration.
    Plane congruence here is only a numerical change of material basis.
    """
    x=W[:,0];T=W[:,1:3];Z=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    U=Z@T
    normal=np.cross(U[:,0],U[:,1])
    normal/=np.linalg.norm(normal,axis=1)[:,None]
    raw=np.einsum('pjd,pd->pj',W[:,3:],normal)
    h=Z@raw[:,[0,1,1,2]].reshape(-1,2,2)@Z.swapaxes(1,2)
    e=np.linalg.eigvalsh(h)
    # normed selection keeps both extreme signed principal curvatures
    ids=np.unique(np.r_[np.argsort(e[:,0])[:quota],np.argsort(e[:,1])[-quota:]])
    if normalized is not None:
        ids=np.unique(np.r_[ids,np.asarray(normalized,dtype=int)])
    f=[(int(i),U[i],normal[i],h[i]) for i in ids]
    z=cKDTree(x);pair={}
    for sg in (-1.,1.):
        center=x+sg*r*normal
        candidates=z.query(center,k=12)[1]
        i=np.repeat(np.arange(len(x)),candidates.shape[1]);j=candidates.ravel()
        d=x[j]-x[i]
        norm=np.einsum('pd,pd->p',d,d)
        nl=abs(np.einsum('pd,pd->p',d,normal[i]))
        # Short material neighbors are covered separately in the focal tests.
        # These finite remote selections do not certify the complete surface.
        good=(norm>.08**2)&(nl>1e-12)
        i=i[good];j=j[good];ratio=norm[good]/(2*nl[good])
        order=np.argsort(ratio);kept=[]
        for o in order:
            ii,jj=int(i[o]),int(j[o])
            if (ii,jj) in pair:continue
            if any(np.linalg.norm(x[ii]-x[k])+.6*np.linalg.norm(x[jj]-x[l])<.14 for k,l in kept):continue
            kept.append((ii,jj));pair[ii,jj]=(ii,jj,x[jj]-x[ii],normal[ii],float(ratio[o]))
            if len(kept)>=quota:break
    # Opposite-ball pairs are selected in world space, with self feet and
    # nearby samples excluded. A full independent geometric check is required.
    opposite=[]
    for sg in (-1.,1.):
        targets=x+sg*r*normal
        source=x-sg*r*normal
        near=cKDTree(targets).query(source,k=18)[1]
        i=np.repeat(np.arange(len(x)),near.shape[1]);j=near.ravel()
        d=x[j]-x[i]
        v=targets[j]-source[i]
        dist=np.linalg.norm(v,axis=1)
        ok=(np.einsum('pd,pd->p',d,d)>.12**2)&(dist>1e-12)
        ix=np.flatnonzero(ok); made=[]
        for o in ix[np.argsort(dist[ix])]:
            ii,jj=int(i[o]),int(j[o])
            if any(np.linalg.norm(x[ii]-x[k])+.6*np.linalg.norm(x[jj]-x[l])<.16 for k,l in made):continue
            z=v[o]/dist[o]
            made.append((ii,jj))
            opposite.append((ii,jj,x[jj]-x[ii],normal[ii],normal[jj],sg,z,float(dist[o]-2*r)))
            if len(made)>=quota:break
    return f,list(pair.values()),opposite


def pack4(X):
    return np.stack([(1. if i==j else np.sqrt(2.))*X[...,i,j] for j in range(4) for i in range(j+1)],axis=-1)


def diameter_rows(p,quota=35):
    hull=ConvexHull(p).vertices
    out=[]
    for i in range(0,len(hull),60):
        hv=hull[i:i+60];D=cdist(p[hv],p[hull])
        ix=np.argpartition(D.ravel(),-min(quota,D.size))[-min(quota,D.size):]
        a,b=np.unravel_index(ix,D.shape)
        out.extend((float(D[u,v]),int(hv[u]),int(hull[v])) for u,v in zip(a,b))
    kept=[]
    for val,i,j in sorted(out,reverse=True):
        d=p[i]-p[j];d=d if tuple(d)>tuple(-d) else -d
        if any(np.linalg.norm(d-z[2])<.009 for z in kept):continue
        kept.append((i,j,d,val))
        if len(kept)>=quota:break
    return kept


def scalar(cols,offset,row,knots):
    ix=[];a=[]
    for k in np.flatnonzero(knots>0):
        ix.extend(range(6*k,6*k+6));a.extend(cols*knots[k])
    row.add(offset,ix,np.array(a)[None],clarabel.NonnegativeConeT(1))


def solve(E,mt,kt,active,epsilon,geom,geom_times,diameter,macro,Dbar,r,trust=.19):
    """All P knots, including the initial one, are independent positive matrices."""
    from scipy.sparse import diags
    tbase=aff.time_basis(kt,mt);gbase=aff.time_basis(kt,geom_times)
    sites=np.unique(active[:,1]);at={int(p):i for i,p in enumerate(sites)}
    off=6*len(kt);next_id=off+3*len(sites);y_ids={}
    for k,(_,__,opposite) in enumerate(geom):
        for i,j,d,ni,nj,sg,z,margin in opposite:
            for site,n in ((i,ni),(j,nj)):
                if sg*(z@n)>0 and (k,site) not in y_ids:
                    y_ids[k,site]=(next_id,n);next_id+=1
    slack=next_id;size=slack+1
    rows=aff.ConeRows(size);I=np.eye(3);J=np.eye(2)
    # A positive working trust region permits contraction in every world direction.
    for k in range(len(kt)):
        ids=np.arange(6*k,6*k+6)
        for sg in (-1.,1.):
            rows.add(aff.pack3(trust*I),ids,aff.pack3(sg*aff.P3).T,clarabel.PSDTriangleConeT(3))
    sa,sb=two_endpoint_lower(*macro)
    ii=np.r_[np.arange(6),np.arange(off-6,off)]
    a=np.r_[np.einsum('ij,kij->k',sa,aff.P3),np.einsum('ij,kij->k',sb,aff.P3)]
    rows.add(float(np.trace(sa+sb)-(.3*Dbar)**2),ii,a[None],clarabel.NonnegativeConeT(1))
    for i,j,d,_ in diameter:
        z=np.einsum('i,kij,j->k',d,aff.P3,d)
        rows.add(Dbar**2-d@d,np.arange(6),-z[None],clarabel.NonnegativeConeT(1))
    for k,(f,pairs,opposite) in enumerate(geom):
        ts=gbase[k];js=np.flatnonzero(ts>0)
        for _,T,n,h in f:
            g=np.einsum('ia,kab,jb->kij',T,aff.P3,T)
            normal=np.einsum('a,kab,b->k',n,aff.P3,n)
            for sign in (-1.,1.):
                mat=g+sign*r*.5*normal[:,None,None]*h
                ids=np.concatenate([np.arange(6*j,6*j+6) for j in js])
                coef=np.concatenate([ts[j]*mat for j in js])
                rows.add(aff.pack2(J+sign*r*h),ids,aff.pack2(coef).T,clarabel.SecondOrderConeT(3))
        for _,__,d,n,_ratio in pairs:
            dot=abs(n@d)
            z=(np.einsum('a,kab,b->k',d,aff.P3,d)-r*dot*np.einsum('a,kab,b->k',n,aff.P3,n))/(d@d)
            scalar(z,1-2*r*dot/(d@d),rows,ts)
        # In the direction Az/|Az|, positive normal coefficients use a
        # shared exact hypograph for s=1/sqrt(n.P^-1.n). Negative ones
        # use the affine upper tangent 1+n.(P-I).n/2 at the parent.
        for (gk,site),(vid,n) in y_ids.items():
            if gk!=k:continue
            full=np.eye(4);full[:3,3]=n;full[3,:3]=n
            ds=np.zeros((6,4,4));ds[:,:3,:3]=aff.P3
            dy=np.zeros((4,4));dy[3,:3]=n;dy[:3,3]=n
            idx=np.r_[np.concatenate([np.arange(6*j,6*j+6) for j in js]),vid]
            mats=np.concatenate([*(ts[j]*ds for j in js),dy[None]])
            rows.add(pack4(full),idx,pack4(mats).T,clarabel.PSDTriangleConeT(4))
        for i,j,d,ni,nj,sg,z,margin in opposite:
            coeff=np.einsum('a,kab,b->k',z,aff.P3,d-r*z)
            yt=[];yv=[]
            for site,n in ((i,ni),(j,nj)):
                c=sg*r*(z@n)
                if c>0:
                    yt.append(y_ids[k,site][0]);yv.append(c)
                else:
                    coeff+=.5*c*np.einsum('a,kab,b->k',n,aff.P3,n)
            idx=np.r_[np.concatenate([np.arange(6*j,6*j+6) for j in js]),np.array(yt,dtype=int)]
            vals=np.concatenate([*(ts[j]*coeff for j in js),np.asarray(yv)])
            rows.add(margin,idx,vals[None],clarabel.NonnegativeConeT(1))
    for t,p in active:
        T=E[t,p];G=T@T.T
        pl=np.einsum('ia,kab,jb->kij',T,aff.P3,T)
        js=np.flatnonzero(tbase[t]>0);loc=off+3*at[int(p)]+np.arange(3)
        for sign,c in ((1.,1-epsilon),(-1.,1+epsilon)):
            idx=np.r_[np.concatenate([np.arange(6*k,6*k+6) for k in js]),loc,slack]
            coef=np.concatenate([*(sign*tbase[t,k]*pl for k in js),-sign*c*aff.P2,J[None]])
            rows.add(aff.pack2(sign*(G-c*J)),idx,aff.pack2(coef).T,clarabel.SecondOrderConeT(3))
    A,b=rows.matrices();q=np.zeros(size);q[-1]=1.;reg=np.full(size,5e-8);reg[-1]=0
    options=clarabel.DefaultSettings();options.verbose=False;options.max_iter=125
    options.tol_gap_abs=2e-8;options.tol_gap_rel=2e-8
    ans=clarabel.DefaultSolver(diags(reg,format='csc'),q,A,b,rows.cones,options).solve()
    info=dict(status=str(ans.status),iterations=int(ans.iterations),primal=float(ans.r_prim),
        dual=float(ans.r_dual),material_rows=len(active),focal_rows=sum(len(a) for a,_,__ in geom),
        remote_rows=sum(len(b) for _,b,__ in geom),diameter_rows=len(diameter),opposite_rows=sum(len(c) for _,__,c in geom),normal_hypographs=len(y_ids))
    if str(ans.status) not in ('Solved','AlmostSolved'):return None,info
    coeff=np.asarray(ans.x);P=I+np.einsum('ik,kab->iab',coeff[:off].reshape(-1,6),aff.P3)
    info.update(raw_slack=float(coeff[-1]),norm=float(abs(P-I).max()))
    return P,info

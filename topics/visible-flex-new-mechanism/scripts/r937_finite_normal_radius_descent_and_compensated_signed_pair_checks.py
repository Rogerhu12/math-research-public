"""Locate limiting sampled normal radii using point-specific nearest-neighbour queries."""
import numpy as np
from scipy.spatial import cKDTree


def nearest(tree,centres,sources,same):
    _,js=tree.query(centres,k=2,workers=2)
    return js[np.arange(len(sources)),((js[:,0]==sources)&same).astype(int)]


def sampled_limit(d,passes=20):
    P=d.P;N=d.N;n=len(P);all_ids=np.arange(n);records=[];diagnostics=[]
    # The source remains fixed as the centre moves down its normal. A test at a
    # remote initial radius also finds partners just below the imposed threshold.
    for side in (1,-1):
        dest=P*np.array([1.,1.,side]);tree=cKDTree(dest);same=side==1
        j=nearest(tree,P,all_ids,same);min_sq=((dest[j]-P)**2).sum(axis=1)
        if not np.isfinite(min_sq).all() or np.any(min_sq<=0):
            raise ArithmeticError('coincident distinct sampled labels require a separate embedding check')
        for sign in (-1,1):
            nrm=sign*N;r=np.full(n,1.25*d.r);cur=np.arange(n)
            best=np.full(n,-np.inf);partner=np.full(n,-1,int);steps=np.zeros(n,int)
            for _ in range(passes):
                if not len(cur):break
                j=nearest(tree,P[cur]+r[cur,None]*nrm[cur],cur,same)
                delta=dest[j]-P[cur];sq=(delta*delta).sum(axis=1);proj=(delta*nrm[cur]).sum(axis=1)
                ratio=2*d.r*proj/sq-1
                good=ratio>best[cur];src=cur[good];best[src]=ratio[good];partner[src]=j[good]
                nr=np.divide(sq,2*proj,out=np.full(len(cur),np.inf),where=proj>0)
                forward=nr<r[cur]*(1-8.e-13)
                cur=cur[forward];r[cur]=nr[forward];steps[cur]+=1
            # Evaluate the early stopping bound from the proof; output is explicitly
            # finite arithmetic, never an enclosure for the continuous shell.
            jj=nearest(tree,P+r[:,None]*nrm,all_ids,same);delta=dest[jj]-P
            sq=(delta*delta).sum(axis=1);proj=(delta*nrm).sum(axis=1);z=sq-2*r*proj
            value=2*d.r*proj/sq-1;good=value>best;best[good]=value[good];partner[good]=jj[good]
            scale=np.max(abs(P),axis=1)+np.max(abs(dest[jj]),axis=1)+2*r
            eps=96*np.finfo(float).eps*np.maximum(1.,scale)**2
            upper=d.r/r*(1+np.maximum(0,-z+eps)/min_sq)-1
            if not np.isfinite(best).all() or not np.isfinite(upper).all():raise ArithmeticError('invalid sampled radius')
            diagnostics.append(dict(reflected=side,sign=sign,descents=int(steps.sum()),updated_sources=int(np.count_nonzero(steps)),
                remaining_after_iteration_limit=int(len(cur)),largest_observed=float(best.max()),
                numerical_upper=float(upper.max()),largest_unresolved_source_gap=float(np.max(upper-best))))
            for i in np.argsort(best)[-32:]:
                records.append((int(i),int(partner[i]),side,sign,float(best[i])))
    records.sort(key=lambda z:-z[4])
    return records,diagnostics


def signed_checks(f,d,ids,J):
    i=np.array([z[0] for z in ids]);j=np.array([z[1] for z in ids])
    z=np.array([k[2] for k in ids]);sg=np.array([k[3] for k in ids],np.longdouble)
    ref=np.stack((np.ones(len(z)),np.ones(len(z)),z),axis=1).astype(np.longdouble)
    P=d.P.astype(np.longdouble);Z=ref*P[j]-P[i]
    tang=d.T[i].astype(np.longdouble);result=[]
    for seed in (93517,93720):
        v=np.random.default_rng(seed).normal(size=f.q.shape);v/=np.linalg.norm(v)
        u=(f.basis(d.t[i],d.p[i])@v).astype(np.longdouble)
        w=(f.basis(d.t[j],d.p[j])@v).astype(np.longdouble)
        # Both independently replayed paths use centre differences before the small
        # perturbation. No finite displacement is lost by adding it to absolute x.
        change=ref*w[:,0]-u[:,0]
        def sample(h):
            y=Z+h*change;U=tang[:,0]+h*u[:,1];V=tang[:,1]+h*u[:,2]
            normal=np.cross(U,V)
            return 2*d.r*sg*(normal*y).sum(axis=-1)/(np.sqrt((normal*normal).sum(axis=-1))*(y*y).sum(axis=-1))-1
        analytic=J@v.ravel();den=max(1.,np.linalg.norm(analytic));rows=[]
        for h0 in ('0.000001','0.00000025','0.0000000625','0.000000015625'):
            h=np.longdouble(h0);fd=(sample(h)-sample(-h))/(2*h)
            rows.append([h0,float(np.linalg.norm(fd-analytic)/den)])
        hi=np.clongdouble('1e-20j')
        complex_error=float(np.linalg.norm(sample(hi).imag/hi.imag-analytic)/den)
        ok=complex_error<4.e-4 and min(vv[1] for vv in rows[-2:])<4.e-4
        result.append(dict(seed=seed,centered=rows,complex_error=complex_error,passes=ok))
    return result

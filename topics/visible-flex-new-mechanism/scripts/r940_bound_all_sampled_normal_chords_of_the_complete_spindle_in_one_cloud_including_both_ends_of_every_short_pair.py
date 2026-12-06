"""Compare every retained material layout and its reflected cap in one signed normal-chord test."""
import numpy as np
from scipy.spatial import cKDTree


def ordered_chords(worlds,hard,r,short=(.0001,.001,.008,.025,.055),near_far_tolerance=.00015,packet=256):
    positions=[];normals=[];origins=[]
    for k,w in enumerate(worlds):
        P=w["W"][0];N=w["N"]
        low=w["x"]<=min(w["x"])+1.e-10
        sign=np.einsum("ij,ij->i",N[low,:2],P[low,:2])
        if sign.min()*sign.max()<=0:raise ValueError("The recorded lower collar did not fix this material orientation")
        positions.append(P);normals.append(np.sign(sign[0])*N)
        origins.append(np.column_stack((np.full(len(P),k),np.arange(len(P)),np.zeros(len(P),dtype=int))))
    P=hard["X"];N=hard["N"];positions.append(P);normals.append(N)
    origins.append(np.column_stack((np.full(len(P),-1),np.arange(len(P)),np.zeros(len(P),dtype=int))))
    P=np.vstack(positions);N=np.vstack(normals);origin=np.vstack(origins)
    flip=np.array([1.,1.,-1.]);P=np.vstack((P,P*flip));N=np.vstack((N,N*flip))
    lower=origin.copy();lower[:,2]=1;origin=np.vstack((origin,lower))
    norms=np.linalg.norm(N,axis=1)
    if not np.isfinite(norms).all() or np.max(abs(norms-1))>3.e-8:
        raise ArithmeticError("The physical cloud contains a nonunit or invalid normal")
    N=N/norms[:,None];total=len(P)
    _,ids=np.unique(np.column_stack((P,N)),axis=0,return_index=True)
    P=P[ids];N=N[ids];origin=origin[ids];tree=cKDTree(P)
    bins=np.asarray(short);squares=bins**2;nb=len(bins)-1
    population=np.zeros(nb,dtype=np.int64);over=np.zeros((nb,2),dtype=np.int64)
    best=np.full((nb,2),-np.inf);witness=np.full((nb,2,2),-1,dtype=np.int64)
    smaller=exact=0
    def neighbors(centers,rad):
        groups=tree.query_ball_point(centers,rad,return_sorted=False)
        sizes=np.fromiter((len(g) for g in groups),np.int64,len(groups))
        if not sum(sizes):return np.array([],dtype=int),np.array([],dtype=int)
        return np.repeat(np.arange(len(groups)),sizes),np.concatenate(groups).astype(int)
    for i in range(0,len(P),packet):
        a,b=neighbors(P[i:i+packet],np.nextafter(bins[-1],np.inf))
        a+=i;use=a<b
        a=a[use];b=b[use];d=P[b]-P[a];ds=np.einsum("ij,ij->i",d,d)
        val=np.searchsorted(squares,ds,side="right")-1
        val[ds==squares[-1]]=nb-1
        smaller+=int(np.sum((ds>0)&(ds<squares[0])));exact+=int(np.sum(ds==0))
        for k in range(nb):
            which=val==k
            if not np.any(which):continue
            ia=a[which];ib=b[which];D=d[which];q=2/ds[which]
            population[k]+=len(ia)
            curvature=np.column_stack((q*np.einsum("ij,ij->i",D,N[ia]),-q*np.einsum("ij,ij->i",D,N[ib])))
            for j,sg in enumerate((-1,1)):
                values=sg*curvature
                over[k,j]+=np.sum(values>1/r)
                m,rev=np.unravel_index(np.argmax(values),values.shape)
                if values[m,rev]>best[k,j]:
                    best[k,j]=values[m,rev]
                    witness[k,j]=((ia[m],ib[m]) if rev==0 else (ib[m],ia[m]))
    def endpoint(i,j,sg):
        d=P[j].astype(np.longdouble)-P[i].astype(np.longdouble)
        ds=d@d;dot=N[i].astype(np.longdouble)@d
        return dict(source=origin[i].tolist(),target=origin[j].tolist(),P=P[i].tolist(),Q=P[j].tolist(),
                    N=N[i].tolist(),target_N=N[j].tolist(),chord=float(np.sqrt(ds)),reciprocal_radius=float(2*sg*dot/ds),
                    squared_ball_excess=float(2*sg*r*dot-ds))
    close=[]
    for k in range(nb):
        row=dict(interval=[float(bins[k]),float(bins[k+1])],unordered_pairs=int(population[k]),ordered_above=over[k].tolist(),signed=[])
        for j,sg in enumerate((-1,1)):
            i,b=witness[k,j];row["signed"].append(endpoint(i,b,sg) if i>=0 else None)
        close.append(row)
    far=[]
    for sg in (-1,1):
        max_loss=-near_far_tolerance;arg=None;count=0
        for i in range(0,len(P),packet):
            centers=P[i:i+packet]+sg*r*N[i:i+packet]
            a,b=neighbors(centers,np.nextafter(r+near_far_tolerance,np.inf));a+=i
            D=P[b]-P[a];ds=np.einsum("ij,ij->i",D,D);keep=ds>squares[-1]
            if not np.any(keep):continue
            a=a[keep];b=b[keep];D=D[keep];ds=ds[keep]
            # Rationalize r - |Q-P-srN| so that the subtraction stays stable near contact.
            denominator=r+np.linalg.norm(D-sg*r*N[a],axis=1)
            loss=(2*sg*r*np.einsum("ij,ij->i",D,N[a])-ds)/denominator
            count+=np.sum(loss>0);k=np.argmax(loss)
            if loss[k]>max_loss:
                max_loss=float(loss[k]);arg=(a[k],b[k])
        far.append(dict(sign=sg,above_zero=int(count),max_or_negative_search_cutoff=max_loss,
                        witness=endpoint(*arg,sg) if arg is not None else None))
    return dict(original_nodes=total,union_nodes=len(P),identical_point_normal_removed=total-len(P),
                coincident_position_different_normal=int(exact),subresolution_nonzero_pairs=int(smaller),
                short_unsigned_cutoff=float(bins[0]),near=close,far=far,radius=r)

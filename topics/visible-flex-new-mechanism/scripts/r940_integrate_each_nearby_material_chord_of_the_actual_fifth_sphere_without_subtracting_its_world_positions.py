"""Resolve tiny actual material secants by two tensor-integral identities; keep unrelated near world feet."""
import numpy as np
from scipy.spatial import cKDTree
from numpy.polynomial.legendre import leggauss


def canonical(q):
    q=np.array(q,dtype=float,copy=True);q[:,1]%=1.;q[q[:,0]==1.,1]=0.
    return np.unique(q,axis=0)


def integrated(shape,t,p,delta,n0,r,order):
    u,w=leggauss(order);u=(u+1)/2;w=w/2
    h=np.linalg.norm(delta,axis=1);e=delta/h[:,None];two=np.stack((e[:,0]**2,2*e[:,0]*e[:,1],e[:,1]**2),axis=1)
    points=p[:,None,:]+u[None,:,None]*delta[:,None,:];points[:,:,1]%=1.
    jets=shape(float(t),points.reshape(-1,2)).reshape(len(p),order,6,3)
    vel=np.einsum('pksi,ps,k->pi',jets[:,:,1:3],e,w)
    acc=np.einsum('pksi,ps,k->pi',jets[:,:,3:],two,w*(1-u))
    den=np.sum(vel*vel,axis=1)
    if np.any(den<=0.):raise ArithmeticError('the averaged material tangent collapsed')
    return 2*r*abs(np.sum(n0*acc,axis=1))/den,vel


def contact(z,z0,r,cy,q,t,shape,old):
    X=z[:,0];T=z[:,1:3];T0=z0[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    G=T@T.swapaxes(1,2);G0=T0@T0.swapaxes(1,2)
    W=np.linalg.inv(np.linalg.cholesky(G));W0=np.linalg.inv(np.linalg.cholesky(G0))
    H=np.einsum('nij,nj->ni',z[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    kap=np.linalg.eigvalsh(W@H@W.swapaxes(1,2));ev=np.linalg.eigvalsh(W0@G@W0.swapaxes(1,2))
    f=r*np.max(abs(kap),axis=1);e=np.max(abs(ev-1),axis=1);sg=np.array([1.,1.,-1.])
    cz,where=cy(np.vstack((z,z*sg)))
    before=dict(N=N,gram_error=e,focal=f,where=where)
    values=np.array([max(e),max(f),0.,cz])
    world=np.vstack((X,X*sg));tree=cKDTree(world);n=len(X);peak=np.zeros(n);endpoint=np.zeros(n,dtype=int)
    raw=.86;changed=[];near_count=0;maxdiff=0.;maxratio=0.
    # Discover all close *material* pairs first and evaluate the physical field in
    # one quadrature batch per order. The spatial search below still tests every
    # pair with small world distance and does not discard a distant material foot.
    material_tree=cKDTree(np.vstack((q,q+np.array([0.,1.]),q-np.array([0.,1.]))))
    adj=material_tree.query_ball_point(q,3.e-5*(1+1e-12))
    pairs=sorted({(i,int(j)%n) for i,neighbors in enumerate(adj) for j in neighbors if i!=int(j)%n})
    indexed={}
    if pairs:
        pq=np.array(pairs,dtype=int);ends=q[pq[:,1]]-q[pq[:,0]]
        ends[:,1]=np.where(ends[:,1]>.5,ends[:,1]-1,np.where(ends[:,1]<-.5,ends[:,1]+1,ends[:,1]))
        for piece in np.array_split(np.arange(len(pq)),max(1,(len(pq)+239)//240)):
            a=pq[piece,0];b=pq[piece,1];delta=ends[piece]
            if np.any(q[a,0]==1.) or np.any(q[b,0]==1.):raise ValueError('a near-pole chord requires its Cartesian chart')
            A,va=integrated(shape,t,q[a],delta,N[a],r,4)
            B,vb=integrated(shape,t,q[a],delta,N[a],r,8)
            diff=np.maximum(abs(A-B)/(1+abs(B)),np.linalg.norm(va-vb,axis=1)/(1+np.linalg.norm(vb,axis=1)))
            if diff.max()>2e-6:raise ArithmeticError(('nested quadrature discrepancy on true material secants',diff.max()))
            for i,j,v,err in zip(a,b,B,diff):indexed[int(i),int(j)]=(v,err)
    for lo in range(0,n,96):
        rows=np.arange(lo,min(n,lo+96))
        nb=tree.query_ball_point(X[rows],(2*r/.86)*(1+1e-11),return_sorted=True)
        lengths=np.fromiter(map(len,nb),int);ii=np.repeat(rows,lengths);jj=np.concatenate(nb)
        d=world[jj]-X[ii];d2=np.einsum('pi,pi->p',d,d)
        out=np.divide(2*r*abs(np.einsum('pi,pi->p',N[ii],d)),d2,out=np.zeros_like(d2),where=d2>0.)
        raw=max(raw,float(out.max()))
        if np.any((ii!=jj)&(d2==0.)&(jj>=n)):
            raise ArithmeticError('distinct opposite-hemisphere material points coincide')
        same=(jj<n)&(ii!=jj);dp=q[jj%n]-q[ii]
        dp[:,1]=np.where(dp[:,1]>.5,dp[:,1]-1.,np.where(dp[:,1]<-.5,dp[:,1]+1.,dp[:,1]))
        h=np.linalg.norm(dp,axis=1)
        close=np.flatnonzero(same&(h<3.e-5))
        if np.any(same&(h==0.)):raise ArithmeticError('duplicate material coordinates entered the support test')
        if np.any((ii!=jj)&(d2==0)&~np.isin(np.arange(len(ii)),close)):
            raise ArithmeticError('unrelated distinct material points coincide')
        if len(close):
            a=ii[close];b=jj[close];delta=dp[close]
            near_values=[indexed[int(i),int(j)] for i,j in zip(a,b)];B,diff=np.asarray(near_values).T
            maxdiff=max(maxdiff,float(diff.max()));near_count+=len(B);maxratio=max(maxratio,float(max(B)))
            j=int(np.argmax(out[close]))
            changed.append(dict(p=q[a[j]].tolist(),q=q[b[j]].tolist(),material_distance=float(h[close[j]]),
                                world_distance=float(np.sqrt(d2[close[j]])),direct=float(out[close[j]]),integral=float(B[j])))
            out[close]=B
        out[ii==jj]=0.
        starts=np.r_[0,np.cumsum(lengths)[:-1]];high=np.maximum.reduceat(out,starts)
        idx=np.minimum.reduceat(np.where(out==np.repeat(high,lengths),np.arange(len(out)),len(out)),starts)
        peak[rows]=high;endpoint[rows]=jj[idx]
    before['raw_ordinary']=raw;before['dscore']=peak;before['endpoint']=endpoint
    before['secants']=dict(raw=raw,integrated_near_max=maxratio,near_orders=near_count,nested_error=maxdiff,
                          worst_raw_pair=max(changed,key=lambda a:a['direct']) if changed else None)
    values=values.copy();values[2]=max(.86,float(peak.max()))
    return values,before


def check_on_unit_sphere():
    """Keep ordinary row indices independent of the integrated nearby pairs in each spatial block."""
    tau=2*np.pi
    def sphere(t,q):
        y,u=q.T;a=tau*u;c=np.cos(a);s=np.sin(a);cy=np.cos(y);sy=np.sin(y);zero=np.zeros_like(y)
        return np.stack((np.c_[sy*c,sy*s,cy],np.c_[cy*c,cy*s,-sy],tau*np.c_[-sy*s,sy*c,zero],
                         np.c_[-sy*c,-sy*s,-cy],tau*np.c_[-cy*s,cy*c,zero],
                         tau*tau*np.c_[-sy*c,-sy*s,zero]),axis=1)
    q=np.array([[.46,.2],[.46+1e-12,.2],[.37,.27],[.49,.208]])
    z=sphere(0.,q);v,a=contact(z,z,.91,lambda zz:(0.,{}),q,0.,sphere,None)
    if a['secants']['near_orders']!=2 or abs(v[2]-.91)>1e-10 or max(abs(a['dscore']-.91))>1e-10:
        raise ArithmeticError(('near and ordinary unit-sphere contacts',v,a['dscore']))

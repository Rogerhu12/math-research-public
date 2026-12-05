"""Compare the same original donor marks across five physical spheres by two independent path upper bounds."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.spatial.distance import cdist
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

def coordinates(nr,na):
    a=np.linspace(0,1,nr);u=2*np.pi*np.arange(na)/na
    q,p=np.meshgrid(a,u,indexing='ij')
    return q.ravel(),p.ravel()

def ends(nr,na,step):
    k=np.arange(0,na,step)
    return np.r_[k,(nr-1)*na+k]

def mark_lower(y,n,r):
    D=y[None,:,:]-y[:,None,:]
    length=np.linalg.norm(D,axis=2);w=D/np.maximum(length[:,:,None],1e-13)
    alpha=np.arcsin(np.clip(abs(np.einsum('ijk,ik->ij',w,n)),0,1))
    beta=np.arcsin(np.clip(abs(np.einsum('ijk,jk->ij',w,n)),0,1))
    cost=r*(alpha-np.sin(alpha)+beta-np.sin(beta))
    # The real chord already pays both disjoint turning windows whenever this test holds.
    return length+np.where(length>=r*(alpha+beta)+2e-11,cost,0.)

def path(pred,i,j,ids):
    route=[int(ids[j])]
    while route[-1]!=int(ids[i]):
        v=int(pred[i,route[-1]])
        if v<0 or len(route)>len(pred[i]):return []
        route.append(v)
    return route[::-1]

def conditional(y,n,hard,ids,eta):
    # The compared labels are on the two original upper material circles. Lower-hemisphere
    # vertices are only extra physical curve witnesses. No cross-frame lower relabeling is used.
    N=len(y);reflection=np.array([1.,1.,-1.]);v=np.r_[y,y*reflection]
    r=max(np.linalg.norm(hard,axis=1).max(),np.linalg.norm(y,axis=1).max()-eta)/5
    allowance=np.full(2*N,eta);allowance[np.r_[ids,ids+N]]=0
    d=cdist(v,v)+allowance[:,None]+allowance[None,:]+2e-10
    live=(d<2*r)&(d>3e-10)
    row,col=np.where(live);length=2*r*np.arcsin(d[row,col]/(2*r))
    graph=csr_matrix((length,(row,col)),shape=d.shape)
    raw,pred=dijkstra(graph,indices=ids,return_predecessors=True)
    return raw[:,ids],pred,r

def price(eval_metric,x,u,a,b,ng):
    dx=x[b]-x[a];du=np.angle(np.exp(1j*(u[b]-u[a])));v=np.c_[dx,du];z,w=leggauss(ng)
    length=np.zeros(len(a))
    for zz,ww in zip((1+z)/2,w/2):
        for i in range(0,len(a),1200):
            sl=slice(i,i+1200);g=eval_metric(x[a[sl]]+zz*dx[sl],u[a[sl]]+zz*du[sl])
            length[sl]+=ww*np.sqrt(np.einsum('ni,nij,nj->n',v[sl],g,v[sl]))
    return length

def actual_reference(eval_metric,nr,na,ids):
    x,u=coordinates(nr,na);g=np.arange(nr*na).reshape(nr,na);edges=[]
    for dr,da in ((0,1),(1,-2),(1,-1),(1,0),(1,1),(1,2),(2,-1),(2,1)):
        a=g[:nr-dr];b=np.roll(g[dr:],-da,axis=1)
        edges.append((a.ravel(),b.ravel()))
    a=np.concatenate([t[0] for t in edges]);b=np.concatenate([t[1] for t in edges])
    c=price(eval_metric,x,u,a,b,3)
    E=csr_matrix((np.r_[c,c],(np.r_[a,b],np.r_[b,a])),shape=(len(x),len(x)))
    D,pred=dijkstra(E,indices=ids,return_predecessors=True)
    return D[:,ids],pred

def run(worlds,nr,na,steps,eta_values,metric):
    x,u=coordinates(nr,na);ids=ends(nr,na,steps)
    # Each callback returns the true positions and normals on this same set of material labels.
    sample=[fn(x,u) for fn,h in worlds]
    upper,pred=actual_reference(metric,nr,na,ids)
    output=[];arrays=dict(x=x,u=u,marks=ids,direct_upper=upper)
    for ei,eta in enumerate(eta_values):
        U=[];L=[];preds=[];radii=[]
        for i,((fn,hard),F) in enumerate(zip(worlds,sample)):
            D,p,r=conditional(F['X'],F['N'],hard,ids,eta)
            U.append(D);preds.append(p);radii.append(r);L.append(mark_lower(F['X'][ids],F['N'][ids],r))
        U,L=np.array(U),np.array(L);arrays[f'upper_{ei}']=U;arrays[f'lower_{ei}']=L
        for source in range(len(worlds)):
            for target in range(len(worlds)):
                if source==target:continue
                lower=L[target];upper0=U[source]
                ratio=np.divide(lower,upper0,out=np.zeros_like(lower),where=upper0>0)
                i,j=np.unravel_index(np.argmax(ratio),ratio.shape);q=ratio[i,j]**2
                route=path(preds[source],i,j,ids)
                output.append(dict(eta=eta,source=source,target=target,mark_indices=[int(i),int(j)],
                      conditional_upper=float(upper0[i,j]),hard_lower=float(lower[i,j]),
                      relative_error=(q-1)/(q+1),route=route,source_reach_lower=radii[source],target_reach_lower=radii[target]))
    # For a redesigned target with the same hard donors, the available diameter lower
    # bound may use only fixed hard points and their fixed physical antipodes.
    L=np.array([mark_lower(F['X'][ids],F['N'][ids],np.linalg.norm(hard,axis=1).max()/5)
                for F,(_,hard) in zip(sample,worlds)])
    ratio=np.divide(L[1:],upper[None,:,:],out=np.zeros_like(L[1:]),where=upper[None,:,:]>0)
    j,i,k=np.unravel_index(ratio.argmax(),ratio.shape);route=path(pred,i,k,ids);a,b=np.array(route[:-1]),np.array(route[1:])
    p=[price(metric,x,u,a,b,n).sum() for n in (6,12)] if len(a) else [0.,0.]
    direct=dict(source=0,target=int(j+1),marks=[int(i),int(k)],prices=p,hard_lower=float(L[j+1,i,k]),route=route,
                relative_error_first_metric=(L[j+1,i,k]/p[-1])**2-1 if p[-1] else 0.)
    return arrays,output,direct

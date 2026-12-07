"""All regular cells of a Wells body whose free sources have independent squared radii."""
import itertools
import subprocess
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree


def faces(parent):
    n=parent.shape[1]
    ij=np.array(list(itertools.combinations(range(n),n-1)))
    unique,inv=np.unique(parent[:,ij].reshape(-1,n-1),axis=0,return_inverse=True)
    return unique,inv.reshape(len(parent),n)


def write_sites(A,beta,R,path="weighted-sites.txt"):
    if not np.isfinite(beta).all() or beta.min()<=-R*R:
        raise ValueError("need finite positive squared site radii")
    np.savetxt(path,np.c_[A,beta],fmt="%.17g",header=f"{len(A)} {R:.17g}",comments="")


def circles(A,beta,ids):
    pts=A[ids];dif=pts[:,1:]-pts[:,:1];w=beta[ids]
    rhs=np.sum(dif*dif,axis=2)*.5-(w[:,1:]-w[:,:1])
    if ids.shape[1]==4:
        off=np.linalg.solve(dif,rhs[...,None])[...,0]
        bary=np.linalg.solve(dif.swapaxes(1,2),off[...,None])[...,0]
    elif ids.shape[1]==2:
        bary=rhs/np.sum(dif*dif,axis=2)
        off=(bary[...,None]*dif).sum(axis=1)
    else:
        gram=dif@dif.swapaxes(1,2)
        bary=np.linalg.solve(gram,rhs[...,None])[...,0]
        off=(bary[...,None]*dif).sum(axis=1)
    center=pts[:,0]+off
    power=np.sum(off**2,axis=1)-2*w[:,0]
    inside=(bary.min(axis=1)>=-1e-11)&(bary.sum(axis=1)<=1+1e-11)
    return center,power,inside


def all_cells(A,beta,R):
    write_sites(A,beta,R)
    subprocess.run(["./weighted","regular","weighted-sites.txt","weighted-tet.bin"],check=True)
    T=np.sort(np.fromfile("weighted-tet.bin",dtype=np.uint32).reshape(-1,4),axis=1)
    tri,mt=faces(T);edge,me=faces(tri);vert,mv=faces(edge)
    ids={0:vert,1:edge,2:tri,3:T};maps={1:mv,2:me,3:mt};v=vert.ravel()
    # Euclidean nearest neighbors after lifting sites into R⁴ are exactly weighted
    # power nearest neighbors of any (y,0). The common shift in all weights cancels.
    shift=2*float(beta.max())
    tree=cKDTree(np.c_[A,np.sqrt(np.maximum(0,shift-2*beta))])
    vals={0:dict(c=A[v],power=-2*beta[v],M=-2*beta[v])}
    for dim in (1,2,3):
        c,rho,ok=circles(A,beta,ids[dim])
        M=np.where(ok,rho,vals[dim-1]['M'][maps[dim]].max(axis=1))
        vals[dim]=dict(c=c,power=rho,M=M)
    vals[3]['lo']=vals[3]['power'].copy();vals[3]['hi']=vals[3]['power'].copy()
    hulltri=np.bincount(mt.ravel(),minlength=len(tri))==1
    for dim in (2,1,0):
        val=vals[dim];m=maps[dim+1];higher=vals[dim+1]
        lo=np.full(len(val['c']),np.inf);hi=-lo
        np.minimum.at(lo,m.ravel(),np.repeat(higher['lo'],m.shape[1]))
        np.maximum.at(hi,m.ravel(),np.repeat(higher['hi'],m.shape[1]))
        near=tree.query(np.c_[val['c'],np.zeros(len(val['c']))])[0]**2-shift
        gab=near>=val['power']-1e-10*np.maximum(1.,val['power'])
        val['lo']=np.where(gab,val['power'],lo);val['hi']=hi
        if dim==2:val['hi'][hulltri]=np.inf
    critical=[]
    for dim,row in vals.items():
        lower=np.maximum(row['lo'],4*R*R-row['M'])
        upper=np.minimum(row['hi'],4*R*R+2*beta[ids[dim]].max(axis=1))
        possible=np.flatnonzero(lower<=upper+1e-11)
        inds=possible[np.argsort(lower[possible])[:18]]
        critical.extend(dict(dim=dim,ids=ids[dim][i].tolist(),minimum_power=float(lower[i]),
                             power_lo=float(row['lo'][i]),modified_variance_max=float(row['M'][i]))
                        for i in inds)
    critical.sort(key=lambda z:z['minimum_power'])
    radius=np.sqrt(max(0.,(critical[0]['minimum_power']-2*R*R)/2))
    reach_level=2*R*R
    inc={d:vals[d]['lo']<=reach_level for d in vals}
    kept=np.flatnonzero(inc[0]);rank0=np.full(len(v),-1);rank0[kept]=np.arange(len(kept))
    links=rank0[mv[inc[1]]]
    if np.any(links<0):raise ArithmeticError("invalid power alpha edge")
    b0=connected_components(coo_matrix((np.ones(len(links)),(links[:,0],links[:,1])),shape=(len(kept),)*2),
                            directed=False,return_labels=False)
    excluded=np.flatnonzero(~inc[3]);outside=len(excluded);rank=np.full(len(T),-1,dtype=int)
    rank[excluded]=np.arange(outside)
    flat=mt[excluded].ravel();owners=np.repeat(rank[excluded],4)
    first=np.full(len(tri),outside,dtype=int);second=first.copy()
    order=np.argsort(flat,kind='stable');flat=flat[order];owners=owners[order]
    if len(flat):
        start=np.r_[True,flat[1:]!=flat[:-1]]
        first[flat[start]]=owners[start];second[flat[~start]]=owners[~start]
    free=~inc[2]
    dual=coo_matrix((np.ones(free.sum()),(first[free],second[free])),shape=(outside+1,)*2)
    b2=connected_components(dual,directed=False,return_labels=False)-1
    f=np.array([int(inc[i].sum()) for i in range(4)])
    b1=b0+b2-f@[1,-1,1,-1]
    return dict(radius=float(radius),top=[int(b0),int(b1),int(b2)],alpha_counts=f.tolist(),
                hidden=len(A)-len(v),tetrahedra=len(T),worst=critical[:24])

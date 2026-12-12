"""Find new endpoint triangles using the real sphere positions and both marked distance windows."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from scipy.linalg import null_space

import r940_recover_the_actual_material_shear_on_both_complete_marked_spherical_disks as disks


def surface_windows(model,t,n,r):
    out = [disks.physical(model,t,chunk) for chunk in np.array_split(n,(len(n)+799)//800)]
    x = np.concatenate([v[0] for v in out])
    J = np.concatenate([v[1] for v in out])
    N = np.cross(J[:,:,0],J[:,:,1])
    N /= np.linalg.norm(N,axis=1)[:,None]
    v = x[None,:,:]-x[:,None,:]
    c = np.linalg.norm(v,axis=2)
    proj = np.abs(np.einsum('ijc,ic->ij',v,N))/np.maximum(c,1e-15)
    alpha = np.arcsin(np.clip(proj,0.,1.))
    excess = np.where(c>=r*(alpha+alpha.T),r*(alpha+alpha.T-np.sin(alpha)-np.sin(alpha.T)),0.)
    edges = (c>2e-8)&(c<1.88*r)
    i,j = np.nonzero(edges)
    links = csr_matrix((2*r*np.arcsin(c[i,j]/(2*r)),(i,j)),shape=c.shape)
    upper = dijkstra(links,directed=False)
    if not np.isfinite(upper).all():
        raise ValueError('endpoint distance search graph is disconnected')
    return x,c,c+excess,upper


def centered_covariance(x,w):
    B = null_space(np.sqrt(w).reshape(1,-1))*np.sqrt(w)[:,None]
    mat = x.transpose(0,2,1)@B
    C = mat.transpose(0,2,1)@mat
    return C


def bank(rng,n,count,old_index):
    indices = rng.integers(0,n,size=(count,3))
    indices = indices[(indices[:,0]!=indices[:,1])&(indices[:,2]!=indices[:,1])&(indices[:,2]!=indices[:,0])]
    return np.unique(np.vstack([old_index,indices]),axis=0)


def rows(m,idx):
    return np.stack([m[idx[:,0],idx[:,1]],m[idx[:,0],idx[:,2]],m[idx[:,1],idx[:,2]]],axis=1)


def choose(model,sparse,cfg):
    old = disks.old
    protected = old.lat.unit(sparse['material'])
    grid = old.lat.loop.joint.sphere(cfg['triangle_level'])[0]
    # Remove any duplicate of the three exact parental directions from the auxiliary grid.
    near = cKDTree(protected).query(grid)[0]
    n = np.vstack([protected,grid[near>1e-7]])
    rng = np.random.default_rng(120127)
    data = [surface_windows(model,t,n,.70997645) for t in [0.,1.]]
    tri = [bank(rng,len(n),cfg['triangle_count'],np.arange(3)) for _ in data]
    lower = [rows(q[2],k) for q,k in zip(data,tri)]
    upper = [rows(q[3],k) for q,k in zip(data,tri)]
    tree = cKDTree(upper[1])
    weights = [np.array([1/3]*3),np.asarray(sparse['weights'][0]).copy(),
               np.array([.45,.45,.1]),np.array([.49,.49,.02]),np.array([.45,.1,.45])]
    best = [-np.inf,None]
    shortlist = []
    for w in weights:
        w = w/w.sum()
        C = [centered_covariance(q[0][k],w) for q,k in zip(data,tri)]
        T = [a.trace(axis1=1,axis2=2) for a in C]
        det = [np.maximum(0.,np.linalg.det(a)) for a in C]
        for start in range(0,len(tri[0]),480):
            ii = np.arange(start,min(start+480,len(tri[0])))
            jj = tree.query(upper[0][ii],k=cfg['triangle_neighbors'])[1]
            common_width = np.min(np.minimum(upper[0][ii,None,:],upper[1][jj])-
                                  np.maximum(lower[0][ii,None,:],lower[1][jj]),axis=2)
            trace = np.einsum('nik,njki->nj',C[0][ii],C[1][jj])
            sv = np.sqrt(np.maximum(0.,trace+2*np.sqrt(det[0][ii,None]*det[1][jj])))
            sign = np.sqrt(np.maximum(0.,T[0][ii,None]+T[1][jj]-2*sv))
            # The finite graph supplies actual upper routes. Similar upper route lengths are a
            # search preference, while overlapping certified lower/upper bounds are only necessary.
            diff = np.max(np.abs(upper[0][ii,None,:]-upper[1][jj]),axis=2)
            score = np.where(common_width>.01,sign-.075*diff,-np.inf)
            a,b = np.unravel_index(np.argmax(score),score.shape)
            if score[a,b]>best[0]:
                j = jj[a,b]; i = ii[a]
                chosen = [tri[0][i].copy(),tri[1][j].copy(),w.copy(),sign[a,b],common_width[a,b],diff[a,b]]
                best = [score[a,b],chosen]
                shortlist.append([score[a,b],sign[a,b],common_width[a,b],diff[a,b],*tri[0][i],*tri[1][j],*w])
    if best[1] is None:
        raise ValueError('no feasible triple in the finite window search')
    i,j,w,sign,width,err = best[1]
    print('BOTH TRUE ENDPOINT TRIANGLES RELEASED',i,j,w,sign,'required',2.12992938,
          'window width',width,'route mismatch',err,
          'endpoint Euclidean',rows(data[0][1],i[None,:]),rows(data[1][1],j[None,:]),flush=True)
    return n[i],n[j],np.stack([w,w]),np.array(shortlist),n



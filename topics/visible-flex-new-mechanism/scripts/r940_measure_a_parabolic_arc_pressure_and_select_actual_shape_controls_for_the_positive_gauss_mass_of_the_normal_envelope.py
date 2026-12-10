"""Physical curvature-mass directions on the parallel centers of the post-window world."""
import numpy as np
from parallel_envelope import Center, bump


def grid(shape, shift=.347):
    u, v = np.meshgrid((np.arange(shape[0])+shift)/shape[0],
                       (np.arange(shape[1])+shift)/shape[1], indexing="ij")
    return np.column_stack((u.ravel(), v.ravel()))


def gauss_density(n, dn):
    return np.einsum("pi,pi->p", n, np.cross(dn[:, 0], dn[:, 1]))


def boundary_segments(q, values, shape):
    """Straight trial arcs from the positive polygon in each oriented material triangle."""
    n, m = shape
    z = values.reshape(n, m)
    sides = np.array([[0., 0.], [1/n, 0.], [1/n, 1/m], [0., 1/m]])
    fields = [z, np.roll(z,-1,axis=0), np.roll(np.roll(z,-1,axis=0),-1,axis=1),
              np.roll(z,-1,axis=1)]
    midpoints, vectors = [], []
    for tri in ((0,1,2),(0,2,3)):
        a = np.stack([fields[j].ravel() for j in tri], axis=1)
        keep = (a.min(axis=1)<0) & (a.max(axis=1)>0)
        ids = np.flatnonzero(keep)
        if not len(ids):
            continue
        pos = a[ids]>=0
        exit_edge = np.argmax(pos & ~np.roll(pos,-1,axis=1), axis=1)
        enter_edge = np.argmax(~pos & np.roll(pos,-1,axis=1), axis=1)
        def cross(edge):
            k = np.asarray(tri)[edge]; l = np.asarray(tri)[(edge+1)%3]
            h = a[ids,edge]/(a[ids,edge]-a[ids,(edge+1)%3])
            return sides[k]+h[:,None]*(sides[l]-sides[k])
        x, y = cross(exit_edge), cross(enter_edge)
        d = y-x
        good = np.linalg.norm(d,axis=1)>1e-14
        midpoints.extend((q[ids][good]+.5*(x+y)[good])%1)
        vectors.extend(d[good])
    return np.asarray(midpoints).reshape(-1,2), np.asarray(vectors).reshape(-1,2)


def edge_response(parent, t, b, terms, shape):
    q = grid(shape); _, _, n, dn = parent.query(t,q)
    density = gauss_density(n,dn)
    mid, vector = boundary_segments(q, density, shape)
    if not len(mid):
        return np.zeros(len(terms)), [0, 0.]
    C = Center(*parent.query(t,mid),b)
    normal_tangent = np.einsum("pi,pia->pa",vector,C.N)
    adjoint = np.cross(normal_tangent,C.n)
    direction = []
    for entry in terms:
        h, grad, hes = bump(C.X,*entry)
        nu = C.response(h,grad,hes)[2]
        direction.append(np.einsum("pi,pi->",nu,adjoint))
    return np.asarray(direction), [len(mid),float(np.linalg.norm(adjoint,axis=1).sum())]


def actual_sites(parent, b, known):
    shape=(37,43);q=grid(shape);records=[]
    for t in parent.ts[[0, 23, 140, 164, 192, 230, 292, 328, -1]]:
        F,T,n,N=parent.query(t,q);area=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
        K=gauss_density(n,N)/area;kr=K.reshape(shape)
        partial=np.column_stack([((np.roll(kr,-1,axis=i)-np.roll(kr,1,axis=i))*(k/2)).ravel()
                                  for i,k in enumerate(shape)])
        L=np.linalg.cholesky(T@T.swapaxes(-1,-2));E=np.linalg.solve(L,T)
        S=-np.linalg.solve(L,N)@E.swapaxes(-1,-2)
        ev,V=np.linalg.eigh(.5*(S+S.swapaxes(-1,-2)))
        i=np.argmin(np.abs(ev),axis=1);j=np.arange(len(i))
        weak=V[j,:,i];normal_deriv=np.linalg.solve(L,partial[:,:,None])[:,:,0]
        trans=np.abs(np.einsum("pi,pi->p",weak,normal_deriv))/(.01+np.linalg.norm(normal_deriv,axis=1))
        # Near a regular parabolic arc the true pressure is proportional to k_strong * trans^2.
        rank=np.abs(ev[j,1-i])*trans**2/(1+(ev[j,i]/.18)**2)
        for k in np.argsort(rank)[-45:]:
            if abs(ev[k,i[k]])<.22 and abs(ev[k,1-i[k]])>.45:
                records.append((float(rank[k]),F[k]-b*n[k],weak[k]@E[k]))
    chosen=[];terms=[];zeros=np.zeros((3,3)).tolist()
    for score,x,v in sorted(records,key=lambda a:-a[0]):
        if all(np.linalg.norm(x-c)>.30 for c in chosen):
            center=np.rint(x*256)/256;chosen.append(center)
            for width in (.21,.33):
                z=np.rint(v*256)/256;z/=np.linalg.norm(z)
                terms.append((center.tolist(),width,z.tolist(),zeros,0))
        if len(chosen)>=8:break
    return list(known)+terms

"""Physical polynomial displacements centered on actual principal directions and ordered contacts."""
import numpy as np
from scipy.sparse import csr_matrix, vstack
import r938_localize_the_true_spatial_normal_loads_of_annular_boundary_energies_and_build_compact_cartesian_bends as local
import r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface as maps
import r938_fit_three_global_cylindrical_displacements_and_both_material_maps_to_actual_bending_and_contact_of_the_lowered_polar_surface as ring


def unit(v):
    length=np.linalg.norm(v,axis=-1,keepdims=True)
    if np.any(length<1e-12):raise ValueError('A selected spatial direction vanished')
    return v/length


def geometry(W):
    tang=W[1:3].transpose(1,0,2)
    N=unit(np.cross(tang[:,1],tang[:,0]))
    ell,m,n=-np.einsum('nc,knc->kn',N,W[3:])
    II=np.stack((ell,m,m,n),axis=1).reshape(-1,2,2)
    inv=np.linalg.inv(np.linalg.cholesky(tang@tang.transpose(0,2,1)))
    k,V=np.linalg.eigh(inv@II@inv.transpose(0,2,1))
    directions=np.einsum('nij,njc->nic',V.transpose(0,2,1)@inv,tang)
    return N,k,directions


def pick(layouts,clock,hard,r,hard_end,counts,widths):
    reflections=np.array([np.diag((i,j,1.)) for i in (-1.,1.) for j in (-1.,1.)])
    candidates=[[] for _ in range(6)]
    flip=np.array([1.,1.,-1.])
    for W,q in layouts:
        N,k,direction=geometry(W)
        _,(T,e,V)=maps.metric_read(W,clock,q)
        physical=unit(np.einsum('nki,nkc->nic',V,T))
        free=(q>hard_end+.003)&(q<.996)&(W[0,:,2]>.502)
        for idx,(order,which) in enumerate(((1,0),(1,1),(2,0),(2,1))):
            val=(abs(np.log(e[:,which])) if order==1 else abs(k[:,which]))
            act=np.where(free,val,-1.)
            for i in ring.diverse(act,W,800):
                if not free[i]:continue
                v=physical[i,which] if order==1 else direction[i,which]
                out=v if order==1 else N[i]
                candidates[idx].append((val[i],W[0,i],v,out))
        for hit in ring.contacts(W,N,hard,r,110):
            for source,target,score,ray in zip(hit['i'],hit['j'],hit['depth'],hit['ray']):
                if score<=0:continue
                for id0,sg in ((source,-1.),(target,1.)):
                    i=id0%hit['base']
                    if i>=len(q) or not free[i]:continue
                    v=sg*ray*(flip if id0>=hit['base'] else 1.)
                    candidates[4].append((score,W[0,i],v,v))
                    if id0==source:
                        tangent=v-np.dot(v,N[i])*N[i]
                        magnitude=np.linalg.norm(tangent)
                        if magnitude>1e-4:
                            # This tilts the true source normal while fixing the position and first fundamental form there.
                            candidates[5].append((score*magnitude,W[0,i],tangent/magnitude,N[i]))
    centers=[];vectors=[];directions=[];radii=[];orders=[];types=[]
    for group,pool in enumerate(candidates):
        old=len(orders)
        for score,center,vec,direction in sorted(pool,key=lambda p:-p[0]):
            width=widths[group][(len(orders)-old)%len(widths[group])]
            copies=reflections@center
            if len(centers)>old and np.min(np.linalg.norm(np.asarray(centers[old:])[:,None,:]-copies[None,:,:],axis=2))<.67*width:continue
            centers.append(center.copy());vectors.append(vec.copy());directions.append(direction.copy())
            radii.append(width);orders.append((1,1,2,2,0,1)[group]);types.append(group)
            if len(orders)-old>=counts[group]:break
    if not orders:raise ValueError('All physical witness centers lie in the hard collars')
    return dict(centers=np.asarray(centers),vectors=np.asarray(vectors),directions=np.asarray(directions),
                radii=np.asarray(radii),orders=np.asarray(orders),groups=np.asarray(types),reflections=reflections)


def columns(W,q,hard_end,definition):
    """At a single isolated copy, the order-two term has zero value and gradient at its center."""
    D=np.zeros((len(q),6,3,len(definition['orders'])))
    gate=local.polar_gate(W,q,hard_end)
    for col,(center,axis,direction,r,order) in enumerate(zip(*(definition[k] for k in ('centers','vectors','directions','radii','orders')))):
        for R in definition['reflections']:
            v=R@axis
            d=W[0]-R@center
            inside=np.sum(d*d,axis=1)<r**2
            if not inside.any():continue
            X=d[inside];T,U,TT,TU,UU=W[1:,inside]
            dot=lambda a,b:np.einsum('nc,nc->n',a,b)
            a=1-dot(X,X)/r**2;ax=-2*dot(X,T)/r**2;au=-2*dot(X,U)/r**2
            axx=-2*(dot(T,T)+dot(X,TT))/r**2;axu=-2*(dot(T,U)+dot(X,TU))/r**2
            auu=-2*(dot(U,U)+dot(X,UU))/r**2
            f=4*a**3;g=12*a**2
            B=np.stack((a**4,f*ax,f*au,f*axx+g*ax**2,f*axu+g*ax*au,f*auu+g*au**2))
            if order:
                linear=np.stack([Y@v for Y in (X,T,U,TT,TU,UU)])
                polynomial=linear if order==1 else .5*local.product(linear,linear)
                B=local.product(B,polynomial)
            B=local.product(B,gate[:,inside])
            D[inside,:,:,col]+=B.T[:,:,None]*(R@direction)
    return D/len(definition['reflections'])


class CartesianBank:
    def __init__(self,W,q,hard_end,definition):
        self.W=W;self.n=len(q);self.size=len(definition['orders']);parts=[]
        for j in range(0,len(q),640):
            sl=slice(j,j+640)
            D=columns(W[:,sl],q[sl],hard_end,definition)
            parts.append(csr_matrix(D.reshape(-1,self.size)))
        self.matrix=vstack(parts,format='csr')

    def apply(self,c):
        return self.W+(self.matrix@c).reshape(self.n,6,3).transpose(1,0,2)

    def directions_at(self,ids):
        ids=np.asarray(ids,dtype=int)
        rows=(18*ids[:,None]+np.arange(18)).ravel()
        return self.matrix[rows].toarray().reshape(len(ids),6,3,self.size).transpose(1,0,2,3)

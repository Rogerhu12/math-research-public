"""P1 and Crouzeix--Raviart eigenvalue comparison for a closed projected two-dimensional surface."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh


def assemble(vertices,faces,distortion,min_jac,max_jac):
    """K, J_min, J_max are upper/lower pointwise projection bounds on each complete face."""
    vertices=np.asarray(vertices);faces=np.asarray(faces,dtype=np.int64);p=vertices[faces]
    edge=np.stack((p[:,1]-p[:,0],p[:,2]-p[:,0]),axis=1);gram=edge@edge.transpose(0,2,1)
    area=np.sqrt(np.linalg.det(gram))/2
    if not np.all(area>0):raise ValueError('Singular affine triangle')
    hat=np.array([[-1.,-1.],[1.,0.],[0.,1.]])
    G=area[:,None,None]*(hat@np.linalg.inv(gram)@hat.T)
    P=area[:,None,None]*(np.ones((3,3))+np.eye(3))/12
    E=np.sort(np.stack((faces[:,[1,2]],faces[:,[2,0]],faces[:,[0,1]]),axis=1),axis=2)
    edges,ids,counts=np.unique(E.reshape(-1,2),axis=0,return_inverse=True,return_counts=True)
    if not np.all(counts==2):raise ValueError('Every unoriented edge must belong to two triangles')
    uses=np.unique(faces)
    if not np.array_equal(uses,np.arange(len(vertices))):raise ValueError('The vertex set contains an unused index')
    cedges=ids.reshape(-1,3)
    def matrix(nodes,Q):
        row=np.broadcast_to(nodes[:,:,None],Q.shape);col=np.broadcast_to(nodes[:,None,:],Q.shape)
        return sparse.coo_matrix((Q.ravel(),(row.ravel(),col.ravel())),shape=(int(nodes.max()+1),)*2).tocsc()
    dist,jlo,jhi=np.broadcast_arrays(np.asarray(distortion)+np.zeros_like(area),min_jac,max_jac)
    if np.min(dist)<1 or np.min(jlo)<=0 or np.any(jhi<jlo):raise ValueError('Inconsistent local metric bounds')
    KC=matrix(cedges,4*G/dist[:,None,None]);m=np.bincount(cedges.ravel(),weights=np.repeat(area*jhi/3,3))
    MC=sparse.diags(m).tocsc();KP=matrix(faces,G*dist[:,None,None]);MP=matrix(faces,P*jlo[:,None,None])
    h2=np.linalg.norm(p-p[:,[1,2,0]],axis=2).max(axis=1)**2
    return (KC,MC),(KP,MP),float((h2*dist*jhi).max()),edges


def band(vertices,faces,distortion,min_jac,max_jac,count):
    cr,p1,h2b,edges=assemble(vertices,faces,distortion,min_jac,max_jac)
    def first(pair):
        K,M=pair
        values,vectors=eigsh(K,k=count,M=M,sigma=-.1,which='LM',tol=2e-12,
                             v0=np.cos(np.arange(K.shape[0])*np.sqrt(2.))+np.sin(np.arange(K.shape[0])*np.sqrt(3.)))
        ix=np.argsort(values);v=values[ix];V=vectors[:,ix]
        residual=np.linalg.norm(K@V-(M@V)*v,axis=0)
        return v,V,residual
    lo,X,e=first(cr);up,Y,f=first(p1)
    c2=(1/np.pi**2+1/48)*h2b;coarse=(49/48)*h2b
    return dict(lower=lo/(1+c2*lo),upper=up,raw_cr=lo,raw_p1=up,cr_vectors=X,p1_vectors=Y,
                cr_residual=e,p1_residual=f,cr_constant_squared=c2,self_contained_lower=lo/(1+coarse*lo),edges=edges,
                finite_eigenvalue_inertia_certified=False)

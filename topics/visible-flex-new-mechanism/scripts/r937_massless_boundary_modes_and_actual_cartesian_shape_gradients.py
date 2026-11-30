"""Boundary harmonic responses and Cartesian shape gradients on the actual R937 spatial annulus."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from r937_alternate_genuine_two_dimensional_registration_and_cartesian_shape_at_the_original_metric import space_jac
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN,mesh


def rule(nr,na,offset):
    extra=np.linspace(LEFT,RIGHT,nr+1)
    if offset:
        extra[1:-1]+=offset*SPAN/nr
    tagged=sorted({LEFT,RIGHT,*[float(t) for t in mesh() if LEFT<float(t)<RIGHT]})
    # The conforming trial space need not carry two nearly identical radial nodes.
    # A strict integration pass must still split at every actual source break.
    candidates=np.unique(np.r_[tagged,extra])
    chosen=[LEFT]
    for x in candidates[1:-1]:
        if x-chosen[-1]>1.e-8 and RIGHT-x>1.e-8:chosen.append(x)
    r=np.asarray(chosen+[RIGHT]);a=np.arange(na)*2*np.pi/na
    ind=[];vertices=[];grads=[];areas=[]
    for i in range(len(r)-1):
        for j in range(na):
            k=(j+1)%na;p=a[j];q=p+2*np.pi/na
            p0=[r[i],p];p1=[r[i+1],p];p2=[r[i+1],q];p3=[r[i],q]
            for ids,v in (([i*na+j,(i+1)*na+j,(i+1)*na+k],[p0,p1,p2]),
                          ([i*na+j,(i+1)*na+k,i*na+k],[p0,p2,p3])):
                # Explicit local differences avoid forming a badly scaled affine
                # Vandermonde matrix near adjacent hard/source cuts.
                tri=np.array(v);edge=tri[1:]-tri[0];det=np.linalg.det(edge)
                if det<=0:raise ArithmeticError('triangle orientation lost')
                a12=np.linalg.solve(edge,np.eye(2)).T
                grads.append(np.vstack((-a12.sum(axis=0),a12)));ind.append(ids);vertices.append(tri);areas.append(det/2)
    return r,a,np.asarray(ind),np.asarray(vertices),np.asarray(grads),np.asarray(areas)


def boundary(t,p,modes):
    # The smooth lift is exact on both registered rims, including between FE nodes.
    y=(t-LEFT)/SPAN;out=[np.column_stack((np.full_like(p,1/SPAN),np.zeros_like(p)))]
    labels=[('constant','outer',0)]
    for n in range(1,modes+1):
        for side in ('inner','outer'):
            w=y if side=='outer' else 1-y
            s=1. if side=='outer' else -1.
            for name,value,deriv in (('cos',np.cos(n*p),-n*np.sin(n*p)),('sin',np.sin(n*p),n*np.cos(n*p))):
                labels.append((name,side,n))
                out.append(np.column_stack((s*value/SPAN,w*deriv)))
    return np.stack(out,axis=-1),labels


def coefficients(S,points,weights,shape=False):
    t,p=points.T
    jets=S.field(t,p);T=jets[:,1:3]
    h=T@T.swapaxes(1,2);area=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    if np.any(area<=0) or not np.isfinite(h).all():raise ArithmeticError('singular finite metric')
    inv=np.linalg.inv(h);A=area[:,None,None]*inv
    if not shape:return A
    J=space_jac(S,t,p,T)
    dt=np.einsum('nij,nijk->nk',inv,J,optimize=True)
    dA=.5*A[:,:,:,None]*dt[:,None,None,:]-np.einsum('nij,njlk,nlp->nipk',A,J,inv,optimize=True)
    return A,dA


def weak(S,nr,na,offset,modes=2,gradient=False):
    r,a,ids,verts,grad,area=rule(nr,na,offset)
    bary=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
    points=np.einsum('bj,njd->nbd',bary,verts).reshape(-1,2)
    w=np.repeat(area/3,3);idx=np.repeat(ids,3,axis=0);phi=np.repeat(grad,3,axis=0)
    m=len(points);nn=len(r)*len(a)
    A=np.concatenate([coefficients(S,points[j:j+128],w[j:j+128]) for j in range(0,m,128)])
    lift,labels=boundary(*points.T,modes);dim=lift.shape[2]
    loc=np.einsum('nki,nij,nlj,n->nkl',phi,A,phi,w,optimize=True)
    row=np.broadcast_to(idx[:,:,None],loc.shape).ravel();col=np.broadcast_to(idx[:,None,:],loc.shape).ravel()
    K=coo_matrix((loc.ravel(),(row,col)),shape=(nn,nn)).tocsc()
    free=np.arange(na,nn-na);extra=np.arange(1,nn)
    rhs=np.zeros((nn,dim))
    fv=-np.einsum('nki,nij,njq,n->nkq',phi,A,lift,w,optimize=True)
    np.add.at(rhs,idx.reshape(-1),fv.reshape(-1,dim))
    U=np.zeros((nn,dim));U[free]=splu(K[free][:,free]).solve(rhs[free])
    F=lift+np.einsum('nki,nkq->niq',phi,U[idx],optimize=True)
    E=np.einsum('niq,nij,njf,n->qf',F,A,F,w,optimize=True)
    # Curl of any nodal continuous periodic P1 function plus c*phi/(2pi)
    # has matching conormal components and exact zero divergence as a distribution.
    # det A=1 makes R^T A^{-1} R=A; fix one potential node to remove constants.
    R=np.array([[0.,1.],[-1.,0.]])
    mon=np.array([0.,1/(2*np.pi)])
    coupling=np.einsum('nki,nij,j,n->nk',phi,A,mon,w,optimize=True)
    bvec=np.zeros(nn);np.add.at(bvec,idx.reshape(-1),coupling.ravel())
    total=float(np.einsum('i,nij,j,n->',mon,A,mon,w,optimize=True))
    from scipy.sparse import bmat,csc_matrix
    mat=bmat([[K[extra][:,extra],csc_matrix(bvec[extra,None])],
              [csc_matrix(bvec[None,extra]),csc_matrix([[total]])]],format='csc')
    cross=np.einsum('nki,ji,njq,n->nkq',phi,R,F,w,optimize=True)
    right=np.zeros((nn,dim));np.add.at(right,idx.reshape(-1),cross.reshape(-1,dim))
    last=np.einsum('i,ji,njq,n->q',mon,R,F,w,optimize=True)
    coef=splu(mat).solve(np.vstack((right[extra],last)))
    W=np.zeros((nn,dim));W[extra]=coef[:-1]
    pw=np.einsum('nki,nkq->niq',phi,W[idx])+mon[None,:,None]*coef[-1][None,None,:]
    flux=np.einsum('ij,njq->niq',R,pw,optimize=True)
    defect=A@F-flux
    gap=np.einsum('niq,nij,njf,n->qf',defect,np.linalg.inv(A),defect,w,optimize=True)
    tests=[]
    for i,li in enumerate(labels):
        for j,lj in enumerate(labels[:i]):
            if li[2]==lj[2] and not (li[1]==lj[1] and li[0]!=lj[0]):continue
            norm=np.sqrt(E[i,i]*E[j,j])
            e=abs(E[i,j])/norm
            residual=np.sqrt(max(0.,gap[i,i]*gap[j,j]))
            tests.append(dict(i=i,j=j,weights=[li,lj],correlation=float(e),
                              signed=float(E[i,j]/norm),residual=float(residual/norm),
                              estimated_lower=float(max(0.,e-residual/norm))))
    tests.sort(key=lambda x:-x['correlation'])
    details=dict(trials=labels,shape=S.q.shape,radial_nodes=r.tolist(),angles=na,offset=offset,
                 energies=E.tolist(),reconstruction_gap=gap.tolist(),tests=tests,
                 exact_quadrature_verified=False,stationary_discrete_solutions=True)
    if not gradient:return details,dict(r=r,theta=a,primal=U,conjugate=W,winding=coef[-1])
    chosen=tests[:min(18,len(tests))]
    d=np.zeros((len(chosen),S.q.size))
    for lo in range(0,m,64):
        sl=slice(lo,lo+64)
        _,dA=coefficients(S,points[sl],w[sl],True)
        # The Galerkin equations make the coefficient derivative of the signed
        # optimum cross energy vanish. All spatial metric derivatives remain.
        for k,z in enumerate(chosen):
            i,j=z['i'],z['j'];a1=F[sl,:,i];b1=F[sl,:,j]
            bil=lambda x,y:np.einsum('ni,nijl,nj,n->l',x,dA,y,w[sl],optimize=True)
            denom=np.sqrt(E[i,i]*E[j,j]);corr=E[i,j]/denom
            d[k]+=(bil(a1,b1)/denom-.5*corr*(bil(a1,a1)/E[i,i]+bil(b1,b1)/E[j,j]))
    return details,dict(r=r,theta=a,primal=U,conjugate=W,winding=coef[-1],selected=np.array([[x['i'],x['j']] for x in chosen]),jac=d)

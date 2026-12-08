"""Bounded, globally invertible quadratic world displacements of the whole torus."""
import numpy as np


class Quadratic:
    def __init__(self,base,knots,Q,centers,basis,R=4.):
        self.base=base;self.knots=np.asarray(knots);self.Q=np.asarray(Q)
        self.centers=np.asarray(centers);self.basis=basis;self.R=R
        if 2*R*np.linalg.norm(self.Q.reshape(len(Q),-1),axis=1).max()>=.95:
            raise ValueError('ambient deformation lacks its whole-space Lipschitz margin')

    def six(self,t,x):
        W=self.base.six(t,x)
        b=self.basis(self.knots,np.array([t]))[0]
        o=b@self.centers;Q=np.einsum('k,kabd->abd',b,self.Q)
        z=W[:,0]-o;T=W[:,1:3]
        g=1/(1+np.einsum('pa,pa->p',z,z)/(self.R**2))
        ri=2*np.einsum('pa,pia->pi',z,T)/self.R**2
        v=np.einsum('pa,pb,abd->pd',z,z,Q,optimize=True)
        vi=2*np.einsum('pa,pib,abd->pid',z,T,Q,optimize=True)
        out=W.copy();out[:,0]+=g[:,None]*v
        out[:,1:3]+=g[:,None,None]*vi-(g*g)[:,None,None]*ri[:,:,None]*v[:,None]
        for k,(i,j) in enumerate([(0,0),(0,1),(1,1)]):
            U=W[:,3+k]
            rij=2*(np.sum(T[:,i]*T[:,j],axis=1)+np.sum(z*U,axis=1))/self.R**2
            vij=2*(np.einsum('pa,pb,abd->pd',z,U,Q,optimize=True)
                  +np.einsum('pa,pb,abd->pd',T[:,i],T[:,j],Q,optimize=True))
            out[:,3+k]+=g[:,None]*vij-(g*g)[:,None]*(ri[:,i,None]*vi[:,j]+ri[:,j,None]*vi[:,i]+rij[:,None]*v)+(2*g**3*ri[:,i]*ri[:,j])[:,None]*v
        return out


def controls(T,Y,B,t,knots,centers,basis,R=4.):
    projections=[]
    for j in range(len(t)):
        o=basis(knots,np.array([t[j]]))[0]@centers
        z=Y[j]-o
        g=1/(1+np.sum(z*z,axis=1)/R**2)
        # Differentiate the *whole tapered* quadratic displacement of tangents.
        zt=np.einsum('na,nib->niab',z,T[j])
        dz=2*np.einsum('na,nia->ni',z,T[j])/R**2
        K=g[:,None,None,None]*(zt+zt.swapaxes(-1,-2))-np.einsum('n,ni,na,nb->niab',g*g,dz,z,z)
        projections.append(np.einsum('nid,niab->abd',B[j],K,optimize=True))
    ww=np.asarray(projections)
    # Remove the three tensors whose quadratic numerator is a projective
    # infinitesimal, leaving independent shape-changing modes.
    eye=np.eye(3)
    V=np.stack([.5*(np.einsum('a,bd->abd',u,eye)+np.einsum('b,ad->abd',u,eye)) for u in eye]).reshape(3,-1)
    Q=ww.reshape(len(t),-1)
    projector=V.T@np.linalg.solve(V@V.T,V)
    rem=Q-Q@projector
    smooth=np.exp(-((t[:,None]-knots[None,:])/(.14*knots[-1]))**2)
    chosen=-(smooth.T@rem)
    chosen/=max(1e-30,np.linalg.norm(chosen,axis=1).max())
    return chosen.reshape(-1,3,3,3),dict(total_work=float(np.linalg.norm(Q)),
        remaining_nonprojective_work=float(np.linalg.norm(rem)),
        residual_projective_component=float(abs(rem@V.T).max()))


def curvature_signs(W0,W1,x):
    def Kg(W):
        T=W[:,1:3];N=np.cross(T[:,0],T[:,1]);den=np.sum(N*N,axis=1)
        h=np.einsum('pjd,pd->pj',W[:,3:],N)
        return (h[:,0]*h[:,2]-h[:,1]**2)/den**2
    a,b=Kg(W0),Kg(W1);ids=np.where(a*b<0)[0]
    if not len(ids):return dict(opposite=0)
    j=ids[np.argmax(np.minimum(abs(a[ids]),abs(b[ids])))]
    return dict(opposite=int(len(ids)),strict_margin=float(min(abs(a[j]),abs(b[j]))),
        material=x[j].tolist(),initial=float(a[j]),terminal=float(b[j]))

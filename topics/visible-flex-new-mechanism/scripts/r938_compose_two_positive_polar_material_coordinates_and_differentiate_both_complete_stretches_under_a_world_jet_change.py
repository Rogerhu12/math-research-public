"""Two oriented triangular material changes, their full physical chain and both principal strain variations."""
import numpy as np
from scipy.interpolate import BSpline
import r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface as maps
import r938_correct_a_whole_polar_material_foliation_and_certify_the_gauss_curvature_of_its_reciprocal_radius as fol


class Coordinates:
    def __init__(self,basis,c):
        self.basis=basis
        self.coeff=np.split(c,[basis.count[0]])
        self.spl=[]
        for x in self.coeff:
            blocks=basis.B.c@x.reshape(basis.rad,-1)
            self.spl.append(BSpline(basis.B.t,blocks,5,extrapolate=False))

    def partial(self,r,u,axis):
        freq=self.basis.freq[axis]
        wave=(np.cos,np.sin)[axis]
        radial=[np.nan_to_num(self.spl[axis](r,nu)) for nu in range(3)]
        angles=[wave(u[:,None]*freq+nu*np.pi/2)*freq**nu for nu in range(3)]
        pairs=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        return np.stack([np.einsum('ij,ij->i',radial[i],angles[j]) for i,j in pairs])

    def jets(self,q,a,variations=False):
        qi,ai=fol.identity(q,a)
        Q=qi+self.partial(q,a,0)
        angular=ai+self.partial(Q[0],a,1)
        A=maps.compose(angular,Q,ai)
        if not variations:return Q,A
        rq=self.basis.design(q,a,0)
        az=self.basis.design(Q[0],a,1)
        nr,na=self.basis.count
        dQ=np.zeros((3,len(q),nr+na));dA=np.zeros_like(dQ)
        dQ[:,:,:nr]=rq[:3]
        dA[0,:,:nr]=angular[1,:,None]*rq[0]
        dA[0,:,nr:]=az[0]
        for i in (1,2):
            dA[i,:,:nr]=angular[1,:,None]*rq[i]+(angular[3]*Q[i]+angular[4]*ai[i])[:,None]*rq[0]
            dA[i,:,nr:]=az[1]*Q[i,:,None]+az[2]*ai[i,:,None]
        return Q,A,dQ,dA

    def lower_derivatives(self):
        return fol.bounds_on_orientation(self.basis,*self.coeff)


def gram_rows(Z,clock,Q,A,dQ,dA,D):
    """The physical and material coordinates have separate coefficient blocks and the radius/lapse are fixed."""
    _,(T,e,V)=maps.metric_read(Z,clock,Q[0])
    P,l,pl,ll=clock.first(Q[0])
    scales=np.column_stack((l,P));logs=np.column_stack((ll,pl))
    Jinv=np.linalg.inv(np.stack((Q[1:3].T,A[1:3].T),axis=-1))
    prim=np.einsum('nij,jnck->nick',Jinv,D[1:3])/scales[:,:,None,None]
    labels=-np.einsum('nij,jnk,nc->nick',Jinv,dQ[1:3],Z[1])
    labels-=np.einsum('nij,jnk,nc->nick',Jinv,dA[1:3],Z[2])
    labels=labels/scales[:,:,None,None]-logs[:,:,None,None]*T[:,:,:,None]*dQ[0,:,None,None,:]
    both=np.concatenate((prim,labels),axis=-1)
    rows=[]
    for j in range(2):
        ray=V[:,:,j]
        cart=np.einsum('ni,nic->nc',ray,T)
        grad=2*np.einsum('ni,nc,nick->nk',ray,cart,both)/e[:,j,None]
        rows.append((np.log(e[:,j]),grad))
    return rows

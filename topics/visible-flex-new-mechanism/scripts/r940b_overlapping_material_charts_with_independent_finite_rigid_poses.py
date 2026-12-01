"""Overlapping material charts carrying independent proper rigid motions on one genuine smooth closed body."""
import numpy as np
from scipy.spatial.transform import Rotation
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import chain
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import prod
from r940b_independent_finite_cap_poses_and_shared_cartesian_interior_positions import rotation_jacobian
from r940b_three_physical_fibre_translations_of_true_material_constellations import clock
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def season(t):
    z=clock(t)
    return np.array((4.*z*(1.-z),z*(2.*z-1.)))


def cover(S,measured,limit):
    """Farthest material points supplement the previously observed material and physical locations."""
    fixed=[]
    for i in measured:
        if all(S[i]@S[j]<.87 for j in fixed):fixed.append(int(i))
        if len(fixed)>=limit//2:break
    if not fixed:fixed=[int(np.argmax(S[:,2]))]
    closest=np.max(S@S[fixed].T,axis=1)
    while len(fixed)<limit:
        k=int(np.argmin(closest))
        if closest[k]>.99999:break
        fixed.append(k);closest=np.maximum(closest,S@S[k])
    return np.asarray(fixed,dtype=int)


class PoseGraph:
    def __init__(self,centers,pivots,D,sharpness):
        self.centers=np.array(centers);self.pivots=np.array(pivots);self.D=D;self.k=len(centers)
        self.sharp=float(sharpness);self.count=12*self.k
    def fields(self,S):
        q=S@self.centers.T
        q[:,0]-=1.;q*=self.sharp
        W=np.stack([chain(x,np.exp,np.exp,np.exp) for x in q.transpose(2,0,1)],axis=2)
        a=W.sum(axis=2)
        inv=chain(a,lambda z:1./z,lambda z:-1./z**2,lambda z:2./z**3)
        return prod(W,inv[:,:,None])
    def spec(self):
        return dict(centers=self.centers,pivots=self.pivots,sampled_D=self.D,sharpness=self.sharp)
    def apply(self,X,F,t,q,derivative=False):
        if X.shape[1:]!=(6,3) or F.shape!=(len(X),6,self.k):raise ValueError('inconsistent material and physical two-jets')
        W=season(t);block=np.tensordot(W,np.asarray(q).reshape(2,self.k,6),axes=1)
        Y=X.copy()
        if derivative:J=np.zeros((*X.shape,self.count))
        for j,(par,pivot) in enumerate(zip(block,self.pivots,strict=True)):
            R=Rotation.from_rotvec(par[:3]).as_matrix()
            local=X.copy();local[:,0]-=pivot
            rot=local@R.T;delta=rot-local;delta[:,0]+=self.D*par[3:]
            w=F[:,:,j,None];Y+=prod(w,delta)
            if derivative:
                H=rotation_jacobian(par[:3])
                angular=np.stack([np.cross(H[:,i],rot) for i in range(3)],axis=3)
                cols=prod(w[:,:,:,None],angular)
                for m,wt in enumerate(W):
                    off=6*(m*self.k+j);J[:,:,:,off:off+3]=wt*cols
                    J[:,:,:,off+3:off+6]=wt*self.D*w[:,:,:,None]*np.eye(3)
        if derivative:return Y,J
        return Y


@measured('B0_weighted_local_proper_poses_from_the_actual_large_deformation_and_the_accepted_sphere')
def initialize(model,two_snapshots,h,F):
    from scipy.linalg import lstsq
    initial=np.zeros((2,model.k,6));fits=[]
    L=np.linalg.inv(np.linalg.cholesky(h))
    for i,(t,Y,Z) in enumerate(two_snapshots):
        X=Y[:,0];V=Z[:,0];T=L@Y[:,1:3];U=L@Z[:,1:3];row=[]
        for j,c in enumerate(model.pivots):
            w=F[:,0,j];w=w/w.sum();mx=w@X;my=w@V
            cross=(V-my).T@(w[:,None]*(X-mx))+.025*model.D**2*np.einsum('n,nac,nad->cd',w,U,T)
            P,d,Q=np.linalg.svd(cross);P[:,-1]*=np.linalg.det(P@Q);R=P@Q
            est=(my-c)-R@(mx-c)
            initial[i,j,:3]=Rotation.from_matrix(R).as_rotvec();initial[i,j,3:]=est/model.D
            err=(X-mx)@R.T-(V-my);row.append(dict(positional_rms=float(np.sqrt(w@np.sum(err**2,axis=1))),singular=d))
        fits.append(row)
    time_matrix=np.array([season(float(t)) for t,_,_ in two_snapshots])
    coeff=lstsq(time_matrix,initial.reshape(2,-1),lapack_driver='gelsd')[0].ravel()
    return coeff,dict(local_rigid_fits=fits,physical_clocks=time_matrix)


def corrected_chord(model,co,pair_X,pair_F,initial_len,mode,threshold=.604):
    """Project all terminal translations together. No patch interior is required to keep its previous position."""
    out=np.array(co,copy=True)
    if mode=='free':return out,None
    y=model.apply(pair_X,pair_F,1.,out)[:,0];d=y[1]-y[0];length=np.linalg.norm(d)
    target=initial_len+threshold*model.D if mode=='expand' else initial_len-threshold*model.D
    if target<0.:return None,dict(mode=mode,impossible_negative_contracted_length=target)
    if (mode=='expand' and length>=target) or (mode=='contract' and length<=target):return out,dict(mode=mode,actual=length,target=target)
    axis=d.copy() if length>1.e-12*model.D else pair_X[1,0]-pair_X[0,0]
    if np.linalg.norm(axis)==0.:return None,dict(mode=mode,unresolved_direction=True)
    axis/=np.linalg.norm(axis);v=pair_F[1,0]-pair_F[0,0];norm2=v@v
    if norm2<=1.e-16:return None,dict(mode=mode,insufficient_independent_translation_rank=norm2)
    out.reshape(2,model.k,6)[1,:,3:]+=v[:,None]*(target*axis-d)[None,:]/(model.D*norm2)
    final=model.apply(pair_X,pair_F,1.,out)[:,0]
    return out,dict(mode=mode,actual=float(np.linalg.norm(final[1]-final[0])),target=float(target),translation_rank=float(norm2))

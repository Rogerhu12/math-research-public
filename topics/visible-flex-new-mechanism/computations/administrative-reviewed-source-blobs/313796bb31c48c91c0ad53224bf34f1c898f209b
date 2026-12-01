"""Signed mean-curvature moments against fixed material functions and their full Cartesian gradient."""
import numpy as np
from r938_integrated_two_jet_normal_chords_on_genuinely_distinct_helical_material_labels import ray


def functions(labels,area):
    # A fixed, nonconstant low-order part of the material polynomial dictionary.
    p=np.asarray([ray(key) for key in labels],float);p=p/np.linalg.norm(p,axis=1)[:,None]
    x,y,z=p.T
    values=np.column_stack((x,y,z,x*y,x*z,y*z,x*x-y*y,3*z*z-1.,
               x*(5*z*z-1.),y*(5*z*z-1.),z*(5*z*z-3.),x*(x*x-3*y*y),y*(3*x*x-y*y)))
    mass=area/area.sum();values-=mass@values
    norms=np.sqrt(mass@(values*values))
    if np.any(norms==0.):raise ValueError('a requested material test function has zero cubature variance')
    return values/norms


def measured(Y,B,weights,sign,scalar,need_gradient):
    T=Y[:,1:3];n=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(n,axis=1)
    if np.any(area<=0.):raise ArithmeticError('singular actual tangent while measuring signed labelled curvature')
    n=n*(sign/area)[:,None];G=T@T.swapaxes(1,2);inv=np.linalg.inv(G)
    H=np.einsum('nhd,nd->nh',Y[:,3:6],n)
    S=H[:,[0,1,1,2]].reshape(-1,2,2)
    h=.5*np.einsum('nij,nij->n',inv,S)
    w=weights/weights.sum();out=scalar.T@(w*h)
    if not need_gradient:return out,None
    Gamma=(Y[:,3:6]@T.swapaxes(1,2))@inv
    cov=B[:,3:6]-Gamma@B[:,1:3]
    trace=inv[:,0,0,None]*cov[:,0]+2*inv[:,0,1,None]*cov[:,1]+inv[:,1,1,None]*cov[:,2]
    # n dot the covariant Hessian accounts for the variation of this same actual normal.
    local=.5*trace[:,:,None]*n[:,None,:]-np.einsum('nik,nid->nkd',B[:,1:3],(inv@S@inv)@T)
    J=np.einsum('n,nr,nkd->rkd',w,scalar,local,optimize=True)
    return out,J


class FixedMaterialMoments:
    def __init__(self,shell,rule):
        keys,w,self.sign=rule;mapping={tuple(k):i for i,k in enumerate(shell.mesh.labels)}
        ids=np.array([mapping[l] for l in keys],dtype=int)
        f=shell.mesh.f[ids];self.end=shell.end[ids];self.B=shell.B[ids]
        self.weights=w*np.linalg.norm(np.cross(f[:,1],f[:,2]),axis=1)
        self.phi=functions(keys,self.weights)
        self.ref,_=measured(f,None,self.weights,self.sign,self.phi,False)

    def read(self,q,diff):
        now,J=measured(self.end+self.B@q,self.B,self.weights,self.sign,self.phi,diff)
        rows=[];pairs=[]
        for sign in (1,-1):
            delta=now-sign*self.ref;score=float(np.linalg.norm(delta))
            pairs.append(dict(reference_sign=sign,material_moment_vector=delta.tolist(),euclidean_moment_norm=score))
            if diff:
                if score>0.:u=delta/score
                else:
                    # Any dual unit covector supplies a valid affine directional proposal at zero.
                    u=np.zeros(len(now));u[int(np.argmax(np.linalg.norm(J.reshape(len(J),-1),axis=1)))]=1.
                grad=np.tensordot(u,J,axes=(0,0))
                rows.append((score,grad,max(.02,float(np.linalg.norm(self.ref)),score)))
        return dict(fixed_material_reference=self.ref.tolist(),current=now.tolist(),both_global_signs=pairs,
                    finite_dictionary=len(now),fixed_initial_area_cubature=float(self.weights.sum()),
                    analytically_required_positive_gap=None,continuous_certificate=False),rows

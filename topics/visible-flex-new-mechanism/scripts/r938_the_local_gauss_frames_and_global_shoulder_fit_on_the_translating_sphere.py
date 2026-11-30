"""The R935 local Gauss projection on both actual nets of the retained translating shell."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
from r938_covariant_cartesian_two_jets_from_the_actual_145_change_translating_sphere import contracted_jets

def gauss_direction(meshes,q,tau,reg,trust,hot,sweep):
    mats=[];rhs=[];reports=[]
    scales=(.61,.96,1.70)
    rho=tau*scales[sweep%3]
    for mesh in meshes:
        row,pack=mesh.sample(q,1.,tau)
        J=contracted_jets(mesh.op,pack[0]);T=J[:,:2];H=J[:,2:]
        g=pack[4];kk=pack[6]
        rough=np.max(abs(g-1),axis=1)+.60*tau*np.max(abs(kk),axis=1)
        rough+=tau*np.max(np.linalg.norm(H-np.einsum('nki,ni->nk',H,pack[1])[:,:,None]*pack[1][:,None,:],axis=2),axis=1)
        rank=np.argsort(-rough);base=np.linspace(0,len(T)-1,min(416,len(T)),dtype=int)
        ids=np.unique(np.r_[base,rank[:4*hot]])
        good=abs(mesh.K[ids])*tau**2<=1.
        miss=ids[~good].tolist()
        ids=ids[good]
        if not len(ids):raise ArithmeticError('all target curvatures exceed the proposed local principal bound')
        B,Hstar,debt,meta=frame_target(T[ids],H[ids],mesh.K[ids],1/tau,rho,1)
        mat=np.einsum('nkh,nhj->nkj',mesh.op[ids],mesh.b[ids],optimize=True)
        want=np.concatenate((B-T[ids],Hstar-H[ids]),axis=1)
        weight=np.sqrt((1+np.minimum(9.,debt/max(1.e-8,float(np.mean(debt)))))/len(ids))
        ell=[1.,1.,rho,np.sqrt(2)*rho,rho]
        for j,f in enumerate(ell):
            mats.append(sparse.csr_matrix(mat[:,j]*(f*weight[:,None])))
            rhs.append(want[:,j]*(f*weight[:,None]))
        meta.update(sampled=len(ids),infeasible_labels=[mesh.label(i) for i in miss],
                    source_curvature_range=[float(mesh.K.min()),float(mesh.K.max())])
        reports.append(meta)
    A=sparse.vstack(mats,format='csr');target=np.vstack(rhs)
    sc=1/np.maximum(.1,np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()+reg**2))
    U=sparse.vstack((A.multiply(sc),sparse.diags(reg*sc)),format='csr')
    d=[]
    for j in range(3):
        z=lsmr(U,np.r_[target[:,j],np.zeros_like(sc)],atol=1.e-7,btol=1.e-7,maxiter=210)
        d.append(z[0]*sc)
    d=np.stack(d,axis=1)
    d/=max(1.,float(np.max(np.linalg.norm(d,axis=1)))/trust)
    return np.stack((d,np.zeros_like(d))),dict(mode='bounded Gauss pairs and fixed reference connection',rho=rho,
        complete_reference_frames=reports,scalar_columns=len(sc),least_squares_rows=A.shape[0])

"""Joint fit of the actual fixed-metric Cartesian first and covariant second jets with both rolling orders."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r938_the_published_local_gauss_and_bounded_principal_frames import frame_target

def contract(W,H):
    full=H[:,[0,1,1,2]].reshape(len(H),2,2,-1)
    v=np.einsum('nai,nbj,nijk->nabk',W,W,full,optimize=True)
    return np.stack((v[:,0,0],v[:,0,1],v[:,1,1]),axis=1)

def direction(meshes,q,tau,trust,reg,length_weight,shift):
    matrices=[];right=[];report=[]
    nvar=meshes[0].nvar
    for mesh in meshes:
        row,packet=mesh.sample(np.stack((q,np.zeros_like(q))),1.,tau)
        Y,n,G,dirs,E,aux,cur,balls,X,N=packet
        T0=mesh.f[:,1:3];g0=mesh.g;dual0=np.linalg.solve(g0,T0)
        Gm=np.einsum('nih,njh->nij',mesh.f[:,[3,4,5]],dual0)
        n0=np.cross(T0[:,0],T0[:,1]);n0/=np.linalg.norm(n0,axis=1)[:,None]
        ii0=np.einsum('nih,nh->ni',mesh.f[:,[3,4,5]],n0)
        K=(ii0[:,0]*ii0[:,2]-ii0[:,1]**2)/np.linalg.det(g0)
        err=abs(E-1).max(axis=1)
        curvature=tau*abs(cur).max(axis=1)
        active=np.unique(np.r_[np.arange(shift%4,len(Y),4),np.argsort(-err)[:75],
            np.argsort(-curvature)[:90],np.argsort(E[:,0])[:45],len(Y)-1,len(Y)-2])
        invalid=active[abs(K[active])>1/tau**2]
        ids=active[abs(K[active])<=1/tau**2]
        if not len(ids):raise ArithmeticError('no sampled fixed-metric Gauss sheet inside proposed radius')
        W=mesh.W[ids];gamma=Gm[ids]
        T=W@Y[ids,1:3];Tj=W@mesh.b[ids,1:3]
        H=contract(W,Y[ids][:,[3,4,5]]-gamma@Y[ids,1:3])
        Hj=contract(W,mesh.b[ids][:,[3,4,5]]-gamma@mesh.b[ids,1:3])
        target,hstar,point,meta=frame_target(T,H,K[ids],1/tau,length_weight,1)
        wt=np.sqrt(1.+np.minimum(12.,point/max(float(np.mean(point)),1.e-10)));wt/=np.linalg.norm(wt)
        fs=[1.,1.,length_weight,np.sqrt(2.)*length_weight,length_weight]
        Jsp=np.concatenate((Tj,Hj),axis=1);rhs=np.concatenate((target-T,hstar-H),axis=1)
        for j,f in enumerate(fs):
            A=sparse.csr_matrix((f*wt)[:,None]*Jsp[:,j])
            matrices.append(sparse.kron(A,sparse.eye(3),format='csr'))
            right.append(((f*wt)[:,None]*rhs[:,j]).ravel())
        dual=np.linalg.solve(G,Y[:,1:3]);contact=[];debt=[]
        for score,i,j,sg in balls:
            if score<=.92:continue
            d=X[j]-X[i];r2=d@d;nd=N[i]@d
            if r2<=0 or nd==0:continue
            gr=(mesh.b[j,0]-mesh.b[i,0])[:,None]*(N[i]/nd-2*d/r2)
            gr-=(mesh.b[i,1]*(d@dual[i,0])+mesh.b[i,2]*(d@dual[i,1]))[:,None]*N[i]/nd
            if np.any(gr):contact.append(gr.ravel());debt.append(-np.log(score))
        if contact:
            f=.92/np.sqrt(len(contact));matrices.append(sparse.csr_matrix(f*np.array(contact)));right.append(f*np.array(debt))
        report.append(dict(frames=meta,samples=len(ids),ordered_balls=len(contact),
            target_K=[float(K.min()),float(K.max())],ineligible_labels=[mesh.label(int(i)) for i in invalid]))
    A=sparse.vstack(matrices,format='csr');b=np.concatenate(right)
    scale=1/np.maximum(.06,np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()+reg**2))
    J=sparse.vstack((A.multiply(scale),sparse.diags(reg*scale)),format='csr');target=np.r_[b,np.zeros(len(scale))]
    sol=lsmr(J,target,atol=4e-7,btol=4e-7,maxiter=240)
    v=(sol[0]*scale).reshape(nvar,3);v/=max(1.,float(np.linalg.norm(v,axis=1).max())/trust)
    if not np.isfinite(v).all():raise ArithmeticError('unusable local/global direction')
    return v,dict(method='fixed-metric local frames and joint Cartesian reconstruction',row_count=A.shape[0],
        actual_columns=A.shape[1],nnz=A.nnz,lsmr=int(sol[2]),peak_samples=report)

"""A common instantaneous tangent, covariant-Hessian, pose and two-ordered-ball step on the present shell."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import EXT,layout
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
from r938_all_three_pieces_of_the_actual_bent_disk_against_each_return_label import measure

def solve(grids,q,t,tau,mode,trust):
    rho,cap_factor,boost,penalty=mode
    matrices=[];rhs=[];meta=[];eye=sparse.eye(3,format='csr');contact_count=0
    for mesh in grids:
        _,packet=mesh.sample(q,t,tau);Y,n,G,_,ev,_,_,balls,pos,normals=packet
        I=mesh.moving;C=mesh.cov[I];J=np.einsum('nhr,nrk->nhk',C,mesh.b[I])
        U=np.einsum('nhr,nri->nhi',C,Y[I]);K=mesh.K[I]
        B,H,energy,info=frame_target(U[:,:2],U[:,2:],K,max(cap_factor/tau,np.sqrt(max(abs(K)))*(1+1.e-8)),rho,1)
        target=np.concatenate((B-U[:,:2],H-U[:,2:]),axis=1)
        w=mesh.area_weights[I];w=w/w.sum();w*=1+boost*np.minimum(9.,energy/max(1.e-12,np.average(energy,weights=w)))
        w*=1+np.minimum(4.,.12/np.sqrt(np.maximum(ev[I,0],1.e-12)))
        weight=np.sqrt(w/(w.sum()*len(grids)))[:,None]*np.array([1.,1.,rho,np.sqrt(2)*rho,rho])
        W=weight[:,:,None]
        xyz=sparse.kron(sparse.csr_matrix((W*J).reshape(-1,mesh.nvar)),eye,format='csr')
        rr,tr=mesh.pose_columns[t]
        rot=np.einsum('nhr,nrjk->nhkj',C,rr[I])*W[:,:,:,None]
        trans=sparse.kron(sparse.csr_matrix((weight*np.einsum('nhr,nr->nh',C,tr[I])).reshape(-1,1)),eye,format='csr')
        matrices.append(sparse.hstack((xyz,sparse.csr_matrix(rot.reshape(-1,3)),trans),format='csr'))
        rhs.append((W*target).ravel());meta.append(dict(labels=len(I),projector=info))
        # The actual hard curved disk, opposed centers, and both surface orders use their own labels.
        reads,rows,debts=measure(mesh,q,t,tau,rows=True,depth=1,count=12)
        dual=np.linalg.solve(G,Y[:,1:3])
        for ratio,i,j,sg in balls:
            if ratio<.98:continue
            delta=pos[j]-pos[i];e=delta-sg*tau*normals[i];length=np.linalg.norm(e)
            direction=e/length if length else -sg*normals[i]
            row=mesh.covector(t,j,0,direction)-mesh.covector(t,i,0,direction)
            if i<len(Y):
                row+=sg*tau*(mesh.covector(t,i,1,n[i])*(direction@dual[i,0])
                            +mesh.covector(t,i,2,n[i])*(direction@dual[i,1]))
            elif i==len(Y):
                row[-2]-=sg*tau*(mesh.pole_differentials[t]@direction)
            wq=min(30.,max(1.,.10/(delta@delta+1.e-15)))
            rows.append(row*wq);debts.append((tau-length)*wq)
        ip=int(np.argmin(abs(mesh.p)));upper=int(np.argmin(abs(mesh.s-EXT)))*mesh.na+ip
        outer=int(np.argmin(abs(mesh.s-layout()[2])))*mesh.na+ip
        dp=pos[upper]-pos[outer];chord=np.linalg.norm(dp)
        if chord>1.468:
            unit=dp/chord
            rows.append(6*(mesh.covector(t,outer,0,unit)-mesh.covector(t,upper,0,unit)))
            debts.append(6*(chord-1.488))
        if rows:
            contact_count+=len(rows);wq=.8/np.sqrt(len(rows)*len(grids))
            matrices.append(sparse.csr_matrix(np.asarray(rows).reshape(len(rows),-1)*wq))
            rhs.append(np.array(debts)*wq)
    A=sparse.vstack(matrices,format='csr');b=np.concatenate(rhs)
    scale=1/np.maximum(.04,np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()+penalty**2))
    operator=sparse.vstack((A.multiply(scale),sparse.diags(scale*penalty)),format='csr')
    sol=lsmr(operator,np.r_[b,np.zeros_like(scale)],atol=2.e-7,btol=2.e-7,maxiter=400)
    x=scale*sol[0];raw=x.reshape(-1,3);factor=min(1.,trust/max(1.e-14,max(np.linalg.norm(raw,axis=1))))
    return raw*factor,dict(rows=A.shape[0],variables=A.shape[1],physical_rows=contact_count,
        scale=float(factor),iterations=int(sol[2]),initial_linear=float(b@b),
        proposed_linear=float(np.sum((b-A@(x*factor))**2)),frames=meta)

"""A common instantaneous tangent, covariant-Hessian, pose and two-ordered-ball step on the present shell."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import EXT,layout
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
from r938_all_three_pieces_of_the_actual_bent_disk_against_each_return_label import measure

from scipy.interpolate import CubicSpline
from r938_intrinsic_upper_material_phase_and_time_interpolation import instantaneous,time_interpolant
from r938_real_sagittal_meridian_and_all_inclined_upper_disk_comparisons import guide_rows,directed_rows
from r938_all_three_pieces_of_the_actual_bent_disk_against_each_return_label import disk_jet

def system(grids,q,t,tau,mode):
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
        rec,dr,dv=directed_rows(mesh,t,Y,.26094,rows=True)
        rows.extend([2.2*x for x in dr]);debts.extend([2.2*x for x in dv])
        meta[-1]['both_meridians']=rec
        guides,geo,detail=guide_rows(mesh,t,Y)
        rows.extend([.65*x for x in guides]);debts.extend([.65*x for x in geo])
        meta[-1]['registered_guide']=detail
        upper_ids=np.r_[np.flatnonzero(np.repeat(mesh.s<=EXT,mesh.na)),len(Y)]
        # Match the separate upper rigid source against each type of lower offset.
        from r938_all_three_pieces_of_the_actual_bent_disk_against_each_return_label import whole_disk
        for sg in (-1,1):
            for source,offset,radius in [(0,sg*tau,tau),(sg,0.,tau),(sg,-sg*tau,2*tau)]:
                pp=pos[upper_ids]+source*tau*normals[upper_ids]
                dist,_,uu,vv=whole_disk(pp,t,offset,1)
                for k in np.argsort(dist)[:3]:
                    if dist[k]>radius+.015:continue
                    i=upper_ids[k];XX,NN=disk_jet(uu[k],vv[k],t)
                    v=(pp[k]-XX-offset*NN)/dist[k] if dist[k] else -NN
                    R=mesh.covector(t,i,0,v)
                    if source and i<len(Y):
                        R-=source*tau*(mesh.covector(t,i,1,n[i])*(v@dual[i,0])+mesh.covector(t,i,2,n[i])*(v@dual[i,1]))
                    elif source:
                        R[-2]+=source*tau*(mesh.pole_differentials[t]@v)
                    rows.append(R);debts.append(radius-dist[k])
        if t==1. and Y[upper,0,2]>-.758:
            rows.append(-2*mesh.covector(t,upper,0,np.array([0.,0.,1.])));debts.append(2*(Y[upper,0,2]+.758))
        if rows:
            contact_count+=len(rows);wq=.8/np.sqrt(len(rows)*len(grids))
            matrices.append(sparse.csr_matrix(np.asarray(rows).reshape(len(rows),-1)*wq))
            rhs.append(np.array(debts)*wq)
    A=sparse.vstack(matrices,format='csr');b=np.concatenate(rhs)
    return A,b,dict(rows=A.shape[0],physical_rows=contact_count,frames=meta)

def solve_times(grids,base,times,controls,ids,samples,tau,mode,trust):
    ids=np.asarray(ids,dtype=int);curve=time_interpolant(times,controls)
    cardinal=CubicSpline(times,np.eye(len(times)),axis=0,bc_type='natural')
    matrices=[];rhs=[];diag=[];p=controls.shape[1]*3
    for t in samples:
        Z=instantaneous(base,t,curve(t))
        A,b,one=system(grids,Z,t,tau,mode)
        coeff=cardinal(t)[ids];matrices.append(sparse.hstack([c*A for c in coeff],format='csr'))
        rhs.append(b);diag.append(dict(t=float(t),**one))
    A=sparse.vstack(matrices,format='csr');b=np.concatenate(rhs)
    reg=[sparse.eye(p*len(ids),format='csr')*mode[-1]]
    if len(ids)>1:
        eye=sparse.eye(p,format='csr')
        reg.append(sparse.hstack([-eye,eye],format='csr')*.06)
    R=sparse.vstack(reg,format='csr')
    scale=1/np.maximum(.04,np.sqrt(np.asarray(A.power(2).sum(axis=0)+R.power(2).sum(axis=0)).ravel()))
    op=sparse.vstack((A.multiply(scale),R.multiply(scale)),format='csr')
    fit=lsmr(op,np.r_[b,np.zeros(R.shape[0])],atol=2.e-7,btol=2.e-7,maxiter=370)
    x=scale*fit[0];delta=x.reshape((len(ids),)+controls.shape[1:])
    damp=min(1.,trust/max(1.e-14,float(np.linalg.norm(delta,axis=2).max())))
    return damp*delta,dict(frames=diag,variables=A.shape[1],rows=A.shape[0],iterations=int(fit[2]),
        damp=float(damp),initial_linear=float(b@b),proposed_linear=float(np.sum((b-A@(x*damp))**2)))

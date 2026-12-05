"""One coupled vector solve for the whole symmetric strain. Finite spectral cuts are taken on physical positions."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.optimize import linprog
import r939_project_the_true_rotated_differentials_of_a_thick_spindle_movie_onto_integrable_cartesian_sphere_changes as h
import r939_project_all_saved_spindle_frames_at_the_frozen_midpoint_and_evaluate_separate_pole_constraints as old
import r939_read_the_opposite_rolling_ball_pairs_and_their_finite_spatial_directions_on_a_complete_registered_spindle_sphere as balls


def symmetric_fit(blocks,tref,plan):
    total=None
    rhs=None
    count=0
    for block in blocks:
        ref=block.reference(tref)
        B=h.Basis(block.s,block.u,block.bound,plan['radial'],plan['angular'])
        cr=h.T(np.linalg.inv(np.linalg.cholesky(ref)))
        Bs,Bu=B.fields[1:3]
        D=[h.mul(Bs,cr[:,0,k])+h.mul(Bu,cr[:,1,k]) for k in range(2)]
        area=B.cell*np.sqrt(np.linalg.det(ref))
        for t,j in zip(block.ts,block.j):
            times=h.temporal(t,tref,plan['temporal'])
            if np.max(np.abs(times))<1e-12:continue
            P=j[1:3].transpose(1,2,0)
            F=P@cr
            gram=h.T(F)@F
            strain=np.max(abs(np.linalg.eigvalsh(gram)-1),axis=1)
            weight=area*(.25+3*(strain/max(.012,strain.max()))**plan['weight_power'])
            first,bend,mass,_=h.sub_blocks(j,ref,B,plan['weight_power'])
            penalty=plan['differential_penalty']*first+plan['bending_length']**2*bend+plan['mass']**2*mass
            local=sparse.kron(sparse.eye(3,format='csr'),penalty,format='csr')
            f=np.zeros(3*B.n)
            for a,b in [(0,0),(1,1),(0,1)]:
                mult=1 if a==b else np.sqrt(2)
                A=sparse.hstack([.5*mult*(h.mul(D[b],F[:,k,a])+h.mul(D[a],F[:,k,b])) for k in range(3)],format='csr')
                target=.5*mult*(float(a==b)-gram[:,a,b])
                local+=h.sparse_gram(A,weight)
                f+=A.T@(weight*target)
            H=sparse.kron(sparse.csr_matrix(np.outer(times,times)),local,format='csr')
            load=np.outer(times,f).ravel()
            total=H if total is None else total+H
            rhs=load if rhs is None else rhs+load
            count+=1
    total+=sparse.eye(total.shape[0],format='csr')*.00020
    sol=spsolve(total.tocsc(),rhs)
    if not np.all(np.isfinite(sol)):raise ArithmeticError('nonfinite full strain update')
    coef=sol.reshape(len(times),3,B.n).transpose(0,2,1)
    return coef,dict(frames=count,unknowns=len(sol),max_control=float(abs(coef).max()),
                     residual=float(np.linalg.norm(total@sol-rhs)/max(1e-20,np.linalg.norm(rhs))))


class Pieces(old.Pieces):
    def __init__(self,s,u,bound,tref,plan,coef):
        super().__init__(s,u,bound,tref,plan,coef)
        # Split each inherited column into three overlapping angular sectors.
        z=np.arange(plan['angular'])*2*np.pi/plan['angular']
        w=np.exp(1.4*np.cos(z[:,None]-np.arange(3)*2*np.pi/3))
        w=np.tile(w/w.sum(axis=1)[:,None],(self.D.shape[1]//len(z),1))
        self.D=(self.D[:,:,:,None,:]*w[None,:,None,:,None]).reshape(len(coef),self.body.n,-1,3)
        self.m=self.D.shape[2]
        if np.max(abs(self.D.sum(axis=2)-coef))>1e-10:raise ValueError('direction reconstruction')

    def whole(self,j,t,x):
        self.tau=t
        self.pieces(j,None)
        c=(self.current.reshape(self.body.n,self.m,3)*x[None,:,None]).sum(axis=1)
        return np.stack([a@c for a in self.body.fields[:3]])


def normalize(block,tref,plan,coef):
    pc=old.mod.native.b.POLE
    return Pieces(np.r_[block.s,-pc,pc],np.r_[block.u,0.,0.],block.bound,tref,plan,coef)


def geometric_rows(blocks,models,tref):
    A=[];v=[];k=[]
    for block,M in zip(blocks,models):
        g=block.reference(tref);r=block.cfg['target_reach'];cuts=block.cfg['cuts']
        for t,j,p,n in zip(block.ts,block.j,block.p,block.n):
            M.tau=t
            J,q,c=old.field.old.frame_rows(j,g,M,p,n,t,r,cuts)[:3]
            use=c!=0
            A.append(J[use]);v.append(q[use]);k.append(c[use])
            for code,builder,args in [(3,old.field.joint.remote,(j,p,n,M,t,r,cuts[2]//2)),
                                      (5,balls.rows,(j,p,n,M,t,r,8))]:
                J,q=builder(*args)
                A.append(J);v.append(q);k.append(np.full(len(q),code))
            if t==0:
                J,q=old.field.joint.diameter_rows(j,p,n,M,t,24)
                A.append(J);v.append(q);k.append(np.full(len(q),4))
    A,v,k=np.vstack(A),np.concatenate(v),np.concatenate(k)
    limits={1:1.314,2:0.,3:1.332,4:7.26,5:0.}
    for code in limits:
        take=k==code
        if take.any():limits[code]=max(limits[code],float(max(v[take]))+1e-12)
    return A,np.array([limits[i] for i in k])-v,limits


def spectra(blocks,models,tref,x,per):
    rows=[];rhs=[];worst=-np.inf;true_peak=0.
    for block,M in zip(blocks,models):
        cr=h.T(np.linalg.inv(np.linalg.cholesky(block.reference(tref))))
        for t,j in zip(block.ts,block.j):
            w=M.whole(j,t,x)[:,:len(block.s)]
            P=j[1:3].transpose(1,2,0)@cr
            V=w[1:3].transpose(1,2,0)@cr
            F=P+V;H=h.T(F)@F;L=H-h.T(V)@V
            true_peak=max(true_peak,float(np.max(abs(np.linalg.eigvalsh(H)-1))))
            for sg,G in [(1,H),(-1,L)]:
                ev,vec=np.linalg.eigh(G)
                a=1 if sg==1 else 0
                err=sg*(ev[:,a]-1)
                idx=np.argpartition(err,-per)[-per:]
                worst=max(worst,float(max(err[idx])))
                q=vec[idx,:,a]
                mat=np.einsum('nij,nj->ni',cr[idx],q)
                Z=M.columns(idx)
                d=mat[:,0,None,None]*Z[1]+mat[:,1,None,None]*Z[2]
                tangent=np.einsum('nij,nj->ni',(F if sg==1 else P)[idx],q)
                grad=2*sg*np.einsum('nk,nmk->nm',tangent,d)
                rows.append(grad)
                rhs.append(grad@x-err[idx])
    return np.vstack(rows),np.concatenate(rhs),worst,true_peak


def minimize_sup(blocks,tref,plan,coef):
    M=[normalize(b,tref,plan,coef) for b in blocks]
    G,geo,lim=geometric_rows(blocks,M,tref)
    A=[np.column_stack([G,np.zeros(len(G))])];b=[geo]
    n=M[0].m;x=np.zeros(n);best=np.inf;chosen=x.copy();hist=[]
    for it in range(plan['cut_rounds']+1):
        cut,bb,e,actual=spectra(blocks,M,tref,x,plan['sites_per_frame'])
        if e<best:
            best=e;chosen=x.copy()
        A.append(np.column_stack((cut,-np.ones(len(cut)))));b.append(bb)
        if it==plan['cut_rounds']:
            hist.append([float(e),float(actual),None]);break
        problem=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack(A),b_ub=np.concatenate(b),
                        bounds=[(-1.4,1.4)]*n+[(0.,None)],method='highs')
        if not problem.success:raise ArithmeticError(problem.message)
        hist.append([float(e),float(actual),float(problem.fun)])
        # A half-step is always a feasible geometric interpolation with the previous point.
        x=problem.x[:-1] if it==0 else .70*problem.x[:-1]+.30*x
    return M[0].combined(chosen),chosen,dict(geometry_rows=len(G),limits=lim,finite_cut_history=hist,
                                              minimum_sampled_convex_upper=best)

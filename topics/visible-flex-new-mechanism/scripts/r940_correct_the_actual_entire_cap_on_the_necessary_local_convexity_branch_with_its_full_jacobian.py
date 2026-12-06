"""Continue the actual complete cap in its necessary local-convexity branch.

Continues the saved final full-Jacobian field on the same 301-dimensional space.
The exact fixed-metric time-continuous cap must have N_out dot Y_ij <= 0.
No old scalar, belt PDE, L-BFGS step, or directional check is repeated.
"""
from pathlib import Path
import argparse,hashlib,json,time
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import splu
import focal as fc
h=fc.h
old=fc.old

def product_variation(a,db):
    v=np.empty_like(db)
    v[:,0]=a[:,0,None]*db[:,0]
    v[:,1]=a[:,0,None]*db[:,1]+a[:,1,None]*db[:,0]
    v[:,2]=a[:,0,None]*db[:,2]+a[:,2,None]*db[:,0]
    v[:,3]=a[:,0,None]*db[:,3]+2*a[:,1,None]*db[:,1]+a[:,3,None]*db[:,0]
    v[:,4]=a[:,0,None]*db[:,4]+a[:,1,None]*db[:,2]+a[:,2,None]*db[:,1]+a[:,4,None]*db[:,0]
    v[:,5]=a[:,0,None]*db[:,5]+2*a[:,2,None]*db[:,2]+a[:,5,None]*db[:,0]
    return v

def world_variation(r,Z,dr,dZ):
    x,z=Z[:,:,0],Z[:,:,1]
    dx,dz=dZ[:,:,0],dZ[:,:,1]
    one=h.const(np.ones(len(r)))
    q=h.mul(x,x)+h.mul(z,z)
    dq=2*product_variation(x,dx)+2*product_variation(z,dz)
    v=h.inv(one+q)
    dv=-product_variation(h.mul(v,v),dq)
    w=h.mul(r,v)
    dw=product_variation(v,dr)+product_variation(r,dv)
    return np.stack((
        2*(product_variation(w,dx)+product_variation(x,dw)),
        product_variation(one-q,dw)-product_variation(w,dq),
        2*(product_variation(w,dz)+product_variation(z,dw))),axis=2)

def state_jacobian(problem,current):
    u=current["r"][:,1:3];a=np.sqrt(1-np.sum(u*u,axis=1))
    p,q=u.T;D=(problem.U,problem.V);dA=problem.dA
    xx=(a+p*p/a)*dA;xy=p*q/a*dA;yy=(a+q*q/a)*dA
    A=D[0].T@(old.mulrows(D[0],xx)+old.mulrows(D[1],xy))
    A+=D[1].T@(old.mulrows(D[0],xy)+old.mulrows(D[1],yy))
    diagonal=A.diagonal();active=int(np.argmax(diagonal))
    if active!=current["active_reg_diagonal"]:
        raise ArithmeticError("Regularizer index changed without a field change")
    K=(A+problem.reg_factor*diagonal[active]*sp.eye(problem.B.dim)).tocsc()
    factor=splu(K)
    ga=np.column_stack([Dj[:,active].toarray().ravel() for Dj in D])
    uga=np.sum(u*ga,axis=1);ga2=np.sum(ga*ga,axis=1)
    reg_load=-ga2[:,None]*u/a[:,None]+2*uga[:,None]*ga/a[:,None]
    reg_load+=uga[:,None]**2*u/a[:,None]**3
    reg_gradient=problem.reg_factor*sum(D[j].T@(dA*reg_load[:,j]) for j in range(2))
    derivatives=[];weak_errors=[]
    for alpha in range(2):
        z=current["Z"][:,1:3,alpha]
        uz=np.sum(u*z,axis=1)
        S=(uz/a)[:,None,None]*np.eye(2)[None]
        S+=(u[:,:,None]*z[:,None,:]-z[:,:,None]*u[:,None,:])/a[:,None,None]
        S+=u[:,:,None]*u[:,None,:]*(uz/a**3)[:,None,None]
        rhs=np.zeros((problem.B.dim,problem.B.dim))
        for i in range(2):
            for j in range(2):
                rhs-=(D[i].T@old.mulrows(D[j],dA*S[:,i,j])).toarray()
        rhs-=current["coeff"][:,alpha,None]*reg_gradient[None,:]
        derivative=factor.solve(rhs)
        weak_errors.append(float(np.max(abs(K@derivative-rhs))))
        derivatives.append(derivative)
    return derivatives,dict(implicit_linear_residual=weak_errors,regularizer_index=active)

def complete_normal_equations(problem,current,chunk):
    started=time.perf_counter()
    dc,state_info=state_jacobian(problem,current)
    m=problem.B.dim;H=np.zeros((m,m));g=np.zeros(m);cost=0.
    total=len(problem.rbase);rho=problem.rho
    for begin in range(0,total,chunk):
        end=min(begin+chunk,total);ids=slice(begin,end);n=end-begin
        r,Z=current["r"][ids],current["Z"][ids]
        dr=np.stack([B[ids].toarray() for B in problem.B.op],axis=1)
        dZ=np.stack([np.stack([B[ids]@d for B in problem.B.op],axis=1) for d in dc],axis=2)
        F=h.inverse_map(Z.transpose(2,0,1),r)
        dF=world_variation(r,Z,dr,dZ)
        tang=F[:,1:3];G=tang@tang.swapaxes(1,2)
        cross=np.cross(tang[:,0],tang[:,1]);area=np.linalg.norm(cross,axis=1)
        N=cross/area[:,None]
        delta_cross=np.cross(dF[:,1].transpose(0,2,1),tang[:,1,None,:])
        delta_cross+=np.cross(tang[:,0,None,:],dF[:,2].transpose(0,2,1))
        dN=delta_cross.transpose(0,2,1)
        dN=(dN-N[:,:,None]*np.einsum("ni,nim->nm",N,dN)[:,None,:])/area[:,None,None]
        dG=np.einsum("niam,nja->nijm",dF[:,1:3],tang)
        dG+=dG.swapaxes(1,2).copy()
        second=np.einsum("nka,na->nk",F[:,3:],N)
        II=second[:,[0,1,1,2]].reshape(n,2,2)
        dsecond=np.einsum("nkam,na->nkm",dF[:,3:],N)
        dsecond+=np.einsum("nka,nam->nkm",F[:,3:],dN)
        dII=dsecond[:,[0,1,1,2]].reshape(n,2,2,m)
        residual=np.zeros((n,10));jac=np.zeros((n,10,m))
        rootw=np.sqrt(problem.W[ids])
        residual[:,:3]=np.column_stack((G[:,0,0]-1,np.sqrt(2)*G[:,0,1],G[:,1,1]-1))*rootw[:,None]
        jac[:,:3]=np.stack((dG[:,0,0],np.sqrt(2)*dG[:,0,1],dG[:,1,1]),axis=1)*rootw[:,None,None]
        for start,sign in ((3,1),(5,-1)):
            eigen,vectors=np.linalg.eigh(G+sign*rho*II)
            delta=dG+sign*rho*dII
            deigen=np.einsum("nik,nijm,njk->nkm",vectors,delta,vectors,optimize=True)
            scale=np.sqrt(problem.focal_weight)*rootw
            residual[:,start:start+2]=np.minimum(eigen,0)*scale[:,None]
            jac[:,start:start+2]=deigen*(eigen<0)[:,:,None]*scale[:,None,None]
        support=np.einsum("ni,ni->n",F[:,0],N)
        delta_support=np.einsum("nim,ni->nm",dF[:,0],N)
        delta_support+=np.einsum("ni,nim->nm",F[:,0],dN)
        scale=np.sqrt(problem.support_weight)*rootw
        residual[:,7]=np.minimum(support-rho,0)*scale
        jac[:,7]=delta_support*(support<rho)[:,None]*scale[:,None]
        eigen,vectors=np.linalg.eigh(II)
        deigen=np.einsum("nik,nijm,njk->nkm",vectors,dII,vectors,optimize=True)
        branch_scale=np.sqrt(problem.convex_weight)*rho*rootw*(problem.ref.labels[ids]>0)
        residual[:,8:10]=np.maximum(eigen,0)*branch_scale[:,None]
        jac[:,8:10]=deigen*(eigen>0)[:,:,None]*branch_scale[:,None,None]
        J=jac.reshape(-1,m);R=residual.ravel()
        H+=J.T@J;g+=J.T@R;cost+=.5*float(R@R)
    H=.5*(H+H.T)
    gradient_error=float(np.linalg.norm(g-current["gradient"])/max(np.linalg.norm(g),np.linalg.norm(current["gradient"]),1.e-14))
    objective_error=float(abs(cost-current["objective"])/max(cost,current["objective"],1.e-14))
    scale=np.sqrt(np.maximum(H.diagonal(),max(H.diagonal())*1.e-13))
    scaled=H/scale[:,None]/scale[None,:];sg=g/scale
    eigen,vectors=np.linalg.eigh(scaled)
    keep=eigen>max(eigen[-1]*1.e-9,1.e-12)
    reduction=.5*float(np.sum((vectors[:,keep].T@sg)**2/eigen[keep]))
    info=dict(**state_info,jacobian_adjoint_relative_error=gradient_error,
        exact_objective_relative_error=objective_error,
        normalized_eigenvalue_range=[float(eigen[0]),float(eigen[-1])],
        numerical_rank=int(sum(keep)),dimension=m,
        linearized_minimum_cost=max(0.,cost-reduction),
        linearized_fraction_removable=min(1.,max(0.,reduction/max(cost,1.e-30))),
        assembly_seconds=time.perf_counter()-started)
    if gradient_error>3.e-7 or objective_error>3.e-10:
        raise ArithmeticError(("The complete actual Jacobian disagrees with the validated reverse adjoint",info))
    return H,g,scale,info


_base_focal_objective=fc.actual_focal_objective

class ConvexBranchProblem(fc.FocalProblem):
    def __init__(self,cfg):
        super().__init__(cfg)
        self.convex_weight=float(cfg["convex_weight"])
        selected=self.ref.labels>0
        convex_weight=self.convex_weight
        def objective(h,r,Z,weight,rho,focal_weight,support_weight,need_gradient):
            result=_base_focal_objective(h,r,Z,weight,rho,focal_weight,support_weight,need_gradient)
            if result is None:return None
            F,N=result["F"],result["N"]
            second=np.einsum("nka,na->nk",F[:,3:],N)
            B=second[:,[0,1,1,2]].reshape(-1,2,2)
            neg,squares=fc.negative_part(-B);positive=-neg
            weighted=convex_weight*rho*rho*weight*selected
            value=float(.5*np.sum(weighted*squares))
            result["terms"]["positive_cap_branch"]=value
            result["objective"]+=value
            if not need_gradient:return result
            qB=weighted[:,None,None]*positive
            load=np.zeros_like(F)
            load[:,3]=qB[:,0,0,None]*N
            load[:,4]=2*qB[:,0,1,None]*N
            load[:,5]=qB[:,1,1,None]*N
            qN=qB[:,0,0,None]*F[:,3]+2*qB[:,0,1,None]*F[:,4]+qB[:,1,1,None]*F[:,5]
            tang=F[:,1:3];area=np.linalg.norm(np.cross(tang[:,0],tang[:,1]),axis=1)
            qcross=(qN-N*np.einsum("ni,ni->n",N,qN)[:,None])/area[:,None]
            load[:,1]=np.cross(tang[:,1],qcross)
            load[:,2]=np.cross(qcross,tang[:,0])
            qr,qz=fc.world_jet_pullback(h,r,Z,load)
            result["radial_direct"]+=qr
            result["sphere_direct"]+=qz
            return result
        fc.actual_focal_objective=objective

    def diagnostics(self,result):
        data,fields=super().diagnostics(result)
        F,N=fields[:2]
        second=np.einsum("nka,na->nk",F[:,3:],N)
        B=second[:,[0,1,1,2]].reshape(-1,2,2)
        eigen=np.linalg.eigvalsh(B[self.ref.labels>0])
        data["upper_positive_B_max"]=float(max(eigen[:,-1]))
        data["upper_B_nonpositive_fraction"]=float(np.mean(eigen[:,-1]<=0))
        return data,fields

def main(cfg):
    started=time.perf_counter();Path("out").mkdir(exist_ok=True)
    problem=ConvexBranchProblem(cfg)
    previous=np.load("focal_previous/actual-focal-cap-current.npz")
    if not np.array_equal(problem.B.extra_centers,previous["extra_centers"]):
        raise ArithmeticError("Changed retained local material basis")
    c=previous["radial_increment_coefficients"].copy()
    current=problem.solve(c)
    if current is None:raise ArithmeticError("Saved focal field lost radial admissibility")
    match=dict(radial=float(np.max(abs(current["r"]-previous["radial_two_jet"]))),
        sphere=float(np.max(abs(current["Z"]-previous["sphere_chart_two_jets"]))),
        basis=problem.B.dim,points=len(problem.rbase))
    if max(match["radial"],match["sphere"])>2.e-9:
        raise ArithmeticError(("Changed saved actual field",match))
    diag,fields=problem.diagnostics(current)
    print("ACTUAL_CONVEX_BRANCH_NEWTON_RESTORED",json.dumps(dict(match=match,physical=diag)),flush=True)
    problem.checkpoint(c,current,fields,0)
    rows=[dict(iteration=0,**diag)];linear=[];mu=float(cfg["initial_damping"])
    for iteration in range(1,int(cfg["iterations"])+1):
        H,g,scale,info=complete_normal_equations(problem,current,int(cfg["chunk"]))
        linear.append(dict(iteration=iteration,**info))
        print("ACTUAL_CONVEX_BRANCH_NEWTON_JACOBIAN",json.dumps(linear[-1]),flush=True)
        accepted=None;trials=[];direction=None;accepted_step=None
        for damping_trial in range(4):
            normalized=H/scale[:,None]/scale[None,:]+mu*np.eye(problem.B.dim)
            d=-np.linalg.solve(normalized,g/scale)/scale
            dr=problem.B.apply(d)
            limiter=max(float(max(abs(dr[:,0])))/float(cfg["maximum_radius_step"]),
                float(max(np.linalg.norm(dr[:,1:3],axis=1)))/float(cfg["maximum_gradient_step"]),1.)
            d/=limiter;predicted=float(g@d)
            if predicted>=0:raise ArithmeticError("Positive regularized Gauss-Newton direction")
            step=1.
            for trial in range(15):
                candidate=problem.solve(c+step*d)
                reason="radial_support"
                if candidate is not None:
                    det=np.linalg.det(candidate["Z"][:,1:3])*np.sign(np.linalg.det(problem.xi[:,1:3]))
                    reason="angle_fold" if min(det)<=0 else "actual_objective"
                    if min(det)>0 and candidate["objective"]<=current["objective"]+1.e-4*step*predicted:
                        accepted=candidate;direction=d;accepted_step=step;break
                trials.append(dict(damping=mu,step=step,reason=reason,
                    objective=None if candidate is None else candidate["objective"]))
                step*=.5
            if accepted is not None:break
            mu*=10
        if accepted is None:
            print("ACTUAL_CONVEX_BRANCH_NEWTON_NO_STEP",json.dumps(dict(iteration=iteration,trials=trials)),flush=True)
            break
        d=direction;step=accepted_step
        model_decrease=-step*float(g@d)-.5*step**2*float(d@H@d)
        ratio=(current["objective"]-accepted["objective"])/max(model_decrease,1.e-30)
        c+=step*d;current=accepted;diag,fields=problem.diagnostics(current)
        row=dict(iteration=iteration,step=step,damping=mu,actual_to_model_decrease=float(ratio),
            failed_trials=len(trials),**diag)
        rows.append(row);print("ACTUAL_CONVEX_BRANCH_NEWTON_PHYSICAL_STEP",json.dumps(row),flush=True)
        fc.dump("out/actual-convex-branch-newton-steps.json",dict(steps=rows,linearizations=linear))
        problem.checkpoint(c,current,fields,iteration)
        mu=max(mu*.4,1.e-9) if ratio>.75 else min(mu*4,1.e4) if ratio<.25 else mu
        if diag["gram"]<=1.e-6 and diag["curvature"]<=1/problem.rho and diag["support"]>=problem.rho and diag["upper_positive_B_max"]<=1.e-8:break
    F,N,err,k,support,edge=fields
    samples=np.r_[np.flatnonzero(problem.ref.labels==0)[::6],
        np.flatnonzero(problem.ref.labels==1)[::3],
        np.flatnonzero(problem.ref.labels==2)[::2],np.flatnonzero(problem.ref.labels==3)]
    belt=np.load("actual-hard.npz")["jets"]
    omega=2j*np.pi*np.fft.fftfreq(belt.shape[1],d=h.cap.PERIOD/belt.shape[1])
    bf=np.fft.ifft(np.fft.fft(belt[::max(1,len(belt)//12)],axis=1)
        *np.exp(omega*.32*.025/.95)[None,:,None,None],axis=1).real[:,::max(1,belt.shape[1]//192)]
    balls=h.surf.pair_gates(np.vstack((F[samples,0],bf[:,:,0].reshape(-1,3))),
        np.vstack((N[samples],h.surf.unpack(bf.reshape(-1,6,3)))),.946346)
    summary=dict(restoration=match,steps=rows,linearizations=linear,balls=balls,
        physical_evaluations=problem.calls,seconds=time.perf_counter()-started,
        old_scalar_and_lbfgs_steps_repeated=0,old_negative_belt_pde_calls=0,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="The newly proved exact local-convexity branch is measured on the actual full cap and differentiated with both harmonic responses. This is a finite-state continuation, not an all-phase isometry or tube proof.")
    fc.dump("out/actual-convex-branch-newton-summary.json",summary)
    print("ACTUAL_CONVEX_BRANCH_NEWTON_FINAL",json.dumps(summary),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    args=p.parse_args();main(json.loads(args.config.read_text()))

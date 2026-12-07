"""Separate the radial controls from a richer exact-hard harmonic space.

Continue the saved actual eight-step waist-cap field. The same301 radius
functions and16 waist controls are retained, while both coordinate solves
use1617 functions. All initial metric, actual hard jets, true physical
residuals, complete chain derivatives and line-search gates remain explicit.
"""
from pathlib import Path
from types import MethodType
import argparse,hashlib,json,time,gc
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from scipy.signal import resample
from scipy.spatial import cKDTree
import refined_joint as rj
import harmonic_study as hs
fc=rj.fc
cb=rj.cb
bd=rj.bd
wa=rj.wa
belt=rj.belt
h=rj.h
old=rj.old

def separated_solve(self,c,gradient=True):
    r=self.rbase+self.R.apply(c)
    u=r[:,1:3];a2=1-np.sum(u*u,axis=1);w2=r[:,0]**2*a2
    if min(r[:,0])<=0 or min(a2)<=1.e-8 or min(w2)<self.w2_floor:return None
    a=np.sqrt(a2);p,q=u.T
    xx=(a+p*p/a)*self.dA;xy=p*q/a*self.dA;yy=(a+q*q/a)*self.dA
    A=self.U.T@(old.mulrows(self.U,xx)+old.mulrows(self.V,xy))
    A+=self.V.T@(old.mulrows(self.U,xy)+old.mulrows(self.V,yy))
    rhs=-self.U.T@(xx[:,None]*self.base[:,1]+xy[:,None]*self.base[:,2])
    rhs-=self.V.T@(xy[:,None]*self.base[:,1]+yy[:,None]*self.base[:,2])
    rhs+=self.zero_correction
    diagonal=A.diagonal();active=int(np.argmax(diagonal))
    K=(A+self.reg_factor*diagonal[active]*sp.eye(self.B.dim)).tocsc()
    factor=splu(K);coeff=factor.solve(rhs)
    Z=self.base+self.B.apply(coeff)
    obj=fc.actual_focal_objective(h,r,Z,self.W,self.rho,self.focal_weight,
                              self.support_weight,gradient)
    if obj is None:return None
    result=dict(objective=obj["objective"],objective_terms=obj["terms"],
        r=r,Z=Z,coeff=coeff,G=obj["G"],err=obj["err"],
        min_w2=float(min(w2)),min_lambda=float(min(a2)),
        weak_residual=float(np.max(abs(K@coeff-rhs))),
        active_reg_diagonal=active)
    self.calls+=1
    if not gradient:return result
    qr,qz=obj["radial_direct"],obj["sphere_direct"]
    qc=sum(B.T@qz[:,k] for k,B in enumerate(self.B.op))
    adj=factor.solve(qc)
    DAdj=np.stack((self.U@adj,self.V@adj),axis=1)
    DZ=Z[:,1:3]
    M=.5*(DAdj@DZ.swapaxes(1,2)+DZ@DAdj.swapaxes(1,2))
    gactive=np.column_stack((self.U[:,active].toarray().ravel(),
                             self.V[:,active].toarray().ravel()))
    M+=self.reg_factor*float(np.sum(adj*coeff))*gactive[:,:,None]*gactive[:,None,:]
    Mu=np.einsum("nij,nj->ni",M,u);trace=np.trace(M,axis1=1,axis2=2)
    state=(trace/a-old.dot(u,Mu)/a**3)[:,None]*u-2*Mu/a[:,None]
    qr[:,1:3]+=self.dA[:,None]*state
    grad=sum(B.T@qr[:,k] for k,B in enumerate(self.R.op))
    result.update(gradient=grad,adjoint=adj,radial_six_cotangent=qr,
                  sphere_six_direct_cotangent=qz)
    return result


def separated_state_jacobian(problem,current):
    u=current["r"][:,1:3];a=np.sqrt(1-np.sum(u*u,axis=1))
    p,q=u.T;D=(problem.U,problem.V);R=problem.R.op[1:3];dA=problem.dA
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
    reg_gradient=problem.reg_factor*sum(R[j].T@(dA*reg_load[:,j]) for j in range(2))
    derivatives=[];weak_errors=[]
    for alpha in range(2):
        z=current["Z"][:,1:3,alpha]
        uz=np.sum(u*z,axis=1)
        S=(uz/a)[:,None,None]*np.eye(2)[None]
        S+=(u[:,:,None]*z[:,None,:]-z[:,:,None]*u[:,None,:])/a[:,None,None]
        S+=u[:,:,None]*u[:,None,:]*(uz/a**3)[:,None,None]
        rhs=np.zeros((problem.B.dim,problem.R.dim))
        for i in range(2):
            for j in range(2):
                rhs-=(D[i].T@old.mulrows(R[j],dA*S[:,i,j])).toarray()
        rhs-=current["coeff"][:,alpha,None]*reg_gradient[None,:]
        derivative=factor.solve(rhs)
        weak_errors.append(float(np.max(abs(K@derivative-rhs))))
        derivatives.append(derivative)
    return derivatives,dict(implicit_linear_residual=weak_errors,regularizer_index=active)


def joint_state_jacobian(problem,current,drh,dzh):
    interior,info=separated_state_jacobian(problem,current)
    u=current["r"][:,1:3];a=np.sqrt(1-np.sum(u*u,axis=1))
    p,q=u.T;D=(problem.U,problem.V);dA=problem.dA
    conductivity=a[:,None,None]*np.eye(2)[None]+u[:,:,None]*u[:,None,:]/a[:,None,None]
    A=sum(D[i].T@old.mulrows(D[j],dA*conductivity[:,i,j]) for i in range(2) for j in range(2))
    diagonal=A.diagonal();active=int(np.argmax(diagonal))
    K=(A+problem.reg_factor*diagonal[active]*sp.eye(problem.B.dim)).tocsc()
    factor=splu(K)
    ga=np.column_stack([Dj[:,active].toarray().ravel() for Dj in D])
    uga=np.sum(u*ga,axis=1);ga2=np.sum(ga*ga,axis=1)
    reg_load=-ga2[:,None]*u/a[:,None]+2*uga[:,None]*ga/a[:,None]+uga[:,None]**2*u/a[:,None]**3
    dreg=problem.reg_factor*np.einsum("n,ni,nim->m",dA,reg_load,drh[:,1:3])
    result=[];errors=[]
    for alpha in range(2):
        z=current["Z"][:,1:3,alpha];uz=np.sum(u*z,axis=1)
        S=(uz/a)[:,None,None]*np.eye(2)[None]
        S+=(u[:,:,None]*z[:,None,:]-z[:,:,None]*u[:,None,:])/a[:,None,None]
        S+=u[:,:,None]*u[:,None,:]*(uz/a**3)[:,None,None]
        forcing=np.einsum("nij,njm->nim",S,drh[:,1:3])
        forcing+=np.einsum("nij,njm->nim",conductivity,dzh[:,1:3,alpha])
        rhs=-sum(D[i].T@(dA[:,None]*forcing[:,i]) for i in range(2))
        rhs-=current["coeff"][:,alpha,None]*dreg[None]
        derivative=factor.solve(rhs)
        errors.append(float(np.max(abs(K@derivative-rhs))))
        result.append(np.column_stack((interior[alpha],derivative)))
    info["waist_implicit_linear_residual"]=errors
    return result,info

def joint_normal_equations(problem,current,drh,dzh,chunk):
    started=time.perf_counter()
    dc,state_info=joint_state_jacobian(problem,current,drh,dzh)
    m0=problem.R.dim;m=m0+drh.shape[-1];H=np.zeros((m,m));g=np.zeros(m);cost=0.
    total=len(problem.rbase);rho=problem.rho
    for begin in range(0,total,chunk):
        end=min(begin+chunk,total);ids=slice(begin,end);n=end-begin
        r,Z=current["r"][ids],current["Z"][ids]
        dr=np.concatenate((np.stack([B[ids].toarray() for B in problem.R.op],axis=1),drh[ids]),axis=2)
        dZ=np.stack([np.stack([B[ids]@d for B in problem.B.op],axis=1) for d in dc],axis=2)
        dZ[:,:,:,m0:]+=dzh[ids]
        F=h.inverse_map(Z.transpose(2,0,1),r)
        dF=cb.world_variation(r,Z,dr,dZ)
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
    gradient_error=float(np.linalg.norm(g-current["joint_gradient"])/max(np.linalg.norm(g),np.linalg.norm(current["joint_gradient"]),1.e-14))
    objective_error=float(abs(cost-current["objective"])/max(cost,current["objective"],1.e-14))
    interior_gradient_error=float(np.linalg.norm(g[:m0]-current["gradient"])/max(np.linalg.norm(g[:m0]),np.linalg.norm(current["gradient"]),1.e-14))
    waist_gradient_error=float(np.linalg.norm(g[m0:]-current["joint_gradient"][m0:])/max(np.linalg.norm(g[m0:]),np.linalg.norm(current["joint_gradient"][m0:]),1.e-14))
    scale=np.sqrt(np.maximum(H.diagonal(),max(H.diagonal())*1.e-13))
    scaled=H/scale[:,None]/scale[None,:];sg=g/scale
    eigen,vectors=np.linalg.eigh(scaled)
    keep=eigen>max(eigen[-1]*1.e-9,1.e-12)
    reduction=.5*float(np.sum((vectors[:,keep].T@sg)**2/eigen[keep]))
    interior_eigen,interior_vectors=np.linalg.eigh(scaled[:m0,:m0])
    interior_keep=interior_eigen>max(interior_eigen[-1]*1.e-9,1.e-12)
    interior_reduction=.5*float(np.sum((interior_vectors[:,interior_keep].T@sg[:m0])**2/interior_eigen[interior_keep]))
    info=dict(**state_info,jacobian_adjoint_relative_error=gradient_error,
        interior_adjoint_relative_error=interior_gradient_error,waist_adjoint_relative_error=waist_gradient_error,
        interior_only_linearized_fraction_removable=interior_reduction/max(cost,1.e-30),
        added_waist_linearized_fraction_removable=(reduction-interior_reduction)/max(cost,1.e-30),
        exact_objective_relative_error=objective_error,
        normalized_eigenvalue_range=[float(eigen[0]),float(eigen[-1])],
        numerical_rank=int(sum(keep)),dimension=m,
        linearized_minimum_cost=max(0.,cost-reduction),
        linearized_fraction_removable=min(1.,max(0.,reduction/max(cost,1.e-30))),
        assembly_seconds=time.perf_counter()-started)
    if max(gradient_error,interior_gradient_error,waist_gradient_error)>3.e-7 or objective_error>3.e-10:
        raise ArithmeticError(("The complete actual Jacobian disagrees with the validated reverse adjoint",info))
    return H,g,scale,info



def separated_checkpoint(problem,c,res,fields,iteration):
    F,N,error,curvature,support,edge=fields
    temp=Path("out/actual-focal-cap-current.tmp.npz")
    np.savez_compressed(temp,six=F,N=N,labels=problem.ref.labels,
        gram_error=error,curvature=curvature,support=support,
        radial_two_jet=res["r"],sphere_chart_two_jets=res["Z"],
        radial_increment_coefficients=c,harmonic_coefficients=res["coeff"],
        old_centers=problem.R.old_centers,extra_centers=problem.R.extra_centers,
        extra_scales=problem.R.extra_scales,
        harmonic_added_centers=problem.harmonic_added_centers,
        harmonic_added_scales=problem.harmonic_added_scales,
        separate_radial_and_harmonic_spaces=True,
        radial_six_cotangent=res["radial_six_cotangent"],
        sphere_six_direct_cotangent=res["sphere_six_direct_cotangent"],
        radial_gradient=res["gradient"],edge_six=edge,iteration=iteration,phase=.025)
    temp.replace("out/actual-focal-cap-current.npz")

class SeparatedJoint(rj.RefinedJoint):
    def __init__(self,cfg):
        super().__init__(cfg)
        current_field=np.load("corrected_previous/actual-focal-cap-current.npz")
        current_waist=np.load("corrected_previous/actual-joint-waist-cap-state.npz")
        problem=self.cap
        problem.R=problem.B
        self.c=current_waist["radial_coefficients"].copy()
        self.theta=current_waist["waist_coefficients"].copy()
        fine=current_waist["hard_six"].copy()
        aligned=resample(fine,self.aligned_nodes,axis=0)
        rh,zh=h.stereographic(aligned)
        # Preserve the actual old continuous representation, not only nodal
        # values: the same baseline plus the same exact hard-radial increment.
        self.rbase=self.rbase+self.lift.forward(rh-self.hr0)
        self.zbase=self.zbase+np.stack([self.lift.forward(zh[:,:,j]-self.hz0[:,:,j]) for j in range(2)],axis=2)
        problem.rbase=self.rbase.copy();problem.base=self.zbase.copy()
        radial_restoration=float(np.max(abs(problem.rbase+problem.R.apply(self.c)-current_field["radial_two_jet"])))
        chart_restoration=float(np.max(abs(problem.base+problem.R.apply(current_field["harmonic_coefficients"])-current_field["sphere_chart_two_jets"])))
        if max(radial_restoration,chart_restoration)>float(cfg["preceding_field_restoration_gate"]):
            raise ArithmeticError(("The preceding actual eight-step field changed before enrichment",radial_restoration,chart_restoration))
        self.hard0fine=fine;self.hard0=aligned
        self.hr0,self.hz0=rh,zh
        problem.ref.hard.j=aligned
        self.refined_saved=current_waist
        mask,_=problem.bound.lifts(problem.xi,problem.bound.Zdata,True)
        centers=np.vstack((problem.R.old_centers,problem.R.extra_centers))
        scales=np.r_[np.full(len(problem.R.old_centers),2.7*.115),problem.R.extra_scales]
        added_centers=[];added_scales=[];settings=[]
        B=problem.R
        for spacing in cfg["harmonic_spacings"]:
            v=np.arange(-1.,1.0000001,float(spacing))
            points=np.stack(np.meshgrid(v,v,indexing="ij"),axis=-1).reshape(-1,2)
            points=points[problem.bound.radial_level(points)<1.11]
            points=points[cKDTree(centers).query(points)[0]>float(spacing)*.12]
            support=np.full(len(points),2.7*float(spacing))
            operators=fc.kernel_operators(problem.xi,mask,points,support)
            centers=np.vstack((centers,points));scales=np.r_[scales,support]
            B=hs.Enriched(B,operators,centers,scales)
            added_centers.append(points);added_scales.append(support)
            settings.append(dict(spacing=float(spacing),added=len(points),dimension=B.dim))
        problem.B=B;problem.U,problem.V=B.op[1:3]
        problem.harmonic_added_centers=np.vstack(added_centers)
        problem.harmonic_added_scales=np.concatenate(added_scales)
        p,q=problem.r0[:,1:3].T;a=np.sqrt(1-p*p-q*q)
        xx=(a+p*p/a)*problem.dA;xy=p*q/a*problem.dA;yy=(a+q*q/a)*problem.dA
        problem.zero_correction=problem.U.T@(xx[:,None]*problem.xi[:,1]+xy[:,None]*problem.xi[:,2])
        problem.zero_correction+=problem.V.T@(xy[:,None]*problem.xi[:,1]+yy[:,None]*problem.xi[:,2])
        problem.solve=MethodType(separated_solve,problem)
        problem.checkpoint=MethodType(separated_checkpoint,problem)
        fc.dump("out/actual-separated-spaces-prior-restoration.json",
            dict(radial=radial_restoration,sphere=chart_restoration,settings=settings,
                 prior_source_artifact=16019374093))
        self.current=problem.solve(self.c)
        if self.current is None:raise ArithmeticError("The enriched coordinate field is inadmissible")
        self.enrichment=dict(radial_functions=problem.R.dim,harmonic_functions=B.dim,
            new_settings=settings,preceding_radial_restoration=radial_restoration,
            preceding_chart_restoration=chart_restoration,
            reference="the retained actual eighth joint field, not the older diagnostic radius",
            source_artifact=16019374093)
        self.restoration={**self.restoration,"preceding_actual_pair":self.enrichment}
        fc.dump("out/actual-separated-spaces-initial.json",self.enrichment)
        print("ACTUAL_SEPARATED_SPACES_RESTORED",json.dumps(self.enrichment),flush=True)

def main(cfg):
    started=time.perf_counter();Path("out").mkdir(exist_ok=True)
    joint=SeparatedJoint(cfg);problem=joint.cap
    current,reason=joint.evaluate(joint.c,joint.theta)
    if current is None:raise ArithmeticError(("The retained actual waist-cap pair was rejected",reason))
    replay=float(np.max(abs(current["terminal"]-joint.refined_saved["state"])))
    actual_restore=dict(radial=float(np.max(abs(current["cap"]["r"]-joint.current["r"]))),
        sphere=float(np.max(abs(current["cap"]["Z"]-joint.current["Z"]))),
        actual_hard=float(np.max(abs(current["hard"]-joint.hard0fine))),waist_replay=replay)
    if max(actual_restore.values())>2.e-8:raise ArithmeticError(("Baseline actual hard lift changed retained field",actual_restore))
    diag,fields=problem.diagnostics(current["cap"])
    def belt_summary(state):
        return dict(maximum_hard_gram=max(a["summary"]["gram"] for a in state["snaps"]),
            maximum_hard_curvature=max(a["summary"]["peak"] for a in state["snaps"]),
            minimum_hard_support=min(a["summary"]["support"] for a in state["snaps"]),
            four_material_mark_error=state["curve"]["four_material_mark_error"])
    rows=[dict(iteration=0,**diag,**belt_summary(current))]
    checks=[];linear=[];mu=float(cfg["initial_damping"])
    joint.save(current,fields,0)
    print("ACTUAL_SEPARATED_SPACE_JOINT_WAIST_CAP_RESTORED",json.dumps(dict(
        saved_cap=joint.restoration,actual_pair=actual_restore,controls=joint.control_reports,initial=rows[0])),flush=True)
    for iteration in range(1,int(cfg["iterations"])+1):
        joint.restore(current)
        drh,dzh,dy,dk,dm,check=joint.boundary_columns(current)
        checks.append(dict(iteration=iteration,**check))
        np.savez_compressed("out/actual-joint-boundary-columns-current.npz",
            initial_state_columns=dy,relative_curvature_columns=dk,torsion_over_d_columns=dm,
            independent_waist_gradient=np.asarray(check["independent_waist_gradient"]),
            radial_coefficients=current["c"],waist_coefficients=current["theta"],iteration=iteration)
        H,g,scale,info=joint_normal_equations(problem,current["cap"],drh,dzh,int(cfg["chunk"]))
        linear.append(dict(iteration=iteration,**info))
        print("ACTUAL_SEPARATED_SPACE_JOINT_WAIST_CAP_FULL_JACOBIAN",json.dumps(dict(linear=linear[-1],chain=checks[-1])),flush=True)
        np.savez_compressed("out/actual-joint-normal-equations-current.npz",
            H=H,gradient=g,scale=scale,radial_coefficients=current["c"],waist_coefficients=current["theta"],
            damping=mu,iteration=iteration)
        accepted=None;trials=[];m0=problem.R.dim
        for damping_trial in range(4):
            d=-np.linalg.solve(H/scale[:,None]/scale[None,:]+mu*np.eye(len(g)),g/scale)/scale
            dr=problem.R.apply(d[:m0])+np.einsum("nkm,m->nk",drh,d[m0:])
            dki=dk@d[m0:];dmi=dm@d[m0:]
            limiter=max(float(max(abs(dr[:,0])))/float(cfg["maximum_radius_step"]),
                float(max(np.linalg.norm(dr[:,1:3],axis=1)))/float(cfg["maximum_gradient_step"]),
                float(np.max(abs(dki)))/float(cfg["maximum_waist_curvature_fraction"]),
                float(np.max(abs(dmi)))/float(cfg["maximum_waist_torsion_fraction"]),1.)
            d/=limiter;prediction=float(g@d)
            if prediction>=0:raise ArithmeticError("Nonnegative joint full physical direction")
            step=1.
            for trial in range(12):
                candidate,reason=joint.evaluate(current["c"]+step*d[:m0],current["theta"]+step*d[m0:])
                if candidate is not None:
                    reason="actual_objective"
                    if candidate["cap"]["objective"]<=current["cap"]["objective"]+1.e-4*step*prediction:
                        accepted=candidate;break
                trials.append(dict(damping=mu,step=step,reason=reason,
                    objective=None if candidate is None else candidate["cap"]["objective"]))
                del candidate
                step*=.5
            if accepted is not None:break
            mu*=10
        del drh,dzh,dy,dk,dm
        if accepted is None:
            fc.dump("out/actual-joint-no-step.json",dict(iteration=iteration,trials=trials))
            print("ACTUAL_SEPARATED_SPACE_JOINT_WAIST_CAP_NO_STEP",json.dumps(dict(iteration=iteration,trials=trials)),flush=True)
            joint.restore(current);break
        decrease=-step*float(g@d)-.5*step**2*float(d@H@d)
        ratio=(current["cap"]["objective"]-accepted["cap"]["objective"])/max(decrease,1.e-30)
        current=accepted;gc.collect()
        diag,fields=problem.diagnostics(current["cap"])
        row=dict(iteration=iteration,step=step,damping=mu,failed_trials=len(trials),trial_rejections=trials,
            actual_to_model_decrease=float(ratio),waist_coefficient_norm=float(np.linalg.norm(current["theta"])),
            **diag,**belt_summary(current))
        rows.append(row);joint.save(current,fields,iteration)
        np.savez_compressed(Path("out")/("accepted-actual-joint-"+str(iteration)+".npz"),
            six=fields[0],N=fields[1],labels=problem.ref.labels,
            radial_two_jet=current["cap"]["r"],sphere_chart_two_jets=current["cap"]["Z"],harmonic_coefficients=current["cap"]["coeff"],
            harmonic_added_centers=problem.harmonic_added_centers,harmonic_added_scales=problem.harmonic_added_scales,
            radial_coefficients=current["c"],waist_coefficients=current["theta"],
            initial_state=current["initial"],state=current["terminal"],hard_six=current["hard"],
            jets=np.asarray([a["jets"] for a in current["snaps"]]),
            actual_six=np.asarray([a["actual_six"] for a in current["snaps"]]))
        fc.dump("out/actual-joint-waist-cap-progress.json",dict(steps=rows,linearizations=linear,chain_checks=checks))
        print("ACTUAL_SEPARATED_SPACE_JOINT_WAIST_CAP_ACCEPTED",json.dumps(row),flush=True)
        mu=max(mu*.4,1.e-9) if ratio>.75 else min(mu*4,1.e4) if ratio<.25 else mu
        if diag["gram"]<=1.e-6 and diag["curvature"]<=1/problem.rho and diag["support"]>=problem.rho and diag["upper_positive_B_max"]<=1.e-8:break
    F,N,err,k,support,edge=fields
    samples=np.r_[np.flatnonzero(problem.ref.labels==0)[::6],
        np.flatnonzero(problem.ref.labels==1)[::3],np.flatnonzero(problem.ref.labels==2)[::2],
        np.flatnonzero(problem.ref.labels==3)]
    bf=np.asarray([wa.shift(a["actual_six"],joint.eta)[::max(1,len(joint.s)//192)] for a in current["snaps"]])
    balls=h.surf.pair_gates(np.vstack((F[samples,0],bf[:,:,0].reshape(-1,3))),
        np.vstack((N[samples],h.surf.unpack(bf.reshape(-1,6,3)))),.946346)
    summary=dict(restoration=joint.restoration,actual_pair_restoration=actual_restore,
        harmonic_enrichment=joint.enrichment,resampling_transpose=joint.resampling_check,controls=joint.control_reports,steps=rows,linearizations=linear,chain_checks=checks,
        balls=balls,physical_cap_evaluations=problem.calls,actual_belt_evaluations=joint.belt_calls,
        seconds=time.perf_counter()-started,previous_scalar_optimization_steps_repeated=0,
        previous_positive_amplitude_trials_repeated=0,retained_fine_replay_for_RK_stages=1,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="A new317-control actual waist/radius solve with1617 independent harmonic-coordinate functions. The preceding eight-step radius and actual hard field are restored before changing the coordinate space. Same initial metric and raw2048 waist functions; one phase, not a closed all-phase completion.")
    fc.dump("out/actual-joint-waist-cap-summary.json",summary)
    print("ACTUAL_SEPARATED_SPACE_JOINT_WAIST_CAP_FINAL",json.dumps(summary),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    args=p.parse_args();main(json.loads(args.config.read_text()))

"""Free the complete actual physical annuli using a canonical full-ring metric.

Every working ring retains all angular nodes for its exact fixed quadrature.
Only the cone sites are selected. All actual rings and all physical capsule
geometry conditions are reconstructed for nonlinear acceptance. The initial
physical shape and its diameter bound are both construction variables.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy import sparse
import clarabel
import joint_carrier_solve as S
from ambient_basis import farthest_indices
from reference_build import named
from canonical_ring_metric import CanonicalRingMetric,audit as ring_audit
from capsule_geometry import CapsuleGeometry

def triplet(A):
    return np.stack([.5*(A[...,0,0]+A[...,1,1]),.5*(A[...,0,0]-A[...,1,1]),A[...,0,1]],axis=-1)
def symmetric_triplet(A):
    return np.stack([.5*(A[...,0]+A[...,1]),.5*(A[...,0]-A[...,1]),A[...,2]/np.sqrt(2.)],axis=-1)
def transform_transpose(load,L):
    out=np.array(load,copy=True)
    out[:,1:3]=np.einsum("nji,njc->nic",L,load[:,1:3])
    H=np.stack([load[:,3],.5*load[:,4],.5*load[:,4],load[:,5]],axis=1).reshape(-1,2,2,load.shape[-1])
    T=np.einsum("nai,nabc,nbj->nijc",L,H,L)
    out[:,3]=T[:,0,0];out[:,4]=T[:,0,1]+T[:,1,0];out[:,5]=T[:,1,1]
    return out
def mesh_weights(W,faces):
    pos=W[:,0]
    a=np.linalg.norm(np.cross(pos[faces[:,1]]-pos[faces[:,0]],pos[faces[:,2]]-pos[faces[:,0]]),axis=1)/2
    out=np.zeros(len(W))
    for k in range(3):np.add.at(out,faces[:,k],a/3)
    return out

def covariant_column_scales(basis,W):
    # Constant tangent-chart normalization preserves the actual jets. Remove
    # only the initial Christoffel part when choosing a parameter scale.
    # The physical field and every geometry calculation retain the full jet.
    gamma=np.einsum("njc,nkc->njk",W[:,3:6],W[:,1:3])
    answer=np.zeros(basis.shape)
    for xyz,M in enumerate(basis.matrices):
        peaks=[abs(M[0]).max(axis=0).toarray().ravel()]
        peaks += [.4*abs(M[j]).max(axis=0).toarray().ravel() for j in (1,2)]
        for q in range(3):
            cov=M[q+3]-M[1].multiply(gamma[:,q,0,None])-M[2].multiply(gamma[:,q,1,None])
            peaks.append(.12*abs(cov).max(axis=0).toarray().ravel())
        answer[:,xyz]=1/np.maximum(np.max(peaks,axis=0),.05)
    return answer

class RingModel:
    def __init__(self,data,atlas,cfg):
        self.cfg=cfg;self.data=data
        rows=np.asarray(data["world_six_global_rows"])
        self.nr,self.na=rows.shape[:2];self.ring_count=self.nr*self.na
        self.raw=np.concatenate([rows.reshape(-1,6,3),np.asarray(data["pole_six"])])
        if self.raw.shape!=(self.ring_count+2,6,3):raise ValueError("Actual two regular pole charts are required")
        self.n=len(self.raw);self.P=float(data["period"])
        self.faces=np.asarray(data["F"],int)
        normals=np.concatenate([np.asarray(data["world_normal"]).reshape(-1,3),[[0.,-1.,0.],[0.,1.,0.]]])
        sm=np.asarray(atlas["soft_mask_six_global_rows"])
        if sm.shape==(self.nr,6):
            # The retained atlas stores its scalar mask in the common v chart:
            # every full ring has the same mask jet and zero s, ss and sv jets.
            if np.any(sm[:,[1,3,4]]!=0):
                raise ValueError("A row-only mask must have zero actual angular derivatives")
            sm=np.broadcast_to(sm[:,None,:,None],(*rows.shape[:3],1))
        elif sm.ndim==3:
            sm=sm[...,None]
        if sm.shape!=(*rows.shape[:3],1):
            raise ValueError(("The full hard-core mask uses different true charts",sm.shape,rows.shape))
        self.raw_mask=np.concatenate([sm.reshape(-1,6,1),np.zeros((2,6,1))])
        U,ss,_=np.linalg.svd(self.raw[:,1:3],full_matrices=False)
        if ss.min()<=0:raise ArithmeticError("A true source material chart collapsed")
        self.L=(U/ss[:,None,:])@U.swapaxes(1,2)
        first=np.einsum("nij,njc->nic",self.L,self.raw[:,1:3])
        signs=np.sign(np.einsum("ni,ni->n",np.cross(first[:,0],first[:,1]),normals))
        if np.any(signs==0):raise ArithmeticError("The original physical orientation was unresolved")
        self.L[:,1]*=signs[:,None];self.Linv=np.linalg.inv(self.L)
        self.W=S.transform_six(self.raw,self.L);self.mask=S.transform_six(self.raw_mask,self.L)
        allowed=(self.mask[:,0,0]>.01)&np.all(self.W[:,0]>=-1e-10,axis=1)
        candidates=self.W[allowed,0]
        bins=np.floor(candidates/cfg["orbit_grid"]).astype(int)
        _,keep=np.unique(bins,axis=0,return_index=True);candidates=candidates[keep]
        if not len(candidates):raise ArithmeticError("No actual soft geometry is available")
        self.orbits=candidates[farthest_indices(candidates,min(len(candidates),cfg["maximum_orbits"]))]
        self.basis=S.SymmetricMaskedBasis(self.W,self.mask,self.orbits,cfg["basis_radius"])
        self.scales=covariant_column_scales(self.basis,self.W)
        self.nf=int(np.prod(self.basis.shape));self.size=self.nf+1
        self.d0=float(cfg["initial_diameter_epigraph"])
        self.geometry=CapsuleGeometry(self.W,normals,rank_floor=cfg["physical_rank_floor"],
            support_floor=cfg["capsule_support_floor"],half_length=cfg["capsule_half_length"])
        self.weights=mesh_weights(self.W,self.faces)
        self.hard=np.all(self.mask==0,axis=(1,2))
        self.scalar_scales=np.array([self.d0,self.d0,cfg["capsule_support_scale"]])
    def split(self,z):
        z=np.asarray(z);C=z[:self.nf].reshape(self.basis.shape)*self.scales
        return C,self.d0+self.cfg["diameter_parameter_scale"]*z[-1]
    def variation_coefficients(self,dz):
        C=np.asarray(dz)[:self.nf].reshape(self.basis.shape)*self.scales
        return C,self.cfg["diameter_parameter_scale"]*dz[-1]
    def transpose(self,coefficient_load,diameter_load):
        return np.r_[(coefficient_load*self.scales).ravel(),diameter_load*self.cfg["diameter_parameter_scale"]]
    def full(self,z):
        C,d=self.split(z);W=self.W+self.basis.eval(C)
        raw=S.transform_six(W,self.Linv)
        metric=CanonicalRingMetric(raw[:self.ring_count].reshape(self.nr,self.na,6,3),self.P,
            self.weights[:self.ring_count].reshape(self.nr,self.na))
        geo=self.geometry.linearize(W,d)
        return W,raw,metric,geo

class RingView:
    def __init__(self,model,metric_sites,geometry_sites):
        self.model=model;self.metric_global=np.unique(np.asarray(metric_sites,int))
        if len(self.metric_global)==0 or self.metric_global.max()>=model.ring_count:
            raise ValueError("Every metric site belongs to an actual regular complete ring")
        self.rows=np.unique(self.metric_global//model.na)
        self.body_ids=(self.rows[:,None]*model.na+np.arange(model.na)).ravel()
        local_rows=np.searchsorted(self.rows,self.metric_global//model.na)
        self.metric_ids=local_rows*model.na+self.metric_global%model.na
        self.geometry_ids=np.unique(np.asarray(geometry_sites,int))
        self.Bm=model.basis.subset(self.body_ids);self.Bg=model.basis.subset(self.geometry_ids)
    def fields(self,z):
        M=self.model;C,d=M.split(z)
        wn=M.W[self.body_ids]+self.Bm.eval(C)
        raw=S.transform_six(wn,M.Linv[self.body_ids])
        wg=M.W[self.geometry_ids]+self.Bg.eval(C)
        return raw.reshape(len(self.rows),M.na,6,3),wg,d
    def variation(self,dz):
        M=self.model;C,dd=M.variation_coefficients(dz)
        dm=S.transform_six(self.Bm.eval(C),M.Linv[self.body_ids])
        return dm.reshape(len(self.rows),M.na,6,3),self.Bg.eval(C),dd
    def transpose(self,lm,lg,ld):
        M=self.model
        ln=transform_transpose(lm.reshape(-1,6,3),M.Linv[self.body_ids])
        coeff=self.Bm.transpose(ln)+self.Bg.transpose(lg)
        return M.transpose(coeff,ld)

class RingState:
    def __init__(self,view,z):
        self.view=view;self.z=np.asarray(z)
        self.raw,self.Wg,self.d=view.fields(z)
        self.metric=CanonicalRingMetric(self.raw,view.model.P)
        self.geometry=view.model.geometry.linearize(self.Wg,self.d,stations=view.geometry_ids)
        self.metric_triplets=triplet(self.metric.common.R[view.metric_ids])
        self.geometry_triplets=triplet(self.geometry.matrices).reshape(-1,3)
        self.scalars=(self.geometry.scalars/view.model.scalar_scales).ravel()
    def derivative(self,dz):
        dm,dg,dd=self.view.variation(dz)
        j=symmetric_triplet(self.metric.jvp(dm)*np.sqrt(self.metric.nr*self.metric.na))[self.view.metric_ids]
        pm,ps=self.geometry.jvp(dg,dd)
        return j,triplet(pm).reshape(-1,3),(ps/self.view.model.scalar_scales).ravel()
    def audit(self):
        rng=np.random.default_rng(202612071641)
        dz=.01*rng.normal(size=len(self.z));dm,dg,dd=self.view.variation(dz)
        lm=rng.normal(size=self.metric.residual().shape)
        lp=rng.normal(size=self.geometry.matrices.shape);ls=rng.normal(size=self.geometry.scalars.shape)
        jm=self.metric.jvp(dm);jp,js=self.geometry.jvp(dg,dd)
        left=float(np.sum(lm*jm)+np.sum(lp*jp)+np.sum(ls*js))
        lg,ld=self.geometry.vjp(lp,ls)
        grad=self.view.transpose(self.metric.vjp(lm),lg,ld)
        right=float(grad@dz);adj=abs(left-right)/max(1.,abs(left),abs(right))
        gaps=[]
        derivative=self.derivative(dz)
        target=np.r_[derivative[0].ravel(),derivative[1].ravel(),derivative[2]]
        for step in (2e-6,1e-6,5e-7):
            plus=RingState(self.view,self.z+step*dz);minus=RingState(self.view,self.z-step*dz)
            p=np.r_[plus.metric_triplets.ravel(),plus.geometry_triplets.ravel(),plus.scalars]
            m=np.r_[minus.metric_triplets.ravel(),minus.geometry_triplets.ravel(),minus.scalars]
            gaps.append(dict(step=step,relative_error=float(np.linalg.norm((p-m)/(2*step)-target)/max(np.linalg.norm(target),1e-30))))
        if adj>2e-8 or min(x["relative_error"] for x in gaps)>2e-5:
            raise ArithmeticError(("The whole physical ring/capsule chain audit failed",adj,gaps))
        return dict(adjoint_relative_error=adj,centered_parameter_derivatives=gaps,
            full_ring_integrals_and_full_psd_geometry_differentiated=True)

def batch_ring_jacobian(state):
    """Differentiate the full ring prefix in all physical columns together."""
    V=state.view;M=V.model;q=state.metric;N=q.nr*q.na;n=M.size
    T=q.T.reshape(-1,3);physical_v=q.V.reshape(-1,3);mixed=q.W.reshape(-1,3)
    h=q.h.ravel();a=q.a.ravel();b=q.b.ravel();hv=q.hv.ravel()
    L=M.Linv[V.body_ids]
    Dh=np.zeros((N,n));Da=np.zeros_like(Dh);Db=np.zeros_like(Dh);Dhv=np.zeros_like(Dh)
    for xyz,B in enumerate(V.Bm.matrices):
        us=(B[1].multiply(L[:,0,0,None])+B[2].multiply(L[:,0,1,None])).toarray()
        vs=(B[1].multiply(L[:,1,0,None])+B[2].multiply(L[:,1,1,None])).toarray()
        ms=(B[3].multiply((L[:,0,0]*L[:,1,0])[:,None])+
            B[4].multiply((L[:,0,0]*L[:,1,1]+L[:,0,1]*L[:,1,0])[:,None])+
            B[5].multiply((L[:,0,1]*L[:,1,1])[:,None])).toarray()
        us*=M.scales[:,xyz];vs*=M.scales[:,xyz];ms*=M.scales[:,xyz]
        ids=np.arange(xyz,M.nf,3)
        dh=T[:,xyz,None]*us
        da=((physical_v[:,xyz]-a*T[:,xyz])/h)[:,None]*us+T[:,xyz,None]*vs
        Dh[:,ids]=dh;Da[:,ids]=da
        Db[:,ids]=(physical_v[:,xyz,None]*vs-a[:,None]*da)/b[:,None]
        Dhv[:,ids]=((mixed[:,xyz]-hv*T[:,xyz])/h)[:,None]*us+T[:,xyz,None]*ms
    shape=(q.nr,q.na,n)
    Dh=Dh.reshape(shape);Da=Da.reshape(shape);Db=Db.reshape(shape);Dhv=Dhv.reshape(shape)
    expand=lambda x:x[...,None]
    dc=q.ds*Dh.sum(axis=1,keepdims=True);dcv=q.ds*Dhv.sum(axis=1,keepdims=True)
    dbmean=(q.ds*(Dh*expand(q.b)+expand(q.h)*Db).sum(axis=1,keepdims=True)-expand(q.average_b)*dc)/expand(q.C)
    pref=lambda x:q.ds*(np.cumsum(x,axis=1)-.5*x-.5*x[:,0:1])
    dl=pref(Dh);dlv=pref(Dhv)
    dbar=dlv-dl*expand(q.Cv/q.C)-expand(q.ell/q.C)*(dcv-expand(q.Cv/q.C)*dc)
    dd=Da-dbar
    dphase=(q.ds*(Dh*expand(q.delta)+expand(q.h)*dd).sum(axis=1,keepdims=True)-expand(q.phase)*dc)/expand(q.C)
    dp=(dd-dphase-expand(q.p)*dbmean)/expand(q.average_b)
    dr=(Db-expand(q.r)*dbmean)/expand(q.average_b)
    gp=np.zeros((N,2,2));gr=np.zeros_like(gp)
    gp[:,0,1]=gp[:,1,0]=1.;gp[:,1,1]=2*q.p.ravel();gr[:,1,1]=2*q.r.ravel()
    jp=triplet(q.common.dlog(gp))[V.metric_ids]
    jr=triplet(q.common.dlog(gr))[V.metric_ids]
    selected_p=dp.reshape(N,n)[V.metric_ids];selected_r=dr.reshape(N,n)[V.metric_ids]
    return sparse.csc_matrix((jp[:,:,None]*selected_p[:,None,:]+jr[:,:,None]*selected_r[:,None,:]).reshape(-1,n))

def cone_direction(state,cfg):
    started=time.perf_counter();V=state.view;M=V.model;n=M.size
    J=batch_ring_jacobian(state)
    gm=[];gs=[];e=np.zeros(n)
    for k in range(n):
        e[k]=1.;C,dd=M.variation_coefficients(e)
        dm,ds=state.geometry.jvp(V.Bg.eval(C),dd)
        gm.append(sparse.csc_matrix(triplet(dm).reshape(-1,1)))
        gs.append(sparse.csc_matrix((ds/M.scalar_scales).reshape(-1,1)));e[k]=0.
    A=sparse.hstack(gm,format="csc");B=sparse.hstack(gs,format="csc")
    del gm,gs
    probe=np.sin(np.arange(n)+.31)/max(1.,np.sqrt(n))
    actual=state.derivative(probe)
    multiplication=max(float(np.max(abs(J@probe-actual[0].ravel()))),
                       float(np.max(abs(A@probe-actual[1].ravel()))),
                       float(np.max(abs(B@probe-actual[2]))))
    if multiplication>cfg["jacobian_column_audit_tolerance"]:
        raise ArithmeticError(("The full batched ring/physical matrix columns differ from the direct JVP",multiplication))
    norm=np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel()/max(1,J.shape[0])+
                 np.asarray(A.power(2).sum(axis=0)).ravel()/max(1,A.shape[0])+
                 np.asarray(B.power(2).sum(axis=0)).ravel()/max(1,B.shape[0]))
    scale=np.minimum(cfg["cone_maximum_right_scale"],1/np.maximum(norm,cfg["cone_column_floor"]))
    J=(J@sparse.diags(scale)).tocsc();A=(A@sparse.diags(scale)).tocsc();B=(B@sparse.diags(scale)).tocsc()
    m=len(V.metric_ids);g=len(state.geometry_triplets)
    tau=sparse.csc_matrix((-np.ones(m),(3*np.arange(m),np.zeros(m,int))),shape=(3*m,1))
    lower=sparse.hstack([-J,tau],format="csc");upper=sparse.hstack([J,tau],format="csc")
    matrix_geometry=sparse.hstack([-A,sparse.csc_matrix((3*g,1))],format="csc")
    scalars=sparse.hstack([B,sparse.csc_matrix((len(state.scalars),1))],format="csc")
    box=sparse.hstack([sparse.eye(n,format="csc"),sparse.csc_matrix((n,1))],format="csc")
    dv=np.zeros((2,n+1));dv[0,n-1]=M.cfg["diameter_parameter_scale"]*scale[-1];dv[1,n-1]=-dv[0,n-1]
    matrix=sparse.vstack([lower,upper,matrix_geometry,scalars,box,-box,sparse.csc_matrix(dv)],format="csc")
    rhs=np.r_[state.metric_triplets.ravel(),-state.metric_triplets.ravel(),state.geometry_triplets.ravel(),
        -state.scalars,np.full(2*n,cfg["cone_scaled_parameter_box"]),
        cfg["maximum_diameter_epigraph"]-state.d,state.d-cfg["minimum_diameter_epigraph"]]
    cones=[clarabel.SecondOrderConeT(3) for _ in range(2*m+g)]
    cones.append(clarabel.NonnegativeConeT(len(state.scalars)+2*n+2))
    P=sparse.diags(np.r_[np.full(n,cfg["cone_step_penalty"]),0.],format="csc")
    objective=np.zeros(n+1);objective[-1]=1.
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=cfg["cone_iterations"]
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=cfg["cone_tolerance"]
    solved=clarabel.DefaultSolver(P,objective,matrix,rhs,cones,settings).solve()
    info=dict(status=str(solved.status),physical_parameters=M.nf,free_initial_diameter=True,
        whole_work_rings=len(V.rows),all_angular_nodes_per_ring=M.na,metric_cone_sites=m,
        geometry_sites=len(V.geometry_ids),full_geometry_matrix_cones=g,
        metric_nonzeros=int(J.nnz),geometry_nonzeros=int(A.nnz+B.nnz),
        full_batched_jacobian_multiplication_error=multiplication,
        right_scale_range=[float(scale.min()),float(scale.max())],seconds=time.perf_counter()-started)
    if solved.x is None or str(solved.status) not in ("Solved","AlmostSolved"):return None,info
    x=np.asarray(solved.x);direction=scale*x[:-1];bound=float(x[-1])
    pred=state.metric_triplets+(J@x[:-1]).reshape(m,3)
    metric_bad=np.max(abs(pred[:,0])+np.linalg.norm(pred[:,1:],axis=1)-bound)
    pgeo=state.geometry_triplets+(A@x[:-1]).reshape(g,3)
    matrix_bad=np.max(np.linalg.norm(pgeo[:,1:],axis=1)-pgeo[:,0])
    scalar_bad=np.max(state.scalars+B@x[:-1])
    dend=state.d+M.cfg["diameter_parameter_scale"]*direction[-1]
    diameter_bad=max(dend-cfg["maximum_diameter_epigraph"],cfg["minimum_diameter_epigraph"]-dend)
    violation=float(max(0,metric_bad,matrix_bad,scalar_bad,diameter_bad))
    info.update(predicted_full_log_bound=bound,maximum_original_unscaled_cone_violation=violation,
        predicted_diameter=dend,seconds=time.perf_counter()-started)
    if violation>cfg["cone_raw_tolerance"]:
        raise ArithmeticError(("An original full-matrix cone inequality failed",info))
    return direction,info

def geometry_report(geo,model):
    ev=np.linalg.eigvalsh(geo.matrices)
    bad=np.maximum(np.maximum(-ev.min(axis=(1,2)),geo.scalars.max(axis=1)),0.)
    chol=np.linalg.inv(np.linalg.cholesky(geo.G))
    curvature=np.linalg.eigvalsh(chol@geo.II@chol.swapaxes(1,2))
    result=dict(actual_initial_diameter_epigraph=geo.d,working_static_normal_radius=geo.r,
        maximum_actual_curvature=float(abs(curvature).max()),minimum_geometry_pencil_eigenvalue=float(ev.min()),
        maximum_point_diameter=float((2*geo.Xlength).max()),
        maximum_inside_ball_diameter=float((2*geo.Clength+2*geo.r).max()),
        minimum_capsule_support=float(np.einsum("ni,ni->n",geo.N,geo.V).min()),
        maximum_actual_inequality_violation=float(bad.max()),
        radius_extra_budget_is_not_a_certificate_for_the_moving_panel=True,
        continuous_geometric_validity_claimed=False)
    return result,bad

def full_state(model,z,cfg,mesh=True):
    W,raw,metric,geo=model.full(z)
    gr,bad=geometry_report(geo,model);mr=metric.diagnostics()
    hard=float(abs(W[model.hard]-model.W[model.hard]).max(initial=0))
    report=dict(metric=mr,geometry=gr,hard_six_jet_difference=hard)
    if mesh:
        pos=W[:,0];faces=model.faces
        cross=np.cross(pos[faces[:,1]]-pos[faces[:,0]],pos[faces[:,2]]-pos[faces[:,0]])
        nsum=geo.N[faces].sum(axis=1)
        oriented=np.einsum("ni,ni->n",cross,nsum)
        report["nonpositive_physical_mesh_faces"]=int(np.sum(oriented<=0))
        report["minimum_physical_mesh_face_orientation"]=float(oriented.min())
    error=np.max(abs(metric.common.loge),axis=1)
    return W,raw,metric,geo,report,error,bad

def physical_mesh_report(W,N,faces):
    pos=W[:,0]
    cross=np.cross(pos[faces[:,1]]-pos[faces[:,0]],pos[faces[:,2]]-pos[faces[:,0]])
    orientation=np.einsum("ni,ni->n",cross,N[faces].sum(axis=1))
    return dict(nonpositive_physical_mesh_faces=int(np.sum(orientation<=0)),
                minimum_physical_mesh_face_orientation=float(orientation.min()))

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    data=np.load(named(root,cfg["physical_member"]));atlas=np.load(named(root,cfg["atlas_member"]))
    S.emit("ACTUAL_CANONICAL_RING_INPUT_KEYS",dict(physical_keys=data.files,atlas_keys=atlas.files))
    model=RingModel(data,atlas,cfg);z=np.zeros(model.size)
    W,raw,metric,geo,full,error,bad=full_state(model,z,cfg)
    if full["nonpositive_physical_mesh_faces"]==len(model.faces):
        model.faces=model.faces[:,[0,2,1]]
        full.update(physical_mesh_report(W,geo.N,model.faces))
    S.save(out/"actual-whole-ring-initial-conditions.json",full)
    if full["geometry"]["maximum_actual_inequality_violation"]>cfg["actual_geometry_tolerance"]:
        raise ArithmeticError(("The original certified physical input violates the selected actual capsule constraints",full))
    if full["nonpositive_physical_mesh_faces"]:
        raise ArithmeticError(("The true complete physical mesh has mixed orientations",full))
    grid=np.arange(model.ring_count).reshape(model.nr,model.na)
    axes=np.unique(np.r_[0,1,model.na//4-1,model.na//4,model.na//2,3*model.na//4])
    metric_sites=np.unique(np.r_[grid[::cfg["metric_row_stride"],::cfg["metric_angle_stride"]].ravel(),
        grid[::cfg["axis_row_stride"]][:,axes].ravel(),
        np.argsort(error)[-cfg["initial_hot_metric_sites"]:]])
    geometry_sites=np.unique(np.r_[grid[::cfg["geometry_row_stride"],::cfg["geometry_angle_stride"]].ravel(),
        grid[::cfg["axis_row_stride"]][:,axes].ravel(),model.n-2,model.n-1,
        np.argsort(bad)[-cfg["initial_hot_geometry_sites"]:]])
    soft=model.mask[:model.ring_count,0,0].reshape(model.nr,model.na).max(axis=1)>.01
    eligible=np.flatnonzero(soft&(metric.h.min(axis=1)>.02)&(metric.b.min(axis=1)>.02))
    if len(eligible)<2:raise ArithmeticError("No regular soft ring pair is available for the independent native audit")
    audit_rows=eligible[np.array([len(eligible)//3,2*len(eligible)//3])]
    independent=ring_audit(raw[:model.ring_count].reshape(model.nr,model.na,6,3)[audit_rows],model.P)
    gaps=abs(abs(geo.C[:,1])-cfg["capsule_half_length"])
    pool=np.flatnonzero(gaps>1e-4)
    ag=np.unique(np.r_[pool[np.linspace(0,len(pool)-1,min(127,len(pool)),dtype=int)],model.n-2,model.n-1])
    av=RingView(model,grid[audit_rows,::cfg["metric_angle_stride"]].ravel(),ag)
    chain=RingState(av,z).audit()
    initial=dict(physical_vertices=model.n,physical_faces=len(model.faces),complete_material_rings=model.nr,
        actual_angular_nodes=model.na,basis_orbits=len(model.orbits),physical_parameters=model.nf,
        free_diameter_parameters=1,metric_sites=len(metric_sites),geometry_sites=len(geometry_sites),
        parameter_scales_from_true_covariant_second_jets=True,independent_ring_audit=independent,
        full_parameter_and_capsule_audit=chain,full_initial=full,
        hard_open_regions_fixed_through_two_jets=True,any_prior_physical_optimization_repeated=False)
    S.save(out/"actual-whole-ring-construction-initial.json",initial)
    S.emit("ACTUAL_CANONICAL_FULL_PHYSICAL_INITIAL",initial)
    history=[];accepted=0;stop="configured new full physical construction step count"
    def checkpoint(label):
        C,d=model.split(z)
        np.savez_compressed(out/"latest-actual-canonical-full-physical-coefficients.npz",
            parameters=z,physical_coefficients=C,initial_diameter_epigraph=d,
            basis_orbit_centers=model.orbits,basis_radius=cfg["basis_radius"],
            basis_parameter_scales=model.scales,metric_sites=metric_sites,geometry_sites=geometry_sites,
            accepted_new_physical_steps=accepted,period=model.P)
        S.save(out/"actual-canonical-full-physical-history.json",history)
        S.save(out/"latest-canonical-full-physical-summary.json",dict(label=label,full=full))
    checkpoint("original new whole physical carrier and both exact hard cores")
    for outer in range(cfg["outer_iterations"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:
            stop="configured finite native construction budget";break
        view=RingView(model,metric_sites,geometry_sites);state=RingState(view,z)
        direction,info=cone_direction(state,cfg)
        if direction is None:
            history.append(dict(outer=outer,accepted=False,linear_solve=info))
            stop="The finite full-cone subproblem returned no checked direction";checkpoint(stop);break
        dC,dd=model.variation_coefficients(direction)
        step_field=view.Bg.eval(dC)
        world=float(np.linalg.norm(step_field[:,0],axis=1).max())
        first=float(np.linalg.norm(step_field[:,1:3],axis=(1,2)).max())
        trust=min(1.,cfg["world_step_trust"]/max(world,1e-30),
            cfg["first_jet_step_trust"]/max(first,1e-30),cfg["diameter_step_trust"]/max(abs(dd),1e-30))
        proposed=direction*trust
        np.savez_compressed(out/("proposed-actual-canonical-direction-%03d.npz"%outer),
            unscaled_direction=direction,trust_scaled_direction=proposed,at_parameters=z,
            metric_sites=metric_sites,geometry_sites=geometry_sites)
        attempts=[];chosen=None;extra_m=[];extra_g=[]
        for ls in range(cfg["line_search_steps"]):
            factor=2.**(-ls)
            try:
                candidate=z+factor*proposed
                cand=full_state(model,candidate,cfg,mesh=False)
                cw,cr,cm,cg,report,ce,cb=cand
                decrease=report["metric"]["maximum_absolute_log_eigenvalue"]<full["metric"]["maximum_absolute_log_eigenvalue"]-cfg["minimum_log_peak_decrease"]*factor
                feasible=report["geometry"]["maximum_actual_inequality_violation"]<=cfg["actual_geometry_tolerance"]
                hard=report["hard_six_jet_difference"]<=cfg["hard_jet_tolerance"]
                entry=dict(scale=factor,full_metric_decreasing=bool(decrease),
                    full_capsule_geometry_feasible=bool(feasible),hard_two_jets_preserved=bool(hard),full=report)
                attempts.append(entry)
                if not decrease:
                    extra_m.extend(np.argsort(ce)[-cfg["new_metric_sites_per_trial"]:].tolist())
                if not feasible:
                    extra_g.extend(np.argsort(cb)[-cfg["new_geometry_sites_per_trial"]:].tolist())
                if not (decrease and feasible and hard):continue
                report.update(physical_mesh_report(cw,cg.N,model.faces))
                if report["nonpositive_physical_mesh_faces"]:continue
                z=candidate;W,raw,metric,geo,full,error,bad=cand
                accepted+=1;chosen=factor;break
            except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as exc:
                attempts.append(dict(scale=factor,error=repr(exc)))
        rec=dict(outer=outer,new_physical_steps_accepted=accepted,accepted_scale=chosen,
            whole_world_trust=trust,unscaled_world_displacement=world,unscaled_first_jet_change=first,
            unscaled_diameter_change=float(dd),linear_solve=info,trials=attempts,full=full)
        history.append(rec);checkpoint("accepted complete new physical field" if chosen is not None else "no nonlinear acceptance")
        S.emit("ACTUAL_CANONICAL_FULL_PHYSICAL_UPDATE",rec)
        # The finite active set follows actual full-mesh extrema, never only
        # a nearby or averaged metric. No one-sided relative-peak gate is added.
        extra_m.extend(np.argsort(error)[-cfg["new_metric_sites_per_trial"]:].tolist())
        gm=np.linalg.eigvalsh(geo.matrices)
        active_score=np.maximum(-gm.min(axis=(1,2)),(geo.scalars/model.scalar_scales).max(axis=1))
        extra_g.extend(np.argsort(active_score)[-cfg["new_geometry_sites_per_trial"]:].tolist())
        new_m=np.setdiff1d(np.asarray(extra_m,int),metric_sites)[:cfg["maximum_new_metric_sites"]]
        new_g=np.setdiff1d(np.asarray(extra_g,int),geometry_sites)[:cfg["maximum_new_geometry_sites"]]
        metric_sites=np.unique(np.r_[metric_sites,new_m]);geometry_sites=np.unique(np.r_[geometry_sites,new_g])
        rec.update(new_actual_metric_sites=new_m.tolist(),new_actual_geometry_sites=new_g.tolist())
        checkpoint("actual full-field working set updated")
        if chosen is None and not len(new_m) and not len(new_g):
            stop="No checked step from this finite physical basis and current full-field extrema";break
    C,d=model.split(z)
    save_fields={key:np.asarray(data[key]) for key in data.files}
    save_fields.update(world_six_global_rows=raw[:model.ring_count].reshape(model.nr,model.na,6,3),
        pole_six=raw[-2:],world_normal=geo.N[:model.ring_count].reshape(model.nr,model.na,3),
        V=W[:,0],F=model.faces,physical_six_normalized=W,source_chart_transform=model.L,
        soft_mask_six_global_rows=model.raw_mask[:model.ring_count].reshape(model.nr,model.na,6,1),
        soft_mask_pole_six=model.raw_mask[-2:],physical_coefficients=C,
        basis_orbit_centers=model.orbits,basis_radius=cfg["basis_radius"],basis_parameter_scales=model.scales,
        initial_diameter_epigraph=d,static_normal_radius_budget=geo.r,
        canonical_shear_p=metric.p,canonical_normal_spacing_ratio=metric.r,
        canonical_circumference=metric.C,canonical_normal_spacing_mean=metric.average_b,
        canonical_mean_phase=metric.phase,full_material_area_weights=model.weights,
        new_physical_steps_accepted=accepted)
    np.savez_compressed(out/"complete-actual-canonical-physical-annuli-with-both-exact-hard-cores.npz",**save_fields)
    result=dict(seconds=time.perf_counter()-began,new_physical_steps_accepted=accepted,stop=stop,
        initial=initial,final_full=full,metric_sites=len(metric_sites),geometry_sites=len(geometry_sites),
        full_integrals_are_fixed_angular_quadrature=True,continuous_integrals_not_yet_certified=True,
        continuous_new_geometry_not_yet_certified=True,moving_panel_not_certified_for_changed_shape=True,
        final_metric_and_parameters_not_frozen=True,completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_CANONICAL_FULL_PHYSICAL_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

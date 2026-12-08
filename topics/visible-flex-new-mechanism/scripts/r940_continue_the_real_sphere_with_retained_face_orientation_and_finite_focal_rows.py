"""Continue the genuine polar sphere with a proved finite focal reserve.

The physical basis is affine. All four exact cap parameters and both closed
waist parameters are held at the ACTUAL retained values in this continuation.
This is essential: a nonlinear hard-shape JVP cannot stand for a finite
physical displacement in the quadratic focal theorem.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy import sparse
import clarabel
import actual_face_orientation as FO
import polar_joint_base as B
from finite_focal_reserve import FiniteFocalReserve,audit_finite_focal_algebra

S,C=B.S,B.C
BaseModel,BaseState=B.Model,B.State
old_full_state,old_full_linear_check=B.full_state,B.full_linear_check
old_save,old_emit=S.save,S.emit
RUN_OUT=None

def active_ids(M):
    return np.r_[np.arange(2*M.nf+M.nafree),M.size-1].astype(np.int64)

def assert_affine_direction(M,direction):
    k=2*M.nf+M.nafree
    if np.max(abs(np.asarray(direction)[k:M.size-1]),initial=0)>1e-15:
        raise ArithmeticError("A nonlinear cap or waist increment entered the affine focal step")

class Model(BaseModel):
    def __init__(self,data,atlas,cfg):
        super().__init__(data,atlas,cfg)
        self.active=active_ids(self)
        # Fix one genuine local coordinate TWO-jet at each material station.
        # x(y)=x0+y-Gamma0[y,y]/2 has identity first derivative.  Apply its
        # chain rule to every physical, coordinate and scalar-mask field.
        # The coefficients Gamma0 stay fixed for this entire continuation.
        self.original_W=self.W
        self.fixed_connection=np.empty((self.n,3,2),dtype=np.longdouble)
        maximum_raw_second=0.;maximum_connection=0.
        for start in range(0,self.n,16384):
            stop=min(self.n,start+16384);w=self.W[start:stop].astype(np.longdouble)
            a,b=w[:,1],w[:,2];h=w[:,3:6]
            g00=np.sum(a*a,axis=1);g01=np.sum(a*b,axis=1);g11=np.sum(b*b,axis=1)
            det=g00*g11-g01*g01
            if np.any(det<=0):raise ArithmeticError("The actual parent tangent frame collapsed")
            ha=np.sum(h*a[:,None],axis=2);hb=np.sum(h*b[:,None],axis=2)
            gam=self.fixed_connection[start:stop]
            gam[:,:,0]=(ha*g11[:,None]-hb*g01[:,None])/det[:,None]
            gam[:,:,1]=(hb*g00[:,None]-ha*g01[:,None])/det[:,None]
            maximum_raw_second=max(maximum_raw_second,float(np.max(abs(h))))
            maximum_connection=max(maximum_connection,float(np.max(abs(gam))))
        self.W=self.change_second_coordinates(self.W,-1)
        self.Y=self.change_second_coordinates(self.Y,-1)
        self.mask=self.change_second_coordinates(self.mask,-1)
        # Evaluate the genuine ambient basis in the new jets.  Subtracting
        # Gamma0 from already rounded sparse Hessian columns would retain the
        # cancellation which this fixed coordinate change is meant to remove.
        self.basis=S.SymmetricMaskedBasis(self.W,self.mask,self.orbits,cfg["basis_radius"])
        self.scales=C.covariant_column_scales(self.basis,self.W)
        for xyz,axis in enumerate(self.basis.matrices):
            maximum=np.max(np.stack([abs(axis[j]).max(axis=0).toarray().ravel()
                                     for j in (0,1,2)]),axis=0)
            self.qscales[:,xyz]=cfg["coordinate_parameter_scale"]/np.maximum(maximum,.05)
        self.qbase=B.sphere_six(self.Y)[0]
        # The retained physical W already includes these actual cap and waist
        # shapes. No nonlinear change or unused full-domain derivative columns
        # are evaluated when all six corresponding parameters are frozen.
        self.actual_cap_report=dict(self.cap.last_report)
        self.actual_waist_report=dict(self.waist.last_report)
        self.frozen_zero=np.zeros_like(self.W)
        self.focal_gamma=None;self.focal_gamma_radius=None
        self.focal_weight_base=None;self.latest_complete=None
        self.focal_weight_updates=[]
        differences=dict(first_form=0.,second_form=0.,normal=0.,scalar=0.,
                         coordinate_roundtrip_relative=0.,residual_connection=0.)
        for start in range(0,self.n,16384):
            ids=np.arange(start,min(self.n,start+16384))
            old=self.geometry.linearize(self.original_W[ids],self.d0,stations=ids)
            new=self.geometry.linearize(self.W[ids],self.d0,stations=ids)
            for name,x,y in (("first_form",old.G,new.G),("second_form",old.II,new.II),
                             ("normal",old.N,new.N),("scalar",old.scalars,new.scalars)):
                differences[name]=max(differences[name],float(np.max(abs(x-y))))
            restored=self.change_second_coordinates(self.W[ids],1,ids)
            differences["coordinate_roundtrip_relative"]=max(
                differences["coordinate_roundtrip_relative"],float(np.max(
                    abs(restored-self.original_W[ids])/np.maximum(1.,abs(self.original_W[ids])))))
            connection=np.einsum("njc,nkc->njk",self.W[ids,3:6],self.W[ids,1:3])
            differences["residual_connection"]=max(differences["residual_connection"],
                                                       float(np.max(abs(connection))))
        if differences["second_form"]>cfg["actual_geometry_tolerance"]:
            raise ArithmeticError(("The fixed coordinate transformation changed actual geometry",differences))
        if differences["coordinate_roundtrip_relative"]>2e-12:
            raise ArithmeticError(("The fixed coordinate two-jet did not invert",differences))
        self.fixed_coordinate_report=dict(
            actual_stations=self.n,longdouble_mantissa_bits=int(np.finfo(np.longdouble).nmant),
            maximum_original_normalized_second_jet=maximum_raw_second,
            maximum_fixed_connection=maximum_connection,
            maximum_transformed_second_jet=float(np.max(abs(self.W[:,3:6]))),
            maximum_transformed_coordinate_second_jet=float(np.max(abs(self.Y[:,3:6]))),
            actual_complete_parent_geometry_differences=differences,
            coordinate_two_jet_is_fixed_and_reversible=True,
            every_basis_and_scalar_mask_rebuilt_in_the_same_coordinates=True,
            output_jets_restored_to_the_original_material_coordinates=True,
            six_actual_hard_shape_parameters_fixed=True,
            no_original_audit_or_geometric_tolerance_relaxed=True)
        old_save(RUN_OUT/"new-fixed-coordinate-two-jet-audit.json",self.fixed_coordinate_report)
        old_emit("ACTUAL_FIXED_COORDINATE_TWO_JET_AUDIT",self.fixed_coordinate_report)
    def change_second_coordinates(self,V,sign,ids=None):
        V=np.asarray(V);result=np.array(V,copy=True)
        for start in range(0,len(V),16384):
            stop=min(len(V),start+16384)
            take=slice(start,stop) if ids is None else np.asarray(ids)[start:stop]
            gamma=self.fixed_connection[take]
            first=V[start:stop,1:3].astype(np.longdouble)
            h=V[start:stop,3:6].astype(np.longdouble)
            correction=gamma[:,:,0,None]*first[:,None,0]+gamma[:,:,1,None]*first[:,None,1]
            result[start:stop,3:6]=np.asarray(h+sign*correction,dtype=V.dtype)
        return result
    def cap_data(self,z,ids=None):
        assert_affine_direction(self,z)
        zero=self.frozen_zero if ids is None else np.zeros((len(ids),6,3))
        return (zero,)*(self.nc+1)
    def waist_data(self,z,ids=None):
        assert_affine_direction(self,z)
        zero=self.frozen_zero if ids is None else np.zeros((len(ids),6,3))
        return (zero,)*(self.nw+1)
    def full(self,z):
        assert_affine_direction(self,z)
        A,Q,a,d=self.split(z)
        F=self.W+self.basis.eval(A);Y=self.Y+self.basis.eval(Q)
        metric=B.JointRotationalMetric(F,Y,self.radial,a,self.weights)
        return F,Y,metric,self.geometry.linearize(F,d)
    def variation(self,dz,z):
        assert_affine_direction(self,z);assert_affine_direction(self,dz)
        A,Q,a,d=self.split(dz)
        return self.basis.eval(A),self.basis.eval(Q),a,d-self.d0
    def export_material_six(self,F,Q,Y):
        # Restore the INCREMENT before adding the retained original parent.
        # This keeps zero changes exactly zero even at fixed polar hard jets.
        delta=self.change_second_coordinates(F-self.W,1)
        original_F=self.original_W+delta
        physical_raw=self.raw+S.transform_six(delta,self.Linv)
        q_raw=S.transform_six(self.change_second_coordinates(Q,1),self.Linv)
        y_raw=S.transform_six(self.change_second_coordinates(Y,1),self.Linv)
        if np.max(abs(physical_raw[self.hard]-self.raw[self.hard]),initial=0)>self.cfg["hard_jet_tolerance"]:
            raise ArithmeticError("The actual original-material hard six-jets changed on export")
        return original_F,physical_raw,q_raw,y_raw

class AffineView(B.View):
    def fields(self,z):
        M=self.model;assert_affine_direction(M,z);A,Q,a,d=M.split(z)
        return (M.W[self.mi]+self.Bm.eval(A),M.Y[self.mi]+self.Bm.eval(Q),a,
                M.W[self.gi]+self.Bg.eval(A),d)
    def variation(self,dz,z):
        M=self.model;assert_affine_direction(M,z);assert_affine_direction(M,dz)
        A,Q,a,d=M.split(dz)
        return self.Bm.eval(A),self.Bm.eval(Q),a,self.Bg.eval(A),d-M.d0
    def transpose(self,lf,ly,la,lg,ld,z):
        M=self.model;assert_affine_direction(M,z)
        return M.transpose(self.Bm.transpose(lf)+self.Bg.transpose(lg),
                           self.Bm.transpose(ly),la,ld,np.zeros(M.nc),np.zeros(M.nw))

def new_reserve(M,F,r,ids=None):
    rmax=max(float(r),.1*M.cfg["maximum_diameter_epigraph"]+.001)
    if M.focal_gamma is None:
        g=M.cfg["focal_initial_gamma"];gr=M.cfg["focal_initial_gamma_radius"]
    else:
        take=slice(None) if ids is None else np.asarray(ids,int)
        g=M.focal_gamma[take];gr=M.focal_gamma_radius[take]
    return FiniteFocalReserve(F,r,rmax,
        tangent_norm_bound=M.cfg["focal_tangent_frobenius_bound"],gamma=g,gamma_radius=gr)

def full_state(M,z,cfg,mesh=True):
    result=old_full_state(M,z,cfg,mesh=mesh)
    if M.latest_complete is None:
        metrics=result["report"]["metric"]
        expected=cfg["retained_parent_metric"]
        errors={key:abs(float(metrics[key])-float(value)) for key,value in expected.items()}
        if max(errors.values(),default=0.)>cfg["parent_metric_reconstruction_tolerance"]:
            raise ArithmeticError(("The actual retained polar metric did not reconstruct",errors,metrics,expected))
        result["report"]["retained_parent_metric_reconstruction_errors"]=errors
    M.latest_complete=result
    return result

def current_full(M,z):
    full=M.latest_complete
    if full is None or not np.array_equal(full["parameters"],z):
        full=full_state(M,z,M.cfg,mesh=False)
    return full

def full_reserve(M,full):
    if "_finite_focal" not in full:
        full["_finite_focal"]=new_reserve(M,full["F"],full["geometry"].r)
    return full["_finite_focal"]

class State(BaseState):
    def __init__(self,V,z):
        super().__init__(V,z)
        self.focal=new_reserve(V.model,self.Fg,self.geometry.r,V.gi)
    def refresh_weights(self):
        M=self.view.model
        self.focal.set_majorizers(M.focal_gamma[self.view.gi],
                                  M.focal_gamma_radius[self.view.gi])
    def derivative(self,dz):
        V=self.view;M=V.model
        dF,dY,da,dG,dd=V.variation(dz,self.z)
        jm=C.symmetric_triplet(self.metric.jvp(dF,dY,da)/self.metric.common.sqrt_weight[:,None])
        gp,gs=self.geometry.jvp(dG,dd)
        dQ,qc,dh=B.coordinate_derivatives(self.metric,M,V.mi,dY,da)
        focal=self.focal.linear_fields(dG,.1*dd)
        return dict(metric=jm.ravel(),geometry=C.triplet(gp).ravel(),
            scalars=np.r_[(gs/M.scalar_scales).ravel(),qc],
            world=dG[:,0].ravel(),physical_first=dG[:,1:3].ravel(),
            coordinate_position=dQ[:,0].ravel(),
            coordinate_first=(self.metric.root_density[:,None,None]*dQ[:,1:3]).ravel(),
            log_density=dh,
            focal_quadratic=focal["convex_quadratic_coordinates"].ravel(),
            tangent_A=focal["A"].ravel(),
            mesh_orientation=(self.face_rows.derivative(dz) if hasattr(self,"face_rows") else np.zeros(0)))
    def audit(self):
        M=self.view.model;rng=np.random.default_rng(202612072259)
        dz=np.zeros(M.size);dz[M.active]=.01*rng.normal(size=len(M.active))
        dz[-1]=-abs(dz[-1])
        dF,dY,da,dG,dd=self.view.variation(dz,self.z)
        ml=rng.normal(size=self.metric.residual().shape)
        gl=rng.normal(size=self.geometry.matrices.shape)
        sl=rng.normal(size=self.geometry.scalars.shape)
        gp,gs=self.geometry.jvp(dG,dd)
        left=float(np.sum(ml*self.metric.jvp(dF,dY,da))+np.sum(gl*gp)+np.sum(sl*gs))
        lf,ly,la=self.metric.vjp(ml);lg,ld=self.geometry.vjp(gl,sl)
        right=float(self.view.transpose(lf,ly,la,lg,ld,self.z)@dz)
        adj=abs(left-right)/max(1.,abs(left),abs(right))
        derivative=self.derivative(dz)
        target=np.r_[derivative["metric"],derivative["geometry"],derivative["scalars"]]
        fd=[]
        for h in (2e-5,5e-6,1e-6):
            plus=State(self.view,self.z+h*dz);minus=State(self.view,self.z-h*dz)
            a=np.r_[plus.mt.ravel(),plus.gt.ravel(),plus.sc]
            b=np.r_[minus.mt.ravel(),minus.gt.ravel(),minus.sc]
            fd.append(dict(step=h,relative_error=float(np.linalg.norm((a-b)/(2*h)-target)/
                                                       max(np.linalg.norm(target),1e-30))))
        cov=self.focal.linear_fields(dG,.1*dd)["linear_pencil_increment"]
        cov=cov.copy();negative=self.geometry.sign<0;cov[negative]=cov[negative,::-1]
        transformed=np.einsum("nai,nsij,nbj->nsab",self.focal.L,gp[:,:2],self.focal.L)
        agreement=float(np.max(abs(cov-transformed)))
        factor=1.
        for _ in range(24):
            finite=self.focal.actual_step_report(factor*dG,factor*.1*dd)
            if not finite["trust_or_radius_failures"]:break
            factor*=.5
        plus_fields=self.view.fields(self.z+factor*dz)
        affine_error=float(max(np.max(abs(plus_fields[0]-self.F-factor*dF)),
                               np.max(abs(plus_fields[3]-self.Fg-factor*dG))))
        if adj>2e-8 or min(x["relative_error"] for x in fd)>3e-5 or agreement>2e-10:
            raise ArithmeticError(("The new affine metric/focal chain failed",adj,fd,agreement))
        if affine_error>2e-12 or finite["trust_or_radius_failures"] or finite["inner_pass_but_actual_fail"]:
            raise ArithmeticError(("The true finite field audit failed",affine_error,finite))
        if finite["minimum_proved_matrix_difference"]< -2e-10:
            raise ArithmeticError(("The new finite focal matrix lower bound failed",finite))
        return dict(adjoint_relative_error=adj,centered_parameter_derivatives=fd,
            current_covariant_focal_jvp_agreement=agreement,
            actual_affine_physical_increment_error=affine_error,
            fixed_reversible_coordinate_two_jet=M.fixed_coordinate_report,
            finite_step_factor=factor,actual_finite_focal_check=finite,
            frozen_true_cap_parameters=M.cap_parameters(self.z).tolist(),
            frozen_true_closed_waist_parameters=M.waist_parameters(self.z).tolist(),
            true_coordinate_and_density_modulus_paths_included=True)

def padded(J,nextra):
    return sparse.hstack([J,sparse.csc_matrix((J.shape[0],nextra+1))],format="csc")

def norm_rows(J,width,limit,nextra):
    count=J.shape[0]//width
    if count*width!=J.shape[0]:raise ValueError("Malformed physical norm block")
    q=J.tocoo();row=(q.row//width)*(width+1)+1+q.row%width
    A=sparse.csc_matrix((-q.data,(row,q.col)),
        shape=(count*(width+1),J.shape[1]+nextra+1))
    rhs=np.zeros(count*(width+1));rhs[::width+1]=limit
    return A,rhs,[clarabel.SecondOrderConeT(width+1) for _ in range(count)]

def solve_cone(state,cfg,reserved):
    began=time.perf_counter();V=state.view;M=V.model;ids=M.active;n=len(ids)
    m,ng=len(V.mi),len(V.gi);ne=ng if reserved else 0;nv=n+ne+1
    state.face_rows=FO.FaceRows(M,state.z,current_full(M,state.z),cfg,AffineView,B.JointRotationalMetric)
    keys=("metric","geometry","scalars","world","physical_first",
          "coordinate_position","coordinate_first","log_density","focal_quadratic","tangent_A","mesh_orientation")
    columns={key:[] for key in keys};unit=np.zeros(M.size)
    for k in ids:
        unit[k]=1.;der=state.derivative(unit)
        for key in keys:columns[key].append(sparse.csc_matrix(der[key][:,None]))
        unit[k]=0.
    jac={key:sparse.hstack(columns[key],format="csc") for key in keys}
    del columns
    probe=np.sin(np.arange(n)+.71)/np.sqrt(n);full_probe=np.zeros(M.size);full_probe[ids]=probe
    direct=state.derivative(full_probe)
    if not hasattr(M,"true_face_orientation_audit"):
        M.true_face_orientation_audit=state.face_rows.audit(.01*full_probe)
        S.save(RUN_OUT/"new-actual-face-orientation-jvp-audit.json",M.true_face_orientation_audit)
        S.emit("ACTUAL_COMPLETE_MESH_ORIENTATION_JVP",M.true_face_orientation_audit)
    agreement={key:float(np.max(abs(jac[key]@probe-direct[key]),initial=0)) for key in keys}
    if max(agreement.values())>cfg["jacobian_column_audit_tolerance"]:
        raise ArithmeticError(("New cone columns disagree with the independent physical JVP",agreement))
    norm=np.sqrt(sum(np.asarray(jac[key].power(2).sum(axis=0)).ravel()/max(1,jac[key].shape[0])
                     for key in ("metric","geometry","scalars")))
    scale=np.minimum(cfg["cone_maximum_right_scale"],1/np.maximum(norm,cfg["cone_column_floor"]))
    for key in keys:jac[key]=(jac[key]@sparse.diags(scale)).tocsc()
    J,A,SC=jac["metric"],jac["geometry"],jac["scalars"]
    tau=sparse.csc_matrix((-np.ones(m),(3*np.arange(m),np.zeros(m,int))),shape=(3*m,1))
    zero=sparse.csc_matrix((3*m,ne))
    blocks=[sparse.hstack([-J,zero,tau],format="csc"),
            sparse.hstack([J,zero,tau],format="csc")]
    rhs=[state.mt.ravel(),-state.mt.ravel()]
    cones=[clarabel.SecondOrderConeT(3) for _ in range(2*m)]
    if reserved:
        gram=C.triplet(state.geometry.G)
        station=np.repeat(np.arange(ng),6)
        rows=(9*np.arange(ng)[:,None]+np.arange(6)[None,:]).ravel()
        values=np.repeat(gram[:,None,:],2,axis=1).ravel()
        eta_gram=sparse.csc_matrix((values,(rows,station)),shape=(9*ng,ng))
        geometry=sparse.hstack([-A,eta_gram,sparse.csc_matrix((9*ng,1))],format="csc")
    else:geometry=padded(-A,0)
    blocks.append(geometry);rhs.append(state.gt.ravel())
    cones.extend(clarabel.SecondOrderConeT(3) for _ in range(3*ng))
    trusts=[("world",3,cfg["world_step_trust"]),("physical_first",6,cfg["first_jet_step_trust"]),
            ("coordinate_position",3,cfg["coordinate_position_trust"]),
            ("coordinate_first",6,cfg["coordinate_first_jet_trust"]),
            ("tangent_A",4,cfg["focal_tangent_frobenius_bound"])]
    for key,width,limit in trusts:
        ma,rr,cc=norm_rows(jac[key],width,limit,ne);blocks.append(ma);rhs.append(rr);cones.extend(cc)
    if reserved:
        # eta >= ||C dz||^2 by one exact 14-dimensional Lorentz cone/site.
        sigma=cfg["focal_epigraph_scale"];q=jac["focal_quadratic"].tocoo()
        qr=(q.row//12)*14+2+q.row%12
        rr=np.r_[qr,14*np.arange(ng),14*np.arange(ng)+1]
        cc=np.r_[q.col,n+np.arange(ng),n+np.arange(ng)]
        vv=np.r_[-2*np.sqrt(sigma)*q.data,-np.ones(ng),-np.ones(ng)]
        blocks.append(sparse.csc_matrix((vv,(rr,cc)),shape=(14*ng,nv)))
        right=np.zeros(14*ng);right[::14]=sigma;right[1::14]=-sigma;rhs.append(right)
        cones.extend(clarabel.SecondOrderConeT(14) for _ in range(ng))
    # Exact finite affine point-diameter constraint: ||2(X+dX)|| <= d+dd.
    q=jac["world"].tocoo();rr=np.r_[(q.row//3)*4+1+q.row%3,4*np.arange(ng)]
    cc=np.r_[q.col,np.full(ng,n-1)]
    ddscale=M.cfg["diameter_parameter_scale"]*scale[-1]
    vv=np.r_[-2*q.data,np.full(ng,-ddscale)]
    blocks.append(sparse.csc_matrix((vv,(rr,cc)),shape=(4*ng,nv)))
    right=np.empty((ng,4));right[:,0]=state.d;right[:,1:]=2*state.Fg[:,0]
    rhs.append(right.ravel());cones.extend(clarabel.SecondOrderConeT(4) for _ in range(ng))
    scalar_blocks=[padded(SC,ne),padded(-jac["mesh_orientation"],ne)]
    scalar_rhs=[-state.sc,np.full(2*len(state.face_rows.face_ids),1-state.face_rows.floor)]
    H=padded(jac["log_density"],ne)
    scalar_blocks.extend([H,-H]);scalar_rhs.extend([np.full(m,cfg["log_density_step_trust"])]*2)
    box=padded(sparse.eye(n,format="csc"),ne)
    scalar_blocks.extend([box,-box]);scalar_rhs.extend([np.full(n,cfg["cone_scaled_parameter_box"])]*2)
    diameter=np.zeros((4,nv));diameter[:,n-1]=[ddscale,-ddscale,ddscale,-ddscale]
    scalar_blocks.append(sparse.csc_matrix(diameter))
    scalar_rhs.append(np.array([cfg["maximum_diameter_epigraph"]-state.d,
        state.d-cfg["minimum_diameter_epigraph"],cfg["diameter_step_trust"],cfg["diameter_step_trust"]]))
    modulus_index=2*M.nf+M.nafree-1
    alpha_scale=M.radial_scale*scale[modulus_index]
    modulus=np.zeros((4,nv));modulus[:,modulus_index]=[alpha_scale,-alpha_scale,alpha_scale,-alpha_scale]
    scalar_blocks.append(sparse.csc_matrix(modulus))
    scalar_rhs.append(np.array([cfg["maximum_modulus_increment"]-state.a[-1],
        state.a[-1]-cfg["minimum_modulus_increment"],cfg["modulus_step_trust"],cfg["modulus_step_trust"]]))
    scalar=sparse.vstack(scalar_blocks,format="csc");br=np.concatenate(scalar_rhs)
    blocks.append(scalar);rhs.append(br);cones.append(clarabel.NonnegativeConeT(len(br)))
    matrix=sparse.vstack(blocks,format="csc");right=np.concatenate(rhs)
    objective=np.zeros(nv);objective[-1]=1.
    P=sparse.diags(np.r_[np.full(n,cfg["cone_step_penalty"]),np.zeros(ne+1)],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=cfg["cone_iterations"]
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=cfg["cone_tolerance"]
    solution=clarabel.DefaultSolver(P,objective,matrix,right,cones,settings).solve()
    cone_index=int(getattr(M,"native_raw_focal_cone_count",0))
    M.native_raw_focal_cone_count=cone_index+1
    raw_member="actual-joint-focal-raw-cone-%03d.npz"%cone_index
    np.savez_compressed(RUN_OUT/raw_member,
        solver_vector=np.array([]) if solution.x is None else np.asarray(solution.x),
        solver_status=np.asarray(str(solution.status)),right_scales=scale,
        physical_and_coordinate_active_ids=ids,base_parameters=state.z,
        metric_sites=state.view.mi,geometry_sites=state.view.gi,
        focal_gamma=state.focal.gamma,focal_gamma_radius=state.focal.gamma_radius,
        retained_actual_face_ids=state.face_rows.face_ids,
        actual_face_physical_normalizers=state.face_rows.pbase,
        actual_face_chart_normalizers=state.face_rows.qbase,
        actual_reserved_cone=np.asarray(bool(reserved)),
        raw_unqualified_vectors_are_never_accepted=np.asarray(True))
    report=dict(status=str(solution.status),parameters=n,physical_parameters=M.nf,
        raw_solver_iterate_member=raw_member,solver_iterations=int(solution.iterations),
        solver_primal_residual=float(solution.r_prim),solver_dual_residual=float(solution.r_dual),
        solver_primal_objective=float(solution.obj_val),solver_dual_objective=float(solution.obj_val_dual),
        solver_solve_seconds=float(solution.solve_time),
        coordinate_parameters=M.nf,finite_focal_epigraph_parameters=ne,
        nonlinear_cap_and_waist_parameters_frozen=True,
            fixed_reversible_coordinate_two_jet_used=True,
            exported_jets_use_the_original_material_coordinates=True,
        frozen_positive_cap_parameters=M.cap_parameters(state.z).tolist(),
        frozen_closed_waist_parameters=M.waist_parameters(state.z).tolist(),
        free_internal_radial_parameters=M.radial.internal_count,
        free_polar_radial_parameters=M.radial.polar_count,free_conformal_modulus_parameters=1,
        free_diameter_parameters=1,metric_sites=m,geometry_sites=ng,
        matrix_rows=int(matrix.shape[0]),matrix_nonzeros=int(matrix.nnz),
        full_column_jvp_errors=agreement,right_scale_range=[float(scale.min()),float(scale.max())],
        actual_quadratic_focal_reserve_enforced=bool(reserved),
        exact_affine_point_diameter_cones=True,
        retained_actual_orientation_faces=len(state.face_rows.face_ids),
        actual_face_orientation_jvp_audit=M.true_face_orientation_audit,
        complete_nonlinear_face_orientation_acceptance_unchanged=True,
        seconds=time.perf_counter()-began)
    if solution.x is None or str(solution.status) not in ("Solved","AlmostSolved"):
        return None,report
    x=np.asarray(solution.x);primary=x[:n];direction=np.zeros(M.size);direction[ids]=primary*scale
    bound=float(x[-1]);pred=state.mt+(J@primary).reshape(m,3)
    pg=(state.gt+(A@primary).reshape(3*ng,3)).reshape(ng,3,3)
    if reserved:pg[:,:2]-=x[n:n+ng,None,None]*C.triplet(state.geometry.G)[:,None,:]
    tests=dict(metric=float(np.max(abs(pred[:,0])+B.row_norm(pred[:,1:])-bound)),
        geometry=float(np.max(np.linalg.norm(pg[...,1:],axis=-1)-pg[...,0])),
        all_scalar_rows=float(np.max(scalar@x-br)),
        linear_relative_face_orientation=float(np.max(state.face_rows.floor-1-jac["mesh_orientation"]@primary)))
    for key,width,limit in trusts:
        tests[key]=float(np.max(B.row_norm((jac[key]@primary).reshape(-1,width))-limit))
    newX=state.Fg[:,0]+(jac["world"]@primary).reshape(ng,3)
    tests["actual_point_diameter"]=float(np.max(2*np.linalg.norm(newX,axis=1)-state.d-ddscale*primary[-1]))
    if reserved:
        quadratic=(jac["focal_quadratic"]@primary).reshape(ng,12)
        tests["focal_quadratic_epigraph"]=float(np.max(np.sum(quadratic**2,axis=1)-x[n:n+ng]))
        report["maximum_focal_epigraph"]=float(np.max(x[n:n+ng]))
    worst=max(0.,*tests.values())
    report.update(predicted_full_log_bound=bound,maximum_original_unscaled_violation=worst,
        original_cone_checks=tests,seconds=time.perf_counter()-began)
    if worst>cfg["cone_raw_tolerance"]:
        raise ArithmeticError(("An original unscaled affine/focal cone failed",report))
    assert_affine_direction(M,direction)
    return direction,report

def update_weights(M,full,seed,label):
    dF,_,_,dd=M.variation(seed,full["parameters"])
    reserve=full_reserve(M,full)
    report=reserve.choose_majorizers_from_direction(dF,.1*dd)
    M.focal_gamma=reserve.gamma.copy();M.focal_gamma_radius=reserve.gamma_radius.copy()
    M.focal_weight_base=np.array(full["parameters"],copy=True)
    report.update(label=label,actual_stations=M.n,affine_world_increment=True)
    M.focal_weight_updates.append(report)
    S.save(RUN_OUT/"finite-focal-majorizer-updates.json",M.focal_weight_updates)
    S.emit("ACTUAL_FINITE_FOCAL_MAJORIZER",report)

def cone_direction(state,cfg):
    M=state.view.model;full=current_full(M,state.z)
    pilot=None;pilot_report=None
    if M.focal_weight_base is None:
        pilot,pilot_report=solve_cone(state,cfg,False)
        S.save(RUN_OUT/"new-frozen-shape-weight-selection-cone.json",pilot_report)
        S.emit("ACTUAL_FINITE_FOCAL_WEIGHT_SELECTION_CONE",pilot_report)
        if pilot is None:return None,pilot_report
        np.savez_compressed(RUN_OUT/"new-frozen-shape-weight-selection-direction.npz",
            direction=pilot,at_parameters=state.z,metric_sites=state.view.mi,geometry_sites=state.view.gi)
        update_weights(M,full,pilot,"one new frozen-shape cone; weights only, no physical step accepted")
    elif not np.array_equal(M.focal_weight_base,state.z):
        update_weights(M,full,state.z-M.focal_weight_base,
                       "actual preceding accepted affine displacement in the new current frame")
    state.refresh_weights()
    direction,report=solve_cone(state,cfg,True)
    if direction is None and pilot is not None:
        retained=dict(pilot_report)
        retained.update(qualified_pilot_retained_after_reserved_failure=True,
            later_unqualified_reserved_report=report,
            later_unqualified_vector_used=False,
            original_complete_finite_focal_and_nonlinear_gates_still_required=True)
        S.emit("ACTUAL_JOINT_QUALIFIED_PILOT_PRESERVED",retained)
        return pilot,retained
    return direction,report


def tighten_the_same_true_direction(M,full,direction):
    """Minimize each positive Young weight on this actual ray only.

    The material base, every constraint row, objective, and direction stay
    fixed. This is not a claim that successive feasible cones are nested.
    """
    reserve=full_reserve(M,full)
    dF,_,_,dd=M.variation(direction,full["parameters"])
    fields=reserve.linear_fields(dF,.1*dd)
    old_eta=np.sum(fields["convex_quadratic_coordinates"]**2,axis=1)
    old_gamma=reserve.gamma.copy();old_radius_gamma=reserve.gamma_radius.copy()
    s=np.linalg.norm(fields["b"],axis=1)/(1-reserve.a0)
    tensor_norm=np.sqrt(np.sum(fields["D"]**2*np.array([1.,2.,1.])[None,:,None],axis=(1,2)))
    dr=abs(fields["dr"])
    lower,upper=.02,1e5
    def minimize_weight(p):
        # Exact endpoint cases avoid replacing a true zero by an artificial
        # denominator. The old positive weights are in this same box.
        w=np.full(M.n,upper)
        nonzero=p>0
        w[nonzero]=np.clip(tensor_norm[nonzero]/p[nonzero],lower,upper)
        w[(p==0)&(tensor_norm==0)]=lower
        return w
    if (np.any(old_gamma<lower) or np.any(old_gamma>upper) or
        np.any(old_radius_gamma<lower) or np.any(old_radius_gamma>upper)):
        raise ArithmeticError("The old positive weights lie outside the retained admissible box")
    gamma=minimize_weight(s);gamma_radius=minimize_weight(dr)
    reserve.set_majorizers(gamma,gamma_radius)
    candidate=reserve.linear_fields(dF,.1*dd)
    eta=np.sum(candidate["convex_quadratic_coordinates"]**2,axis=1)
    # Retain the old pair at any floating-point station that reports a
    # worsening. No scientific or geometric tolerance is changed.
    keep=eta>old_eta
    if np.any(keep):
        gamma[keep]=old_gamma[keep];gamma_radius[keep]=old_radius_gamma[keep]
        reserve.set_majorizers(gamma,gamma_radius)
        eta=np.sum(reserve.linear_fields(dF,.1*dd)["convex_quadratic_coordinates"]**2,axis=1)
    difference=eta-old_eta
    if np.any(difference>32*np.finfo(float).eps*np.maximum(1.,old_eta)):
        raise ArithmeticError(("Same-direction quadratic reserve increased",float(difference.max())))
    M.focal_gamma=reserve.gamma.copy();M.focal_gamma_radius=reserve.gamma_radius.copy()
    M.focal_weight_base=np.array(full["parameters"],copy=True)
    report=dict(actual_stations=M.n,
        maximum_old_quadratic_reserve=float(old_eta.max()),
        maximum_new_quadratic_reserve=float(eta.max()),
        maximum_stationwise_quadratic_increase=float(difference.max()),
        largest_stationwise_quadratic_decrease=float(np.max(old_eta-eta)),
        floating_point_stations_retaining_the_old_weight_pair=int(np.sum(keep)),
        gamma_range=[float(gamma.min()),float(gamma.max())],
        gamma_radius_range=[float(gamma_radius.min()),float(gamma_radius.max())],
        unchanged_actual_affine_direction=True,
        complete_shrinking_ray_not_weakened=True,
        new_cone_solve_performed=False,
        all_original_physical_and_focal_thresholds_unchanged=True,
        proof="R940-rechoosing-positive-focal-weights-on-one-actual-direction-preserves-the-whole-shrinking-ray.md")
    M.focal_weight_updates.append(report)
    S.save(RUN_OUT/"finite-focal-majorizer-updates.json",M.focal_weight_updates)
    S.emit("ACTUAL_SAME_DIRECTION_POINTWISE_OPTIMAL_FOCAL_WEIGHTS",report)
    return report

def full_linear_check(M,full,direction,bound,cfg):
    tightened=tighten_the_same_true_direction(M,full,direction)
    report,ms,gs=old_full_linear_check(M,full,direction,bound,cfg)
    dF,dY,da,dd=M.variation(direction,full["parameters"])
    reserve=full_reserve(M,full);v=reserve.linear_fields(dF,.1*dd)
    eta=np.sum(v["convex_quadratic_coordinates"]**2,axis=1)
    delta=C.triplet(v["linear_pencil_increment"]);base=C.triplet(reserve.base)
    tangent=np.linalg.norm(v["A"].reshape(M.n,-1),axis=1)
    identity_triplet=C.triplet(np.eye(2)[None])[0]
    def inner_score(a):
        q=base+a*delta-a*a*eta[:,None,None]*identity_triplet[None,None,:]
        return np.max(np.linalg.norm(q[...,1:],axis=-1)-q[...,0],axis=1)
    inner=inner_score(1.)
    exact_point=2*np.linalg.norm(full["F"][:,0]+dF[:,0],axis=1)-full["geometry"].d-dd
    gs=np.maximum.reduce([gs,inner,tangent-reserve.a0,exact_point])
    factor=min(float(report["full_linear_geometry_and_trust_factor"]),
               reserve.a0/max(float(tangent.max()),1e-30),1.)
    if float(inner_score(factor).max())>cfg["actual_geometry_tolerance"]:
        lo,hi=0.,factor
        for _ in range(34):
            middle=(lo+hi)/2
            if float(inner_score(middle).max())<=cfg["actual_geometry_tolerance"]:lo=middle
            else:hi=middle
        factor=lo
    focal_factor=factor
    # Direct true scalar geometry on the affine field. No second Darboux
    # solve or changing hard-shape parameter occurs in this finite check.
    F=full["F"];geo=full["geometry"]
    def actual_scalar_max(a):
        X=F[:,0]+a*dF[:,0];T=F[:,1:3]+a*dF[:,1:3]
        cross=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(cross,axis=1)
        if np.any(area<=0):return np.inf
        N=geo.sign[:,None]*cross/area[:,None];d=geo.d+a*dd;r=.1*d+.001
        centre=X-r*N;V=centre.copy();V[:,1]-=np.clip(centre[:,1],-geo.L,geo.L)
        return float(max(np.max(2*np.linalg.norm(X,axis=1)-d),
            np.max(2*np.linalg.norm(centre,axis=1)+2*r-d),
            np.max(M.cfg["capsule_support_floor"]-np.einsum("nc,nc->n",N,V))))
    scalar_attempts=0
    while factor>cfg["minimum_trial_factor"] and actual_scalar_max(factor)>cfg["actual_geometry_tolerance"]:
        factor*=.5;scalar_attempts+=1
    if factor<1:factor*=.98
    while factor>cfg["minimum_trial_factor"] and actual_scalar_max(factor)>cfg["actual_geometry_tolerance"]:
        factor*=.5;scalar_attempts+=1
    report.update(same_direction_optimal_focal_weights=tightened,
        maximum_full_finite_focal_inner_violation=float(max(0.,inner.max())),
        maximum_full_tangent_frobenius=float(tangent.max()),
        maximum_full_focal_quadratic_reserve=float(eta.max()),
        full_focal_feasible_factor_before_scalar_check=float(focal_factor),
        actual_affine_scalar_backtracks=scalar_attempts,
        actual_affine_scalar_violation_at_returned_factor=actual_scalar_max(factor),
        full_linear_geometry_and_trust_factor=float(factor),
        maximum_full_linear_geometry_violation=float(max(0.,gs.max())),
        exact_actual_physical_increment_used=True,
        focal_only_is_not_a_whole_surface_reach_certificate=True)
    face_report,new_faces=FO.exchange_direction_faces(M,full,direction,cfg,(dF,dY,da,dd))
    report.update(face_report)
    M.latest_orientation_exchange_faces=new_faces
    return report,ms,gs

def metadata(data):
    if isinstance(data,dict):
        data.update(actual_finite_focal_quadratic_reserve=True,
            nonlinear_cap_and_waist_parameters_frozen=True,
            frozen_true_positive_cap_parameter_count=4,
            frozen_true_closed_waist_parameter_count=2,
            free_positive_cap_parameter_count=0,free_closed_waist_parameter_count=0,
            old_polar_kernel_audit_not_repeated=True,
            actual_focal_theorem="R940-a-convex-quadratic-remainder-enforces-both-finite-step-focal-inequalities-for-an-actual-surface-displacement.md")
    return data

def save(path,data):
    if Path(path).name in ("summary.json","actual-smooth-coordinate-joint-initial.json"):
        metadata(data)
    return old_save(path,data)

def run(cfg,root,out):
    global RUN_OUT
    RUN_OUT=out;out.mkdir(parents=True,exist_ok=True)
    algebra=json.loads((root/cfg["retained_focal_algebra_audit_path"]).read_text())
    if algebra.get("passed") is not True or algebra.get("kernel_source_blob")!=cfg["finite_focal_kernel_source_blob"]:
        raise ArithmeticError("The original independent finite focal audit did not restore")
    old_save(out/"retained-finite-focal-independent-algebra-audit.json",algebra)
    old_emit("ACTUAL_RETAINED_FINITE_FOCAL_ALGEBRA_AUDIT",dict(
        original_native_run=cfg["retained_focal_algebra_native_run"],
        previous_algebra_audit_repeated=False,kernel_source_blob=cfg["finite_focal_kernel_source_blob"]))
    prior_path=root/cfg["retained_polar_kernel_audit_path"]
    prior=json.loads(prior_path.read_text())
    if not isinstance(prior,dict) or not prior:
        raise ArithmeticError("The original accepted polar audit was not restored")
    def retained_polar(_):
        return dict(retained_original_polar_audit=prior,
            original_source_blob=cfg["retained_polar_kernel_source_blob"],
            completed_native_run=cfg["retained_polar_native_run"],
            previous_polar_audit_repeated=False)
    B.Model=Model;B.View=AffineView;B.State=State;B.full_state=full_state
    B.cone_direction=cone_direction;B.full_linear_check=full_linear_check
    B.audit_new_polar_kernel=retained_polar;S.save=save
    B.main(cfg,root,out)
    result=json.loads((out/"summary.json").read_text())
    metadata(result);old_save(out/"summary.json",result)

if __name__=="__main__":
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

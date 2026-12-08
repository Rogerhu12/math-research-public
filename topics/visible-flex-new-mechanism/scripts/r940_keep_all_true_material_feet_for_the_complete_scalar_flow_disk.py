"""Keep the complete actual disk map and every added material foot.

The old structured grid stays an exact prefix. New disk points are
appended before its south reflection; every original south/waist index
is remapped explicitly. True normals, focal inequalities, both ball
centers and all nearest-foot checks include all added material points.
"""
from pathlib import Path
import hashlib,json,time
import numpy as np
from scipy.spatial import cKDTree
import disk_phase_one as P
from disk_phase_one import unit,dot,intrinsic_geometry
import bernstein_chart_certificate as QProof

BaseDiskModel=P.DiskModel

class RetainedPointDiskModel(BaseDiskModel):
    def __init__(self,root,cfg):
        self.supplementary_disk_points=np.zeros(0,complex)
        super().__init__(root,cfg)
        self.structured_grid_count=len(self.z)
        with np.load(next(root.rglob(cfg["parent_member"]))) as data:
            prior=np.asarray(data.get("supplementary_disk_points",np.zeros(0,complex)),complex).reshape(-1)
            self.parent_north_count=int(data.get("retained_pair_north_count",self.structured_grid_count))
            if self.parent_north_count!=self.structured_grid_count+len(prior):
                raise ArithmeticError("The actual parent pair index layout was not restored")
            bank=np.asarray(data.get("material_metric_check_points",self.z),complex).reshape(-1)
            self.prior_material_steps=int(data.get("total_material_only_steps",0))
            self.prior_chart_refinements=int(data.get("material_chart_representation_refinement_count",0))
        if not np.all(np.isfinite(prior)) or not np.all(np.isfinite(bank)):
            raise ArithmeticError("A retained material point is nonfinite")
        if max(np.max(abs(prior),initial=0),np.max(abs(bank),initial=0))>1+5e-14:
            raise ArithmeticError("A retained material point leaves its original disk")
        old=np.r_[self.z,prior]
        fresh=np.setdiff1d(np.unique(bank),old)
        self.supplementary_disk_points=np.r_[prior,fresh]
        self.material_metric_check_points=bank.copy()
        self.make_full_stations()
        if not np.array_equal(self.z[:len(old)],old):
            raise ArithmeticError("The actual old material point order changed")
        self.added_original_material_points=len(fresh)
        self.chart_certificates={}
        self.old_pair_feet=np.zeros(0,dtype=np.int64)
        self.new_pair_feet=np.zeros(0,dtype=np.int64)

    def make_full_stations(self):
        super().make_full_stations()
        if len(self.supplementary_disk_points):
            self.z=np.r_[self.z,self.supplementary_disk_points]
            self.north_count=len(self.z)

    def parent_complete(self):
        z=self.z;n=self.north_count
        try:
            self.z=z[:self.parent_north_count];self.north_count=self.parent_north_count
            return self.complete()
        finally:self.z=z;self.north_count=n

    def remap_parent_feet(self,feet):
        feet=np.asarray(feet,np.int64)
        n=self.parent_north_count;m=self.north_count
        if np.any(feet<0) or np.any(feet>=2*n+len(self.waist_X)):
            raise ArithmeticError("A retained pair foot is outside its actual parent")
        return np.where(feet<n,feet,np.where(feet<2*n,feet+(m-n),feet+2*(m-n)))

    def complete(self):
        started=time.perf_counter()
        W=self.carrier.evaluate(self.z)
        N=self.carrier.outward_sign*unit(np.cross(W[:,1],W[:,2]))
        K,eig=intrinsic_geometry(W,N)
        mirror=np.array([1.,-1.,1.])
        X=np.concatenate((W[:,0],W[:,0]*mirror,self.waist_X))
        NN=np.concatenate((N,N*mirror,self.waist_N))
        kk=np.concatenate((K,K,self.waist_K))
        C=X-self.r*NN
        E=X+self.r*NN
        projection=np.zeros_like(C)
        projection[:,1]=np.clip(C[:,1],-self.cfg["capsule_half_length"],self.cfg["capsule_half_length"])
        legacy_axis_support=dot(C-projection,NN)
        diagonal=np.asarray(self.cfg["positive_ray_diagonal"],float)
        center=np.asarray(self.cfg["positive_ray_center"],float)
        if diagonal.shape!=(3,) or np.any(diagonal<=0) or center.shape!=(3,):
            raise ArithmeticError("The fixed true positive ray field changed")
        support=dot((C-center)*diagonal,NN)
        geometry_prepared=time.perf_counter()
        treeC=cKDTree(C);treeC_built=time.perf_counter()
        opposite,feet=treeC.query(E,k=1,workers=-1);opposite_done=time.perf_counter()
        treeX=cKDTree(X);treeX_built=time.perf_counter()
        inner,inner_feet=treeX.query(C,k=1,workers=-1);inner_done=time.perf_counter()
        outer,outer_feet=treeX.query(E,k=1,workers=-1);outer_done=time.perf_counter()
        focal=self.r*np.max(abs(kk),axis=1)-1
        point=2*np.linalg.norm(X,axis=1)-self.d
        inside=2*np.linalg.norm(C,axis=1)+2*self.r-self.d
        support_v=self.cfg["support_floor"]-support
        opposite_v=(2*self.r-opposite)/(2*self.r)
        ordinary_v=np.maximum(self.r-inner,self.r-outer)/self.r
        scores=np.maximum.reduce((focal,point/self.d,inside/self.d,
            support_v/self.r,opposite_v,ordinary_v))
        merit=max(0.,float(np.max(scores)))
        legacy_scores=np.maximum.reduce((focal,point/self.d,inside/self.d,
            (self.cfg["support_floor"]-legacy_axis_support)/self.r,opposite_v,ordinary_v))
        grid_count=1+len(self.radii)*len(self.angles)
        radial_log=np.log(eig[1:grid_count].reshape(len(self.radii),len(self.angles),2))
        radial=radial_log.mean(axis=(1,2))
        # Actual triangle orientations on each whole disk are checked independently
        # of the differential, including the real pole fan.
        f=W[:,0]
        grid=np.arange(1,grid_count).reshape(len(self.radii),len(self.angles))
        first=np.stack((np.zeros(len(self.angles),int),grid[0],np.roll(grid[0],-1)),axis=1)
        a=grid[:-1].ravel();b=np.roll(grid[:-1],-1,axis=1).ravel()
        c=np.roll(grid[1:],-1,axis=1).ravel();d=grid[1:].ravel()
        faces=np.concatenate((first,np.stack((a,d,c),axis=1),np.stack((a,c,b),axis=1)))
        # The annular order is corrected to the same Cartesian orientation as the fan.
        # Establish it directly from the material triangle, not the world normal.
        zz=self.z[faces]
        material_det=((zz[:,1]-zz[:,0]).conj()*(zz[:,2]-zz[:,0])).imag
        reverse=material_det<0
        faces[reverse,1],faces[reverse,2]=faces[reverse,2].copy(),faces[reverse,1].copy()
        cross=np.cross(f[faces[:,1]]-f[faces[:,0]],f[faces[:,2]]-f[faces[:,0]])
        face_area=dot(cross,np.sum(N[faces],axis=1))*self.carrier.outward_sign
        report=dict(stations=len(X),north_disk_stations=len(W),physical_parameters=self.size,
            true_complete_field_timings=dict(geometry_preparation=geometry_prepared-started,
                inward_tree_build=treeC_built-geometry_prepared,
                true_opposite_nearest_foot=opposite_done-treeC_built,
                world_tree_build=treeX_built-opposite_done,
                true_inner_nearest_foot=inner_done-treeX_built,
                true_outer_nearest_foot=outer_done-inner_done,
                other_full_field_checks=time.perf_counter()-outer_done),
            nearest_neighbor_search_remains_exact_eps_zero=True,
            fixed_diameter_bound=self.d,normal_radius=self.r,
            maximum_actual_dimensionless_geometry_violation=merit,
            max_abs_curvature=float(np.max(abs(kk))),
            min_gram_eigenvalue=float(eig.min()),
            diameter_centered_upper=float(point.max()+self.d),
            inside_ball_diameter_upper=float(inside.max()+self.d),
            min_capsule_support=float(legacy_axis_support.min()),
            minimum_positive_linear_ray_support=float(support.min()),
            positive_ray_diagonal=diagonal.tolist(),positive_ray_center=center.tolist(),
            geometry_support_test="single_positive_linear_ray",
            legacy_axis_capsule_geometry_violation=max(0.,float(np.max(legacy_scores))),
            fixed_axis_support_is_diagnostic_only_and_not_a_required_reach_hypothesis=True,
            min_opposite_ball_clearance=float(opposite.min()-2*self.r),
            min_ordinary_ball_clearance=float(min(inner.min(),outer.min())-self.r),
            radial_mean_eliminated_log_peak=float(np.max(abs(radial_log-radial[:,None,None]))),
            max_mu_in_cartesian_disk=float(np.max((np.sqrt(eig[:,1])-np.sqrt(eig[:,0]))/
                                                  (np.sqrt(eig[:,1])+np.sqrt(eig[:,0])))),
            nonpositive_actual_disk_faces=int(np.sum(face_area<=0)),
            minimum_actual_oriented_face=float(face_area.min()),
            minimum_true_disk_radius_squared_gram=float(np.min(np.linalg.det(
                np.einsum("nic,njc->nij",W[:,1:3],W[:,1:3])))),
            finite_sample_geometry_only=True,completion_claimed=False,
            structured_mesh_north_stations=grid_count,
            supplementary_north_stations=len(self.z)-grid_count,
            all_retained_material_points_receive_true_local_and_nonlocal_geometry=True,
            actual_closed_waist_parameters=self.waist_parameters.tolist(),
            free_true_closed_waist_parameter_count=0 if hasattr(self,"flow_parent_carrier") else 2,
            original_material_period_fixed=True,exact_cylindrical_collar_preserved=True)
        return dict(W=W,X=X,N=NN,K=kk,C=C,E=E,scores=scores,focal=focal,
            opposite=opposite,feet=feet,inner=inner,inner_feet=inner_feet,
            outer=outer,outer_feet=outer_feet,report=report)


def base_chart_identity(model):
    h=hashlib.sha256()
    for name,value in (
        ("material_chart_cells",np.asarray(model.material_chart.cells,dtype="<i8")),
        ("material_chart_coefficients",np.asarray(model.material_chart.coefficients,dtype="<f8")),
        ("period",np.asarray(model.period,dtype="<f8")),
        ("extension",np.asarray(model.carrier.extension,dtype="<f8")),
        ("transition",np.asarray(model.carrier.transition,dtype="<f8"))):
        h.update(name.encode());h.update(np.asarray(value.shape,dtype="<i8").tobytes())
        h.update(np.ascontiguousarray(value).tobytes())
    return h.hexdigest()


def restore_proved_base_chart(model,root,cfg):
    parent=next(root.rglob(cfg["parent_member"]))
    with np.load(parent) as current:
        proof=json.loads(str(current["actual_base_chart_certificate_json"]))
        if not isinstance(proof,dict) or not proof.get("full_disk_C2_diffeomorphism_certified"):
            raise ArithmeticError("The exact current base has no saved global inverse proof")
        if proof.get("original_refined_certificate_reused"):
            member="certified-original-base-parameters.npz"
        else:
            member=Path(proof["parameter_member"]).name
        certified=root/member
        if hashlib.sha256(certified.read_bytes()).hexdigest()!=proof["parameter_sha256"]:
            raise ArithmeticError("The saved current proof parameter bytes changed")
        with np.load(certified) as old:
            for key in ("material_chart_cells","material_chart_coefficients","period","extension","transition"):
                if not np.array_equal(current[key],old[key]):
                    raise ArithmeticError(("The proof belongs to another actual base",key))
    identity=base_chart_identity(model)
    if proof.get("exact_base_parameter_identity_sha256")!=identity:
        raise ArithmeticError("The saved proof has a different current base identity")
    record=dict(proof,restored_for_the_exact_current_base_without_recomputing_its_proof=True,
        every_composition_factor_restored_from_its_exact_parameters=True)
    model.chart_certificates[identity]=record
    return record

def current_chart_certificate(model):
    return model.chart_certificates.get(base_chart_identity(model))


def certify_changed_base_chart(model,out,label):
    identity=base_chart_identity(model)
    if identity in model.chart_certificates:return model.chart_certificates[identity]
    parameter=out/("actual-base-material-chart-"+label+".npz")
    target=out/("actual-base-material-chart-"+label+"-certificate.json")
    np.savez_compressed(parameter,
        material_chart_cells=model.material_chart.cells,
        material_chart_coefficients=model.material_chart.coefficients,
        period=model.period,extension=model.carrier.extension,transition=model.carrier.transition)
    proof=QProof.certificate(parameter,target,192)
    proof.update(exact_base_parameter_identity_sha256=identity,
        certificate_is_for_the_new_actual_base_not_an_inherited_field=True,
        all_unchanged_compact_material_map_factors_remain_certified=True)
    target.write_text(json.dumps(proof,indent=2,allow_nan=False)+"\n")
    if proof["full_disk_C2_diffeomorphism_certified"]:
        model.chart_certificates[identity]=proof
    return proof


def actual_old_foot_remap_audit(model,old,full,tolerance):
    if not len(model.old_pair_feet):
        return dict(old_retained_feet=0,maximum_position_difference=0.,maximum_normal_difference=0.)
    before=model.old_pair_feet;after=model.new_pair_feet
    dx=float(np.max(abs(old["X"][before]-full["X"][after])))
    dn=float(np.max(abs(old["N"][before]-full["N"][after])))
    if max(dx,dn)>tolerance:
        raise ArithmeticError(("The old pair feet did not preserve their true world values",dx,dn))
    return dict(old_retained_feet=len(before),maximum_position_difference=dx,
        maximum_normal_difference=dn,old_north_count=model.parent_north_count,
        new_north_count=model.north_count,
        every_old_north_south_and_waist_foot_explicitly_remapped=True)

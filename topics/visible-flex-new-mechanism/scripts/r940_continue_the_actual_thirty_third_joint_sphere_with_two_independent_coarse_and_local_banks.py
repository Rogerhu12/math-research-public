"""Enrich the actual thirty-third joint sphere by a separate local basis.

The complete accepted parent and all of its working points are restored.
The current coarse bank remains an exact column subspace. A second,
independently normalized C-infinity ambient partition is appended, with its
duplicate affine column removed. Both physical F and material Q use all
true six jets in the SAME fixed and reversible material two-jet.
No old step, PDE solve, or changed hard-shape evaluation is replayed.
"""
from pathlib import Path
import json,sys
import numpy as np
from scipy import sparse
import finite_focal_joint_driver as K

S,C,B=K.S,K.C,K.B

class IndependentBanks:
    def __init__(self,coarse,local):
        if coarse.n!=local.n:raise ValueError("Different actual parent stations")
        self.W=coarse.W;self.n=coarse.n
        self.coarse_p=coarse.p;self.p=coarse.p+local.p-1
        self.shape=(self.p,3);self.orbits=coarse.orbits
        self.local_orbits=local.orbits
        self.matrices=[[sparse.hstack((a,b[:,1:]),format="csr")
                        for a,b in zip(aa,bb)]
                       for aa,bb in zip(coarse.matrices,local.matrices)]
        difference=0.
        for aa,cc in zip(self.matrices,coarse.matrices):
            for a,c in zip(aa,cc):
                d=a[:,:self.coarse_p]-c
                difference=max(difference,float(np.max(abs(d.data),initial=0)))
        if difference!=0:raise ArithmeticError("The retained coarse columns changed")
        self.coarse_column_maximum_difference=difference
    def subset(self,ids):
        obj=object.__new__(IndependentBanks)
        obj.W=self.W[ids];obj.n=len(ids);obj.p=self.p
        obj.coarse_p=self.coarse_p;obj.shape=self.shape
        obj.orbits=self.orbits;obj.local_orbits=self.local_orbits
        obj.coarse_column_maximum_difference=self.coarse_column_maximum_difference
        obj.matrices=[[m[ids] for m in axis] for axis in self.matrices]
        return obj
    def eval(self,coefficients):
        coefficients=np.asarray(coefficients)
        if coefficients.shape!=self.shape:raise ValueError((coefficients.shape,self.shape))
        return np.stack([np.stack([m@coefficients[:,k] for m in self.matrices[k]],axis=1)
                         for k in range(3)],axis=2)
    def transpose(self,load):
        return np.stack([sum(m.T@load[:,j,k] for j,m in enumerate(self.matrices[k]))
                         for k in range(3)],axis=1)

class EnrichedModel(K.Model):
    def __init__(self,data,atlas,cfg):
        super().__init__(data,atlas,cfg)
        coarse=self.basis
        allowed=(self.mask[:,0,0]>.02)&np.all(self.W[:,0]>=-1e-10,axis=1)
        candidates=self.W[allowed,0]
        bins=np.floor(candidates/cfg["local_orbit_grid"]).astype(np.int64)
        _,keep=np.unique(bins,axis=0,return_index=True)
        candidates=candidates[keep]
        count=min(len(candidates),int(cfg["local_maximum_orbits"]))
        if count<1:raise ArithmeticError("The real parent has no free local orbit")
        local_orbits=candidates[C.farthest_indices(candidates,count)]
        local=S.SymmetricMaskedBasis(self.W,self.mask,local_orbits,cfg["local_basis_radius"])
        self.basis=IndependentBanks(coarse,local)
        self.scales=C.covariant_column_scales(self.basis,self.W)
        self.qscales=np.empty(self.basis.shape)
        for xyz,axis in enumerate(self.basis.matrices):
            maximum=np.max(np.stack([abs(axis[j]).max(axis=0).toarray().ravel()
                                     for j in (0,1,2)]),axis=0)
            self.qscales[:,xyz]=cfg["coordinate_parameter_scale"]/np.maximum(maximum,.05)
        self.nf=int(np.prod(self.basis.shape))
        self.size=2*self.nf+self.nafree+self.nw+self.nc+1
        self.active=K.active_ids(self)
        hard_error=0.
        local_column_counts=[]
        for axis in self.basis.matrices:
            local_column_counts.append([int(m[:,coarse.p:].nnz) for m in axis])
            for m in axis:
                h=m[self.hard]
                hard_error=max(hard_error,float(np.max(abs(h.data),initial=0)))
        if hard_error!=0:raise ArithmeticError(("A new basis column changed a hard six-jet",hard_error))
        active_local=np.zeros(local.p-1,dtype=bool)
        for axis in self.basis.matrices:
            for m in axis:
                active_local |= np.asarray(abs(m[:,coarse.p:]).max(axis=0).toarray()).ravel()>0
        if not np.all(active_local):raise ArithmeticError("A selected local orbit has no true six-jet column")
        self.basis_report=dict(
            complete_actual_stations=self.n,
            prior_coarse_physical_parameters=int(np.prod(coarse.shape)),
            coarse_orbits=len(self.orbits),local_orbits=len(local_orbits),
            coarse_radius=float(cfg["basis_radius"]),local_radius=float(cfg["local_basis_radius"]),
            physical_parameters=self.nf,coordinate_parameters=self.nf,
            total_active_parameters=len(self.active),
            actual_coarse_column_maximum_difference=self.basis.coarse_column_maximum_difference,
            hard_six_jet_column_maximum_difference=hard_error,
            local_six_nonzeros=local_column_counts,
            current_parent_coarse_bank_is_an_exact_subspace=True,
            old_thirtieth_parent_tangent_space_not_identified_with_new_parent=True,
            second_bank_partition_normalized_independently=True,
            shared_affine_column_not_duplicated=True,
            every_true_six_jet_uses_the_same_fixed_material_coordinate_change=True,
            original_complete_parent_restored_without_projection=True,
            original_solver_metric_geometry_and_mesh_gates_unchanged=True)
        K.old_save(K.RUN_OUT/"two-scale-actual-parent-basis-report.json",self.basis_report)
        K.old_emit("ACTUAL_TWO_SCALE_PARENT_BASIS",self.basis_report)
        np.savez_compressed(K.RUN_OUT/"two-scale-actual-parent-basis-definition.npz",
            coarse_orbit_centers=self.orbits,local_orbit_centers=local_orbits,
            coarse_radius=cfg["basis_radius"],local_radius=cfg["local_basis_radius"],
            coarse_scalar_count=coarse.p,local_scalar_count=local.p-1,
            physical_parameter_scales=self.scales,coordinate_parameter_scales=self.qscales,
            coefficient_layout=np.asarray("coarse columns including affine, then independent local columns without affine"),
            actual_parent_artifact_id=cfg["enrichment_actual_parent_artifact_id"],
            original_material_export_preserved=np.asarray(True))
        # The standard full parameter derivative/adjoint audit runs AFTER this
        # replacement. Its random direction includes both complete banks.

def run(cfg,root,out):
    K.Model=EnrichedModel
    K.run(cfg,root,out)
    definition=np.load(out/"two-scale-actual-parent-basis-definition.npz")
    path=out/"latest-actual-smooth-coordinate-joint-coefficients.npz"
    with np.load(path) as old:
        fields={key:np.array(old[key],copy=True) for key in old.files}
    fields.update(
        coarse_basis_orbit_centers=definition["coarse_orbit_centers"],
        local_basis_orbit_centers=definition["local_orbit_centers"],
        local_basis_radius=definition["local_radius"],
        coarse_basis_scalar_count=definition["coarse_scalar_count"],
        local_basis_scalar_count=definition["local_scalar_count"],
        independently_normalized_local_bank=np.asarray(True),
        complete_basis_definition_member=np.asarray("two-scale-actual-parent-basis-definition.npz"))
    np.savez_compressed(path,**fields)
    result=json.loads((out/"summary.json").read_text())
    report=json.loads((out/"two-scale-actual-parent-basis-report.json").read_text())
    result["new_two_scale_basis"]=report
    result["complete_parameters_include_both_independent_banks"]=True
    K.old_save(out/"summary.json",result)
    K.old_emit("ACTUAL_TWO_SCALE_JOINT_RESULT",dict(
        new_joint_steps_accepted=result["new_joint_steps_accepted"],
        metric_sites=result["metric_sites"],geometry_sites=result["geometry_sites"],
        stop=result["stop"],final_full=result["final_full"],basis=report,
        completion_claimed=False))

if __name__=="__main__":
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

"""One actual physical anchor tensor per joint candidate, with retained paired query jets.

A candidate has one reference for every frame and all material points.
The reference is allowed to move between candidate designs. The saved
selected candidate can subsequently be frozen. Every queried anchor jet
is retained and is reused by the coupled physical-coordinate response.
"""
from collections import OrderedDict
import hashlib
import json
import os
import shutil
from pathlib import Path

import numpy as np

import r939_freeze_the_actual_induced_tensor_and_the_already_solved_chart_of_one_saved_physical_frame as actual

green,b=actual.green,actual.b


class CandidateActualReference(actual.TrueFrameReference):
    def __init__(self,experiment,physical_coeff,anchor_field,serial,label,certificate=None):
        self.E,self.R=experiment,experiment.R
        self.coeff=np.asarray(physical_coeff).copy()
        self.anchor_index=int(experiment.cfg["true_reference_frame"])
        self.anchor_time=float(experiment.times[self.anchor_index])
        self.times=np.asarray([self.anchor_time])
        self.cache=OrderedDict();self.query_files={}
        self.queries=self.cache_hits=self.physical_point_queries=0
        self.maximum_inverse_error=0.
        self.gradient_checks=[]
        self.baseline_maximum_error=None
        self.temperature=0.
        self.label=label;self.serial=int(serial)
        self.folder=experiment.out/("candidate-%03d-actual-reference"%serial)
        self.folder.mkdir(exist_ok=True)
        self.chart=green.Chart(self.R.reg,anchor_field["chart"].copy())
        self.chart.constant=anchor_field["shift"].copy()
        self.reference_residual=float(np.linalg.norm(
            anchor_field["matrix"]@self.chart.coeff-anchor_field["rhs"]))
        self.certificate=certificate or dict(
            regular_everywhere=None,
            candidate_chart_certificate_pending=True,
            no_previous_world_certificate_transferred=True)
        restore=experiment.cfg.get("restore_current_actual_reference") if serial==0 else None
        if restore:
            self.restore_definition(Path(restore),anchor_field)
            return
        g,dg=self.tensor_from_jets(anchor_field["W"])
        file=self.folder/"fixed_true_frame_reference.npz"
        np.savez_compressed(file,
            anchor_physical_coefficients=self.coeff,
            anchor_time=self.anchor_time,anchor_time_index=self.anchor_index,
            original_shape=self.R.data["shape"],original_reference=self.R.data["reference"],
            reference_chart=self.chart.coeff,reference_shift=self.chart.constant,
            reference_core_tensor=g,reference_core_gradient=dg,
            reference_matrix=anchor_field["matrix"],reference_rhs=anchor_field["rhs"],
            source_points=experiment.source_points,
            physical_basis=experiment.cfg["physical_basis"],
            reference_kind="actual tensor of this one joint physical candidate",
            reference_angular_nodes=experiment.cfg["reference_angular_nodes"],
            physical_frame_ode_step=.018)
        self.definition_sha256=hashlib.sha256(file.read_bytes()).hexdigest()
        self.save_manifest()


    def restore_definition(self,directory,anchor_field):
        file=directory/"fixed_true_frame_reference.npz"
        manifest=json.loads((directory/"fixed_true_frame_reference_manifest.json").read_text())
        digest=hashlib.sha256(file.read_bytes()).hexdigest()
        if digest!=manifest["definition_sha256"]:
            raise ArithmeticError("The retained actual-reference definition hash changed")
        with np.load(file) as z:
            pairs=[
                (z["anchor_physical_coefficients"],self.coeff),
                (z["reference_chart"],self.chart.coeff),
                (z["reference_shift"],self.chart.constant),
                (z["original_shape"],self.R.data["shape"]),
                (z["original_reference"],self.R.data["reference"]),
                (z["source_points"],self.E.source_points),
                (z["physical_basis"],np.asarray(self.E.cfg["physical_basis"]))]
            if any(not np.array_equal(a,b) for a,b in pairs):
                raise ArithmeticError("A retained actual reference belongs to another world or chart")
            if (float(z["anchor_time"])!=self.anchor_time
                or int(z["anchor_time_index"])!=self.anchor_index
                or int(z["reference_angular_nodes"])!=self.E.cfg["reference_angular_nodes"]):
                raise ArithmeticError("The retained actual anchor sampling definition changed")
        if not self.certificate.get("regular_everywhere"):
            raise ArithmeticError("The unchanged actual anchor lacks its retained chart proof")
        shutil.copy2(file,self.folder/file.name)
        self.definition_sha256=digest
        self.restored_definition_origin=manifest
        self.gradient_checks=manifest.get("independent_reference_gradient_checks",[])
        retained=self.folder/"retained-queries";retained.mkdir(exist_ok=True)
        candidates=list(directory.glob("true-frame-reference-query-*.npz"))
        candidates+=list((directory/"retained_true_frame_queries").glob("*.npz"))
        copied=[]
        for query in candidates:
            with np.load(query) as z:
                definition=str(z["reference_definition_sha256"])
                if definition!=digest:
                    raise ArithmeticError("A restored paired query belongs to another anchor")
                coords=z["coordinates"].copy()
                key=hashlib.sha256(coords.tobytes()).hexdigest()
                if key!=str(z["query_sha256"]):
                    raise ArithmeticError("A retained paired query has different coordinates")
                needed={"anchor_world_six_jets","anchor_original_metric",
                        "anchor_original_metric_gradient","anchor_chart_jacobian",
                        "anchor_chart_hessian","anchor_core_mask"}
                if not needed.issubset(z.files):
                    raise ArithmeticError("The retained query did not preserve its paid physical jets")
            sha=hashlib.sha256(query.read_bytes()).hexdigest()
            target=retained/(sha+".npz")
            if key in self.query_files:
                if hashlib.sha256(self.query_files[key].read_bytes()).hexdigest()!=sha:
                    raise ArithmeticError("Two retained queries disagree at the same input")
                continue
            shutil.copy2(query,target)
            self.query_files[key]=target
            copied.append(dict(name=target.name,bytes=query.stat().st_size,sha256=sha))
        self.restored_query_records=copied
        self.save_manifest()
        print("RESTORED_ACTUAL_CANDIDATE_REFERENCE",json.dumps(dict(
            definition_sha256=digest,paired_queries=len(copied),
            new_reference_equations=0,new_physical_anchor_queries=0,
            unchanged_current_actual_midpoint=True)),flush=True)

    def save_manifest(self):
        record=dict(
            reference_type="the actual anchor induced tensor of one joint physical candidate",
            definition_file="fixed_true_frame_reference.npz",
            definition_sha256=self.definition_sha256,
            anchor_index=self.anchor_index,anchor_time=self.anchor_time,
            anchor_parent_run=os.environ.get("GITHUB_RUN_ID"),
            anchor_field_pattern=self.label,
            anchor_candidate_serial=self.serial,
            parent_selected_input_run=self.E.cfg["selected_input_run"],
            parent_selected_field_pattern=self.E.cfg["selected_field_pattern"],
            one_reference_within_each_candidate=True,
            reference_changes_between_joint_candidate_designs=True,
            physical_coefficients_frozen=True,reference_chart_frozen=True,
            no_metric_coefficient_fit=True,no_average_of_other_frames=True,
            new_reference_two_rhs_forward_solves=0,
            reference_equation_residual=self.reference_residual,
            saved_anchor_chart_certificate=self.certificate,
            exact_common_cap_metric_is_preserved=True,
            target_evaluations=self.queries,exact_query_cache_hits=self.cache_hits,
            new_anchor_physical_point_queries=self.physical_point_queries,
            maximum_target_inverse_error=self.maximum_inverse_error,
            independent_reference_gradient_checks=self.gradient_checks,
            initial_sampled_metric_error=self.baseline_maximum_error,
            fixed_spectral_temperature=self.temperature,
            former_reference_queries_are_not_loaded=True,
            current_physical_evaluation_is_not_a_continuous_position_error_bound=True)
        if hasattr(self,"restored_definition_origin"):
            origin=self.restored_definition_origin
            for key in ["anchor_parent_run","anchor_field_pattern","anchor_candidate_serial"]:
                if key in origin:
                    record[key]=origin[key]
            record.update(restored_unchanged_reference=True,
                current_restore_candidate_serial=self.serial,
                restored_paid_target_queries=len(self.restored_query_records),
                restored_query_records=self.restored_query_records,
                restored_definition_source=self.E.cfg["selected_input_run"])
        (self.folder/"fixed_true_frame_reference_manifest.json").write_text(
            json.dumps(record,indent=2)+"\n")
        return record

    def target(self,U,angle):
        U,angle=np.broadcast_arrays(U,angle);shape=U.shape
        pos=np.stack([U.ravel(),angle.ravel()],axis=-1)
        key=hashlib.sha256(pos.tobytes()).hexdigest()
        if key in self.cache:
            self.cache_hits+=1
            data=self.cache.pop(key);self.cache[key]=data
            return data["tensor"].reshape(shape+(2,2)),data["gradient"].reshape(shape+(2,2,2))
        if key in self.query_files:
            self.cache_hits+=1
            with np.load(self.query_files[key]) as z:
                data={k:z[k].copy() for k in z.files}
            if str(data["reference_definition_sha256"])!=self.definition_sha256:
                raise ArithmeticError("A target query belongs to another physical anchor")
            self.keep(key,data)
            return data["tensor"].reshape(shape+(2,2)),data["gradient"].reshape(shape+(2,2,2))
        x,a,error=self.chart.inverse(pos[:,0],pos[:,1])
        self.maximum_inverse_error=max(self.maximum_inverse_error,error)
        n=len(x);W=np.zeros((6,n,3))
        g,dg=np.empty((n,2,2)),np.empty((n,2,2,2))
        core=abs(x)<self.R.cylinder.end
        if core.any():
            W[:,core]=self.original_jets(self.anchor_time,x[core],a[core])
            self.physical_point_queries+=int(np.count_nonzero(core))
            g[core],dg[core]=self.tensor_from_jets(W[:,core])
        if (~core).any():
            s=self.R.cylinder.inverse(x[~core]);_,r,_,dr,_,_=b.shape(s)
            g[~core]=r[:,None,None]**2*np.eye(2)
            dg[~core]=0.
            dg[~core,:,:,0]=(2*r*r*dr)[:,None,None]*np.eye(2)
        _,B,h=self.chart.get(x,a,2)
        C,C2=green.inverse_jet(B,h)
        G=C.swapaxes(1,2)@g@C
        dG=np.einsum("nijk,nkc,nia,njb->nabc",dg,C,C,C,optimize=True)
        dG+=np.einsum("nij,niac,njb->nabc",g,C2,C,optimize=True)
        dG+=np.einsum("nij,nia,njbc->nabc",g,C,C2,optimize=True)
        if not np.isfinite(G).all() or not np.isfinite(dG).all():
            raise ArithmeticError("Nonfinite actual candidate reference")
        data=dict(coordinates=pos,original_coordinates=np.stack([x,a],axis=-1),
            tensor=G,gradient=dG,inverse_error=error,query_sha256=key,
            reference_definition_sha256=self.definition_sha256,
            anchor_world_six_jets=W,anchor_original_metric=g,
            anchor_original_metric_gradient=dg,anchor_chart_jacobian=B,
            anchor_chart_hessian=h,anchor_core_mask=core)
        file=self.folder/("true-frame-reference-query-%04d.npz"%self.queries)
        np.savez_compressed(file,**data)
        self.queries+=1;self.query_files[key]=file
        self.keep(key,data);self.save_manifest()
        return G.reshape(shape+(2,2)),dG.reshape(shape+(2,2,2))

    def keep(self,key,data):
        self.cache[key]=data
        while len(self.cache)>int(self.E.cfg["reference_cache_size"]):
            self.cache.popitem(last=False)

    def paired_query(self,coordinates):
        pos=np.asarray(coordinates,dtype=float)
        key=hashlib.sha256(pos.tobytes()).hexdigest()
        if key not in self.cache:
            self.target(*pos.T)
        data=self.cache[key]
        if not np.array_equal(data["coordinates"],pos):
            raise ArithmeticError("The saved anchor query has different material coordinates")
        return data

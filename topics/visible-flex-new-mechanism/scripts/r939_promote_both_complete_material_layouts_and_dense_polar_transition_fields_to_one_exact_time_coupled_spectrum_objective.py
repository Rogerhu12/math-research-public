"""Promote both saved complete layouts and the same time spline to the actual metric objective.

New dense collar fields distinguish under-resolved spatial transitions.
No prior coordinate equation, derivative test, or old optimization sequence is repeated.
"""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import time

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize

import r939_minimize_the_actual_fixed_reference_spectrum_by_compact_material_controls_and_the_full_target_tensor_gradient as previous

parent=previous.parent
emit=previous.emit


class AllObservedSpectrum(previous.DirectSpectrum):
    def __init__(self,cfg,out):
        super().__init__(cfg,out)
        self.records.update(retained_source_run=47512110756,
            retained_source_artifact=cfg["retained_relative_artifact"],
            previous_actual_target_derivative_check=self.old["new_objective_directional_check"],
            repeated_old_derivative_checks=0,observed_layouts_now_in_the_objective=True)
        self.coefficients=np.zeros((len(self.times),self.basis.size,2))
        self.time_spline=CubicSpline(self.times,self.coefficients,axis=0)
        self.records["restored_new_dense_source_field_reads"]=0
        self.records["retained_dense_run"]=cfg["retained_dense_run"]
        self.records["retained_dense_artifact"]=cfg["retained_dense_artifact"]
        shutil.copy2(Path(cfg["retained_dense_directory"])/"summary.json",self.out/"retained-dense-partial-summary.json")
        self.save()

    def source(self,t,s,u,name):
        if name.startswith("new-dense-collars-"):
            file=Path(self.cfg["retained_dense_directory"])/"sources"/(name+".npz")
            with np.load(file) as z:
                if float(z["time"])!=float(t) or not np.array_equal(z["s"],s) or not np.array_equal(z["u"],u):
                    raise ArithmeticError("The paid dense source field changed")
                W,I=z["world_six_jets"].copy(),z["tensor"].copy()
            target=self.out/"sources"/file.name
            if not target.exists():shutil.copy2(file,target)
            self.records["restored_new_dense_source_field_reads"]+=1
            if t==.5:self.retain_reference(s,u,W,"restored exact dense anchor source")
            return W,I
        if name.startswith("new-third-"):
            return parent.Experiment.source(self,t,s,u,name)
        return super().source(t,s,u,name)

    def restored_area_read(self):
        self.records["retained_area_read"]=self.old["retained_area_read"]
        for f in sorted(self.retained.glob("retained-coordinate-equation-*.npz")):
            shutil.copy2(f,self.out/f.name)
        self.save()

    def dense_layout(self):
        n=self.cfg["dense_collar_radial_count"];nu=self.cfg["dense_collar_angles"]
        x=np.linspace(0,1,n)
        theta=self.world.inner+(self.world.outer-self.world.inner)*(1-np.cos(np.pi*x))/2
        th,ang=np.meshgrid(theta,2*np.pi*(np.arange(nu)+.419)/nu,indexing="ij")
        bend=(np.sin(np.pi*(th-self.world.inner)/(self.world.outer-self.world.inner)))**2
        upper=self.world.pole-self.world.S*th
        s=np.r_[(upper+.0007*bend*np.sin(5*ang+.17)).ravel(),
                 (-upper+.0007*bend*np.sin(5*ang+.31)).ravel()]
        u=np.r_[(ang+.031*np.sin(3*th)).ravel(),(ang+.019*np.cos(2*th)).ravel()]
        name="new-dense-collars";paths=[];fields=self.basis.read(s,u)
        for i,t in enumerate(self.times):
            label=name+"-time-%02d"%i
            self.source(float(t),s,u,label);paths.append(self.out/"sources"/(label+".npz"));self.save()
        return dict(name=name,s=s,u=u,times=self.times.copy(),fields=fields,paths=paths)

    def prepare_observed(self,layouts):
        weights=CubicSpline(self.times,np.eye(len(self.times)),axis=0)
        if abs(weights(self.times)-np.eye(len(self.times))).max()>2e-15:
            raise ArithmeticError("The time interpolation does not recover its original nodes")
        self.training=[]
        for layout in layouts:
            for t,path in zip(layout["times"],layout["paths"]):
                if t==.5:continue
                with np.load(path) as z:I=z["tensor"].copy()
                w=weights(float(t))
                if abs(w.sum()-1)>5e-15:raise ArithmeticError("Time weights lost constants")
                self.training.append(dict(layout=layout["name"],time=float(t),I=I,
                    invL=np.linalg.inv(np.linalg.cholesky(I)),s=layout["s"],u=layout["u"],
                    fields=layout["fields"],time_weights=w))
        self.records["objective_layouts"]=[dict(name=v["name"],times=v["times"].tolist(),
            spatial_points=len(v["s"])) for v in layouts]
        self.records["objective_nonanchor_frames"]=len(self.training)
        self.save()

    def objective(self,x,role="optimization"):
        x=np.asarray(x,dtype=float)
        key=hashlib.sha256(x.tobytes()).hexdigest()
        if key in self.function_cache:
            result=self.function_cache[key]
            return result[0],result[1].copy()
        started=time.perf_counter_ns()
        controls=self.full_controls(x)
        blocks=[];gradient=np.zeros_like(controls);beta=self.cfg["spectrum_softmax_beta"]
        for item in self.training:
            B,Bs,Bu=item["fields"][:3]
            s,u=item["s"],item["u"]
            c=np.einsum("i,ijk->jk",item["time_weights"],controls)
            y=np.column_stack((s,u))+B@c
            J=np.zeros((len(s),2,2));J[:,:,0]=Bs@c;J[:,:,1]=Bu@c
            J+=np.eye(2)[None,:,:]
            jac=np.linalg.det(J)
            bad=np.maximum(0.,self.cfg["sample_chart_floor"]-jac)
            outside=np.maximum(0.,abs(y[:,0])-(self.world.pole-1e-8))
            if bad.max()>0 or outside.max()>0:
                # A differentiable local penalty supplies a backtracking direction.
                cofactor=np.stack((J[:,1,1],-J[:,1,0],-J[:,0,1],J[:,0,0]),axis=1).reshape(-1,2,2)
                gJ=-2*bad[:,None,None]*cofactor/len(s)
                gy=np.zeros((len(s),2));gy[:,0]=2*outside*np.sign(y[:,0])/len(s)
                local=Bs.T@gJ[:,:,0]+Bu.T@gJ[:,:,1]+B.T@gy
                gradient+=item["time_weights"][:,None,None]*local[None,:,:]
                value=1000.+float(np.mean(bad*bad+outside*outside))
                g=gradient[self.free].ravel()
                record=dict(role=role,invalid_chart_trial=True,
                    minimum_sampled_jacobian=float(jac.min()),objective=value)
                self.records["nonlinear_objective_evaluations"].append(record);self.save()
                self.function_cache[key]=(value,g.copy())
                return value,g
            G,dG=self.target_jets(y[:,0],y[:,1])
            P=J.swapaxes(-1,-2)@G@J
            K=item["invL"]@P@item["invL"].swapaxes(-1,-2)
            eigen,V=np.linalg.eigh((K+K.swapaxes(-1,-2))/2)
            if np.min(eigen)<=0:raise ArithmeticError("Nonpositive actual pullback metric")
            err=1/eigen-1
            blocks.append(dict(**item,J=J,G=G,dG=dG,eigen=eigen,V=V,error=err,
                minimum_jacobian=float(jac.min())))
        peak=max(float(abs(v["error"]).max()) for v in blocks)
        shift=beta*peak
        normalizer=0.
        for v in blocks:
            v["positive"]=np.exp(beta*v["error"]-shift)
            v["negative"]=np.exp(-beta*v["error"]-shift)
            normalizer+=float(v["positive"].sum()+v["negative"].sum())
        total_count=sum(v["error"].size*2 for v in blocks)
        value=(shift+np.log(normalizer)-np.log(total_count))/beta
        for v in blocks:
            B,Bs,Bu=v["fields"][:3]
            a=-(v["positive"]-v["negative"])/(normalizer*v["eigen"]**2)
            # Pull the spectral derivative back through the whitening of I.
            WV=(v["V"]*a[:,None,:])@v["V"].swapaxes(-1,-2)
            WP=v["invL"].swapaxes(-1,-2)@WV@v["invL"]
            gJ=2*v["G"]@v["J"]@WP
            T=v["J"]@WP@v["J"].swapaxes(-1,-2)
            gy=np.einsum("nab,nabe->ne",T,v["dG"],optimize=True)
            local=Bs.T@gJ[:,:,0]+Bu.T@gJ[:,:,1]+B.T@gy
            gradient+=v["time_weights"][:,None,None]*local[None,:,:]
        g=gradient[self.free].ravel()
        if not np.isfinite(g).all() or not np.isfinite(value):raise ArithmeticError("Nonfinite exact spectral gradient")
        record=dict(role=role,index=len(self.records["nonlinear_objective_evaluations"]),
            objective=float(value),maximum_actual_relative_error=peak,
            minimum_sampled_jacobian=min(v["minimum_jacobian"] for v in blocks),
            gradient_norm=float(np.linalg.norm(g)),coefficient_norm=float(np.linalg.norm(x)),
            maximum_coefficient=float(abs(x).max()),reference_definition_sha256=self.reference_sha,
            new_wall_ns=time.perf_counter_ns()-started,
            frame_peaks=[dict(layout=v["layout"],time=v["time"],error=float(abs(v["error"]).max())) for v in blocks])
        self.records["nonlinear_objective_evaluations"].append(record)
        np.savez_compressed(self.out/("nonlinear-evaluation-%03d.npz"%record["index"]),
            controls=controls,objective=value,gradient=g,maximum_actual_relative_error=peak,
            role=role,reference_definition_sha256=self.reference_sha)
        if role=="optimization" and (self.best is None or peak<self.best["peak"]):
            self.best=dict(peak=peak,x=x.copy(),evaluation=record["index"],objective=float(value))
            np.savez_compressed(self.out/"best-native-metric-controls.npz",coefficients=controls,
                maximum_actual_relative_error=peak,evaluation=record["index"],
                reference_definition_sha256=self.reference_sha)
        self.function_cache[key]=(float(value),g.copy())
        self.save()
        emit("DIRECT_SPECTRUM_OBJECTIVE",{k:v for k,v in record.items() if k!="frame_peaks"})
        return float(value),g

    def run(self):
        self.restored_area_read()
        working=self.layout(self.cfg["working_layout"],"new-working")
        promoted=self.layout(self.cfg["held_layout"],"new-independent")
        dense=self.dense_layout()
        layouts=[working,promoted,dense]
        native=[self.old["working_baseline"],self.old["validation"][0],
                self.evaluate(dense,0.,"dense-native-baseline")]
        self.records["native_baseline_layouts"]=native
        self.records["working_baseline"]=native[0]
        native_peak=max(v["maximum_relative_metric_error"] for v in native)
        self.records["native_joint_baseline"]=native_peak
        self.prepare_observed(layouts)
        with np.load(self.retained/"selected-complete-material-family.npz") as z:
            if str(z["reference_definition_sha256"])!=self.reference_sha:
                raise ArithmeticError("The retained selected material state has a different actual tensor")
            if not np.array_equal(z["times"],self.times):raise ArithmeticError("Retained time nodes changed")
            start=z["coefficients"].copy()
        if np.any(start[self.anchor]):raise ArithmeticError("Retained anchor coordinates moved")
        self.best=dict(peak=native_peak,x=np.zeros(len(self.free)*self.basis.size*2),
            evaluation=-1,objective=None)
        emit("ALL_OBSERVED_NATIVE_BASELINE",dict(joint_peak=native_peak,
            layout_peaks=[v["maximum_relative_metric_error"] for v in native],
            nonanchor_frames=len(self.training),old_candidate_held_peak=self.old["validation"][1]["maximum_relative_metric_error"]))
        opt=minimize(self.objective,start[self.free].ravel(),jac=True,method="L-BFGS-B",
            bounds=[(-self.cfg["coefficient_bound"],self.cfg["coefficient_bound"])]*(len(self.free)*self.basis.size*2),
            options=dict(maxiter=self.cfg["nonlinear_iterations"],maxfun=self.cfg["maximum_objective_evaluations"],
                         maxls=16,ftol=1e-13,gtol=2e-8,maxcor=12))
        self.records["optimizer"]=dict(success=bool(opt.success),message=str(opt.message),
            iterations=int(opt.nit),function_evaluations=int(opt.nfev),objective=float(opt.fun),
            best_actual_training_error=self.best["peak"],best_evaluation=self.best["evaluation"])
        self.coefficients=self.full_controls(self.best["x"])
        self.time_spline=CubicSpline(self.times,self.coefficients,axis=0)
        self.records["solver_control_selection"]="lowest actual joint peak over all three objective layouts, compared with the unchanged native joint baseline"
        np.savez_compressed(self.out/"new-all-observed-spectrum-controls.npz",times=self.times,
            coefficients=self.coefficients,certificate_coefficients=self.basis.certificate_coefficients(self.coefficients),
            reference_definition_sha256=self.reference_sha)
        self.save();emit("ALL_OBSERVED_OPTIMIZER",self.records["optimizer"])
        best=native;best_peak=native_peak;chosen=0.
        certificate=dict(regular_everywhere=True,determinant_lower_numerator="1",
            denominator="1",compact_polar_identity=True)
        if np.linalg.norm(self.coefficients)>1e-14:
            for i,amplitude in enumerate(self.cfg["amplitudes"]):
                cert=self.certify(amplitude)
                rec=dict(amplitude=amplitude,certificate=cert,accepted=False)
                self.records["amplitudes"].append(rec);self.save()
                if not cert["regular_everywhere"]:continue
                actual=[self.evaluate(v,amplitude,"all-observed-layout-%d-amplitude-%d"%(j,i))
                        for j,v in enumerate(layouts)]
                peak=max(v["maximum_relative_metric_error"] for v in actual)
                rec.update(actual_layouts=actual,joint_peak=peak)
                if peak<best_peak-1e-9:
                    best=actual;best_peak=peak;chosen=float(amplitude);certificate=cert;rec["accepted"]=True
                self.save()
        self.records.update(selected_amplitude=chosen,selected_layouts=best,
            selected_working=best[0],selected_joint_peak=best_peak,
            selected_whole_time_chart_certificate=certificate)
        held=self.layout(self.cfg["new_held_layout"],"new-third")
        held_zero=self.evaluate(held,0.,"third-native")
        held_new=held_zero if chosen==0 else self.evaluate(held,chosen,"third-selected")
        self.records["validation"]=[held_zero,held_new]
        self.records["independent_layout_also_improved"]=bool(
            held_new["maximum_relative_metric_error"]<held_zero["maximum_relative_metric_error"]-1e-9)
        np.savez_compressed(self.out/"selected-complete-material-family.npz",
            times=self.times,coefficients=chosen*self.coefficients,amplitude=chosen,
            knots=self.basis.knots,active_controls=self.basis.active,cut=self.basis.cut,
            angular_degree=self.basis.degree,reference_definition_sha256=self.reference_sha,
            reference_time=.5,physical_version=self.cfg["physical_version"])
        self.records["all_reference_query_files"]=len(self.reference_files)
        self.records["status"]="complete";self.save()
        emit("ALL_OBSERVED_FINAL",dict(selected_amplitude=chosen,native_joint_peak=native_peak,
            selected_joint_peak=best_peak,selected_layout_peaks=[v["maximum_relative_metric_error"] for v in best],
            baseline_new_held=held_zero["maximum_relative_metric_error"],
            selected_new_held=held_new["maximum_relative_metric_error"],
            whole_time_chart_regular=certificate["regular_everywhere"],
            all_physical_images_unchanged=True,one_actual_reference_unchanged=True,
            reference_definition_sha256=self.reference_sha))
        emit("ALL_OBSERVED_COUNTS",{k:v for k,v in self.records.items()
             if k.endswith("_calls") or k.endswith("_points") or k.endswith("_solves")
             or k in ["scientific_wall_ns","exact_reference_cache_hits","all_reference_query_files",
                       "restored_reference_query_files","restored_source_field_reads","restored_coordinate_equations",
                       "objective_nonanchor_frames"]})


if __name__=="__main__":
    AllObservedSpectrum(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2])).run()

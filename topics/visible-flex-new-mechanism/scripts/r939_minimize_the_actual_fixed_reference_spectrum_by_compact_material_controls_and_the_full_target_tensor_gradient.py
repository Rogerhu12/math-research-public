"""Optimize the actual reciprocal generalized spectrum at one unchanged physical family.

All source six-jet fields, reference samples and the eight old coordinate
equations are restored from 47511104283. No old equation is solved again.
The target derivative is evaluated from the actual saved/new six jets.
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

import r939_solve_relative_elliptic_material_coordinates_on_the_unchanged_six_layout_spindle_and_its_one_actual_middle_tensor as parent

emit=parent.emit


def tensor_gradient(W):
    dot=lambda a,b:np.einsum("ni,ni->n",W[a],W[b])
    d=np.zeros((W.shape[1],2,2,2))
    d[:,0,0,0]=2*dot(1,3)
    d[:,0,1,0]=d[:,1,0,0]=dot(3,2)+dot(1,4)
    d[:,1,1,0]=2*dot(2,4)
    d[:,0,0,1]=2*dot(1,4)
    d[:,0,1,1]=d[:,1,0,1]=dot(4,2)+dot(1,5)
    d[:,1,1,1]=2*dot(2,5)
    return d


class DirectSpectrum(parent.Experiment):
    def __init__(self,cfg,out):
        super().__init__(cfg,out)
        self.retained=Path(cfg["retained_relative_directory"])
        self.old=json.loads((self.retained/"summary.json").read_text())
        if self.old["reference_definition_sha256"]!=self.reference_sha:
            raise ArithmeticError("The actual reference definition changed")
        self.records.update(retained_source_run=47511104283,
            retained_source_artifact=cfg["retained_relative_artifact"],
            restored_reference_query_files=0,restored_source_field_reads=0,
            restored_coordinate_equations=8,nonlinear_objective_evaluations=[],
            original_coordinate_equations_not_repeated=True)
        shutil.copy2(self.retained/"summary.json",self.out/"retained-input-summary.json")
        for f in sorted((self.retained/"queries").glob("*.npz")):
            with np.load(f) as z:
                if str(z["reference_definition_sha256"])!=self.reference_sha:
                    raise ArithmeticError("Mixed actual reference query")
                key,_=self.query_key(z["coordinates"][:,0],z["coordinates"][:,1])
            target=self.out/"queries"/f.name;shutil.copy2(f,target)
            self.reference_files[key]=target
            self.records["restored_reference_query_files"]+=1
        self.free=[i for i in range(len(self.times)) if i!=self.anchor]
        self.function_cache={}
        self.best=None
        self.save()

    def source(self,t,s,u,name):
        file=self.retained/"sources"/(name+".npz")
        if not file.exists():raise ArithmeticError("A supposedly retained source is absent: "+str(file))
        with np.load(file) as z:
            if float(z["time"])!=float(t) or not np.array_equal(z["s"],s) or not np.array_equal(z["u"],u):
                raise ArithmeticError("Retained source coordinates changed: "+name)
            W,I=z["world_six_jets"].copy(),z["tensor"].copy()
        dest=self.out/"sources"/file.name
        if not dest.exists():shutil.copy2(file,dest)
        self.records["restored_source_field_reads"]+=1
        return W,I

    def target_jets(self,s,u):
        key,_=self.query_key(s,u)
        G=self.target(s,u)
        with np.load(self.reference_files[key]) as z:W=z["world_six_jets"].copy()
        return G,tensor_gradient(W)

    def full_controls(self,x):
        c=np.zeros((len(self.times),self.basis.size,2))
        c[self.free]=np.asarray(x).reshape(len(self.free),self.basis.size,2)
        return c

    def restored_area_read(self):
        areas=[]
        for i,t in enumerate(self.times):
            f=self.retained/("coordinate-equation-%02d.npz"%i)
            with np.load(f) as z:
                area=float(np.sum(z["weights"]*np.sqrt(np.linalg.det(z["physical_metric"]))))
                if float(z["time"])!=float(t):raise ArithmeticError("Retained quadrature time changed")
            shutil.copy2(f,self.out/("retained-coordinate-equation-%02d.npz"%i))
            areas.append(area)
        caparea=4*np.pi*self.world.S**2*(1-np.cos(self.world.inner))
        total=np.array(areas)+caparea
        r=dict(compact_native_quadrature_areas=areas,
            exact_common_round_cap_area_numerical_value=caparea,
            complete_area_estimates=total.tolist(),
            relative_to_same_actual_middle=(total/total[self.anchor]-1).tolist(),
            new_physical_evaluations=0,not_a_directed_quadrature_enclosure=True)
        self.records["retained_area_read"]=r;self.save();emit("DIRECT_SPECTRUM_RETAINED_AREAS",r)

    def prepare(self,working):
        self.training=[]
        for i,t in enumerate(self.times):
            j=int(np.argmin(abs(working["times"]-t)))
            if working["times"][j]!=t:raise ArithmeticError("The exact training time was not retained")
            if i==self.anchor:continue
            with np.load(working["paths"][j]) as z:
                I=z["tensor"].copy()
            invL=np.linalg.inv(np.linalg.cholesky(I))
            self.training.append(dict(node=i,time=float(t),I=I,invL=invL))
        self.work=working

    def objective(self,x,role="optimization"):
        x=np.asarray(x,dtype=float)
        key=hashlib.sha256(x.tobytes()).hexdigest()
        if key in self.function_cache:
            result=self.function_cache[key]
            return result[0],result[1].copy()
        started=time.perf_counter_ns()
        controls=self.full_controls(x)
        B,Bs,Bu=self.work["fields"][:3]
        s,u=self.work["s"],self.work["u"]
        blocks=[];gradient=np.zeros_like(controls);beta=self.cfg["spectrum_softmax_beta"]
        for item in self.training:
            node=item["node"];c=controls[node]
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
                gradient[node]+=Bs.T@gJ[:,:,0]+Bu.T@gJ[:,:,1]+B.T@gy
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
            a=-(v["positive"]-v["negative"])/(normalizer*v["eigen"]**2)
            # Pull the spectral derivative back through the whitening of I.
            WV=(v["V"]*a[:,None,:])@v["V"].swapaxes(-1,-2)
            WP=v["invL"].swapaxes(-1,-2)@WV@v["invL"]
            gJ=2*v["G"]@v["J"]@WP
            T=v["J"]@WP@v["J"].swapaxes(-1,-2)
            gy=np.einsum("nab,nabe->ne",T,v["dG"],optimize=True)
            gradient[v["node"]]=Bs.T@gJ[:,:,0]+Bu.T@gJ[:,:,1]+B.T@gy
        g=gradient[self.free].ravel()
        if not np.isfinite(g).all() or not np.isfinite(value):raise ArithmeticError("Nonfinite exact spectral gradient")
        record=dict(role=role,index=len(self.records["nonlinear_objective_evaluations"]),
            objective=float(value),maximum_actual_relative_error=peak,
            minimum_sampled_jacobian=min(v["minimum_jacobian"] for v in blocks),
            gradient_norm=float(np.linalg.norm(g)),coefficient_norm=float(np.linalg.norm(x)),
            maximum_coefficient=float(abs(x).max()),reference_definition_sha256=self.reference_sha,
            new_wall_ns=time.perf_counter_ns()-started,
            frame_peaks=[dict(time=v["time"],error=float(abs(v["error"]).max())) for v in blocks])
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

    def derivative_check(self,x):
        value,gradient=self.objective(x)
        rng=np.random.default_rng(self.cfg["derivative_seed"])
        v=rng.normal(size=len(x));v/=np.linalg.norm(v)
        step=self.cfg["derivative_step"]
        plus,_=self.objective(x+step*v,"new derivative plus")
        minus,_=self.objective(x-step*v,"new derivative minus")
        finite=(plus-minus)/(2*step);analytic=float(gradient@v)
        relative=abs(finite-analytic)/max(1e-7,abs(finite),abs(analytic))
        check=dict(step=step,finite_difference=finite,actual_full_gradient=analytic,
            relative_error=relative,new_pairs=1,old_coordinate_response_checks_repeated=0)
        self.records["new_objective_directional_check"]=check;self.save()
        emit("DIRECT_SPECTRUM_GRADIENT_CHECK",check)
        if relative>self.cfg["derivative_tolerance"]:
            raise ArithmeticError("The actual-target spectrum gradient did not match its new directional check")

    def run(self):
        self.restored_area_read()
        working=self.layout(self.cfg["working_layout"],"new-working")
        self.prepare(working)
        baseline=self.old["working_baseline"]
        self.records["working_baseline"]=baseline
        x0=np.zeros(len(self.free)*self.basis.size*2)
        self.derivative_check(x0)
        opt=minimize(self.objective,x0,jac=True,method="L-BFGS-B",
            bounds=[(-self.cfg["coefficient_bound"],self.cfg["coefficient_bound"])]*len(x0),
            options=dict(maxiter=self.cfg["nonlinear_iterations"],maxfun=self.cfg["maximum_objective_evaluations"],
                         maxls=16,ftol=1e-13,gtol=2e-8,maxcor=12))
        self.records["optimizer"]=dict(success=bool(opt.success),message=str(opt.message),
            iterations=int(opt.nit),function_evaluations=int(opt.nfev),objective=float(opt.fun),
            best_actual_training_error=self.best["peak"],best_evaluation=self.best["evaluation"])
        self.coefficients=self.full_controls(self.best["x"])
        self.time_spline=CubicSpline(self.times,self.coefficients,axis=0)
        self.records["solver_control_selection"]="lowest actual training spectral peak among newly evaluated optimization iterates"
        np.savez_compressed(self.out/"new-direct-spectrum-controls.npz",
            times=self.times,coefficients=self.coefficients,
            certificate_coefficients=self.basis.certificate_coefficients(self.coefficients),
            reference_definition_sha256=self.reference_sha)
        self.save();emit("DIRECT_SPECTRUM_OPTIMIZER",self.records["optimizer"])
        best=baseline;chosen=0.;certificate=dict(regular_everywhere=True,
            determinant_lower_numerator="1",denominator="1",compact_polar_identity=True)
        if np.linalg.norm(self.coefficients)>1e-14:
            for i,amplitude in enumerate(self.cfg["amplitudes"]):
                cert=self.certify(amplitude)
                rec=dict(amplitude=amplitude,certificate=cert,accepted=False)
                self.records["amplitudes"].append(rec);self.save()
                if not cert["regular_everywhere"]:continue
                actual=self.evaluate(working,amplitude,"direct-spectrum-working-%02d"%i)
                rec["actual"]=actual
                if actual["maximum_relative_metric_error"]<best["maximum_relative_metric_error"]-1e-9:
                    best=actual;chosen=float(amplitude);certificate=cert;rec["accepted"]=True
                self.save()
        self.records.update(selected_amplitude=chosen,selected_working=best,
            selected_whole_time_chart_certificate=certificate)
        held=self.layout(self.cfg["held_layout"],"new-independent")
        held_zero=self.old["validation"][0]
        held_new=held_zero if chosen==0 else self.evaluate(held,chosen,"direct-spectrum-independent")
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
        emit("DIRECT_SPECTRUM_FINAL",dict(selected_amplitude=chosen,
            baseline_working_error=baseline["maximum_relative_metric_error"],
            selected_working_error=best["maximum_relative_metric_error"],
            baseline_held_error=held_zero["maximum_relative_metric_error"],
            selected_held_error=held_new["maximum_relative_metric_error"],
            whole_time_chart_regular=certificate["regular_everywhere"],
            all_physical_images_unchanged=True,one_actual_reference_unchanged=True,
            reference_definition_sha256=self.reference_sha))
        emit("DIRECT_SPECTRUM_COUNTS",{k:v for k,v in self.records.items()
             if k.endswith("_calls") or k.endswith("_points") or k.endswith("_solves")
             or k in ["scientific_wall_ns","exact_reference_cache_hits","all_reference_query_files",
                       "restored_reference_query_files","restored_source_field_reads","restored_coordinate_equations"]})


if __name__=="__main__":
    DirectSpectrum(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2])).run()

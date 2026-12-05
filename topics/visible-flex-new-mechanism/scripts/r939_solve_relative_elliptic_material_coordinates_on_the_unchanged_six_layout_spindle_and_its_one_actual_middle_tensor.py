"""Relative elliptic material coordinates on one unchanged complete physical spindle.

The actual native middle tensor is the same target for all amplitudes and
all times. Compact cubic/Fourier fields are exactly zero, with two jets,
on both hard polar open sets. No old spatial direction or old PDE is run.
"""
import hashlib
import json
from pathlib import Path
import sys
import time
from types import SimpleNamespace
from fractions import Fraction

import numpy as np
from scipy.interpolate import BSpline, CubicSpline
from scipy.linalg import cho_factor, cho_solve
from numpy.polynomial.legendre import leggauss

import r939_refine_the_existing_whole_time_chart_certificate_by_exact_radial_and_time_bernstein_restriction as orientation


def emit(tag, record):
    print(tag+" "+json.dumps(record,allow_nan=False),flush=True)


def metric(W):
    P=np.moveaxis(W[1:3],0,-1)
    return P.swapaxes(-1,-2)@P


def density(I):
    return np.sqrt(np.linalg.det(I))[:,None,None]*np.linalg.inv(I)


class CompactBasis:
    def __init__(self,cut,count,degree):
        self.cut=float(cut);self.count=int(count);self.degree=int(degree)
        self.edges=np.linspace(-self.cut,self.cut,self.count-2)
        self.knots=np.r_[np.repeat(-self.cut,4),self.edges[1:-1],np.repeat(self.cut,4)]
        self.active=np.arange(3,self.count-3)
        self.radial=BSpline(self.knots,np.eye(self.count)[:,self.active],3,extrapolate=False)
        self.waves=[(0,0)]+[(k,kind) for k in range(1,degree+1) for kind in (0,1)]
        self.size=len(self.active)*len(self.waves)
        self.exact_knots=[str(Fraction.from_float(self.cut)*(Fraction(2*j,self.count-3)-1))
                          for j in range(self.count-2)]

    def read(self,s,u):
        s,u=np.broadcast_arrays(np.asarray(s),np.asarray(u))
        s=s.ravel();u=u.ravel();inside=abs(s)<self.cut
        radial=np.zeros((3,len(s),len(self.active)))
        for d in range(3):
            radial[d,inside]=self.radial(s[inside],nu=d)
        fields=[[] for _ in range(6)]
        for k,kind in self.waves:
            tr=np.sin(k*u) if kind else np.cos(k*u)
            du=k*np.cos(k*u) if kind else -k*np.sin(k*u)
            ddu=-k*k*tr
            for dest,r,t in zip(fields,[0,1,0,2,1,0],[tr,tr,du,tr,du,ddu]):
                dest.append(radial[r]*t[:,None])
        return tuple(np.concatenate(v,axis=1) for v in fields)

    def certificate_coefficients(self,coeff):
        out=[]
        nr=len(self.active);start=0
        for k,kind in self.waves:
            v=coeff[:,start:start+nr];start+=nr
            if k:out.append(np.zeros((len(coeff),1,2)))
            out.extend((v,np.zeros((len(coeff),1,2))))
        return np.concatenate(out,axis=1)


class Experiment:
    def __init__(self,cfg,out):
        self.cfg=cfg;self.out=Path(out);self.out.mkdir(exist_ok=True,parents=True)
        self.started=time.perf_counter_ns()
        root=Path(cfg["portable_directory"])
        sys.path.insert(0,str(root/"scripts"))
        from r939_evaluate_all_six_material_jets_of_the_portable_five_layout_spindle_from_polar_and_cartesian_control_arrays import Spindle
        self.world=Spindle(root,version=cfg["physical_version"])
        self.basis=CompactBasis(self.world.pole-self.world.S*self.world.inner,
                                cfg["radial_count"],cfg["angular_degree"])
        self.times=np.linspace(0,1,cfg["coordinate_time_count"])
        if self.times[len(self.times)//2]!=.5:raise ValueError("middle time must be an exact node")
        self.anchor=len(self.times)//2
        self.reference_definition=dict(physical_version=cfg["physical_version"],
            portable_archive_sha256=cfg["portable_archive_sha256"],anchor_time=.5,
            chart="unchanged native signed meridian and longitude",
            tensor="actual induced middle tensor at these same material coordinates")
        self.reference_sha=hashlib.sha256(json.dumps(self.reference_definition,sort_keys=True).encode()).hexdigest()
        self.records=dict(reference_definition=self.reference_definition,
            reference_definition_sha256=self.reference_sha,
            physical_images_unchanged_at_every_time=True,hard_polar_labels_identically_preserved=True,
            coordinate_time_nodes=self.times.tolist(),compact_cut=self.basis.cut,
            radial_count=self.basis.count,angular_degree=self.basis.degree,
            scalar_coordinate_basis=self.basis.size,
            exact_uniform_radial_knots=self.basis.exact_knots,
            matrices=[],amplitudes=[],validation=[],
            source_six_jet_calls=0,source_six_jet_points=0,
            new_reference_six_jet_calls=0,new_reference_six_jet_points=0,
            exact_reference_cache_hits=0,new_two_rhs_coordinate_solves=0,
            repeated_old_spatial_models=0,repeated_old_coordinate_solves=0)
        self.reference_files={}
        (self.out/"sources").mkdir(exist_ok=True)
        (self.out/"queries").mkdir(exist_ok=True)
        self.save()

    def save(self):
        self.records["scientific_wall_ns"]=time.perf_counter_ns()-self.started
        (self.out/"summary.json").write_text(json.dumps(self.records,indent=2,allow_nan=False)+"\n")

    @staticmethod
    def query_key(s,u):
        coords=np.column_stack((np.ravel(s),np.ravel(u))).astype(np.float64)
        return hashlib.sha256(coords.tobytes()).hexdigest(),coords

    def retain_reference(self,s,u,W,origin):
        key,coords=self.query_key(s,u)
        if key in self.reference_files:return
        f=self.out/"queries"/(key+".npz")
        I=metric(W)
        np.savez_compressed(f,coordinates=coords,world_six_jets=W,tensor=I,
            reference_definition_sha256=self.reference_sha,origin=origin)
        self.reference_files[key]=f

    def source(self,t,s,u,name):
        W=self.world.read(t,s,u)
        I=metric(W)
        poles,normals=self.world.poles(t)
        if not np.isfinite(W).all() or np.any(np.linalg.det(I)<=0):
            raise ArithmeticError(("nonregular retained physical field",name))
        self.records["source_six_jet_calls"]+=1
        self.records["source_six_jet_points"]+=int(np.size(s))
        f=self.out/"sources"/(name+".npz")
        np.savez_compressed(f,time=t,s=s,u=u,world_six_jets=W,tensor=I,
                           poles=poles,pole_normals=normals)
        if t==.5:self.retain_reference(s,u,W,"same physical source at the exact anchor")
        return W,I

    def target(self,s,u):
        key,coords=self.query_key(s,u)
        if key in self.reference_files:
            self.records["exact_reference_cache_hits"]+=1
            with np.load(self.reference_files[key]) as z:return z["tensor"].copy()
        W=self.world.read(.5,coords[:,0],coords[:,1])
        self.records["new_reference_six_jet_calls"]+=1
        self.records["new_reference_six_jet_points"]+=len(coords)
        self.retain_reference(coords[:,0],coords[:,1],W,"new paired actual anchor query")
        return metric(W)

    def solve(self):
        x,w=leggauss(self.cfg["radial_quadrature"])
        ss=[];ww=[]
        for lo,hi in zip(self.basis.edges[:-1],self.basis.edges[1:]):
            ss.extend((lo+hi)/2+(hi-lo)*x/2);ww.extend((hi-lo)*w/2)
        s=np.repeat(np.asarray(ss),self.cfg["angular_quadrature"])
        u=np.tile(np.arange(self.cfg["angular_quadrature"])*2*np.pi/self.cfg["angular_quadrature"],len(ss))
        weight=np.repeat(np.asarray(ww),self.cfg["angular_quadrature"])*2*np.pi/self.cfg["angular_quadrature"]
        fields=self.basis.read(s,u);D=np.stack((fields[1],fields[2]),axis=-1)
        anchor_W,anchor_I=self.source(.5,s,u,"quadrature-anchor")
        anchor_A=density(anchor_I)
        coeff=np.zeros((len(self.times),self.basis.size,2))
        for i,t in enumerate(self.times):
            if i==self.anchor:W,I=anchor_W,anchor_I
            else:W,I=self.source(float(t),s,u,"quadrature-time-%02d"%i)
            A=density(I)
            M=np.einsum("nia,nab,njb,n->ij",D,A,D,weight,optimize=True)
            rhs=-np.einsum("nia,nab,n->ib",D,A-anchor_A,weight,optimize=True)
            if i!=self.anchor:
                factor=cho_factor(M,lower=True,check_finite=True)
                coeff[i]=cho_solve(factor,rhs)
                self.records["new_two_rhs_coordinate_solves"]+=1
            if i==self.anchor and (np.any(rhs) or np.any(coeff[i])):
                raise ArithmeticError("The actual common reference must give the exact zero anchor field")
            residual=float(np.linalg.norm(M@coeff[i]-rhs))/max(1.,float(np.linalg.norm(rhs)))
            eigen=np.linalg.eigvalsh(M)
            item=dict(time=float(t),index=i,relative_equation_residual=residual,
                      smallest_matrix_eigenvalue=float(eigen[0]),matrix_condition=float(eigen[-1]/eigen[0]),
                      exact_zero_anchor=i==self.anchor)
            if residual>2e-11 or eigen[0]<=0:raise ArithmeticError(item)
            np.savez_compressed(self.out/("coordinate-equation-%02d.npz"%i),
                time=t,s=s,u=u,weights=weight,M=M,rhs=rhs,coefficients=coeff[i],
                physical_metric=I,physical_density=A,reference_density=anchor_A,
                exact_zero_anchor=i==self.anchor,reference_definition_sha256=self.reference_sha)
            self.records["matrices"].append(item);self.save();emit("RELATIVE_GAUGE_EQUATION",item)
        self.coefficients=coeff
        self.time_spline=CubicSpline(self.times,coeff,axis=0)
        embedded=self.basis.certificate_coefficients(coeff)
        np.savez_compressed(self.out/"relative-coordinate-definition.npz",
            times=self.times,coefficients=coeff,certificate_coefficients=embedded,
            knots=self.basis.knots,active_controls=self.basis.active,cut=self.basis.cut,
            reference_definition_sha256=self.reference_sha,reference_time=.5)
        return coeff

    def layout(self,spec,name):
        ns,nu,phase,nt=spec
        s0=np.linspace(-self.basis.cut,self.basis.cut,ns)
        theta=np.array(self.cfg["polar_latitudes"])
        caps=self.world.pole-self.world.S*theta
        meridians=np.unique(np.r_[s0,caps,-caps])
        ss,uu=np.meshgrid(meridians,2*np.pi*(np.arange(nu)+phase)/nu,indexing="ij")
        # The perturbation is zero at both compact boundaries and on the polar pieces.
        q=np.maximum(0.,1-(ss/self.basis.cut)**2)
        s=(ss+.009*q*q*np.sin(3*uu+phase)).ravel()
        u=(uu+phase*.07*np.sin(2*ss/self.world.pole)).ravel()
        times=np.linspace(0,1,nt)
        fields=self.basis.read(s,u)
        paths=[]
        for i,t in enumerate(times):
            label="%s-time-%02d"%(name,i)
            self.source(float(t),s,u,label);paths.append(self.out/"sources"/(label+".npz"))
            self.save()
        return dict(name=name,s=s,u=u,times=times,fields=fields,paths=paths)

    def evaluate(self,layout,amplitude,label):
        allrows=[];worst=0.;minjac=float("inf")
        vals,ds,du=layout["fields"][:3];s=layout["s"];u=layout["u"]
        for i,(t,path) in enumerate(zip(layout["times"],layout["paths"])):
            c=amplitude*self.time_spline(float(t))
            shift=vals@c
            J=np.zeros((len(s),2,2))
            J[:,:,0]=ds@c;J[:,:,1]=du@c
            J+=np.eye(2)[None,:,:]
            jac=np.linalg.det(J)
            if np.min(jac)<=0:raise ArithmeticError(("nonpositive sampled chart",label,float(t)))
            y=np.column_stack((s,u))+shift
            if np.max(abs(y[:,0]))>=self.world.pole:
                raise ArithmeticError(("material image left sphere",label,float(t)))
            with np.load(path) as z:I=z["tensor"].copy()
            C=np.linalg.inv(J)
            H=C.swapaxes(-1,-2)@I@C
            G=self.target(y[:,0],y[:,1])
            invL=np.linalg.inv(np.linalg.cholesky(G))
            K=invL@H@invL.swapaxes(-1,-2)
            eigen=np.linalg.eigvalsh((K+K.swapaxes(-1,-2))/2)
            error=np.max(abs(eigen-1),axis=1);j=int(np.argmax(error))
            peak=float(error[j]);worst=max(worst,peak);minjac=min(minjac,float(jac.min()))
            row=dict(time=float(t),maximum_relative_metric_error=peak,
                minimum_jacobian=float(jac.min()),minimum_relative_eigenvalue=float(eigen.min()),
                maximum_relative_eigenvalue=float(eigen.max()),
                maximum_material_coordinate_shift=float(np.linalg.norm(shift,axis=1).max()),
                worst_original_material_point=[float(s[j]),float(u[j])])
            allrows.append(row)
            np.savez_compressed(self.out/("%s-time-%02d.npz"%(label,i)),
                time=t,source_file=str(path.relative_to(self.out)),source_coordinates=np.column_stack((s,u)),
                material_coordinates=y,chart_jacobian=J,common_induced_tensor=H,
                actual_reference_tensor=G,relative_eigenvalues=eigen,
                chart_coefficients=c,amplitude=amplitude,
                reference_definition_sha256=self.reference_sha)
        rec=dict(layout=layout["name"],amplitude=float(amplitude),time_count=len(allrows),
            spatial_points=len(s),maximum_relative_metric_error=worst,
            minimum_sampled_jacobian=minjac,frames=allrows)
        emit("RELATIVE_GAUGE_TENSOR_READ",{k:v for k,v in rec.items() if k!="frames"})
        return rec

    def certify(self,amplitude):
        c=self.basis.certificate_coefficients(amplitude*self.coefficients)
        charts=[SimpleNamespace(coeff=v) for v in c]
        cert=orientation.certify(charts,self.basis,
            angle_boxes=self.cfg["orientation_sectors"],
            radial_depth=self.cfg["orientation_radial_depth"],
            time_depth=self.cfg["orientation_time_depth"],
            end_subintervals=1)
        cert["amplitude"]=float(amplitude)
        cert["compact_polar_identity"]=True
        cert["reference_definition_sha256"]=self.reference_sha
        emit("RELATIVE_GAUGE_WHOLE_TIME_CHART",cert)
        return cert

    def run(self):
        self.solve()
        working=self.layout(self.cfg["working_layout"],"new-working")
        baseline=self.evaluate(working,0.,"working-zero")
        self.records["working_baseline"]=baseline;self.save()
        best=baseline;chosen=0.;certificate=dict(regular_everywhere=True,
            determinant_lower_numerator="1",denominator="1",compact_polar_identity=True)
        for i,amplitude in enumerate(self.cfg["amplitudes"]):
            cert=self.certify(amplitude)
            rec=dict(amplitude=amplitude,certificate=cert,accepted=False)
            self.records["amplitudes"].append(rec);self.save()
            if not cert["regular_everywhere"]:continue
            actual=self.evaluate(working,amplitude,"working-amplitude-%02d"%i)
            rec["actual"]=actual
            if actual["maximum_relative_metric_error"]<best["maximum_relative_metric_error"]-1e-9:
                best=actual;chosen=float(amplitude);certificate=cert;rec["accepted"]=True
            self.save()
        self.records["selected_amplitude"]=chosen
        self.records["selected_working"]=best
        self.records["selected_whole_time_chart_certificate"]=certificate
        self.save()
        held=self.layout(self.cfg["held_layout"],"new-independent")
        held_zero=self.evaluate(held,0.,"independent-zero")
        held_selected=held_zero if chosen==0 else self.evaluate(held,chosen,"independent-selected")
        self.records["validation"]=[held_zero,held_selected]
        np.savez_compressed(self.out/"selected-complete-material-family.npz",
            times=self.times,coefficients=chosen*self.coefficients,
            amplitude=chosen,knots=self.basis.knots,active_controls=self.basis.active,
            cut=self.basis.cut,angular_degree=self.basis.degree,
            reference_definition_sha256=self.reference_sha,reference_time=.5,
            physical_version=self.cfg["physical_version"])
        self.records["all_reference_query_files"]=len(self.reference_files)
        self.records["status"]="complete";self.save()
        emit("RELATIVE_GAUGE_FINAL",dict(selected_amplitude=chosen,
            baseline_working_error=baseline["maximum_relative_metric_error"],
            selected_working_error=best["maximum_relative_metric_error"],
            baseline_held_error=held_zero["maximum_relative_metric_error"],
            selected_held_error=held_selected["maximum_relative_metric_error"],
            whole_time_chart_regular=certificate["regular_everywhere"],
            all_physical_images_unchanged=True,one_actual_reference_unchanged=True,
            reference_definition_sha256=self.reference_sha))
        emit("RELATIVE_GAUGE_COUNTS",{k:v for k,v in self.records.items()
             if k.endswith("_calls") or k.endswith("_points") or k.endswith("_solves")
             or k in ["scientific_wall_ns","exact_reference_cache_hits","all_reference_query_files"]})


if __name__=="__main__":
    Experiment(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2])).run()

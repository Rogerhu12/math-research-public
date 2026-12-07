"""Build one actual analytic whole closed reference and its marker-constrained basis.

Restores the registered real finite envelope and whole world mesh. It does not
re-run the original mesher, donor ODE, graph paths, or failed Cartesian cap fit.
The new reference and coupled physical derivatives are actually evaluated.
"""
from pathlib import Path
import json,sys,time,subprocess
import numpy as np
from scipy.spatial import cKDTree
from entropy_field import EntropyWells,reference_six,field_report
from ambient_basis import WholeAmbientBasis,ExactMarkerSpace,farthest_indices
from metric_jacobian import CommonMetricResidual
from geometry_jacobian import CompleteGeometryResidual,ActualTemporalChordResidual


def named(root,name):
    found=list(Path(root).rglob(name))
    if len(found)!=1:raise RuntimeError((name,[str(x) for x in found]))
    return found[0]


def save(path,value):
    Path(path).write_text(json.dumps(value,indent=2)+"\n")


def sharp_oracle(A,R,U,X,root,executable):
    root.mkdir(parents=True,exist_ok=True)
    sites=root/"retained-sites.txt";queries=root/"actual-queries.txt";answer=root/"sharp-query.bin"
    with sites.open("w") as f:
        f.write(f"{len(A)} {R:.17g} {R/(R+U):.17g}\n")
        np.savetxt(f,A,fmt="%.17g")
    with queries.open("w") as f:
        f.write(str(len(X))+"\n");np.savetxt(f,X,fmt="%.17g")
    began=time.perf_counter()
    subprocess.run([str(executable),"eval",str(sites),str(queries),str(answer)],check=True)
    a=np.fromfile(answer,dtype=np.float64).reshape(-1,16)
    if a.shape!=(len(X),16) or not np.isfinite(a).all():raise ArithmeticError("Incomplete actual sharp query")
    return a,dict(seconds=time.perf_counter()-began,queries=len(X),
        maximum_dual_gap=float(a[:,5].max()),maximum_iterations=int(a[:,6].max()),
        original_meshing_repeated=False)


class ActualRingTargets:
    def __init__(self,ring,material_ids):
        self.ring=np.asarray(ring,float);self.ids=np.asarray(material_ids,int)
        self.modes=np.fft.fftfreq(len(self.ring),1/len(self.ring))
        self.fourier=np.fft.fft(self.ring,axis=0)/len(self.ring)
        self.angle=2*np.pi*self.ids/len(self.ring)
    def __call__(self,times):
        ans=[]
        for t in np.asarray(times,float):
            raw=(np.exp(1j*(self.angle[:,None]+t)*self.modes)@self.fourier).real
            c,s=np.cos(t),np.sin(t)
            rotation=np.array([[c,s,0],[-s,c,0],[0,0,1.]])
            ans.append(raw@rotation.T)
        return np.stack(ans)


def macro_rms(a,b):
    x=a-a.mean(axis=0);y=b-b.mean(axis=0)
    singular=np.linalg.svd(x.T@y/len(x),compute_uv=False)
    sq=np.mean(np.sum(x*x+y*y,axis=1))-2*singular.sum()
    return float(np.sqrt(max(0.,sq)))


class ActualBundle:
    def __init__(self,W,cfg):
        self.W=W;nt,n=W.shape[:2];self.nt=nt
        self.metric=CommonMetricResidual(W,0,np.ones(n))
        self.geometry=[CompleteGeometryResidual(z,np.ones(n),np.zeros((0,3)),np.zeros((0,3)),
            radius=cfg["radius"],diameter_limit=cfg["diameter_limit"] if j==0 else None,
            outward_sign=1,weights=cfg["geometry_weights"]) for j,z in enumerate(W)]
        self.ids=np.unique(np.r_[np.linspace(0,n-9,min(192,n-8),dtype=int),np.arange(n-8,n)])
        self.chord=ActualTemporalChordResidual(W[:,self.ids,0],radius=cfg["radius"],weight=20.)
        self.parts=[self.metric.residual().ravel()]
        self.parts += [g.residual()/np.sqrt(nt) for g in self.geometry]
        self.parts += [self.chord.residual()]
        self.offset=np.r_[0,np.cumsum([a.size for a in self.parts])]
        self.r=np.concatenate(self.parts)

    def jvp(self,dW):
        return np.r_[self.metric.jvp(dW).ravel(),
             *[g.jvp(z)/np.sqrt(self.nt) for g,z in zip(self.geometry,dW)],
             self.chord.jvp(dW[:,self.ids,0])]

    def vjp(self,L):
        blocks=[L[self.offset[j]:self.offset[j+1]] for j in range(len(self.parts))]
        answer=self.metric.vjp(blocks[0].reshape(self.metric.residual().shape))
        for j,g in enumerate(self.geometry):
            answer[j]+=g.vjp(blocks[j+1]/np.sqrt(self.nt))[0]
        extra=self.chord.vjp(blocks[-1])
        for j in range(self.nt):np.add.at(answer[j,:,0],self.ids,extra[j])
        return answer

    def report(self):
        return dict(total=.5*float(self.r@self.r),metric=self.metric.diagnostics(),
          geometry=[g.diagnostics() for g in self.geometry],temporal_chords=self.chord.diagnostics())


def audit_actual_chain(B,marker,reference,targets,cfg,out):
    times=np.array([0.,.025,.05])
    rng=np.random.default_rng(715426)
    Z=rng.normal(size=(3,B.size,3))*.001
    C=marker.coefficients(Z,targets(times))
    W=reference[None]+B.eval_times(C)
    actual=ActualBundle(W,cfg)
    direction=rng.normal(size=Z.shape)
    direction/=np.linalg.norm(direction)
    dC=marker.variation(direction);dW=B.eval_times(dC)
    jv=actual.jvp(dW)
    load=rng.normal(size=len(jv));load/=np.linalg.norm(load)
    pulled=marker.transpose(B.transpose_times(actual.vjp(load)))
    left=float(jv@load);right=float(np.sum(direction*pulled))
    scale=max(abs(left),abs(right),1e-14)
    checks=[]
    for h in (2e-5,4e-6,8e-7):
        plus=ActualBundle(reference[None]+B.eval_times(marker.coefficients(Z+h*direction,targets(times))),cfg)
        minus=ActualBundle(reference[None]+B.eval_times(marker.coefficients(Z-h*direction,targets(times))),cfg)
        if plus.r.shape==actual.r.shape and minus.r.shape==actual.r.shape:
            fd=(plus.r-minus.r)/(2*h)
            checks.append(dict(h=h,vector_max_abs=float(np.max(abs(fd-jv))),
                  vector_relative=float(np.linalg.norm(fd-jv)/max(1e-15,np.linalg.norm(jv))),
                  active_vector_length_unchanged=True))
        else:checks.append(dict(h=h,active_vector_length_unchanged=False))
    mark_error=float(np.max(abs(marker.reference[None]+np.einsum("mk,tkc->tmc",marker.M,C)-targets(times))))
    result=dict(actual_times=times.tolist(),nonzero_field=True,whole_surface=True,
          adjoint_left=left,adjoint_right=right,adjoint_relative=abs(left-right)/scale,
          finite_differences=checks,maximum_material_marker_error=mark_error,
          actual_physical_state=actual.report(),whole_family_claimed=False)
    np.savez_compressed(out/"actual-nonzero-closed-parameter-chain-audit.npz",Z=Z,C=C,
           W=W,times=times,direction=direction,reference_six=reference)
    save(out/"actual-nonzero-closed-parameter-chain-audit.json",result)
    return result


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    data=np.load(named(root,cfg["centers_member"]))
    mesh=np.load(named(root,cfg["mesh_member"]))
    A=np.asarray(data["centers"]);R=float(data["R_inside"]);U=float(data["R_outside"])
    V=np.asarray(mesh["raw_xyz"]);F=np.asarray(mesh["faces"],int)
    if len(A)!=26904 or abs(R-.905)>1e-14 or abs(U-.995)>1e-14:raise ValueError("Retained actual body differs")
    face_area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2
    mass=np.zeros(len(V))
    for j in range(3):np.add.at(mass,F[:,j],face_area/3)
    rng=np.random.default_rng(715425)
    ids=np.sort(rng.choice(len(V),min(int(cfg["sample_points"]),len(V)),replace=False,p=mass/mass.sum()))
    ring=np.asarray(data["hardX"])[1+63*256:1+64*256]
    if ring.shape!=(256,3):raise ValueError("The final original donor circle is not the appended shoulder")
    mark_ids=4+32*np.arange(8)
    original=np.vstack([V[ids],ring[mark_ids]])
    sharp,sharp_record=sharp_oracle(A,R,U,original,out/"new-query-work",Path(cfg["oracle_executable"]).resolve())
    warm=original-R*sharp[:,1:4]
    field=EntropyWells(A,R,U,cfg["epsilon"],mean_tolerance=cfg["mean_tolerance"],
                       max_iterations=cfg["entropy_iterations"])
    points,answer,projection=field.project(original,warm_mean=warm,steps=cfg["projection_steps"])
    report=field_report(field,points,answer)
    report["maximum_projection_displacement"]=float(np.max(np.linalg.norm(points-original,axis=1)))
    report["sharp_warm_start"]=sharp_record;report["projection_history"]=projection
    if np.max(answer["mean_residual"])>2e-7:raise ArithmeticError("The actual entropy means are insufficiently converged")
    W,N=reference_six(points,answer["gradient"],answer["hessian"])
    sample_six=W[:-8];marker_six=W[-8:]
    work_ids=farthest_indices(points[:-8],cfg["work_points"])
    work_ids=np.r_[work_ids,np.arange(len(points)-8,len(points))]
    center_ids=farthest_indices(points[:-8],cfg["centers"])
    centers=points[center_ids]
    cover=float(cKDTree(centers).query(points)[0].max())
    support=float(cfg["support_cover_multiplier"])*cover
    origin=np.mean(points,axis=0);linear_scale=float(cfg["linear_scale"])
    common=dict(origin=origin,linear_scale=linear_scale,background=cfg["background"])
    basis=WholeAmbientBasis(W[work_ids],centers,support,**common)
    marker_basis=WholeAmbientBasis(marker_six,centers,support,**common)
    scales=np.r_[np.ones(4),np.full(len(centers)+1,max(.25,support)**2)]
    marker=ExactMarkerSpace(marker_basis,scales)
    targets=ActualRingTargets(ring,mark_ids)
    trial_times=np.pi*np.arange(9)/32
    direct=[]
    for j,t in enumerate(trial_times):
        cs,sn=np.cos(t),np.sin(t)
        rot=np.array([[cs,sn,0],[-sn,cs,0],[0,0,1.]])
        direct.append(ring[(mark_ids+4*j)%256]@rot.T)
    target_error=float(np.max(abs(targets(trial_times)-np.stack(direct))))
    macro=macro_rms(targets([0.])[0],targets([np.pi/4])[0])
    held_geo=CompleteGeometryResidual(W,np.ones(len(W)),np.zeros((0,3)),np.zeros((0,3)),
               radius=cfg["radius"],diameter_limit=cfg["diameter_limit"],outward_sign=1,
               weights=cfg["geometry_weights"])
    checks=[]
    for j in np.linspace(0,len(points)-9,6,dtype=int):
        full=field.evaluate_one(points[j],answer["mean"][j],full=True)
        d=rng.normal(size=3);d/=np.linalg.norm(d)
        row=dict(index=int(j),full_value_difference=abs(full["value"]-answer["value"][j]),
            full_gradient_difference=float(np.max(abs(full["gradient"]-answer["gradient"][j]))),
            full_hessian_difference=float(np.max(abs(full["hessian"]-answer["hessian"][j]))),
            full_mean_residual=full["mean_residual"])
        errors=[]
        for step in (1e-5,2e-6):
            plus=field.evaluate_one(points[j]+step*d,answer["mean"][j])
            minus=field.evaluate_one(points[j]-step*d,answer["mean"][j])
            fd=(plus["gradient"]-minus["gradient"])/(2*step)
            errors.append(dict(step=step,hessian_vector_max_abs=float(np.max(abs(fd-answer["hessian"][j]@d)))))
        row["physical_hessian_checks"]=errors;checks.append(row)
    np.savez_compressed(out/"actual-analytic-complete-closed-reference-and-material-markers.npz",
        centers=A,R=R,U=U,epsilon=cfg["epsilon"],reference_points=points,reference_six=W,
        reference_normal=N,field_gradient=answer["gradient"],field_hessian=answer["hessian"],
        field_mean=answer["mean"],source_vertex_ids=ids,work_ids=work_ids,
        basis_centers=centers,basis_support=support,basis_origin=origin,
        basis_linear_scale=linear_scale,basis_background=cfg["background"],
        coefficient_scales=scales,original_ring=ring,material_marker_ids=mark_ids,
        marker_reference=marker_six,original_source_vertices=len(V),
        original_source_faces=len(F))
    audit=audit_actual_chain(basis,marker,W[work_ids],targets,cfg,out)
    result=dict(seconds=time.perf_counter()-began,reference=report,basis=basis.report(),
        marker_condition=marker.condition,source_ring_interpolation_error=target_error,
        actual_eight_marker_endpoint_O3_RMS=macro,
        marker_diameter_budget=macro/.3,initial_reference_geometry=held_geo.diagnostics(),
        entropy_full_sum_and_hessian_checks=checks,actual_chain_audit=audit,
        original_skin_recomputed=False,original_donor_recomputed=False,
        old_cartesian_fit_repeated=False,hard_patch_retained=False,
        whole_closed_isometric_family_claimed=False)
    save(out/"summary.json",result)
    print("ACTUAL_ANALYTIC_WHOLE_REFERENCE_AND_MARKER_SPACE",json.dumps(result),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

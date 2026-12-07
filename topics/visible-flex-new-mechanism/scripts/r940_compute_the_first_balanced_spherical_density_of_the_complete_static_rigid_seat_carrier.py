"""Compute the first complete balanced conformal-density diagnostic of one real static carrier.

The saved 116,994-vertex physical sphere and every analytic six-jet remain unchanged.
FLASH uses the previously audited positive uniform chart scales. Every candidate
is preserved, and only a degree-one map with strictly positive spherical faces is
used for harmonic improvement. A physical-area conformal barycenter then removes
the noncompact Mobius gauge before any rotational-density fit. This is a finite
coordinate and shape diagnostic, not a common-metric or reach certificate.
"""
from pathlib import Path
import hashlib,json,subprocess,sys,time,traceback
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation
from lapy import TriaMesh,conformal
import original_uniformize as U
import positive_spherical as P
from scale_adapters import install_chart_scale_adapters
from reference_build import named

def robust_report(V,F,Q):
    norm=np.linalg.norm(Q,axis=1);omega=P.stable_sphere_area(Q,F)
    e=np.stack([V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]],axis=2)
    d=np.stack([Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]],axis=2)
    center=Q[F].mean(axis=1);radius=np.linalg.norm(center,axis=1);center/=radius[:,None]
    d=(d-center[:,:,None]*np.einsum("ni,nik->nk",center,d)[:,None,:])/radius[:,None,None]
    _,psv,Vh=np.linalg.svd(e,full_matrices=False)
    if np.min(psv[:,1])<=0:raise ArithmeticError("An actual world triangle is degenerate")
    pull=np.einsum("nij,nkj->nik",d,Vh)/psv[:,None,:]
    sv=np.linalg.svd(pull,compute_uv=False)
    mu=(sv[:,0]-sv[:,1])/np.maximum(sv.sum(axis=1),1e-300)
    area=U.areas(V,F);weight=area/area.sum()
    return dict(vertices=len(V),triangles=len(F),degree=float(omega.sum()/(4*np.pi)),
        nonpositive_spherical_triangles=int(np.sum(omega<=0)),
        minimum_signed_spherical_area=float(omega.min()),maximum_signed_spherical_area=float(omega.max()),
        sphere_norm_error=float(np.max(abs(norm-1))),minimum_world_triangle_area=float(area.min()),
        minimum_world_edge_singular_value=float(psv[:,1].min()),
        minimum_world_triangle_singular_ratio=float(np.min(psv[:,1]/psv[:,0])),
        maximum_element_Beltrami_magnitude=float(mu.max()),
        area_weighted_Beltrami_RMS=float(np.sqrt(weight@(mu*mu))),
        element_Beltrami_quantiles=np.quantile(mu,[.5,.9,.99,.999]).tolist(),
        physical_area=float(area.sum()),conformal_coordinates_directedly_certified=False,
        diagnostic_uses_SVD_without_squaring_the_triangle_condition=True)

def balance(Q,F,mass,cfg,out):
    Q=Q.copy();history=[];mass=mass/mass.sum()
    for iteration in range(cfg["balance_iterations"]):
        centroid=mass@Q
        covariance=np.einsum("n,ni,nj->ij",mass,Q,Q)
        H=np.eye(3)-covariance;eig=np.linalg.eigvalsh(H)
        row=dict(iteration=iteration,centroid=centroid.tolist(),
                 centroid_norm=float(np.linalg.norm(centroid)),hessian_eigenvalues=eig.tolist())
        history.append(row)
        U.save(out/"physical-area-conformal-barycenter-history.json",history)
        if row["centroid_norm"]<cfg["balance_tolerance"]:break
        direction=-.5*np.linalg.solve(H,centroid)
        length=np.linalg.norm(direction)
        if length>.35:direction*=.35/length
        old=row["centroid_norm"];accepted=False
        for j in range(24):
            v=direction*2.**(-j);square=float(v@v);dot=Q@v
            candidate=((1-square)*Q+2*(1+dot)[:,None]*v)/(1+square+2*dot)[:,None]
            candidate/=np.linalg.norm(candidate,axis=1)[:,None]
            new=float(np.linalg.norm(mass@candidate))
            omega=P.stable_sphere_area(candidate,F)
            if new<old and omega.min()>0 and abs(omega.sum()/(4*np.pi)-1)<1e-8:
                row.update(accepted_boost=v.tolist(),next_centroid_norm=new,backtracks=j)
                Q=candidate;accepted=True;break
        if not accepted:
            row["stopped"]="No positive-face decreasing-centroid boost";break
    U.save(out/"physical-area-conformal-barycenter-history.json",history)
    report=dict(iterations=len(history),centroid=(mass@Q).tolist(),
        centroid_norm=float(np.linalg.norm(mass@Q)),largest_vertex_mass=float(mass.max()),
        discrete_measure_stable=bool(mass.max()<.5),
        quadrature_and_conformal_errors_still_present=True,history=history)
    np.savez_compressed(out/"balanced-positive-static-carrier-sphere.npz",sphere=Q,faces=F,physical_mass=mass)
    U.save(out/"physical-area-conformal-barycenter-summary.json",report)
    U.emit("ACTUAL_STATIC_CARRIER_CONFORMAL_BALANCE",report)
    return Q,report

def frame(axis):
    axis=np.asarray(axis,float);axis/=np.linalg.norm(axis)
    ref=np.eye(3)[int(np.argmin(abs(axis)))]
    first=np.cross(axis,ref);first/=np.linalg.norm(first)
    second=np.cross(axis,first)
    return axis,first,second

def latitude_grid(axis,nz,nt,offset):
    z,w=np.polynomial.legendre.leggauss(nz);w/=2
    a,b,c=frame(axis);theta=2*np.pi*(np.arange(nt)+offset)/nt
    query=z[:,None,None]*a+np.sqrt(1-z*z)[:,None,None]*(
        np.cos(theta)[None,:,None]*b+np.sin(theta)[None,:,None]*c)
    return query.reshape(-1,3),z,w,theta

def axis_diagnostic(interpolation,axis,nz,nt,offset,save_arrays=False):
    points,z,w,theta=latitude_grid(axis,nz,nt,offset)
    value=interpolation(points).reshape(nz,nt)
    radial=value.mean(axis=1);residual=value-radial[:,None]
    cost=float(np.sum(w*np.mean(residual**2,axis=1)))
    result=dict(axis=(np.asarray(axis)/np.linalg.norm(axis)).tolist(),
        gaussian_latitudes=nz,periodic_angles=nt,weighted_log_density_RMS=float(np.sqrt(cost)),
        maximum_absolute_log_density_deviation=float(np.max(abs(residual))),
        maximum_latitude_log_density_range=float(np.ptp(value,axis=1).max()),
        latitude_values=z.tolist(),latitude_log_density_average=radial.tolist(),
        latitude_maximum_absolute_deviation=np.max(abs(residual),axis=1).tolist())
    if save_arrays:return result,dict(points=points,z=z,theta=theta,log_density=value,residual=residual,radial=radial)
    return cost,result

def fit_axis(Q,V,F,cfg,out):
    log_density=U.vertex_log_density(V,F,Q)
    interpolation=U.SphereInterpolation(Q,F,log_density)
    weights=np.zeros(len(V));fa=U.areas(V,F)
    for j in range(3):np.add.at(weights,F[:,j],fa/3)
    weights/=weights.sum()
    _,vectors=np.linalg.eigh(np.einsum("n,ni,nj->ij",weights,Q,Q))
    axis_poles=Q[-1]-Q[-2]
    seeds=np.vstack([np.eye(3),vectors.T,axis_poles[None,:],U.fibonacci(cfg["axis_fibonacci_seeds"])])
    starts=[]
    for axis in seeds:
        axis=axis/np.linalg.norm(axis)
        cost,report=axis_diagnostic(interpolation,axis,cfg["work_latitudes"],cfg["work_longitudes"],.271)
        starts.append(dict(axis=axis.tolist(),cost=cost,report=report))
    starts.sort(key=lambda a:a["cost"]);U.save(out/"actual-static-carrier-axis-starts.json",starts)
    fits=[]
    for seed in starts[:cfg["axis_optimized_starts"]]:
        base,e1,e2=frame(seed["axis"])
        def axis_at(p):return Rotation.from_rotvec(p[0]*e1+p[1]*e2).apply(base)
        def objective(p):
            return .5*axis_diagnostic(interpolation,axis_at(p),cfg["work_latitudes"],
                                     cfg["work_longitudes"],.271)[0]
        answer=minimize(objective,np.zeros(2),method="BFGS",
                        options=dict(maxiter=cfg["axis_iterations"],gtol=1e-7))
        axis=axis_at(answer.x)
        report,arrays=axis_diagnostic(interpolation,axis,cfg["held_latitudes"],
                                     cfg["held_longitudes"],.413,True)
        report.update(optimizer_success=bool(answer.success),message=str(answer.message),
            iterations=int(answer.nit),function_evaluations=int(answer.nfev),work_cost=float(answer.fun),
            initial_axis=seed["axis"])
        fits.append(report)
        np.savez_compressed(out/("actual-static-carrier-axis-held-"+str(len(fits)-1)+".npz"),**arrays)
        U.save(out/"actual-static-carrier-optimized-axes.json",fits)
        U.emit("ACTUAL_STATIC_CARRIER_ROTATIONAL_DENSITY_FIT",report)
    best=min(fits,key=lambda r:r["weighted_log_density_RMS"])
    np.savez_compressed(out/"static-carrier-balanced-density-and-best-axis.npz",
        physical_vertices=V,faces=F,sphere=Q,vertex_log_density=log_density,best_axis=best["axis"])
    summary=dict(best=best,fit_count=len(fits),start_count=len(starts),
        interpolation_maximum_candidates=interpolation.max_candidates,
        log_vertex_density_range=[float(log_density.min()),float(log_density.max())],
        finite_latitude_sampling_only=True,actual_conformal_error_must_be_paid=True,
        physical_shape_unchanged=True,intrinsic_circle_action_proved=False)
    U.save(out/"static-carrier-rotational-density-summary.json",summary)
    return summary

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    source=Path(conformal.__file__).read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(source)).encode()+bytes([0])+source).hexdigest()
    if blob!=cfg["lapy_conformal_blob"]:raise ArithmeticError(("Unpinned primary source",blob))
    (out/"runtime-freeze.txt").write_bytes(subprocess.check_output([sys.executable,"-m","pip","freeze"]))
    data=np.load(named(root,cfg["physical_carrier_member"]))
    V=np.asarray(data["V"]);F=np.asarray(data["F"],int)
    if V.shape!=(116994,3) or F.shape!=(233984,3):
        raise ArithmeticError(("The restored full physical mesh changed",V.shape,F.shape))
    U.sphere_area=P.stable_sphere_area;U.map_report=robust_report
    radial=V/np.linalg.norm(V,axis=1)[:,None]
    if P.stable_sphere_area(radial,F).sum()<0:F=F[:,[0,2,1]]
    radial_report=robust_report(V,F,radial)
    np.savez_compressed(out/"original-physical-carrier-and-radial-sphere.npz",
                        physical_vertices=V,faces=F,sphere=radial)
    U.save(out/"static-carrier-radial-sphere-report.json",radial_report)
    U.emit("ACTUAL_STATIC_CARRIER_RADIAL_SPHERE",radial_report)
    valid=lambda r:r["nonpositive_spherical_triangles"]==0 and abs(r["degree"]-1)<1e-8
    if not valid(radial_report):raise ArithmeticError(("Actual radial chart is not valid",radial_report))
    records=install_chart_scale_adapters(out);flash_report=None
    seed=radial;seed_kind="verified positive radial sphere"
    try:
        q=conformal.spherical_conformal_map(TriaMesh(V,F),use_cholmod=False)
        if P.stable_sphere_area(q,F).sum()<0:q[:,2]*=-1
        np.savez_compressed(out/"first-FLASH-static-carrier-sphere.npz",sphere=q,faces=F)
        flash_report=robust_report(V,F,q)
        if valid(flash_report):seed=q;seed_kind="first verified positive FLASH sphere"
    except Exception as error:
        flash_report=dict(error=repr(error),traceback=traceback.format_exc(),positive_seed_available=True)
    finally:
        U.save(out/"static-carrier-first-FLASH-report.json",flash_report)
        U.save(out/"positive-chart-scaling-and-independent-Beltrami-audits.json",records)
        U.emit("ACTUAL_STATIC_CARRIER_FIRST_FLASH",flash_report)
    Q,harmonic=P.improve(V,F,seed,cfg,out,0)
    harmonic["actual_seed_kind"]=seed_kind
    face_area=U.areas(V,F);mass=np.zeros(len(V))
    for j in range(3):np.add.at(mass,F[:,j],face_area/3)
    Q,balanced=balance(Q,F,mass,cfg,out)
    balanced_quality=robust_report(V,F,Q)
    U.save(out/"balanced-static-carrier-coordinate-quality.json",balanced_quality)
    U.emit("ACTUAL_STATIC_CARRIER_BALANCED_COORDINATE_QUALITY",balanced_quality)
    density=fit_axis(Q,V,F,cfg,out)
    result=dict(seconds=time.perf_counter()-began,vertices=len(V),faces=len(F),
        radial_coordinates=radial_report,FLASH_coordinates=flash_report,
        harmonic_coordinates=harmonic,balanced_quality=balanced_quality,
        balance_centroid_norm=balanced["centroid_norm"],rotational_density=density,
        physical_coefficients_changed=False,old_sphere_registration_repeated=False,
        shoulder_integration_repeated=False,continuous_common_metric_proved=False,completion_claimed=False)
    U.save(out/"summary.json",result)
    U.emit("ACTUAL_BALANCED_STATIC_CARRIER_DENSITY_DIAGNOSIS",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

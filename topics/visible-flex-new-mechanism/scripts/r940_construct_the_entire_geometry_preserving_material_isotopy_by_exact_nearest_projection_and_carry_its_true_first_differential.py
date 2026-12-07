#!/usr/bin/env python3
"""Finite exact material isotopy of a whole analytic reference sphere.

The defining maps are nearest projections of Gaussian cardinal translations.
Floating evaluations carry explicit residual reports and sufficient global
small-step bounds. They are not replaced by an ODE or an Euler trajectory.
The image of the seed is fixed, so this program does not claim a flex.
"""
from pathlib import Path
import json,math,sys,time
import numpy as np
from entropy_field import EntropyWells,reference_six
from ambient_basis import WholeAmbientBasis,ExactMarkerSpace
from metric_jacobian import CommonMetricResidual


def named(root,name):
    a=list(Path(root).rglob(name))
    if len(a)!=1:raise ValueError((name,len(a)))
    return a[0]


def save(path,value):
    Path(path).write_text(json.dumps(value,indent=2)+"\n")


def actual_marker_points(q,angles,times):
    v=np.asarray(times,float)[:,None]+np.asarray(angles,float)[None]
    return np.stack([q*np.cos(v)-q**3*np.cos(3*v)/3,
                     q*np.sin(v)+q**3*np.sin(3*v)/3,
                     q*q*np.cos(2*v)],axis=-1)


def actual_marker_normals(q,angles,times):
    v=np.asarray(times,float)[:,None]+np.asarray(angles,float)[None]
    return np.stack([-2*q*np.cos(v),2*q*np.sin(v),np.zeros_like(v)+1-q*q],axis=-1)/(1+q*q)


class TrueNearestProjection:
    def __init__(self,field,reach,*,tolerance=1.5e-9,max_iterations=16):
        self.field=field;self.reach=float(reach)
        self.tolerance=float(tolerance);self.max_iterations=int(max_iterations)

    @staticmethod
    def kkt(answer,multiplier):
        n=len(multiplier);K=np.zeros((n,4,4))
        K[:,:3,:3]=np.eye(3)+multiplier[:,None,None]*answer["hessian"]
        K[:,:3,3]=answer["gradient"];K[:,3,:3]=answer["gradient"]
        return K

    @staticmethod
    def update_answer(answer,new,ids):
        for key,value in new.items():
            if isinstance(value,list):
                for i,j in enumerate(ids):answer[key][j]=value[i]
            else:answer[key][ids]=value

    def __call__(self,targets,*,start=None,warm_mean=None,differential=True):
        Z=np.asarray(targets,float)
        Y=Z.copy() if start is None else np.asarray(start,float).copy()
        a=self.field.evaluate(Y,warm_mean)
        lam=np.zeros(len(Y))
        counts=np.zeros(len(Y),int)
        records=[]
        for iteration in range(self.max_iterations):
            h=Y+lam[:,None]*a["gradient"]-Z
            residual=np.maximum(np.linalg.norm(h,axis=1),abs(a["value"]))
            active=np.flatnonzero(residual>self.tolerance)
            records.append(dict(iteration=iteration,active=int(len(active)),
                maximum_level=float(np.max(abs(a["value"]))),
                maximum_normal_equation=float(np.max(np.linalg.norm(h,axis=1))),
                maximum_mean_residual=float(a["mean_residual"].max())))
            if not len(active):break
            aa={key:(np.asarray(value)[active] if not isinstance(value,list) else
                     [value[i] for i in active]) for key,value in a.items()}
            K=self.kkt(aa,lam[active])
            rhs=-np.column_stack([h[active],a["value"][active]])
            delta=np.linalg.solve(K,rhs[...,None])[...,0]
            length=np.linalg.norm(delta[:,:3],axis=1)
            # A numerical safeguard only; the exact map is defined by the KKT
            # equations and the unique normal tube, not by this iteration.
            alpha=np.minimum(1.,(.22*self.reach)/np.maximum(length,1e-300))
            Y[active]+=alpha[:,None]*delta[:,:3]
            lam[active]+=alpha*delta[:,3]
            counts[active]+=1
            new=self.field.evaluate(Y[active],a["mean"][active])
            self.update_answer(a,new,active)
        h=Y+lam[:,None]*a["gradient"]-Z
        level=float(np.max(abs(a["value"])))
        normal=float(np.max(np.linalg.norm(h,axis=1)))
        mean=float(a["mean_residual"].max())
        distance=np.linalg.norm(Y-Z,axis=1)
        if max(level,normal)>8*self.tolerance:
            raise ArithmeticError(("Nearest projection KKT failed",level,normal,records))
        if np.max(distance)>.8*self.reach:
            raise ArithmeticError(("Projection leaves the certified normal tube",float(distance.max())))
        if any(x!="converged" for x in a["status"]):
            raise ArithmeticError(("Entropy mean failed in nearest projection",mean))
        D=None
        if differential:
            K=self.kkt(a,lam)
            rhs=np.zeros((len(Y),4,3));rhs[:,:3,:]=np.eye(3)
            D=np.linalg.solve(K,rhs)[:,:3,:]
        report=dict(points=len(Y),iterations=int(counts.max()),
            total_point_iterations=int(counts.sum()),maximum_level=level,
            maximum_normal_equation=normal,maximum_mean_residual=mean,
            maximum_projection_distance=float(distance.max()),
            minimum_kkt_singular_value=float(np.linalg.svd(self.kkt(a,lam),compute_uv=False)[:,-1].min()),
            actual_nearest_normal_equation_used=True,history=records)
        return Y,a,D,report


def gaussian_map(points,anchors,coefficients,sigma,fraction=1.):
    X=np.asarray(points,float)
    delta=X[:,None,:]-np.asarray(anchors)[None]
    k=np.exp(-np.sum(delta*delta,axis=2)/(2*sigma*sigma))
    u=k@coefficients
    grad=-k[:,:,None]*delta/(sigma*sigma)
    Du=np.einsum("ik,nij->nkj",coefficients,grad)
    return X+fraction*u,np.eye(3)+fraction*Du


def cardinal_coefficients(a,b,sigma,reach):
    d=a[:,None,:]-a[None,:,:]
    G=np.exp(-np.sum(d*d,axis=2)/(2*sigma*sigma))
    C=np.linalg.solve(G,b-a)
    delta=float(np.linalg.norm(C,axis=1).sum())
    derivative=math.exp(-.5)*delta/sigma
    angle=math.sqrt(max(0.,1-(2*delta/reach)**2))
    margin=angle-derivative
    report=dict(sum_coefficient_norms=delta,uniform_displacement_bound=delta,
       uniform_derivative_bound=derivative,normal_angle_cosine_lower=angle,
       invertibility_margin=margin,projection_tube_ratio=delta/reach,
       projected_tangent_singular_value_lower=margin/(1+delta/reach),
       gaussian_cardinal_condition=float(np.linalg.cond(G)),
       marker_linear_solve_error=float(np.max(abs(G@C-(b-a)))),
       sufficient_global_bound_positive=bool(delta<reach/2 and margin>0),
       directed_arithmetic_certificate=False)
    return C,report


def first_only_container(Y,U):
    # Entries 3:6 are deliberately absent. Never use this container for
    # curvature or geometric six-jet calculations.
    W=np.zeros(Y.shape[:-1]+(6,3));W[...,0,:]=Y;W[...,1:3,:]=U
    return W


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    data=np.load(named(root,cfg["reference_member"]))
    if str(data["target_kind"])!="enneper":raise ValueError("This input has a different marker factory")
    A=np.asarray(data["centers"]);R=float(data["R"]);Urad=float(data["U"])
    field=EntropyWells(A,R,Urad,float(data["epsilon"]),
        mean_tolerance=cfg["mean_tolerance"],max_iterations=cfg["entropy_iterations"])
    project=TrueNearestProjection(field,cfg["certified_reach"],
        tolerance=cfg["projection_tolerance"],max_iterations=cfg["projection_iterations"])
    original=np.asarray(data["reference_points"])
    X,a,_,initial_projection=project(original,start=original,warm_mean=np.asarray(data["field_mean"]))
    W0,N0=reference_six(X,a["gradient"],a["hessian"])
    q=float(data["enneper_q"]);angles=np.asarray(data["material_marker_angles"])
    end=float(data["phase_end"]);sigma=float(cfg["gaussian_sigma"])
    grids=[];J=int(cfg["initial_intervals"])
    while True:
        times=np.linspace(0.,end,J+1)
        native=actual_marker_points(q,angles,times)
        normals=actual_marker_normals(q,angles,times)
        flat=native.reshape(-1,3)
        P,pa,_,pr=project(flat,start=flat,warm_mean=flat-R*normals.reshape(-1,3))
        P=P.reshape(J+1,8,3)
        # The defining initial points are the already refined reference marks.
        # Their disagreement with another root solve is numerical, and is paid.
        initial_mark_disagreement=float(np.max(np.linalg.norm(P[0]-X[-8:],axis=1)))
        P[0]=X[-8:]
        C=[];bounds=[]
        for j in range(J):
            c,b=cardinal_coefficients(P[j],P[j+1],sigma,cfg["certified_reach"])
            C.append(c);bounds.append(b)
        rec=dict(intervals=J,minimum_invertibility_margin=min(z["invertibility_margin"] for z in bounds),
            maximum_displacement_bound=max(z["uniform_displacement_bound"] for z in bounds),
            minimum_projection_tangent_singular_value_lower=min(z["projected_tangent_singular_value_lower"] for z in bounds),
            initial_mark_disagreement=initial_mark_disagreement,
            all_sufficient_global_bounds_positive=all(z["sufficient_global_bound_positive"] for z in bounds),
            maximum_marker_projection_error=float(np.max(np.linalg.norm(P-native,axis=2))))
        grids.append(rec);print("ACTUAL_MATERIAL_GRID",json.dumps(rec),flush=True)
        if rec["all_sufficient_global_bounds_positive"]:break
        J*=2
        if J>cfg["maximum_intervals"]:raise ArithmeticError(("No globally safe fixed subdivision",grids))
    C=np.asarray(C)
    save(out/"fixed-cardinal-steps.json",dict(sigma=sigma,reach=cfg["certified_reach"],
         grid_reports=grids,step_bounds=bounds,marker_projection_report=pr))
    sample_count=int(cfg["recorded_times"])
    if (J%(sample_count-1))!=0:raise ValueError("Recorded times must be vertices of the fixed subdivision")
    stride=J//(sample_count-1)
    Y=X.copy();tangent=W0[:,1:3,:].copy();mean=a["mean"].copy()
    savedY=[Y.copy()];savedU=[tangent.copy()];savedMeans=[mean.copy()];savedTimes=[0.]
    reports=[];maximum_marker_error=0.
    for j in range(J):
        Z,DQ=gaussian_map(Y,P[j],C[j],sigma)
        NY,na,Dpi,projection=project(Z,start=Y,warm_mean=mean)
        tangent=np.einsum("nij,njk,nak->nai",Dpi,DQ,tangent)
        Y=NY;mean=na["mean"]
        marker_error=float(np.max(np.linalg.norm(Y[-8:]-P[j+1],axis=1)))
        maximum_marker_error=max(marker_error,maximum_marker_error)
        ge=np.linalg.eigvalsh(tangent@np.swapaxes(tangent,-1,-2))
        record=dict(step=j+1,time=float(times[j+1]),marker_error=marker_error,
           minimum_material_gram=float(ge.min()),maximum_material_gram=float(ge.max()),
           projection=projection)
        reports.append(record)
        if (j+1)%stride==0:
            savedY.append(Y.copy());savedU.append(tangent.copy());savedMeans.append(mean.copy())
            savedTimes.append(float(times[j+1]))
            print("ACTUAL_MATERIAL_MAP",json.dumps(record),flush=True)
            np.savez_compressed(out/"partial-actual-material-map.npz",
                time=np.asarray(savedTimes),material_points=np.asarray(savedY),
                material_first=np.asarray(savedU),material_field_means=np.asarray(savedMeans))
    Yall=np.asarray(savedY);Uall=np.asarray(savedU);tall=np.asarray(savedTimes)
    # A substantive derivative audit on actual points with largest Gaussian
    # displacement, the markers, and distributed free points.
    sample=np.unique(np.r_[np.linspace(0,len(X)-9,cfg["derivative_audit_points"],dtype=int),np.arange(len(X)-8,len(X))])
    h=float(cfg["derivative_audit_step"]);Ybase=X[sample];meanbase=a["mean"][sample]
    firstZ,firstDQ=gaussian_map(Ybase,P[0],C[0],sigma)
    firstY,fa,firstDpi,_=project(firstZ,start=Ybase,warm_mean=meanbase)
    transported=np.einsum("nij,njk,nak->nai",firstDpi,firstDQ,W0[sample,1:3])
    derivative_errors=[]
    for axis in range(2):
        endpoints=[]
        for sign in (-1.,1.):
            pert=Ybase+sign*h*W0[sample,axis+1]
            on,oa,_,_=project(pert,start=Ybase,warm_mean=meanbase)
            z,_=gaussian_map(on,P[0],C[0],sigma)
            endpoint,_,_,_=project(z,start=on,warm_mean=oa["mean"],differential=False)
            endpoints.append(endpoint)
        fd=(endpoints[1]-endpoints[0])/(2*h)
        derivative_errors.append(float(np.max(np.linalg.norm(fd-transported[:,axis],axis=1))))
    if max(derivative_errors)>cfg["derivative_error_limit"]:
        raise ArithmeticError(("Actual nearest-projection material derivative audit failed",derivative_errors))
    grams=Uall@np.swapaxes(Uall,-1,-2)
    metric=CommonMetricResidual(first_only_container(Yall,Uall)).diagnostics()
    # Only value matrices at moving markers are needed for the exact nullspace.
    common=dict(origin=data["basis_origin"],linear_scale=float(data["basis_linear_scale"]),
                background=float(data["basis_background"]))
    conditions=[]
    for k in range(len(tall)):
        wm=first_only_container(Yall[k,-8:],Uall[k,-8:])
        mb=WholeAmbientBasis(wm,np.asarray(data["basis_centers"]),float(data["basis_support"]),**common)
        conditions.append(ExactMarkerSpace(mb,np.asarray(data["coefficient_scales"])).condition)
    initial_endpoint_error=float(np.max(np.linalg.norm(P[0]-native[0],axis=1)))
    final_endpoint_error=float(np.max(np.linalg.norm(P[-1]-native[-1],axis=1)))
    macro=cfg["unprojected_macro_lower_bound"]-initial_endpoint_error-final_endpoint_error
    summary=dict(seconds=time.perf_counter()-began,points=len(X),recorded_times=len(tall),
       fixed_intervals=J,gaussian_sigma=sigma,certified_reference_reach=cfg["certified_reach"],
       certified_reference_diameter_upper=cfg["certified_diameter_upper"],
       initial_projection=initial_projection,grid_reports=grids,
       maximum_actual_marker_error=maximum_marker_error,
       maximum_level_residual=max(z["projection"]["maximum_level"] for z in reports),
       maximum_normal_equation_residual=max(z["projection"]["maximum_normal_equation"] for z in reports),
       maximum_entropy_mean_residual=max(z["projection"]["maximum_mean_residual"] for z in reports),
       minimum_actual_material_gram=float(np.linalg.eigvalsh(grams).min()),
       maximum_actual_material_gram=float(np.linalg.eigvalsh(grams).max()),
       one_step_two_tangent_finite_difference_errors=derivative_errors,
       finite_difference_step=h,common_metric_of_geometry_preserving_seed=metric,
       initial_marker_projection_error=initial_endpoint_error,final_marker_projection_error=final_endpoint_error,
       numerical_macro_lower_after_endpoint_errors=macro,
       numerical_macro_margin_over_point_three_D=macro-.3*cfg["certified_diameter_upper"],
       maximum_moving_marker_condition=max(conditions),
       exact_definition_is_finite_projected_translations=True,
       source_geometry_recomputed=False,source_native_route_search_repeated=False,
       all_step_bounds_use_floating_coefficients=True,
       directed_projection_and_coefficients_still_required=True,
       seed_unmarked_image_is_fixed=True,seed_delta_E=0.,
       common_metric_family_claimed=False)
    arrays={key:np.asarray(data[key]) for key in data.files}
    arrays.update(reference_points=X,reference_six=W0,reference_normal=N0,
       field_gradient=a["gradient"],field_hessian=a["hessian"],field_mean=a["mean"],
       marker_reference=W0[-8:],material_times=tall,material_points=Yall,
       material_first=Uall,material_field_means=np.asarray(savedMeans),
       fixed_grid_times=times,fixed_marker_points=P,fixed_marker_native_points=native,
       fixed_gaussian_coefficients=C,fixed_gaussian_sigma=sigma)
    np.savez_compressed(out/"complete-geometry-preserving-material-map.npz",**arrays)
    (out/"partial-actual-material-map.npz").unlink()
    save(out/"summary.json",summary);save(out/"all-nearest-projection-step-reports.json",reports)
    print("ACTUAL_COMPLETE_GEOMETRY_PRESERVING_MATERIAL_MAP",json.dumps(summary),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

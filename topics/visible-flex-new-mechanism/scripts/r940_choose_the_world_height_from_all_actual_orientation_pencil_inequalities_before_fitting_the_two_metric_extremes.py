"""Choose the world-height clock from the full actual orientation pencil.

This does not retry the three previously rejected clocks. For the fixed
planar diffeomorphism it solves all finite orientation inequalities at once
for the least cubic height coefficient, then builds only that new chart.
Both metric extremes are balanced by the exact finite radial LP reduction.
"""
from pathlib import Path
import json,sys,time
import numpy as np
import world_chart as C
from reference_build import named

def raw_pencil(W,planar):
    P=np.zeros_like(W[:,0]);P[:,[0,2]]=planar[:,0,[0,2]]
    first=planar[:,1].copy();second=planar[:,2].copy()
    first[:,1]=W[:,1,1];second[:,1]=W[:,2,1]
    A=np.einsum("ni,ni->n",P,np.cross(first,second))
    B=first[:,2]*second[:,0]-first[:,0]*second[:,2]
    return A,B

def ratio(y,sigma,alpha):
    excess=np.maximum(y-1.08,0.)
    eta=y+alpha*excess**3
    derivative=1+3*alpha*excess**2
    return np.tanh(sigma*eta)/(sigma*derivative)

def choose_height(W,plane,Y0,cfg):
    A,B=raw_pencil(W,Y0);y=abs(W[:,0,1]);B=B*np.sign(W[:,0,1])
    margin=cfg["relative_orientation_pencil_margin"]
    impossible=(A<=0)&(B<=0)
    report=dict(impossible_points=int(impossible.sum()),coefficient_search_is_a_single_full_pencil=True,
        relative_pencil_margin=margin,previous_three_clocks_repeated=False)
    if np.any(impossible):
        ids=np.flatnonzero(impossible)[:12]
        report.update(impossible_world_points=W[ids,0].tolist(),impossible_A=A[ids].tolist(),impossible_B=B[ids].tolist())
        return None,report
    upper=B<0
    lower=A<0
    if np.any(upper&(A<=0)) or np.any(lower&(B<=0)):raise AssertionError("Pencil sign partition")
    upper_value=(1-margin)*A[upper]/((1+margin)*(-B[upper]))
    lower_value=(1+margin)*(-A[lower])/((1-margin)*B[lower])
    report.update(upper_height_constraints=int(upper.sum()),lower_height_constraints=int(lower.sum()))
    def upper_violation(alpha):
        return float(np.max(ratio(y[upper],plane.sigma,alpha)/upper_value-1,initial=-1.))
    lo=0.;hi=cfg["maximum_height_coefficient"]
    if upper_violation(hi)>0:
        report.update(feasible_coefficient_found=False,maximum_coefficient_tested=hi,
                      remaining_upper_violation=upper_violation(hi))
        return None,report
    if upper_violation(lo)<=0:hi=0.
    else:
        for _ in range(cfg["height_bisection_steps"]):
            mid=(lo+hi)/2
            if upper_violation(mid)>0:lo=mid
            else:hi=mid
    raw=hi
    chosen=hi*(1+cfg["height_extra_fraction"])+cfg["height_extra_absolute"]
    lowerratio=ratio(y[lower],plane.sigma,chosen)
    if np.any(lowerratio<lower_value):
        chosen=raw
        lowerratio=ratio(y[lower],plane.sigma,chosen)
    if np.any(lowerratio<lower_value):
        report.update(feasible_coefficient_found=False,smallest_coefficient_satisfying_upper_constraints=raw,
            lower_constraint_ratio=float(np.min(lowerratio/lower_value)))
        return None,report
    R=ratio(y,plane.sigma,chosen)
    pencil=A+R*B;scale=abs(A)+abs(R*B)
    normalized=pencil/scale
    ids=np.argsort(normalized)[:8]
    report.update(feasible_coefficient_found=True,chosen_coefficient=chosen,
        smallest_coefficient_satisfying_upper_constraints=raw,
        minimum_full_relative_pencil_margin=float(normalized.min()),
        critical_world_points=W[ids,0].tolist(),critical_A=A[ids].tolist(),
        critical_B=B[ids].tolist(),critical_height_ratio=R[ids].tolist(),
        finite_pencil_only=True,continuous_chart_certificate=False)
    return chosen,report

def main(cfg,root,out):
    started=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    old=np.load(named(root,cfg["actual_original_member"]))
    W=np.asarray(old["physical_six"]);mask=np.asarray(old["mask_six"])
    faces=np.asarray(old["faces"],int);weights=np.asarray(old["full_material_area_weights"])
    oldQ=np.asarray(old["coordinate_six"])
    plane=C.PlaneCircle(C.make_profile(),cfg)
    Y0,base_construction=plane.evaluate(W,0.)
    alpha,orientation=choose_height(W,plane,Y0,cfg)
    C.S.emit("ACTUAL_FULL_WORLD_ORIENTATION_PENCIL",orientation)
    if alpha is None:
        np.savez_compressed(out/"unresolved-actual-world-orientation-pencil.npz",
            physical_six=W,planar_six=Y0,mask_six=mask,faces=faces,
            source_chart_transform=old["source_chart_transform"],full_material_area_weights=weights,period=plane.P)
        result=dict(seconds=time.perf_counter()-started,orientation=orientation,
            actual_physical_updates=0,completion_claimed=False)
    else:
        Y,construction=plane.evaluate(W,alpha)
        Q,length,_=C.S.sphere_six(Y)
        jac=np.einsum("ni,ni->n",Q[:,0],np.cross(Q[:,1],Q[:,2]))
        area=C.S.sphere_area(Q[:,0],faces)
        hard=mask[:,0,0]==0
        diff=float(abs(Q[hard]-oldQ[hard]).max())
        A,B=raw_pencil(W,Y)
        y=W[:,0,1];excess=np.maximum(abs(y)-1.08,0.)
        eta=y+alpha*np.sign(y)*excess**3
        derivative=plane.sigma*(1+3*alpha*excess**2)*np.cosh(plane.sigma*eta)
        signed_ratio=np.tanh(plane.sigma*eta)/(plane.sigma*(1+3*alpha*excess**2))
        predicted=derivative*(A+signed_ratio*B)/(length**3)
        audit=float(abs(predicted-jac).max()/max(1.,abs(jac).max()))
        if audit>2e-10 or diff>2e-8:raise ArithmeticError(("Actual pencil or hard-collar audit failed",audit,diff))
        report=dict(construction=construction,orientation=orientation,
            hard_entire_six_jet_difference=diff,pencil_to_true_normalized_jacobian_error=audit,
            minimum_exact_material_jacobian=float(jac.min()),
            minimum_raw_normalizer=float(length.min()),nonpositive_faces=int(np.sum(area<=0)),
            degree=float(area.sum()/(4*np.pi)))
        okay=jac.min()>0 and np.all(area>0) and abs(report["degree"]-1)<1e-8
        report["whole_finite_chart_positive"]=bool(okay)
        radial=C.FlatCollarRadialDensity(plane.P,1.08,cfg["radial_coefficients"])
        if okay:
            metric,fit=C.minimax_density(W,Y,radial,weights,cfg)
            fit["lower_bound_is_floating_solver_value_not_directed_certificate"]=True
            fit["finite_numerical_exchange_gap_met"]=fit.pop("finite_full_mesh_minimax_certified_to_tolerance")
            report.update(minimax_radial_fit=fit,actual_full_metric=metric.diagnostics())
            coeff=metric.coeff
        else:coeff=np.zeros(radial.count)
        np.savez_compressed(out/"complete-actual-orientation-selected-world-sphere-chart.npz",
            physical_six=W,raw_coordinate_six=Y,coordinate_six=Q,mask_six=mask,faces=faces,
            source_chart_transform=old["source_chart_transform"],full_material_area_weights=weights,
            radial_coefficients=coeff,period=plane.P,planar_linear_scale=plane.scale,
            planar_linear_radius=plane.inner,planar_homogeneous_radius=plane.outer,
            vertical_warp=alpha,basis_orbit_centers=old["basis_orbit_centers"],basis_radius=old["basis_radius"],
            physical_shape_changed=False)
        result=dict(seconds=time.perf_counter()-started,actual_physical_updates=0,
            previous_coordinate_updates_repeated=0,chosen=report,
            a_positive_world_chart_was_found=bool(okay),continuous_chart_certificate=False,
            common_metric_proved=False,metric_coefficients_not_frozen=True,completion_claimed=False)
    C.S.save(out/"summary.json",result);C.S.emit("ACTUAL_ORIENTATION_SELECTED_WORLD_CHART_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))

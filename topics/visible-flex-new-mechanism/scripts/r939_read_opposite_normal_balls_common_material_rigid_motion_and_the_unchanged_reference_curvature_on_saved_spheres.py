"""Read stronger two-sided contacts, common-label motion and reference curvature.

Only preserved worlds/operators are restored. There is no new coordinate,
adjoint, Hodge or physical fitting solve. New off-grid material witnesses
and the reference-connection finite differences are saved independently.
"""
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import time
from types import SimpleNamespace

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.spatial.distance import pdist, squareform
from flint import arb, ctx

import r939_recover_the_registered_sphere_world_tangents_and_common_scale_for_the_full_tensor_shape_adjoint as recovery
import r939_make_compact_c2_cartesian_sphere_changes_and_read_their_true_second_jets as cart
import r939_freeze_one_original_material_tensor_and_one_reference_chart_compatible_with_both_exact_caps as reference

ctx.prec = 180


def emit(tag, value):
    print(tag, json.dumps(value, allow_nan=False), flush=True)


def rat(value):
    return Fraction.from_float(float(value))


def ball(value):
    q = value if isinstance(value, Fraction) else rat(value)
    return arb(q.numerator) / q.denominator


def strong_pair_interval(first, second):
    points = [[ball(v) for v in row[0]] for row in (first, second)]
    normals = []
    for row in (first, second):
        a, b = [[ball(v) for v in derivative] for derivative in row[1:3]]
        w = [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
        length = sum(v*v for v in w).sqrt()
        normals.append([v/length for v in w])
    d = [points[0][j]-points[1][j] for j in range(3)]
    A = sum(v*v for v in d)
    B = abs(sum(d[j]*(normals[0][j]+normals[1][j]) for j in range(3)))
    C = sum((normals[0][j]-normals[1][j])**2 for j in range(3))
    radius = A/(B+(B*B+A*C).sqrt())
    return dict(radius_interval=str(radius),
                radius_lower=float(np.nextafter(float(radius.lower()), -np.inf)),
                radius_upper=float(np.nextafter(float(radius.upper()), np.inf)),
                certified_for_exact_saved_binary_positions_and_tangent_vectors=True,
                not_a_position_or_tangent_error_bound_for_the_continuous_world=True)


def strong_read(W, radius, block):
    X = W[0]
    raw = np.cross(W[1], W[2])
    N = raw / np.linalg.norm(raw, axis=1)[:, None]
    n = len(X)
    smallest, largest = np.inf, -np.inf
    pair, bad = None, None
    for first in range(0, n, block):
        last = min(n, first + block)
        D = X[first:last, None, :] - X[None, :, :]
        S = N[first:last, None, :] + N[None, :, :]
        DN = N[first:last, None, :] - N[None, :, :]
        A = np.sum(D*D, axis=2)
        B = abs(np.sum(D*S, axis=2))
        C = np.sum(DN*DN, axis=2)
        denominator = B + np.sqrt(B*B + A*C)
        valid = A > 1e-24
        value = np.full(A.shape, np.inf)
        np.divide(A, denominator, out=value, where=valid & (denominator > 0))
        local = np.unravel_index(np.argmin(value), value.shape)
        if value[local] < smallest:
            smallest = float(value[local]); pair = (first+int(local[0]), int(local[1]))
        defect = radius*radius*C + 2*radius*B - A
        defect[~valid] = -np.inf
        local = np.unravel_index(np.argmax(defect), defect.shape)
        if defect[local] > largest:
            largest = float(defect[local]); bad = (first+int(local[0]), int(local[1]))
    if pair is None:
        raise ArithmeticError("No distinct physical pair was read")
    return dict(points=n, radius=radius, smallest_sampled_opposite_ball_radius=smallest,
                maximum_opposite_ball_defect=largest, closest_pair=list(pair), worst_defect_pair=list(bad),
                pair_interval=strong_pair_interval(W[:, pair[0]], W[:, pair[1]]))


def weighted_alignment(A, B, w):
    ca, cb = w@A, w@B
    a, b = A-ca, B-cb
    U, singular, Vt = np.linalg.svd(a.T @ (w[:, None]*b))
    rotation = U@Vt
    residual = np.sum((a@rotation-b)**2, axis=1)
    return float(w@residual), residual, rotation, cb-ca@rotation


def binary_procrustes_certificate(A, B, weights):
    scale = 2**26
    raw = np.maximum(weights, 0.)
    raw /= raw.sum()
    numerators = np.floor(scale*raw).astype(np.int64)
    rem = scale-int(numerators.sum())
    if rem:
        ids = np.argsort(scale*raw-numerators)[-rem:]
        numerators[ids] += 1
    ids = np.flatnonzero(numerators)
    w = [Fraction(int(numerators[i]), scale) for i in ids]
    aa = [[rat(v) for v in A[i]] for i in ids]
    bb = [[rat(v) for v in B[i]] for i in ids]
    ca = [sum(wi*x[j] for wi,x in zip(w,aa)) for j in range(3)]
    cb = [sum(wi*x[j] for wi,x in zip(w,bb)) for j in range(3)]
    cross = [[sum(wi*x[j]*y[k] for wi,x,y in zip(w,aa,bb))-ca[j]*cb[k]
              for k in range(3)] for j in range(3)]
    va = sum(wi*sum(v*v for v in x) for wi,x in zip(w,aa))-sum(v*v for v in ca)
    vb = sum(wi*sum(v*v for v in x) for wi,x in zip(w,bb))-sum(v*v for v in cb)
    M = np.array([[float(v) for v in row] for row in cross])
    U,s,Vt = np.linalg.svd(M); V=Vt.T
    P, Q = (U*s)@U.T, (V*s)@V.T
    P, Q = .5*(P+P.T), .5*(Q+Q.T)
    margin = 1e-10*max(1.,float(np.linalg.norm(M)))
    certificate = None
    for trial in range(6):
        PP = [[rat(P[i,j]+(margin if i==j else 0.)) for j in range(3)] for i in range(3)]
        QQ = [[rat(Q[i,j]+(margin if i==j else 0.)) for j in range(3)] for i in range(3)]
        matrix = [[Fraction(0) for _ in range(6)] for _ in range(6)]
        for i in range(3):
            for j in range(3):
                matrix[i][j],matrix[i+3][j+3]=PP[i][j],QQ[i][j]
                matrix[i][j+3]=cross[i][j];matrix[j+3][i]=cross[i][j]
        L = [[Fraction(int(i==j)) for j in range(6)] for i in range(6)]
        pivots = []
        good = True
        for j in range(6):
            d = matrix[j][j]-sum(L[j][k]**2*pivots[k] for k in range(j))
            if d<=0:
                good=False;break
            pivots.append(d)
            for i in range(j+1,6):
                L[i][j]=(matrix[i][j]-sum(L[i][k]*L[j][k]*pivots[k] for k in range(j)))/d
        if good:
            nuclear_upper=sum(PP[i][i]+QQ[i][i] for i in range(3))/2
            lower2=va+vb-2*nuclear_upper
            lower=ball(max(Fraction(0),lower2)).sqrt()
            certificate=dict(
                weighted_all_O3_and_translation_lower_interval=str(lower),
                lower=float(np.nextafter(float(lower.lower()),-np.inf)),
                rational_six_by_six_block_is_positive_definite=True,
                minimum_exact_LDL_pivot=float(min(pivots)),
                weight_denominator=scale, positive_weights=len(ids), nuclear_margin=margin,
                actual_analytic_position_error_not_yet_certified=True)
            return certificate, numerators, np.array([[float(v) for v in row] for row in matrix])
        margin*=100
    raise ArithmeticError("The rational nuclear-norm majorant did not become positive definite")


def common_material_motion(R, cfg, definition, sampler, out):
    cut=R.cylinder.end
    x=np.r_[np.linspace(-cut,cut,cfg["motion_radial_nodes"]),-cut-2,cut+2,-cut-12,cut+12]
    u=2*np.pi*(np.arange(cfg["motion_angular_nodes"])+.271)/cfg["motion_angular_nodes"]
    X,U=np.broadcast_arrays(x[:,None],u)
    target=np.stack([X.ravel(),U.ravel()],axis=-1)
    positions, world_fields, inverse_errors = [], [], []
    for it,t in ((0,0.),(8,1.)):
        ch=reference.green.Chart(R.reg,definition["charts"][it])
        ch.constant=definition["shifts"][it]
        xx,uu,error=ch.inverse(target[:,0],target[:,1])
        W=sampler.original_jets(t,xx,uu)
        np.savez_compressed(out/("new-common-material-endpoint-%02d.npz"%it),
                            common_coordinates=target, original_coordinates=np.stack([xx,uu],axis=-1),
                            world_six_jets=W,inverse_error=error,time=t)
        positions.append(W[0]);world_fields.append(W);inverse_errors.append(float(error))
    A,B=positions
    d0,d1=squareform(pdist(A)),squareform(pdist(B))
    gap=abs(d1-d0)
    i,j=np.unravel_index(np.argmax(gap),gap.shape)
    chord_half=float(gap[i,j]/2)
    weights=np.ones(len(A))/len(A)
    trace=[]
    for iteration in range(cfg["weight_iterations"]):
        value,residual,_,_=weighted_alignment(A,B,weights)
        j=int(np.argmax(residual))
        dual_gap=float(residual[j]-value)
        trace.append(dict(iteration=iteration,value=value,dual_gap=dual_gap))
        if dual_gap<1e-10:
            break
        vertex=np.zeros_like(weights);vertex[j]=1.
        fit=minimize_scalar(lambda alpha:-weighted_alignment(A,B,(1-alpha)*weights+alpha*vertex)[0],
                            bounds=(0.,1.),method="bounded",options=dict(xatol=1e-11,maxiter=80))
        alpha=float(fit.x)
        candidate=(1-alpha)*weights+alpha*vertex
        new_value=weighted_alignment(A,B,candidate)[0]
        if new_value<=value+1e-13:
            break
        weights=candidate
    value,residual,rotation,translation=weighted_alignment(A,B,weights)
    cert,masses,block=binary_procrustes_certificate(A,B,weights)
    np.savez_compressed(out/"common-material-rigid-quotient-witness.npz",
                        common_coordinates=target,first=A,last=B,weights=weights,
                        integer_masses=masses,denominator=2**26,majorant_block=block,
                        rotation=rotation,translation=translation,residual_squared=residual)
    report=dict(points=len(A),inverse_errors=inverse_errors,
                largest_sampled_chord_change_half=chord_half,
                optimized_weighted_rms=float(np.sqrt(max(0.,value))),
                sampled_maximum_at_the_selected_O3_alignment=float(np.sqrt(residual.max())),
                binary_certificate=cert,
                conditional_lower_if_each_world_position_error_at_most_001=cert["lower"]-.002,
                required_marked_threshold_if_initial_diameter_below_registered_limit=.3*cfg["initial_diameter_limit"],
                weight_optimization=trace,
                sampled_first_diameter=float(d0.max()),sampled_last_diameter=float(d1.max()),
                no_continuous_diameter_or_displacement_certificate_claimed=True)
    (out/"material_motion.json").write_text(json.dumps(report,indent=2)+"\n")
    emit("ACTUAL_COMMON_MATERIAL_MOTION",{k:v for k,v in report.items() if k!="weight_optimization"})
    return report


def connection(ref,x,u):
    G,dG=ref.original_tensor(x,u)
    L=np.linalg.cholesky(G)
    a,b,c=L[:,0,0],L[:,1,0],L[:,1,1]
    da=dG[:,0,0,:]/(2*a[:,None])
    db=(dG[:,0,1,:]-b[:,None]*da)/a[:,None]
    dc=(dG[:,1,1,:]-2*b[:,None]*db)/(2*c[:,None])
    first=(da[:,1]-db[:,0])/c
    second=(first*b-dc[:,0])/a
    return first,second,a*c,G,dG


def reference_curvature(ref,R,cfg,out):
    xx=np.linspace(-.96*R.cylinder.end,.96*R.cylinder.end,cfg["curvature_radial_nodes"])
    uu=2*np.pi*(np.arange(cfg["curvature_angular_nodes"])+.391)/cfg["curvature_angular_nodes"]
    X,U=np.broadcast_arrays(xx[:,None],uu)
    x,u=X.ravel(),U.ravel()
    # Avoid every Cartesian spline seam for the pointwise connection derivative.
    distance=abs(x[:,None]-ref.E.basis.edges[None,:]).min(axis=1)
    use=distance>10*max(cfg["curvature_difference_steps"])
    x,u=x[use],u[use]
    base=connection(ref,x,u)
    arrays=dict(coordinates=np.stack([x,u],axis=-1),tensor=base[3],gradient=base[4])
    rows=[]
    for number,h in enumerate(cfg["curvature_difference_steps"]):
        xp=connection(ref,x+h,u);xm=connection(ref,x-h,u)
        up=connection(ref,x,u+h);um=connection(ref,x,u-h)
        K=((xp[1]-xm[1])-(up[0]-um[0]))/(2*h*base[2])
        arrays["curvature_%d"%number]=K
        im,ip=int(np.argmin(K)),int(np.argmax(K))
        row=dict(step=h,minimum=float(K[im]),maximum=float(K[ip]),
                 minimum_point=[float(x[im]),float(u[im])],maximum_point=[float(x[ip]),float(u[ip])],
                 finite_connection_differences_not_directed_curvature_bounds=True)
        rows.append(row)
        np.savez_compressed(out/"fixed-reference-connection-curvature-fields.npz",**arrays)
        emit("FIXED_REFERENCE_CURVATURE_DIFFERENCE",row)
    rec=dict(reference_power=ref.power,actual_anchor_physical_coefficients_retained=True,
             reference_is_the_474869_original_coordinate_mean=True,
             no_curvature_values_from_other_pooled_metrics_used=True,
             required_curvature_bound_if_reach_at_least_registered_radius=1/cfg["radius"]**2,
             samples=len(x),differences=rows,
             numeric_diagnosis_only_not_an_exclusion_of_exact_isometry=True)
    (out/"reference_curvature.json").write_text(json.dumps(rec,indent=2)+"\n")
    return rec


def main(cfg,out):
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    selected=Path(cfg["selected_field_directory"])
    R=recovery.Recovery(cfg["restore_directory"],cfg)
    with np.load(selected/"final_cartesian_world_and_two_global_charts.npz") as f:
        definition={k:f[k].copy() for k in f.files}
    basis=cart.CartesianBasis(R.cylinder.end,*cfg["physical_basis"])
    if not np.array_equal(definition["physical_basis"],cfg["physical_basis"]):
        raise ArithmeticError("The actual physical basis changed")
    E=SimpleNamespace(R=R,basis=basis,cfg=cfg,out=out)
    sampler=object.__new__(reference.FixedCompatibleReference)
    sampler.R,sampler.E=R,E
    sampler.coeff=definition["physical_coefficients"]
    sampler.times=definition["times"]
    contacts=[]
    for file in sorted(selected.glob(cfg["held_world_pattern"])):
        with np.load(file) as f:
            W=f["world_six_jets"].copy();t=float(f["time"])
        rec=strong_read(W,cfg["radius"],cfg["pair_block"])
        rec.update(file=file.name,time=t)
        pair=rec["closest_pair"]
        np.savez_compressed(out/("strong-pair-"+file.stem+".npz"),
                            world_six_jets=W[:,pair],time=t,indices=pair)
        contacts.append(rec)
        (out/"opposite_ball_contacts.json").write_text(json.dumps(contacts,indent=2)+"\n")
        emit("ACTUAL_OPPOSITE_BALL_READ",rec)
    if len(contacts)!=34:
        raise ArithmeticError("The two paid seventeen-time complete held layouts were not restored")
    motion=common_material_motion(R,cfg,definition,sampler,out)
    with np.load(selected/"fixed_hard_cap_compatible_reference.npz") as f:
        sampler.coeff=f["anchor_physical_coefficients"].copy()
        sampler.times=f["times"].copy();sampler.power=float(f["reference_power"])
        if not np.array_equal(f["original_shape"],R.data["shape"]):
            raise ArithmeticError("The fixed target's actual source parameters changed")
    curvature=reference_curvature(sampler,R,cfg,out)
    summary=dict(source_run=cfg["selected_input_run"],source_artifact=cfg["selected_input_artifact"],
                 no_new_coordinate_or_adjoint_or_physical_optimization_solve=True,
                 actual_opposite_ball_contacts=contacts,material_motion=motion,
                 fixed_reference_curvature=curvature,scientific_wall_ns=time.perf_counter_ns()-start)
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    emit("ACTUAL_WORLD_DIAGNOSTIC_FINISHED",dict(
        smallest_sampled_opposite_ball_radius=min(v["smallest_sampled_opposite_ball_radius"] for v in contacts),
        maximum_opposite_ball_defect=max(v["maximum_opposite_ball_defect"] for v in contacts),
        binary_common_material_lower=motion["binary_certificate"]["lower"],
        scientific_wall_ns=summary["scientific_wall_ns"]))


if __name__=="__main__":
    main(json.load(open(sys.argv[1])),sys.argv[2])

"""Select real period steps in the full paired-metric normal norm.

No direction is accepted from a linear prediction. Every original complete
grid, preserved principal ray and nonlinear physical guard is re-evaluated.
"""
import argparse
import hashlib
import importlib.util
import json
import inspect
from pathlib import Path
import sys
from types import SimpleNamespace
import numpy as np

CFG = None

def module(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def contact_direction(C, grids, obs, c, D, r, retained, ceiling, inverse, CFG, period_basis):
    from scipy.sparse import csr_matrix, vstack
    s = grids[0].s
    # Reuse the actual normal producer's weight rule, and verify its scaling.
    P = C.S.solve_direction.__globals__.get("P")
    if P is None:
        raise ValueError("the literal complete normal weight rule is unavailable")
    weights, scale = P.weights_and_scale(grids,obs,CFG.metric_regularization,CFG.metric_hot)
    flat = np.broadcast_to(scale[...,None],s.shape).ravel()
    if not np.array_equal(flat,inverse.scale):
        raise ValueError("the contact objective is not the original complete normal norm")
    whitened = P.normal_operator(grids,obs,weights,scale,CFG.metric_regularization)
    normal = lambda value: np.asarray(whitened(np.asarray(value)/flat))/flat
    rhs = np.zeros(s.shape)
    for g,z,w in zip(grids,obs,weights,strict=True):
        rhs -= g.tangent_adjoint(z[1]*w[...,None],z[2],z[3])
    contacts = C.Contacts(grids,c,s.curvature_search-.006)
    contacts.add(c)
    entries, bounds = [], []
    for row,bias in contacts.metric.values():
        entries.append(row)
        bounds.append(ceiling-bias)
    metric_count = len(entries)
    for row,bias in contacts.walls.values():
        entries.append(row)
        bounds.append(-bias)
    curvature_count = len(entries)-metric_count
    material,gradient = getattr(s,"optimization_material",s.registration)(c,True)
    entries.append(csr_matrix(-gradient.reshape(1,-1)))
    bounds.append(material-s.material_floor-s.material_headroom)
    grouped = [[] for g in grids]
    for ig,at,sign,pq,floor in retained.values():
        grouped[ig].append((at,sign,pq,floor))
    for g,items in zip(grids,grouped,strict=True):
        if not items:
            continue
        with g.slice(0):
            six = np.stack([g.base[0,...,k,:]+g.apply(c,k)[0] for k in range(6)],axis=2)
            for at,sign,pq,floor in items:
                ih,ix,iu = at
                if ih != 0:
                    raise ValueError("noninitial retained principal ray")
                cov,value,_ = C.curvature_covectors(six[ix,iu],np.asarray(pq),sign)
                entries.append(-C.coefficient_row(g,at,cov))
                bounds.append(value-floor)
    A = vstack(entries,format="csr")
    bounds = np.asarray(bounds)
    original_rows = len(bounds)
    fraction = CFG.period_target_fraction
    fraction_report = None
    extra_descent_rows = 0
    if CFG.period_contact_fraction_module:
        chooser = module(CFG.period_contact_fraction_module)
        fraction,fraction_report = chooser.choose_fraction(D,r,period_basis,A,bounds,
            C.R.sha(c),safety=CFG.period_fraction_safety)
        if fraction is None:
            fraction_report.update(stage="original-contact-period-fraction",
                contact_kernel_source=digest(CFG.period_contact_module))
            return None,fraction_report
        # This is the same extra full-period descent row used by the LP.
        # It is separately counted and removes none of the original contacts.
        A = vstack((A,csr_matrix((2*r@D).reshape(1,-1))),format="csr")
        bounds = np.r_[bounds,-fraction*float(np.linalg.norm(period_basis.T@r)**2)]
        extra_descent_rows = 1
    kernel = module(CFG.period_contact_module)
    direction,report = kernel.constrained_step(inverse,normal,rhs.ravel(),D,r,A,
        bounds,C.R.sha(c),cutoff=CFG.period_riesz_cutoff,fraction=fraction)
    report.update(submitted_geometric_contact_rows=original_rows,
        extra_true_period_descent_rows=extra_descent_rows,
        period_fraction_feasibility=fraction_report)
    report.update(metric_contact_rows=metric_count,current_curvature_rows=curvature_count,
                  original_retained_rays=len(retained),material_rows=1,
                  contact_kernel_source=digest(CFG.period_contact_module))
    return None if direction is None else direction.reshape(c.shape),report

def run(C, mean, near, physical_geometry, ceiling, retained_step, start_path):
    R = C.R
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    for key in ("warm", "shoulder", "parent", "out"):
        p.add_argument("--"+key, required=True, type=Path)
    for key in ("spans", "modes", "time-degree", "radial", "angles", "phases"):
        p.add_argument("--"+key, required=True, type=int)
    p.add_argument("--include-independent-fit", action="store_true")
    for key, value in (("exchange-radial",24), ("exchange-angles",98),
                       ("exchange-phases",9), ("retained-grid-count",4)):
        p.add_argument("--"+key, type=int, default=value)
    p.add_argument("--additional-fit", nargs=3, type=int, action="append", default=[])
    guards = (("material-floor",.1848), ("material-headroom",.00003),
              ("diameter-search",3.694), ("curvature-search",2.704), ("offset-search",1.8))
    for key,value in guards:
        p.add_argument("--"+key, type=float, default=value)
    o,_ = p.parse_known_args()
    o.out.mkdir(parents=True, exist_ok=True)
    s = R.Space(o.shoulder, o.parent, o.spans, o.modes, o.time_degree)
    for key,_ in guards:
        name = key.replace("-","_")
        setattr(s,name,getattr(o,name))
    c = R.load_field(o.warm,s,True)
    with np.load(CFG.period_linearization,allow_pickle=False) as z:
        if str(z["base"]) != R.sha(c):
            raise ValueError("linearization belongs to another physical field")
        D,r,phases,weights = (z[k].copy() for k in ("jacobian","residual","phases","weights"))
    old = json.loads(CFG.period_linearization.with_suffix(".json").read_text())
    if D.shape != (len(r),c.size) or not np.all(np.isfinite(D)):
        raise ValueError("foreign or nonfinite complete period differential")
    if old["coefficients"] != R.sha(c) or not np.array_equal(phases,old["phases"]) or not np.array_equal(weights,old["weights"]):
        raise ValueError("period identity or positive time rule differs")
    J = float(r@r)
    if abs(J-old["period_objective"]) > 2e-15*max(J,1e-300):
        raise ValueError("actual residual and scalar report differ")
    adj,period,residual = [module(x) for x in
        (CFG.period_adjoint_module,CFG.period_energy_module,CFG.period_residual_module)]
    for path,key in ((CFG.period_adjoint_module,"adjoint_source"),
                     (CFG.period_energy_module,"period_source"),
                     (CFG.period_residual_module,"source")):
        if digest(path) != old[key]:
            raise ValueError("period source differs: "+key)
    if "shift_rate" in old and old["shift_rate"] != CFG.period_shift_rate:
        raise ValueError("material phase shifts differ")
    F = module(CFG.frozen_family_module)
    with np.load(o.warm,allow_pickle=False) as z:
        if not np.array_equal(z["c"],c):
            raise ValueError("literal parent required, without prolongation")
        rate = float(z["basis_rotation_rate"])
    family = F.load_family(CFG.period_native_factory,o.warm,o.shoulder,o.parent,
                           *CFG.period_native_inputs)
    if family.physical != old["physical"]:
        raise ValueError("original factory physical identity differs from the true differential")
    other = family.space
    left_identity,right_identity = dict(s.identity()),dict(other.identity())
    # The solver's subclass only adds this search-constraint provenance tag;
    # it changes no physical coordinates. Keep and verify it separately.
    guard_key = "discovery_own_curvature_branch_source"
    guard_source = digest(CFG.physical_solver_source/"3f95_root_discovery_own_initial_branch.py")
    if left_identity.pop(guard_key,None)!=guard_source or guard_key in right_identity:
        raise ValueError("unregistered actual initial curvature-branch guard")
    with np.load(o.warm,allow_pickle=False) as archive:
        if str(archive[guard_key])!=guard_source:
            raise ValueError("parent's original curvature guard has changed")
    if left_identity!=right_identity or s.shape!=other.shape or s.parent.physical!=other.parent.physical:
        raise ValueError("period and complete-metric physical coordinate spaces differ")
    if not np.array_equal(c,family.controls) or rate!=family.rate or not np.array_equal(s.m.bs,other.m.bs):
        raise ValueError("period and complete-metric controls, phase rotation or material knots differ")
    for left,right in ((s.factors,other.factors),(s.time,other.time),
                       (C.B.angular,family.basis.angular)):
        if inspect.getsource(left)!=inspect.getsource(right):
            raise ValueError("period and complete-metric basis implementation differs")
    if not np.array_equal(C.B.JET,family.basis.JET):
        raise ValueError("different material derivative ordering")
    rule = period.Rule(old["radial"],old["angles"],old["degree"],old["quadrature"])
    if CFG.period_checkpoint:
        residual.CHECKPOINT = CFG.period_checkpoint
        residual.CHECKPOINT.mkdir(parents=True,exist_ok=True)
    spec = [(o.radial,o.angles,o.phases,.5),
            (o.radial+5,o.angles+13,o.phases+2,.231),
            (o.radial+11,o.angles+25,o.phases+4,.137)]
    if o.include_independent_fit:
        spec.append((o.exchange_radial,o.exchange_angles,o.exchange_phases,.137))
    spec.extend((*triple,.137) for triple in o.additional_fit)
    if not 1 <= o.retained_grid_count <= len(spec):
        raise ValueError("missing original ray grid prefix")
    grids = [R.B.Grid(s,nr,nu,nt,off,"period-full-"+str(i))
             for i,(nr,nu,nt,off) in enumerate(spec)]
    retained = mean.load_step(C,grids[:o.retained_grid_count],c,retained_step)
    grouped = [[] for g in grids]
    for ig,at,sign,pq,floor in retained.values():
        grouped[ig].append((at,sign,pq,floor))
    sig = mean.grid_signature(grids)
    obs = [g.evaluate(c,True) for g in grids]
    if max(z[0]["peak"] for z in obs) > ceiling:
        raise ValueError("parent violates complete enlarged metric budget")
    R.emit("actual-period-full-normal-input",field=R.sha(c),grid=sig,
        points=[g.npoints for g in grids],retained=len(retained),unknowns=c.size,
        period_rows=len(r),linearization=digest(CFG.period_linearization))
    C.S.solve_direction(grids,obs,c,CFG.metric_regularization,CFG.metric_hot,180)
    inverse = C.S.solve_direction.contact_riesz
    if inverse is None or inverse.field != R.sha(c):
        raise ValueError("full physical normal inverse is missing")
    V = np.array([inverse.apply(row) for row in D])
    G = D@V.T
    asymmetry = float(np.max(abs(G-G.T))/max(float(np.max(abs(G))),1e-300))
    if asymmetry > 3e-8:
        raise ArithmeticError(("complete period Riesz Gram symmetry",asymmetry))
    G = (G+G.T)/2
    eigen,U = np.linalg.eigh(G)
    if eigen[-1] <= 0 or eigen[0] < -3e-8*eigen[-1]:
        raise ArithmeticError("complete period Riesz Gram is not positive")
    keep = eigen > CFG.period_riesz_cutoff*eigen[-1]
    projected = U[:,keep]@(U[:,keep].T@r)
    multiplier = U[:,keep]@((U[:,keep].T@r)/eigen[keep])
    fraction = CFG.period_target_fraction
    d = -fraction*(V.T@multiplier).reshape(c.shape)
    contact_report = None
    if CFG.period_contact_module:
        d,contact_report = contact_direction(C,grids,obs,c,D,r,retained,ceiling,inverse,CFG,U[:,keep])
        contact_path = o.out/"period-contact-KKT.json"
        contact_path.write_text(json.dumps(contact_report,indent=2,allow_nan=False)+"\n")
        R.emit("actual-period-preserving-contact-KKT",**contact_report)
        if d is None:
            R.emit("actual-period-full-normal-terminal",accepted=False,parent=R.sha(c),
                reason=contact_report["status"],whole_continuous_proof=False)
            return
    if contact_report:
        fraction = contact_report["requested_period_fraction"]
    linear = D@d.ravel()
    error = float(np.linalg.norm(U[:,keep].T@(linear+fraction*r))/
        max(fraction*np.linalg.norm(U[:,keep].T@r),1e-300))
    if error > 5e-7 or float(2*r@linear) >= 0:
        raise ArithmeticError(("physical retained period projection unresolved",error))
    rays = np.array([[ig,*at,sign,*pq,floor] for ig,at,sign,pq,floor in retained.values()])
    path = o.out/"period-riesz-direction.npz"
    with path.with_suffix(".partial").open("wb") as stream:
        np.savez_compressed(stream,base=R.sha(c),direction=d.ravel(),direction_sha=R.sha(d),
            retained=rays,grid_sha=sig,period_gram=G,period_eigenvalues=eigen,
            kept=keep,period_residual=r,period_jacobian=D,
            old=np.array(near.objective([z[0] for z in obs])))
    path.with_suffix(".partial").replace(path)
    result = dict(parent=R.sha(c),direction=R.sha(d),direction_archive=digest(path),
        full_normal_method=inverse.method,unknowns=c.size,points=sum(g.npoints for g in grids),
        grid=sig,retained_rays=len(retained),gram_symmetry=asymmetry,eigenvalues=eigen.tolist(),
        kept_rank=int(sum(keep)),projection_error=error,direction_norm=float(np.linalg.norm(d)),
        true_derivative=float(2*r@linear),projected_derivative=-2*fraction*float(projected@projected),
        requested_period_fraction=fraction,
        original_period_objective=J,predicted_period_objective=float((r+linear)@(r+linear)),
        trials=[],accepted=False,source=digest(__file__),
        step_model="full-normal-period-preserving-contacts" if CFG.period_contact_module else "minimum-full-normal-period-step",
        contact_report=contact_report)
    R.emit("actual-period-full-normal-direction",**{k:v for k,v in result.items() if k!="trials"})
    for g,z in zip(grids,obs,strict=True):
        g.release_linear(z)
    del obs
    for alpha in CFG.period_scales:
        y = c+alpha*d
        rows = [g.evaluate(y) for g in grids]
        mat = s.material(y)
        margins = []
        for g,items in zip(grids,grouped,strict=True):
            if not items:
                continue
            with g.slice(0):
                six = np.stack([g.base[0,...,k,:]+g.apply(y,k)[0] for k in range(6)],axis=2)
            for at,sign,pq,floor in items:
                ih,ix,iu = at
                if ih != 0:
                    raise ValueError("noninitial retained ray")
                margins.append(C.curvature_functional(six[ix,iu],pq,sign)-floor)
        minimum = min(margins) if margins else None
        hard = bool(physical_geometry(s,rows,mat)
            and mat["material_lower"] >= s.material_floor+s.material_headroom
            and all(z["minimum_area"]>1e-4 and z["normal_pose_max_debt"]<=1e-8 for z in rows)
            and (minimum is None or minimum>=0))
        trial = dict(alpha=alpha,field=R.sha(y),peaks=[z["peak"] for z in rows],
            max_K=max(z["K"] for z in rows),material=mat["material_lower"],
            minimum_retained=minimum,all_physical_guards=hard,
            paired_budget_met=max(z["peak"] for z in rows)<=ceiling,accepted=False)
        if hard and trial["paired_budget_met"]:
            Hs = residual.phase_data(adj,period,adj.Variation(family,d,alpha),
                phases,CFG.period_shift_rate,rule)[3]
            rr = residual.residual_values(adj,Hs,weights,old["determinant_normalized"])
            trial["actual_period_objective"] = float(rr@rr)
            trial["accepted"] = trial["actual_period_objective"] < J*(1-1e-8)
        result["trials"].append(trial)
        R.emit("actual-period-full-normal-trial",**trial)
        if trial["accepted"]:
            archive = R.save(o.out/"field.npz",s,y)
            result.update(accepted=True,accepted_field=R.sha(y),accepted_archive=archive,
                accepted_alpha=alpha,accepted_rows=rows,accepted_material=mat)
            break
    result.update(whole_continuous_proof=False,fixed_metric_convergence=False)
    (o.out/"period-riesz-summary.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    R.emit("actual-period-full-normal-terminal",accepted=result["accepted"],parent=R.sha(c),
           whole_continuous_proof=False)

def main():
    global CFG
    p = argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    p.add_argument("--physical-solver-source",type=Path,default=Path(__file__).parent)
    for key in ("period-linearization","period-adjoint-module","period-energy-module",
                "period-residual-module","frozen-family-module"):
        p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--period-native-factory",type=Path,required=True)
    p.add_argument("--period-native-inputs",type=Path,nargs="+",required=True)
    p.add_argument("--period-contact-module",type=Path)
    p.add_argument("--period-contact-fraction-module",type=Path)
    p.add_argument("--period-target-fraction",type=float,default=1.)
    p.add_argument("--period-fraction-safety",type=float,default=.9)
    p.add_argument("--period-checkpoint",type=Path)
    p.add_argument("--period-shift-rate",type=float,required=True)
    p.add_argument("--period-riesz-cutoff",type=float,default=1e-12)
    p.add_argument("--metric-regularization",type=float,default=.001)
    p.add_argument("--metric-hot",type=float,default=24.)
    p.add_argument("--period-scales",nargs="+",type=float,
                   default=[1.,.5,.25,.125,.0625,.03125,.015625,.0078125])
    CFG,rest = p.parse_known_args()
    if not 0<CFG.period_riesz_cutoff<1 or CFG.metric_regularization<=0:
        raise ValueError("positive normal regularization and spectral cutoff required")
    if not 0<CFG.period_target_fraction<=1 or not 0<CFG.period_fraction_safety<=1:
        raise ValueError("invalid explicit retained period fraction")
    if CFG.period_contact_fraction_module and (
            not CFG.period_contact_module or CFG.period_target_fraction!=1.):
        raise ValueError("the fraction LP requires the contact kernel and selects its own fraction")
    if not all(0<a<=1 for a in CFG.period_scales):
        raise ValueError("invalid trial fractions")
    if "--continuous-grid-bridge-start" not in rest:
        raise ValueError("explicit registered parent required")
    sys.argv = [sys.argv[0],*rest]
    entry = module(CFG.physical_solver_source/"3f95_root_c493_complementarity.py")
    original = entry.load
    entry.load = lambda name: SimpleNamespace(run=run) if name=="3f95_r262_material_grid_bridge" else original(name)
    entry.main()

if __name__=="__main__":
    main()

"""Continue the real trial-10 inverse material with its independent polar fields.

Solve the new endpoint adjoint on each accepted material. First maximize the
joint linear reduction, then minimize the physical nodal-rate infinity norm
at 80% of that prediction. Evaluate proposed materials on the whole physical
core and sphere with all original gates, and preserve each actual prefix.
"""
import argparse
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.optimize import linprog

import r938_resume_the_released_core_from_its_actual_physical_joint_plan as ref


PARENT = "12a334a76149a3cce3bbec91861a0f164865e619000daa49e9c29e48a92ec69f"
TERMINAL = "aea9d43386a878ff48a21e410b5e75a6b4ff5c9fc4eb346e964c1b4f90963035"
THRESHOLD = 1e-4


def minimum_change(metrics, jac, geom, differentials, scale, trust):
    radius, dr, curvature, dk, window, dw = differentials
    n = jac.shape[1]
    # Variables: physical nodal rates, fractional radius and curvature bounds,
    # common predicted progress, and the nodal infinity norm.
    rows, bounds = [], []
    def add(rates, radial, kappa, progress, norm, rhs):
        rates = np.atleast_2d(rates)
        side = [np.broadcast_to(v, len(rates)) for v in (radial, kappa, progress, norm)]
        rows.append(np.column_stack((rates, *side)))
        bounds.append(np.broadcast_to(rhs, len(rates)))

    zero = np.zeros(n)
    for value, deriv, initial in zip(metrics, jac, scale):
        # Once an individual residual has reached the numerical target,
        # maintain its absolute tolerance; never divide by a near-zero output.
        budget = max(abs(value), initial*1e-7)
        gain = abs(value) if abs(value) > initial*1e-7 else 0.
        add(deriv/budget, 0, 0, gain/budget, 0, 1-value/budget)
        add(-deriv/budget, 0, 0, gain/budget, 0, 1+value/budget)
    upper = max(0., geom["max_old_waist_weak_excess"])
    # A sampled positive maximum is driven slightly through zero when
    # feasible. After crossing, every sampled window retains its sign.
    window_gain = upper+0.001 if upper > 0 else 0.
    add(dw, 0, 0, window_gain, 0, upper-window)
    r0 = max(radius)
    k0 = max(curvature)
    add(dr/r0, -1, 0, 0, 0, 1-radius/r0)
    add(dk/k0, 0, -1, 0, 0, 1-curvature/k0)
    add(zero, 1, 1, 0, 0, 2*(np.sqrt(.998/(2*r0*k0/10))-1))
    add(zero, 1, 0, 0, 0, 2.38/(2*r0)-1)
    add(np.eye(n), 0, 0, 0, -1, 0)
    add(-np.eye(n), 0, 0, 0, -1, 0)
    A = np.vstack(rows)
    rhs = np.concatenate(bounds)
    box = [(-trust, trust)]*n+[(-.20,.25),(-.22,.35),(0.,1.),(0.,trust)]
    first = linprog(np.r_[np.zeros(n+2),-1.,0.], A_ub=A,b_ub=rhs,bounds=box,method="highs")
    if not first.success:
        raise ArithmeticError("Common physical descent: "+first.message)
    best = float(first.x[-2])
    box[-2] = (.80*best,1.)
    second = linprog(np.r_[np.zeros(n+3),1.], A_ub=A,b_ub=rhs,bounds=box,method="highs")
    if not second.success:
        raise ArithmeticError("Minimum physical rate at the attained fraction: "+second.message)
    change = second.x[:n]
    return change, dict(unrestricted_fraction=best, required_fraction=box[-2][0],
        fraction=float(second.x[-2]), max_nodal_rate=float(max(abs(change))),
        unrestricted_max_nodal_rate=float(max(abs(first.x[:n]))),trust=trust,
        four_predicted=(metrics+jac@change).tolist(), predicted_maximum_weak=float(max(window+dw@change)),
        predicted_D=float(2*max(radius+dr@change)), predicted_kappa=float(max(curvature+dk@change)),
        inequality_rows=len(rhs), max_row_violation=float(max(0.,max(A@second.x-rhs))))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("signed","state","leaf","new","parent","terminal","out"):
        p.add_argument("--"+key, required=True,type=Path)
    p.add_argument("--steps",type=int,default=5)
    args = p.parse_args()
    out = args.out
    out.mkdir(parents=True,exist_ok=True)
    started = time.perf_counter_ns()
    report = dict(status="entered", parent=PARENT, terminal=TERMINAL, source=ref.old.sha(__file__),
        old_three_steps_recomputed=0, old_adjoint_or_LP_recomputed=0, old_terminal_physical_shoots_repeated=0,
        iterations=[], trials=[], accepted_count=0,
        scope="Each accepted point is a newly selected material. Fifth-order projections away from cubic zero are conditional. Geometry, old-oval windows and residuals are floating.")
    def save():
        report["elapsed_ns"] = time.perf_counter_ns()-started
        tmp = out/"summary.tmp"
        tmp.write_text(ref.encoded(report)+"\n")
        tmp.replace(out/"summary.json")
    def state(tag, **arrays):
        tmp = out/(tag+".partial.npz")
        target = out/(tag+".npz")
        np.savez_compressed(tmp,**arrays)
        tmp.replace(target)
        return dict(name=target.name,bytes=target.stat().st_size,sha256=ref.old.sha(target))
    def physical_fields(item,tag):
        item["fields"] = {}
        def put(key, val):
            path=out/(tag+"-"+key+".json")
            tmp=out/(path.name+".tmp")
            tmp.write_text(ref.encoded(val)+"\n")
            tmp.replace(path)
            item["fields"][key]=dict(name=path.name,bytes=path.stat().st_size,sha256=ref.old.sha(path))
            save()
        return put

    save()
    previous_waist=ref.ports.WAIST
    try:
        ref.ports.WAIST=ref.HEIGHT
        ref.authenticated(args.parent,PARENT)
        ref.authenticated(args.terminal,TERMINAL)
        parent=json.loads(args.parent.read_bytes())
        if parent["accepted_count"]!=3 or len(parent["trials"])!=10 or parent["status"]!="completed released physical experiment":
            raise ValueError("Expected the authenticated three accepted steps and ten finite trials")
        row=parent["trials"][-1]
        if not row["accepted"] or row["state"]["sha256"]!=TERMINAL or row["fraction"]!=1.:
            raise ValueError("Wrong terminal material")
        fields={}
        for key, mark in row["independent_fields"]["physical_fields"].items():
            file=args.terminal.parent/mark["name"]
            ref.authenticated(file,mark["sha256"])
            if file.stat().st_size!=mark["bytes"]:
                raise ValueError("Stored independent field size: "+key)
            fields[key]=json.loads(file.read_bytes())
        low, high=fields["lower"],fields["upper"]
        frozen=row["frozen_refinement"]
        val=ref.objectives(low,high)
        if not np.array_equal(val,[frozen["low"]["I3"],frozen["upper"]["I5"],frozen["upper"]["R32"],
                                    ref.number(frozen["upper"]["robin"],2)]):
            raise ValueError("Restored physical lower/upper harmonics differ from the frozen read")
        parent_case=ref.local.fixed_case(args.signed,args.state,ref.old.SIGNED,"2336")
        family=ref.Family(ref.old.Restored(parent_case,args.leaf,args.new))
        with np.load(args.terminal,allow_pickle=False) as s:
            c=s["coefficients"].copy()
            if (s["material"].item()!=ref.old.NEW or float(s["waist_halfheight"])!=ref.HEIGHT or
                c.shape!=(family.n,) or not np.array_equal(s["nodes"],family.nodes)):
                raise ValueError("Full physical nodal generator identity failed")
        report.update(restored_fields=row["independent_fields"]["physical_fields"],restored_geometry=frozen["geometry"],
                      restored_four=val.tolist(),profile_identity_error=family.audit)
        scale=1+abs(val)
        verify=frozen["geometry"]
        save()
        for it in range(args.steps):
            material=family.point(c)
            vals=ref.objectives(low,high)
            paths,dd,dx,JI,audit=ref.true_rows(material,low,high,2e-11,True)
            J,da=ref.four_derivatives(material,low,high,JI)
            geom,diff=ref.geometry(material,paths,low["D0"],dd,75)
            if (abs(geom["D"]-verify["D"])>.0007 or abs(geom["kappa"]-verify["kappa"])>.011 or
                abs(geom["max_old_waist_weak_excess"]-verify["max_old_waist_weak_excess"])>.004):
                raise ArithmeticError("Restored material geometry disagrees with its last independent read")
            item=dict(iteration=it,baseline_four=vals.tolist(),baseline_geometry=geom,
                      terminal_coordinate=audit["x"],terminal_d=audit["d"],A2=low["A2"],
                      adjoint_independent_relative_error=audit["relative_I"],
                      normalized_derivative_singular_values=np.linalg.svd(J[:2]/scale[:2,None],compute_uv=False).tolist())
            report["iterations"].append(item)
            item["adjoint_state"]=state("terminal-adjoint-"+str(it),coefficients=c,nodes=family.nodes,
                J=J,d_derivative=dd,x_derivative=dx,A2_derivative=da,
                subordinated_waist_matrix=np.asarray(audit["waist_matrix"]))
            save()
            direction,plan=minimum_change(vals,J,geom,diff,scale,3.)
            item["plan"]=plan
            item["plan_state"]=state("minimum-rate-plan-"+str(it),coefficients=c,nodes=family.nodes,direction=direction)
            save()
            if plan["fraction"]<THRESHOLD:
                report["stop_reason"]="No material-scale common linear descent above the gate at this point"
                break
            accepted=False
            for frac in (1.,.5,.25,.125,.0625,.03125):
                nc=c+frac*direction
                candidate=family.point(nc)
                trial=dict(iteration=it,fraction=frac,accepted=False)
                report["trials"].append(trial)
                index=len(report["trials"])
                trial["state"]=state("actual-terminal-trial-"+str(index),material=ref.old.NEW,nodes=family.nodes,
                                      coefficients=nc, waist_halfheight=ref.HEIGHT)
                save()
                try:
                    for tag,tol,angles,radial in (("trial",1.2e-11,56,76),("frozen",1.5e-12,80,135)):
                        sample={}
                        trial[tag]=sample
                        a,h=ref.measured(candidate,tol,angles,physical_fields(sample,tag+"-"+str(index)))
                        curves,zero,_,_,ind=ref.true_rows(candidate,a,h,tol,False)
                        g,_=ref.geometry(candidate,curves,a["D0"],zero,radial)
                        actual=ref.objectives(a,h)
                        active=np.abs(vals)>1e-7*scale
                        decrease=1-abs(actual[active]/vals[active])
                        near_zero_ok=bool(np.all(abs(actual[~active])<=scale[~active]*1e-7))
                        # Use the last verified baseline for both amplitude and
                        # window gates, including when a positive window crosses zero.
                        W0=max(0.,verify["max_old_waist_weak_excess"])
                        W=g["max_old_waist_weak_excess"]
                        weak_ok=bool(W<=0. if W0==0 else (1-max(W,0.)/W0)>THRESHOLD)
                        reduction_ok=bool((not len(decrease) or min(decrease)>THRESHOLD) and near_zero_ok)
                        reliable=bool(max(a["kappa_D_over_10"],g["thickness_product"])<.999
                            and max(a["Dsample"],g["D"])<2.38 and abs(a["H2"])<2e-7*(1+abs(a["A2"])))
                        gain_change=float(np.log(a["A2"]/low["A2"]))
                        prediction=-float((family.nodes[2:]-family.nodes[:-2])@(nc-c))
                        if abs(gain_change-prediction)>1e-6:
                            raise ArithmeticError("Physical polar amplitude disagrees with the complete nodal integral")
                        sample.update(four=actual.tolist(),geometry=g,compact_lower=ref.compact_low(a),
                            compact_upper=ref.compact_high(h),x=ind["x"],independent_relative_error=ind["relative_I"],
                            gain_log_actual=gain_change,gain_log_from_nodal_integral=prediction,
                            active_fractions=decrease.tolist(),near_zero_ok=near_zero_ok,
                            all_four_progress=reduction_ok,weak_ok=weak_ok,physical_gates=reliable)
                        save()
                        if not (reduction_ok and weak_ok and reliable):
                            break
                        if tag=="frozen":
                            accepted=trial["accepted"]=True
                            c,low,high,verify=nc,a,h,g
                            report["accepted_count"]+=1
                            save()
                    if accepted:
                        break
                except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as exc:
                    trial["stop"]=repr(exc)
                    save()
            if not accepted:
                report["stop_reason"]="No additional finite point met all four residual, window and physical gates"
                break
            if np.all(abs(ref.objectives(low,high))<=scale*1e-7) and verify["max_old_waist_weak_excess"]<=0.:
                report["stop_reason"]="Joint numerical tolerance with all sampled waist windows passed"
                break
        report["status"]="completed continuation from the previously measured terminal point"
        save()
    except Exception as exc:
        report.update(status="partial",error=repr(exc),traceback=traceback.format_exc())
        save()
        raise
    finally:
        ref.ports.WAIST=previous_waist


if __name__=="__main__":
    main()

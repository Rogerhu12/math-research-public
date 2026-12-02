"""Correct quadrature stationarity with original-span gradients and sparse tangents.

The trial space, body gauges, material and controls remain fixed. Original-span
energy decides every accepted step. The compact quadrature Hessian supplies
Newton directions only; its finite-dimensional sign test is recorded separately.
"""
import json,time
import numpy as np
from amplitude_orientation import EqualitySystem
from amplitude_readback import readback_many
from amplitude_stability import stable_tangent


def polish_many(model,states,controls,*,cache,order=4,n_angle=256,
                tolerance=2e-5,max_steps=8,checkpoint=None,stability=True,return_tangents=False,
                quadrature_config=None,final_peak_search=True,native_newton_after=None,fixed_native_metric=None):
    shapes=[np.asarray(x).copy() for x in states]
    controls=[dict(c) for c in controls]
    histories=[[] for _ in shapes]
    started=time.time()
    full=EqualitySystem(model,model.constraints)
    rays={}

    def ray_system(control):
        alpha=float(control['alpha_deg'])
        theta=np.deg2rad(2*alpha)
        e=np.array([np.cos(theta),np.sin(theta)])
        s=np.array([-e[1],e[0]])
        key=round(alpha%180,10)
        if key not in rays:
            rays[key]=EqualitySystem(model,np.vstack((model.G,s@model.A)))
        return rays[key],e

    def read(xs,cs,peak_search=False):
        recs,grads=readback_many(model,xs,cache=cache,order=order,n_angle=n_angle,
            controls=cs,tolerance=tolerance,return_gradients=True,
            quadrature_config=quadrature_config,peak_search=peak_search)
        if fixed_native_metric is not None:
            for x,control,rec,g in zip(xs,cs,recs,grads,strict=True):
                if control["kind"]!="fixed":
                    raise ValueError("the two-harmonic natural metric requires a fixed section")
                rec["native_reference_audit"]=fixed_native_metric.audit(model,x,g,rec)
        return recs,grads

    def residual(rec,control):
        if fixed_native_metric is not None:
            return max(rec["projected_gradient_dual_norm"],rec["native_reference_audit"]["dual"])
        return (rec['projected_gradient_dual_norm'] if control['kind']=='fixed'
                else rec['orientation_kkt_dual_residual'])

    def gate(rec,control):
        return (residual(rec,control)<=tolerance and
                (control['kind']=='fixed' or rec['orientation_kkt_pass']))

    records,gradients=read(shapes,controls)
    initial=[r['U_J'] for r in records]
    initial_residual=[residual(r,c) for r,c in zip(records,controls)]
    blocked=set()
    exact_cache={}
    native_direction_counts=[0]*len(shapes)
    if native_newton_after is not None and (int(native_newton_after)!=native_newton_after or native_newton_after<1):
        raise ValueError("native_newton_after must be a positive integer")

    def fill_exact(indices):
        missing=[i for i in indices if i not in exact_cache or exact_cache[i][0] is not shapes[i]]
        if missing:
            from amplitude_native_tangent import native_hessian_many
            mats=native_hessian_many(model,[shapes[i] for i in missing],cache=cache,
                      order=order,n_angle=n_angle,quadrature_config=quadrature_config)
            for i,mat in zip(missing,mats):
                exact_cache[i]=(shapes[i],mat)

    def needs_exact(i):
        if native_newton_after is None:
            return False
        recent=[r for r in histories[i] if r.get("status")=="accepted_original_span_descent"][-native_newton_after:]
        if not recent:
            return False
        if recent[-1].get("direction_tangent")=="original_span":
            return True
        return len(recent)==native_newton_after and recent[-1]["after_dual"]>.05*recent[0]["before_dual"]

    for iteration in range(max_steps):
        pending=[i for i,(r,c) in enumerate(zip(records,controls))
                 if not gate(r,c) and i not in blocked]
        if not pending:
            break
        proposals={}
        exact={i for i in pending if needs_exact(i)}
        fill_exact(sorted(exact))
        for i in pending:
            x,g,ctrl=shapes[i],gradients[i],controls[i]
            active=ctrl['kind']=='fixed' or bool(ctrl.get('active_zero',False))
            if ctrl['kind']=='orientation':
                ray,e=ray_system(ctrl)
                if active and not records[i]['complementarity_pass']:
                    active=False
                system=full if active else ray
            else:
                system=full;e=None
            if i in exact:
                native_direction_counts[i]+=1
                H=exact_cache[i][1]
            else:
                H=model.hessian(x)
            step=system.direction(system.project(g),H)
            slope=float(g@step)
            if not np.isfinite(slope) or slope>=0:
                blocked.add(i)
                histories[i].append(dict(iteration=iteration,status='no_native_descent_direction'))
                continue
            cap=1.
            if ctrl['kind']=='orientation' and not active:
                c=float(e@(model.q0+model.A@x));dc=float(e@(model.A@step))
                if c<=1e-10 and dc<=0:
                    step=-ray.tangent_solve(ray.reference,ray.project(g))
                    slope=float(g@step)
                    dc=float(e@(model.A@step))
                if dc<0:
                    cap=min(1.,max(0.,-c/dc))
            if cap<=1e-14:
                blocked.add(i)
                histories[i].append(dict(iteration=iteration,status='unresolved_active_set'))
                continue
            proposals[i]=dict(step=step,slope=slope,cap=cap,system=system,
                              target=system.rows@x,active=active,e=e)
        waiting=list(proposals)
        for backtrack in range(12):
            if not waiting:
                break
            trials=[];trial_controls=[]
            for i in waiting:
                proposal=proposals[i]
                t=proposal['cap']*2.**(-backtrack)
                system=proposal['system']
                trial=shapes[i]+t*proposal['step']
                # Rows are already normalized; apply their right inverse.
                trial+=system.corrector@(proposal['target']-system.rows@trial)
                ctrl=dict(controls[i])
                if ctrl['kind']=='orientation':
                    c=float(proposal['e']@(model.q0+model.A@trial))
                    ctrl['active_zero']=bool(proposal['active'] or c<=1e-10)
                    if ctrl['active_zero']:
                        target=np.r_[np.zeros(len(model.G)),-model.q0]
                        trial=full.fix(trial,target)
                trials.append(trial);trial_controls.append(ctrl)
            trial_records,trial_gradients=read(trials,trial_controls)
            rejected=[]
            for i,x,ctrl,r,g in zip(waiting,trials,trial_controls,trial_records,trial_gradients):
                proposal=proposals[i];t=proposal['cap']*2.**(-backtrack)
                old_energy=records[i]['U_J']
                roundoff=128*np.finfo(float).eps*max(abs(old_energy),1e-14)
                bound=old_energy+1e-4*t*proposal['slope']/1000+roundoff
                feasible=(ctrl['kind']=='fixed' or r['ray_feasible'])
                if np.isfinite(r['U_J']) and r['U_J']<=bound and feasible and r['min_area_ratio']>1e-8:
                    histories[i].append(dict(iteration=iteration,step=t,before_J=old_energy,
                        after_J=r['U_J'],before_dual=residual(records[i],controls[i]),
                        after_dual=residual(r,ctrl),direction_tangent=('original_span' if i in exact else 'compact'),
                        status='accepted_original_span_descent'))
                    shapes[i],controls[i],records[i],gradients[i]=x,ctrl,r,g
                else:
                    rejected.append(i)
            waiting=rejected
        for i in waiting:
            blocked.add(i)
            histories[i].append(dict(iteration=iteration,status='native_line_search_unresolved'))
        print(json.dumps(dict(event='native_polish',iteration=iteration+1,
              pending=len(pending),blocked=len(blocked),elapsed_s=time.time()-started)),flush=True)
        if checkpoint:
            from pathlib import Path
            Path(checkpoint).write_text(json.dumps(dict(status='native_correction_in_progress',
                iteration=iteration+1,histories=histories,elapsed_s=time.time()-started))+'\n')
    # Search strain extrema only for the final states, using the identical
    # positive-weight quadrature for the energy and residual audit.
    if final_peak_search:
        records,gradients=read(shapes,controls,peak_search=True)
    # Each accepted coefficient/control pair already owns its exact original-span
    # record and gradient in records/gradients, including rejected-trial handling.
    audits=[]
    native_hessians={}
    stable_indices=[i for i,(r,c) in enumerate(zip(records,controls)) if gate(r,c)]
    if (stability or return_tangents) and stable_indices:
        fill_exact(stable_indices)
        native_hessians={i:exact_cache[i][1] for i in stable_indices}
    for i,(x,ctrl,r) in enumerate(zip(shapes,controls,records)):
        passed=gate(r,ctrl)
        audit=dict(initial_native_energy_J=initial[i],final_native_energy_J=r['U_J'],
            initial_native_dual=initial_residual[i],final_native_dual=residual(r,ctrl),
            native_stationarity_pass=bool(passed),history=histories[i],
            controls=ctrl,hessian_quadrature_role='compact tangent for directions; original spans for final inertia',
            original_span_energy_acceptance=True,native_newton_directions=native_direction_counts[i],
            final_peak_search=bool(final_peak_search),spatially_converged=False)
        if passed and stability:
            if ctrl['kind']=='fixed':
                system=full
            else:
                ray,_=ray_system(ctrl)
                strict=ctrl['active_zero'] and r['radial_force_N']>r['radial_force_tolerance_N']
                system=full if strict else ray
            inertia=stable_tangent(native_hessians[i],system.rows,model.reference_hessian)
            audit.update(critical_tangent_inertia=inertia,
                hessian_native_gauss_order=order,hessian_native_n_angle=n_angle,
                hessian_quadrature_config=quadrature_config,
                hessian_quadrature_identity=r.get('native_quadrature_identity'),
                stable_computed_tangent=bool(inertia['negative']==0 and inertia['near_zero']==0))
        audits.append(audit)
    if checkpoint:
        from pathlib import Path
        Path(checkpoint).write_text(json.dumps(dict(status='native_correction_finished',
            audits=audits,elapsed_s=time.time()-started),indent=2)+'\n')
    if return_tangents:
        return shapes,records,audits,[native_hessians.get(i) for i in range(len(shapes))]
    return shapes,records,audits

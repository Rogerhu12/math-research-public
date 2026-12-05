"""Use a 512-angle shell tangent for search directions and evaluate every trial at 4096 angles."""
from time import perf_counter

import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw,save


def stationary_field(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes,read_seed_axis=None):
    import contact_pressure_joint_gradient_descent_4f20805d as descent
    from contact_pressure_phase_stationary_4f20805d import stationary_field as solve
    from contact_phase_fine_trust_4f20805d import direction
    from contact_loaded_tangent_4f20805d import assemble_loaded
    check(ctrl.W.shape==(4203,4197) and not ctrl.soft and ctrl.p.end=='free' and ctrl.p.h==.6 and
          ctrl.shell.K==24 and ctrl.shell.M==28 and ctrl.p.penalty==256. and not np.any(seed[1]) and
          high.name=='g5t4096' and list(source_axes)==[(3,4096,16),(5,8192,32)],
          'Different pressure-patch and material-phase operator or final source tests')
    signed=descent.correct

    def search(control,rule,x,d,state,keep,event,limit):
        check(control is ctrl and rule is high and state[1].shape==(4197,) and
              state[2]['operator_identity']==ctrl.operator_identity and
              raw(x)==state[2]['x_sha256'] and raw(d)==state[2]['d_sha256'],
              'The current 4096-angle field does not own this gradient')
        coarse=build(5,512,32,0.)
        time_summary=dict(shell_source='g5t512',accepted_source=high.name,
                          low_rule_source_build_s=0.,low_rule_source_blocks=0,
                          material_tangent_s=0.,current_contact_s=0.,accepted_rule_trials_s=0.)
        stream=coarse.stream
        former=stream._data
        def measured(i,chart,side,q):
            begin=perf_counter()
            try:return former(i,chart,side,q)
            finally:
                time_summary['low_rule_source_build_s']+=perf_counter()-begin
                time_summary['low_rule_source_blocks']+=1
        stream._data=measured
        old_matrix=None;age=0;radius=2.;linearization=None
        try:
            for it in range(120):
                limit()
                if ctrl.allowed(state[2]):break
                if old_matrix is None or age>=6:
                    begin=perf_counter()
                    try:
                        old_matrix,cal=stream.tangent(x,ctrl.W)
                    except (np.linalg.LinAlgError,ValueError) as exc:
                        event(dict(kind='search_curvature_unavailable',detail=str(exc),source='g5t512'))
                        break
                    finally:time_summary['material_tangent_s']+=perf_counter()-begin
                    if old_matrix.shape!=(4197,4197) or not np.isfinite(old_matrix).all():
                        event(dict(kind='invalid_search_curvature',source='g5t512'));break
                    age=0;linearization=raw(x)
                    event(dict(kind='low_rule_material_tangent',source='g5t512',x=linearization,
                               calibration=cal,source_used_to_accept=high.name))
                before=perf_counter()
                H,_,_,contact=assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,
                                               spring_stiffness=ctrl.stiffness,guard=limit)
                time_summary['current_contact_s']+=perf_counter()-before
                H+=old_matrix
                try:step,shift=direction(H,state[1],radius)
                except np.linalg.LinAlgError:
                    event(dict(kind='search_factorization_unavailable',x=raw(x)));break
                slope=float(state[1]@step)
                if not np.isfinite(slope) or slope>=0:
                    event(dict(kind='no_descent_direction',x=raw(x),slope=slope if np.isfinite(slope) else None));break
                accepted=False
                for j in range(6):
                    limit();alpha=2.**(-j);tx,td=ctrl.trial(x,d,alpha*step);before=perf_counter()
                    try:trial=ctrl.read(high,tx,td)
                    except ValueError as exc:
                        if str(exc)!='Degenerate or nonfinite fine-rule field':raise
                        event(dict(kind='degenerate_4096_trial',iteration=it,alpha=alpha));continue
                    finally:time_summary['accepted_rule_trials_s']+=perf_counter()-before
                    en,g,ob=trial
                    accepted=bool(ob['proper_pose'] and ob['constraint_residual']<1e-7 and
                                  np.isfinite(g).all() and en<=state[0]+1e-4*alpha*slope)
                    event(dict(kind='current_contact_512_shell_search_4096_trial',iteration=it,alpha=alpha,
                               previous_x=raw(x),previous_d=raw(d),material_x=linearization,material_age=age,
                               activity=contact['active_set_sha256'],shift=shift,slope_Nmm=slope,
                               energy_J=en/1000.,projected_inf=ob['projected_inf'],accepted=accepted))
                    if accepted:
                        predicted=-alpha*slope-.5*alpha**2*float(step@H@step)
                        ratio=(state[0]-en)/predicted if predicted>0 else 0.
                        x,d,state=tx,td,trial
                        keep(x,d,ob)
                        age+=1
                        if alpha<.5 or ratio<.15:
                            radius=max(1e-8,.5*radius);old_matrix=None
                        elif alpha==1. and ratio>.7 and np.linalg.norm(step)>.65*radius:
                            radius=min(100.,2.*radius)
                        break
                if not accepted:break
        finally:
            stream._data=former
            stream.close()
            save(folder/'search_rule_timing.json',time_summary)
        # solve continues with its actual 4096-angle tangent at this precise state when needed.
        return x,d,state

    descent.correct=search
    try:return solve(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes,read_seed_axis)
    finally:descent.correct=signed

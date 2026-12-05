"""Optional source-Hessian search for the next real H060 K24/M28 fixed/free continuation."""
from time import monotonic
from unittest.mock import patch

import numpy as np
from scipy.linalg import cho_factor, cho_solve

from contact_F15_30deg_fine_4f20805d import check, raw
from contact_H020_true_source_Krylov_direction_4f20805d import truncated_step


def apply_source(stream, x, W, finger, v, guard, calibrated):
    """Project the physical shell action at x and add the current unilateral contact action."""
    from koiter_block_tangent_kernel_4f20805d import local_material_tangent
    physical=W@v
    result=np.zeros_like(x);checks=[]
    for i,(chart,side,q,_) in enumerate(stream.schedule):
        guard()
        block,_=stream.explicit_block(i)
        measured=block.hessian_action(x)(physical)
        if (chart,side) not in calibrated:
            # Contract the existing production 15 by 15 Cartesian material derivative
            # with the test displacement's five weighted jet derivatives and their adjoint.
            Jv=block.basis.apply(physical)[1:]
            jets=Jv.transpose(1,2,0,3).reshape(len(q),len(stream.u),15)
            L=local_material_tangent(block,x)
            weighted=(L@jets[...,None])[...,0].reshape(len(q),len(stream.u),5,3).transpose(2,0,1,3)
            other=block.basis.adj(weighted)
            absolute=float(np.linalg.norm(measured-other))
            relative=absolute/max(float(np.linalg.norm(measured)),np.finfo(float).tiny)
            if not np.isfinite(relative) or (relative>2e-8 and absolute>1e-11):
                raise ArithmeticError('The analytic action differs from the local Cartesian contraction')
            checks.append(dict(chart=chart,side=side,tile=i,relative=relative,absolute=absolute))
            calibrated.add((chart,side))
        result+=measured
    answer=W.T@result+finger@v
    if not np.isfinite(answer).all():raise ArithmeticError('Nonfinite projected Hessian action')
    return answer,checks


def correct(control,fine,x,d,actual,keep,record,guard,memory,eligible):
    """Preserve the signed previous-H search. Before a fresh full H, try up to three current Krylov steps."""
    import contact_H060_phase_path_current_tangent_4f20805d as current_module
    from contact_H060_previous_material_search_4f20805d import correct as previous_then_current
    from contact_loaded_tangent_4f20805d import assemble_loaded
    previous_current=current_module.correct
    W=control.W
    def optional(c,rule,z,e,measured,save_event,emit,deadline):
        owner=measured[2]
        stream=rule.stream.source.stream
        check(c is control and rule is fine and W is memory.W and W.shape==(4131,4125) and
              stream is not None and stream.size==4131 and stream.en is None and rule.name=='g5t512' and
              stream.rule==memory.owner['source_rule'] and stream.rule['kind']=='source' and
              (stream.rule['order'],len(stream.u))==(5,512) and c.shell.h==.6 and c.shell.K==24 and c.shell.M==28 and
              c.p.end=='free' and c.p.gap=='fixed' and not c.soft and np.array_equal(e,np.zeros(2)) and
              owner['x_sha256']==raw(z) and owner['d_sha256']==raw(e) and owner['operator_identity']==c.operator_identity and
              measured[1].shape==(4125,), 'Different chronological physical field, material operator or allowed basis')
        radius=2.;witnessed=set()
        for k in range(3):
            if c.allowed(measured[2]):return z,e,measured
            deadline()
            begin=monotonic();before=raw(z)
            finger,_,_,active=assemble_loaded(c.cp,z,c.theta,e,c.p.penalty,W,spring_stiffness=c.stiffness,guard=deadline)
            old=memory.latest
            ok=(old is not None and old[0]['owner']==memory.owner and
                (old[0]['linearization_x'],old[0]['source_control']) in eligible)
            # The matrix and the optional previous shell information enter only the
            # search metric. Neither alters the measured gradient or the G5 action.
            metric='positive allowed-coordinate diagonal plus absolute contact diagonal'
            diagonal=1.+np.abs(finger.diagonal())
            factor=None
            if ok:
                try:
                    factor=cho_factor(old[1]+.5*(finger+finger.T),lower=True,check_finite=True)
                    metric='accepted same-coordinate shell block plus current symmetric contact'
                except np.linalg.LinAlgError:
                    pass
            def inverse(residual):
                return cho_solve(factor,residual,check_finite=False) if factor is not None else residual/diagonal
            products=[]
            def action(v):
                started=monotonic()
                ans,checks=apply_source(stream,z,W,finger,v,deadline,witnessed)
                products.append(dict(tiles=len(stream.schedule),elapsed_s=monotonic()-started,checks=checks,
                                     input_sha256=raw(v),output_sha256=raw(ans)))
                return ans
            log=dict(kind='true G5 Hessian actions before current full tangent',step=k,operator=c.operator_identity,
                     x_sha256=before,d_sha256=raw(e),theta=c.theta,metric=metric,contact_set=active['active_set_sha256'],
                     saved_material_x=(old[0]['linearization_x'] if factor is not None else None),products=products,trials=[])
            try:
                delta,reason=truncated_step(measured[1],inverse,action,radius,2)
            except (ArithmeticError,np.linalg.LinAlgError) as err:
                log.update(fallback=str(err),elapsed_s=monotonic()-begin);emit(log);break
            slope=float(delta@measured[1]);log.update(linear_exit=reason,slope_Nmm=slope)
            if not np.isfinite(slope) or slope>=0:
                log.update(fallback='not a descent direction',elapsed_s=monotonic()-begin);emit(log);break
            accepted=False
            for scale in (1.,.5,.25):
                deadline();zz,ee=c.trial(z,e,scale*delta)
                try:E,g,obs=c.read(rule,zz,ee)
                except ValueError as err:
                    if str(err)!='Degenerate or nonfinite fine-rule field':raise
                    log['trials'].append(dict(scale=scale,degenerate=True));continue
                yes=bool(np.isfinite(E) and np.isfinite(g).all() and obs['proper_pose'] and obs['constraint_residual']<1e-7 and
                         E<=measured[0]+1e-4*scale*slope)
                log['trials'].append(dict(scale=scale,projected_inf=obs['projected_inf'],total_J=obs['total_potential_J'],accepted=yes))
                if yes:
                    z,e,measured=zz,ee,(E,g,obs);save_event(z,e,obs);accepted=True
                    if scale==1. and np.linalg.norm(delta)>.7*radius:radius=min(8.,1.5*radius)
                    elif scale<.5:radius*=.5
                    break
            log.update(accepted=accepted,elapsed_s=monotonic()-begin);emit(log)
            if not accepted:break
        if c.allowed(measured[2]):return z,e,measured
        return previous_current(c,rule,z,e,measured,save_event,emit,deadline)
    # previous_then_current imports the current solver inside its call; all original
    # candidate, pose, chronological and spectrum handling stays in the path driver.
    with patch.object(current_module,'correct',optional):
        return previous_then_current(control,fine,x,d,actual,keep,record,guard,memory,eligible)

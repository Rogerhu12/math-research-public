"""Use a few exact source-quadrature Hessian actions for a held-shell search direction."""
from time import monotonic

import numpy as np
from scipy.linalg import cho_factor, cho_solve

from contact_F15_30deg_fine_4f20805d import raw


def boundary_length(step, direction, radius):
    """Positive intersection of step + t*direction and the Euclidean trust sphere."""
    squared = float(direction @ direction)
    remaining = max(0., radius*radius - float(step @ step))
    cross = float(step @ direction)
    root = np.sqrt(cross*cross + squared*remaining)
    if cross >= 0. and root+cross > 0.:
        return remaining/(root+cross)
    return (root-cross)/squared


def truncated_step(gradient, inverse, action, radius, max_products):
    step = np.zeros_like(gradient)
    residual = -gradient.copy()
    preconditioned = inverse(residual)
    initial = float(residual @ preconditioned)
    if not np.isfinite(initial) or initial <= 0.:
        raise ArithmeticError('The search preconditioner is not positive in the measured direction')
    norm2 = initial
    direction = preconditioned.copy()
    status = 'product budget'
    for _ in range(max_products):
        product = action(direction)
        curvature = float(direction @ product)
        if not np.isfinite(curvature):
            raise ArithmeticError('Nonfinite source Hessian action')
        if curvature <= 0.:
            step += boundary_length(step,direction,radius)*direction
            status = 'nonpositive curvature in Krylov subspace'
            break
        length = norm2/curvature
        candidate = step + length*direction
        if np.linalg.norm(candidate) >= radius:
            step += boundary_length(step,direction,radius)*direction
            status = 'trust boundary'
            break
        step = candidate
        residual -= length*product
        preconditioned = inverse(residual)
        next_norm2 = float(residual @ preconditioned)
        if next_norm2 < 0. or not np.isfinite(next_norm2):
            raise ArithmeticError('Invalid preconditioned linear residual')
        if next_norm2 <= .04*initial:
            status = 'inexact linear solve'
            break
        direction = preconditioned + (next_norm2/norm2)*direction
        norm2 = next_norm2
    return step,status


def correct(folder,control,rule,x,d,current,keep,record,guard,cache_stats):
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_saved_secant_source_1245_4f20805d import bind,write
    from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

    W = control.W
    stream = rule.stream.stream
    if not (rule.name=='g5t512' and stream.rule['kind']=='source' and stream.rule['nt']==512 and
            stream.rule['order']==5 and stream.en is None and stream.size==len(x)==W.shape[0] and
            (W.shape,control.p.end,control.p.gap)==((1251,1245),'free','fixed') and
            current[2]['x_sha256']==raw(x) and current[2]['d_sha256']==raw(d) and
            current[2]['operator_identity']==control.operator_identity):
        raise ValueError('Different true source, retained state or held physical coordinates')

    H0 = control.shell._reference
    if H0.shape!=(len(x),len(x)) or not np.isfinite(H0).all():
        raise ValueError('The saved natural reference does not span the loaded displacement chart')
    natural = W.T @ (H0 @ W)
    pairs,radius = bind(folder,control,rule,x,d) or ([],2.)
    radius = min(8.,max(1.e-6,radius))
    checked = set()
    for iteration in range(10):
        guard()
        if control.allowed(current[2]): break
        hook_start = monotonic()
        fixed_x = raw(x)
        contact,_,_,activity = assemble_loaded(control.cp,x,control.theta,d,control.p.penalty,W,
                                              spring_stiffness=control.stiffness,guard=guard)
        prior = .5*(natural+natural.T+contact+contact.T)
        try:
            factor = cho_factor(prior,lower=True,check_finite=True)
            metric = 'saved projected natural reference plus current contact'
        except np.linalg.LinAlgError:
            diag = np.maximum(np.abs(prior.diagonal()),1.e-6)
            factor = None
            metric = 'positive diagonal of natural reference and current contact'

        def inverse(residual):
            q=residual.copy();weights=[]
            for step,change,rho in reversed(pairs):
                weight=rho*float(step@q);q-=weight*change;weights.append(weight)
            z=cho_solve(factor,q,check_finite=False) if factor is not None else q/diag
            for (step,change,rho),weight in zip(pairs,reversed(weights)):
                z+=step*(weight-rho*float(change@z))
            return z

        products=[]
        def action(vector):
            started=monotonic()
            physical=W@vector
            shell=np.zeros_like(x)
            witnesses=[]
            for i,(chart,side,q,weights) in enumerate(stream.schedule):
                guard()
                block,_=stream.explicit_block(i)
                value=block.hessian_action(x)(physical)
                if chart not in checked:
                    other=cartesian_tangent(block,x)@physical
                    error=float(np.linalg.norm(other-value))
                    relative=error/max(float(np.linalg.norm(value)),np.finfo(float).tiny)
                    if not np.isfinite(relative) or (relative>2.e-8 and error>1.e-11):
                        raise ArithmeticError('Source-block HVP disagrees with the Cartesian tangent')
                    witnesses.append(dict(tile=i,chart=chart,side=side,relative=relative,absolute=error))
                    checked.add(chart)
                shell+=value
            result=W.T@shell+contact@vector
            if not np.isfinite(result).all():raise ArithmeticError('Nonfinite projected source Hessian action')
            products.append(dict(tiles=len(stream.schedule),elapsed_s=monotonic()-started,
                                 input_sha256=raw(vector),output_sha256=raw(result),witnesses=witnesses))
            return result

        linear=dict(stage='true G5 truncated Newton',iteration=iteration,at_x=fixed_x,at_d=raw(d),
                    operator=control.operator_identity,metric=metric,secant_pairs=len(pairs),radius=radius,
                    active_set=activity['active_set_sha256'],products=products,trials=[])
        try:
            step,linear['linear_exit']=truncated_step(current[1],inverse,action,radius,3)
        except (ArithmeticError,np.linalg.LinAlgError) as err:
            linear['fallback']=str(err);record(linear);break
        slope=float(current[1]@step)
        linear['directional_derivative_Nmm']=slope
        if not np.isfinite(slope) or slope>=0.:
            linear['fallback']='direction failed the true gradient descent condition';record(linear);break
        accepted=False
        for scale in (1.,.5,.25,.125):
            guard()
            tx,td=control.trial(x,d,scale*step)
            try:trial=control.read(rule,tx,td)
            except ValueError as exc:
                if str(exc)!='Degenerate or nonfinite fine-rule field':raise
                linear['trials'].append(dict(scale=scale,degenerate=True));continue
            E,g,obs=trial
            ok=bool(np.isfinite(E) and np.isfinite(g).all() and obs['proper_pose'] and
                    obs['constraint_residual']<1.e-7 and E<=current[0]+1.e-4*scale*slope)
            linear['trials'].append(dict(scale=scale,accepted=ok,total_J=obs['total_potential_J'],
                                         projected_inf=obs['projected_inf']))
            if not ok:continue
            taken=scale*step; change=g-current[1];sy=float(taken@change)
            if sy>1.e-10*np.linalg.norm(taken)*np.linalg.norm(change):
                pairs=(pairs+[(taken.copy(),change.copy(),1./sy)])[-16:]
            if scale<.5:radius=max(1.e-6,.5*radius)
            elif scale==1. and np.linalg.norm(step)>.75*radius:radius=min(64.,1.5*radius)
            x,d,current=tx,td,trial
            write(folder,control,rule,x,d,pairs,radius)
            keep(x,d,obs)
            accepted=True
            break
        linear.update(accepted=accepted,elapsed_s=monotonic()-hook_start,next_x=raw(x),
                      mapped_tile_hits=cache_stats.get('mapped_hits',0))
        record(linear)
        if not accepted:break
    return x,d,current

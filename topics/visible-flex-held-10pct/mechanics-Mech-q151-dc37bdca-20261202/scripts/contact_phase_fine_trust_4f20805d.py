"""Correct the signed two-finger phase state using the full fine-rule energy and gradient at every trial."""
from time import monotonic

import numpy as np
from scipy.linalg import cho_factor, cho_solve, eigh

from contact_F15_30deg_fine_4f20805d import check, raw


def direction(matrix, gradient, radius):
    """A positive-definite shifted Newton system, with a trust radius in the signed allowed coordinates."""
    h=(matrix+matrix.T)*.5
    eye=np.eye(len(gradient))
    scale=max(1.,float(np.max(abs(h.diagonal()))))
    shift=0.
    try:
        fact=cho_factor(h,lower=True,check_finite=True)
    except np.linalg.LinAlgError:
        lowest=float(eigh(h,eigvals_only=True,subset_by_index=[0,0],check_finite=True)[0])
        shift=max(1.e-9*scale,-lowest+1.e-9*scale)
        fact=cho_factor(h+shift*eye,lower=True,check_finite=True)
    step=cho_solve(fact,-gradient,check_finite=True)
    if np.linalg.norm(step)>radius:
        # A secular shift controls the step without scaling all positive-curvature components equally.
        low=shift
        high=shift+max(float(np.linalg.norm(gradient))/radius,1.e-9*scale)
        for _ in range(32):
            trial=cho_solve(cho_factor(h+high*eye,lower=True,check_finite=False),-gradient,check_finite=False)
            if np.linalg.norm(trial)<=radius:break
            low=high;high=max(2.*high,high+1.e-9*scale)
        for _ in range(12):
            mid=.5*(low+high)
            v=cho_solve(cho_factor(h+mid*eye,lower=True,check_finite=False),-gradient,check_finite=False)
            if np.linalg.norm(v)>radius:
                low=mid
            else:
                high=mid;trial=v
        step=trial;shift=high
    check(np.isfinite(step).all() and float(step@gradient)<0.,'Expected a finite descent direction')
    return step,shift


def correct(control, fine, x, d, current, keep, record, guard):
    """Reuse a material matrix only for directions. Rebuild contact for every accepted state."""
    from contact_loaded_tangent_4f20805d import assemble_loaded
    W=control.W;n=W.shape[1]
    check(len(current[1])==n+2==839 and control.soft,'Expected the two-spring phase tangent')
    x=x.copy();d=d.copy()
    radius=2.; material=None;age=0;bad=0
    for it in range(200):
        guard()
        if control.allowed(current[2]):return x,d,current
        t=monotonic()
        if material is None or age>=6:
            material,cal=fine.stream.tangent(x,W)
            check(material.shape==(n,n) and np.isfinite(material).all(),'Invalid fine material tangent')
            age=0;linearization=raw(x)
            record(dict(kind='fresh_material_tangent',iteration=it,x_sha256=linearization,
                        full_shell_HVP_check=cal,elapsed_s=monotonic()-t))
        hc,_,_,meta=assemble_loaded(control.cp,x,control.theta,d,control.p.penalty,W,
                   spring_stiffness=control.stiffness,guard=guard)
        hc[:n,:n]+=material
        st,shift=direction(hc,current[1],radius)
        slope=float(st@current[1])
        event=dict(kind='fine_direction',iteration=it,x_sha256=raw(x),d_sha256=raw(d),
                   material_linearization=linearization,material_age=age,
                   pad_active_set=meta['active_set_sha256'],radius=radius,shift=shift,
                   gradient_inf=current[2]['projected_inf'],energy_before_J=current[0]/1000.,
                   slope_Nmm=slope,trials=[])
        accepted=False
        for k in range(13):
            guard();alpha=2.**(-k);v=st*alpha
            tx,td=control.trial(x,d,v)
            try:
                trial=control.read(fine,tx,td)
            except ValueError as exc:
                if str(exc)!='Degenerate or nonfinite fine-rule field':raise
                event['trials'].append(dict(alpha=alpha,degenerate=True));continue
            E,g,o=trial
            ok=bool(o['proper_pose'] and o['constraint_residual']<1.e-7 and
                    np.isfinite(E) and np.isfinite(g).all() and E<=current[0]+1.e-4*alpha*slope)
            event['trials'].append(dict(alpha=alpha,energy_J=E/1000.,gradient_inf=o['projected_inf'],
                 constraint=o['constraint_residual'],proper_pose=o['proper_pose'],accepted=ok))
            if not ok:continue
            predicted=-float(alpha*slope+.5*v@(hc@v))
            rho=float((current[0]-E)/predicted) if predicted>0. else None
            event.update(accepted=True,accepted_step_norm=float(np.linalg.norm(v)),gain_ratio=rho,
                         actual_delta_J=(E-current[0])/1000.,x_after=raw(tx),d_after=raw(td))
            # Publish signed physical state before diagnostics; a timeout preserves the last true G5 point.
            x,d,current=tx,td,trial;keep(x,d,o)
            age+=1;bad=0;accepted=True
            if alpha<.5 or rho is None or rho<.15:
                radius=max(1.e-8,.5*radius);material=None
            elif rho>.7 and alpha==1. and np.linalg.norm(v)>.65*radius:
                radius=min(100.,2.*radius)
            break
        if not accepted:
            event['accepted']=False;bad+=1
            radius=max(1.e-9,radius*.2)
            if age>0:material=None
        event['elapsed_s']=monotonic()-t;record(event)
        if bad>=4:return x,d,current
    return x,d,current

"""Retain up to sixteen accepted G5 secant pairs for this 1043-coordinate soft hand."""
from time import monotonic
import numpy as np
from scipy.linalg import cho_solve
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_saved_secant_source_1245_4f20805d import bind,write,state_path
from contact_H020_true_radial_gradient_descent_4f20805d import metric,two_loop


def correct(folder,control,fine,x,d,current,keep,record,guard):
    from contact_held_actual_fine_direction_4f20805d import correct as current_tangent
    check(len(current[1])==1043 and control.soft,'Different gradient-first control')
    x=x.copy();d=d.copy();cf=None;refreshed=False
    pairs,radius=bind(folder,control,fine,x,d) or ([],4.)
    if not state_path(folder,x,d).exists():
        write(folder,control,fine,x,d,pairs,radius)
    # A fallback uses only the latest accepted physical state. Its gradient and all spring coupling remain live.
    start=monotonic();recent=[];stalls=0
    for i in range(4096):
        guard()
        if control.allowed(current[2]):return x,d,current
        if cf is None:cf=metric(control,x,d,record,guard)
        g=current[1];step=two_loop(g,pairs,cf);slope=float(g@step)
        if not np.isfinite(slope) or slope>=0:
            pairs=[];step=-cho_solve(cf,g,check_finite=False);slope=float(g@step)
        check(np.isfinite(step).all() and slope<0,'No descending preconditioned direction')
        norm=float(np.linalg.norm(step))
        if norm>radius:
            step*=radius/norm;slope=float(g@step)
        event=dict(kind='G5_lbfgs',iteration=i,owner_x=raw(x),owner_d=raw(d),energy_before_J=current[0]/1000.,
                   residual_before=float(np.max(abs(g))),secants=len(pairs),radius=radius,slope_Nmm=slope,trials=[])
        for ls in range(16):
            guard();alpha=2.**(-ls);s=alpha*step;tx,td=control.trial(x,d,s)
            try:next_state=control.read(fine,tx,td)
            except ValueError as ex:
                if str(ex)!='Degenerate or nonfinite fine-rule field':raise
                event['trials'].append(dict(alpha=alpha,degenerate=True));continue
            E,ng,ob=next_state
            ok=bool(np.isfinite(E) and np.isfinite(ng).all() and ob['proper_pose'] and ob['constraint_residual']<1.e-7 and
                    E<=current[0]+1.e-4*alpha*slope)
            event['trials'].append(dict(alpha=alpha,energy_J=E/1000.,residual_inf=ob['projected_inf'],accepted=ok))
            if not ok:continue
            y=ng-g;sy=float(s@y)
            if sy>1.e-12*np.linalg.norm(s)*np.linalg.norm(y) and np.isfinite(sy):
                pairs.append((s.copy(),y.copy(),1./sy));pairs=pairs[-16:]
            drop=current[0]-E;current=next_state;x,d=tx,td
            if ls==0 and norm>=.8*radius:radius=min(100.,2.*radius)
            elif ls>3:radius=max(1.e-6,radius*.5)
            bank=write(folder,control,fine,x,d,pairs,radius)
            keep(x,d,ob)
            for old in folder.glob('optimizer_*.npz'):
                if old!=bank:old.unlink(missing_ok=True)
            recent.append((float(np.linalg.norm(ng)),float(drop)));recent=recent[-32:]
            event.update(accepted_x=raw(x),accepted_d=raw(d),gain_Nmm=drop,curvature=sy)
            refreshed=False
            break
        else:
            event['line_search_failed']=True;record(event)
            if refreshed:break
            cf=None;pairs=[];refreshed=True;radius=max(1.e-6,radius*.25);continue
        record(event)
        if len(recent)==32:
            grad=np.asarray([v[0] for v in recent]);drop=sum(v[1] for v in recent)
            # These checks only choose a search direction. They never declare equilibrium or stability.
            poor=(np.min(grad[16:])>=.95*np.min(grad[:16]) and drop<=1.e-7*max(1.,abs(current[0])))
            if poor:
                stalls+=1;recent=[];cf=None;pairs=[]
                if stalls>=2:break
            elif np.min(grad[16:])<.9*np.min(grad[:16]):
                stalls=0
    guard()
    if control.allowed(current[2]):return x,d,current
    record(dict(kind='sluggish_or_failed_descent_switch_to_current_material_tangent',x=raw(x),d=raw(d),
                residual_inf=current[2]['projected_inf'],minutes=(monotonic()-start)/60.))
    def keep_tangent(xx,dd,observed):
        bank=write(folder,control,fine,xx,dd,[],4.)
        keep(xx,dd,observed)
        for old in folder.glob('optimizer_*.npz'):
            if old!=bank:old.unlink(missing_ok=True)
    return current_tangent(control,fine,x,d,current,keep_tangent,record,guard)

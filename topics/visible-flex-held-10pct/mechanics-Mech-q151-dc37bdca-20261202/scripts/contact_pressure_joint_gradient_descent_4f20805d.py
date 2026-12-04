"""Descend on the measured shell and both actual hands with retained pressure and material-phase coordinates."""
from time import monotonic
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_loaded_tangent_4f20805d import assemble_loaded


def metric(control,x,d,record,guard):
    W=control.W;H0=control.shell._reference
    n=W.shape[1]
    check((W.shape,bool(control.soft)) in (((2439,2433),True),((3015,3009),True),((4203,4197),False)) and
          H0.shape==(W.shape[0],W.shape[0]) and control.p.end=='free',
          'Incorrect retained pressure, direct material or real finger coordinates')
    start=monotonic()
    H,_,_,info=assemble_loaded(control.cp,x,control.theta,d,control.p.penalty,W,
                              spring_stiffness=control.stiffness,guard=guard)
    H[:n,:n]+=W.T@(H0@W)
    H=(H+H.T)*.5
    size=n+2*int(control.soft)
    check(H.shape==(size,size) and np.isfinite(H).all(),'Nonfinite directional preconditioner')
    scale=max(1.,float(np.max(abs(np.diag(H)))))
    for shift in (0.,scale*1.e-12,scale*1.e-9,scale*1.e-6,scale*1.e-3,scale,2*np.linalg.norm(H,ord=np.inf)):
        try:
            cf=cho_factor(H+shift*np.eye(len(H)),lower=True,check_finite=False)
            record(dict(kind='direction_metric',source='signed Koiter metric plus current hand and its actual spring coordinates',
                        x=raw(x),d=raw(d),active_set=info['active_set_sha256'],shift=float(shift),seconds=monotonic()-start))
            return cf
        except np.linalg.LinAlgError:continue
    raise ArithmeticError('Unable to factor the finite descent preconditioner')


def two_loop(g,pairs,cf):
    q=g.copy();alphas=[]
    for s,y,rho in reversed(pairs):
        alpha=rho*float(s@q);alphas.append(alpha);q-=alpha*y
    r=cho_solve(cf,q,check_finite=False)
    for (s,y,rho),alpha in zip(pairs,reversed(alphas)):
        r+=s*(alpha-rho*float(y@r))
    return -r


def correct(control,fine,x,d,current,keep,record,guard):
    check(len(current[1])==control.W.shape[1]+2*int(control.soft) and control.shell.size==control.W.shape[0],
          'Incorrect complete force or physical shell coordinates')
    x=x.copy();d=d.copy();pairs=[];cf=None;refreshed=False
    # A fallback uses only the latest accepted physical state. Its gradient and all spring coupling remain live.
    start=monotonic();recent=[];radius=4.;stalls=0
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
            keep(x,d,ob)
            if ls==0 and norm>=.8*radius:radius=min(100.,2.*radius)
            elif ls>3:radius=max(1.e-6,radius*.5)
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
    return x,d,current

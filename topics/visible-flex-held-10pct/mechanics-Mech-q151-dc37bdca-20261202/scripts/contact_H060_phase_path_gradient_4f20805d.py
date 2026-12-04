"""Descent on the actual held G5 potential using the active normal-gap Jacobian for search directions."""
from time import monotonic
import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.sparse.linalg import LinearOperator, cg
from contact_F15_30deg_fine_4f20805d import check, raw
from contact_loaded_tangent_4f20805d import visit


def precondition(control, x, d, emit, guard):
    """Use I+J.T J in the signed allowed coordinates. Only the positive normal term enters this search metric."""
    W = control.W
    check(W.shape == (4131,4125) and not control.soft and not np.any(d), 'Different fixed/free H060 phase chart')
    started = monotonic()
    rows = []
    projected = np.zeros(W.shape[1])
    def collect(band,r,u,factor,take,finger,p,q,n,jac,offset,direction,distance,gap,kw,axis,near):
        active = np.flatnonzero((gap > 0) & (kw > 0))
        check(np.all(kw >= 0), 'Negative reference contact weight')
        if not len(active):
            return
        ids = take[active]
        s = direction[active]
        normal = n[active]
        eta = (offset[active]/jac[active])[:,None]*(s-normal*np.sum(s*normal,axis=1)[:,None])
        local = [s,np.cross(q[active],eta),np.cross(eta,p[active])]
        physical = np.zeros((len(ids),band.size))
        regular = physical[:,:band.nbase].reshape(len(ids),band.nbase//3,3)
        for j,vec in enumerate(local):
            regular += factor[j][ids].reshape(len(ids),-1,1)*vec[:,None,:]
            physical[:,band.nbase:] += np.einsum('at,atk->ak',vec,band.extra[j][r[ids],u[ids]],optimize=True)
        allowed = physical @ W
        projected[:] -= (kw[active]*gap[active]) @ allowed
        rows.append(np.sqrt(kw[active])[:,None]*allowed)
    _, meta = visit(control.cp,x,control.theta,d,control.p.penalty,0.,collect,chunk=32,guard=guard)
    _, physical_gradient, _, _, _ = control.cp.value(x,control.theta,d,control.p.penalty)
    actual = W.T @ physical_gradient
    difference = np.linalg.norm(projected-actual)
    # A failed optional preconditioner leaves the full solve available.
    ok = np.isfinite(difference) and difference <= 1.e-8+1.e-7*np.linalg.norm(actual)
    U = np.concatenate(rows) if rows and ok else np.empty((0,len(actual)))
    identity = dict(kind='search_metric',x=raw(x),d=raw(d),active=meta['active_set_sha256'],
            actual_nodes=meta['active_material_nodes'],positive_rows=len(U),projected_gradient_error=float(difference),
            source_gradient_l2=float(np.linalg.norm(actual)),calibrated=bool(ok))
    if not len(U):
        inverse = lambda v: v.copy()
        method = 'identity'
    elif len(U)<=1024:
        factor = cho_factor(np.eye(len(U))+U@U.T,lower=True,check_finite=False)
        def inverse(v):
            return v-U.T@cho_solve(factor,U@v,check_finite=False)
        method='Woodbury normal-gap rows'
    else:
        diagonal=1.+np.sum(U*U,axis=0)
        operator=LinearOperator((len(actual),len(actual)),matvec=lambda v:v+U.T@(U@v),dtype=float)
        left=LinearOperator(operator.shape,matvec=lambda v:v/diagonal,dtype=float)
        def inverse(v):
            z,status=cg(operator,v,M=left,rtol=1.e-4,atol=0.,maxiter=60)
            return z if status==0 and float(z@v)>0 else v/diagonal
        method='iterated normal-gap rows'
    emit(dict(identity,method=method,seconds=monotonic()-started))
    return inverse


def correct(control,fine,x,d,current,keep,emit,guard):
    """Check the current G5 energy, complete gradient and hand constraints for every accepted step."""
    from contact_H060_phase_path_current_tangent_4f20805d import correct as full_tangent
    pairs=[];inverse=None;radius=2.;stalled=0;window=[]
    for it in range(512):
        guard()
        if control.allowed(current[2]):return x,d,current
        if inverse is None:inverse=precondition(control,x,d,emit,guard)
        g=current[1];q=g.copy();alphas=[]
        for step,y,rho in reversed(pairs):
            alpha=rho*float(step@q);alphas.append(alpha);q-=alpha*y
        z=inverse(q)
        for (step,y,rho),alpha in zip(pairs,reversed(alphas)):
            z+=step*(alpha-rho*float(y@z))
        step=-z;slope=float(step@g)
        if not np.isfinite(slope) or slope>=0:
            pairs=[];step=-g.copy();slope=-float(g@g)
        norm=float(np.linalg.norm(step))
        if norm>radius:
            step*=radius/norm;slope=float(step@g)
        event=dict(kind='current_G5_limited_memory_descent',iteration=it,start=raw(x),before_J=current[0]/1000.,
                   before_residual=current[2]['projected_inf'],secants=len(pairs),trials=[])
        accepted=False
        for ls in range(14):
            guard();alpha=2.**(-ls);move=alpha*step;tx,td=control.trial(x,d,move)
            try:trial=control.read(fine,tx,td)
            except ValueError as exc:
                if str(exc)!='Degenerate or nonfinite fine-rule field':raise
                event['trials'].append(dict(alpha=alpha,degenerate=True));continue
            E,ng,obs=trial
            ok=bool(np.isfinite(E) and np.isfinite(ng).all() and obs['proper_pose'] and obs['constraint_residual']<1.e-7
                    and E<=current[0]+1.e-4*alpha*slope)
            event['trials'].append(dict(alpha=alpha,energy_J=E/1000.,residual=obs['projected_inf'],accepted=ok))
            if not ok:continue
            y=ng-g;sy=float(move@y)
            if sy>1.e-12*np.linalg.norm(move)*np.linalg.norm(y):
                pairs.append((move.copy(),y.copy(),1./sy));pairs=pairs[-20:]
            improvement=current[0]-E;x,d,current=tx,td,trial;keep(x,d,obs)
            window.append((float(np.linalg.norm(ng)),float(improvement)))
            if ls==0 and norm>.8*radius:radius=min(60.,2*radius)
            elif ls>3:radius=max(1.e-8,.5*radius)
            accepted=True
            break
        emit(event)
        if not accepted:
            stalled+=1
        elif len(window)>=32:
            early=min(v[0] for v in window[:16]);late=min(v[0] for v in window[16:])
            poor=(late>=.95*early and sum(v[1] for v in window)<=1.e-7*max(1.,abs(current[0])))
            if not poor:
                window=[];stalled=0;continue
            stalled+=1
        else:continue
        window=[];pairs=[];inverse=None
        if stalled>=2:break
    if control.allowed(current[2]):return x,d,current
    emit(dict(kind='actual_G5_stagnation_current_tangent',x=raw(x),d=raw(d),residual=current[2]['projected_inf']))
    return full_tangent(control,fine,x,d,current,keep,emit,guard)

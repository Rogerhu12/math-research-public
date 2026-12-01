"""Minimise the original frozen annulus residual along one Newton line inside its sampled positive domain."""
import math

import numpy as np
from scipy.optimize import brentq
from annulus_lobatto import assemble, interpolated


def maximum(a):
    return float(np.max(np.abs(a)))


def limit_step(D, B, C, bound, floor):
    """D(lambda)-floor = (D-floor)+B*lambda-C*lambda^2 with C nonnegative."""
    slack = D-floor
    if np.any(slack <= 0) or not np.isfinite([slack.min(),slack.max(),B.min(),B.max(),C.max()]).all():
        raise FloatingPointError('Current physical sample is outside the required domain')
    mask = slack+bound*(B-bound*C) <= 0
    if not np.any(mask):
        return bound
    a, b, c = C[mask], B[mask], slack[mask]
    roots = np.empty_like(c)
    linear = a == 0.
    if np.any(linear):
        if not np.all(b[linear] < 0.):
            raise FloatingPointError('Inconsistent linear metric-domain crossing')
        roots[linear] = -c[linear]/b[linear]
    for use_small in (True,False):
        idx = (~linear) & ((b < 0) == use_small)
        if np.any(idx):
            av,bv,cv = a[idx],b[idx],c[idx]
            radical = np.hypot(bv,2*np.sqrt(av)*np.sqrt(cv))
            roots[idx] = 2*cv/(radical-bv) if use_small else (radical+bv)/(2*av)
    if not np.isfinite(roots).all() or np.any(roots<=0.):
        raise FloatingPointError('Nonpositive or nonfinite metric-domain right endpoint')
    return min(bound,float(roots.min()))


def terms(model, t, Y, V, dY, dV, right, floor):
    """Return Jd, Q(d), and the physical D-positive right endpoint at these collocation samples."""
    m = model.M
    L = np.empty_like(Y)
    Q = np.zeros_like(Y)
    limit = right
    for a in range(0,len(t),32):
        s = slice(a,min(a+32,len(t)))
        _,w,A = model.background(t[s])
        w2,A = w[:,None]**2,A[:,None]
        E = 1+w2
        p = Y[s,m:]@model.co
        u = Y[s,:m]@model.dt[1:]
        v = Y[s,:m]@model.dtt[1:]
        b = Y[s,m:]@model.dt-u
        px = V[s,m:]@model.co
        dp = dY[s,m:]@model.co
        du = dY[s,:m]@model.dt[1:]
        dv = dY[s,:m]@model.dtt[1:]
        db = dY[s,m:]@model.dt-du
        dpx = dV[s,m:]@model.co
        S = 1+p+E*v
        L[s,:m] = dV[s,:m]+(1+A)*dY[s,:m]-dY[s,m+1:]
        L[s,m:] = ((dp+E*dv)*px + S*dpx +
                   A*((2+2*p+v)*dp+(1+p)*dv+2*w2*u*du)-2*E*b*db)@model.project.T
        Q[s,m:] = ((dp+E*dv)*dpx + A*(dp*dp+dp*dv+w2*du*du)-E*db*db)@model.project.T
        D = 1-w2*(u*u+(1+p)**2/E)
        linear = 2*w2*(u*du+(1+p)*dp/E)
        quadratic = w2*(du*du+dp*dp/E)
        limit = limit_step(D,linear,quadratic,limit,floor)
    return L,Q,limit


def separating_points(a,b,c,right):
    """Real turning points of a cubic, from the stable quadratic roots of its derivative."""
    if a == 0.:
        roots = [] if b == 0. else [-c/b]
    else:
        disc = b*b-4*a*c
        if disc < 0.:
            roots = []
        elif disc == 0.:
            roots = [-b/(2*a)]
        else:
            q = -.5*(b+math.copysign(math.sqrt(disc),b))
            roots = [q/a,c/q]
    return sorted({0.,right,*(x for x in roots if 0.<x<right)})


def all_candidates(r,L,Q,right):
    """Return endpoints and every interior local minimum candidate of the squared original residual."""
    size = max(maximum(r),maximum(L),maximum(Q))
    if size == 0.:
        return [0.,right]
    a,b,c = [np.asarray(v/size,dtype=np.longdouble) for v in (r,-L,Q)]
    # Half the derivative of ||a+b*l+c*l^2||^2.
    raw = np.array([a@b, b@b+2*(a@c), 3*(b@c),2*(c@c)],dtype=np.longdouble)
    norm = np.max(np.abs(raw))
    if norm == 0.:
        return [0.,right]
    co = raw/norm
    v0,v1,v2,v3 = map(float,co)
    points = separating_points(3*v3,2*v2,v1,right)
    def derivative(x):
        x = np.longdouble(x)
        return float(((co[3]*x+co[2])*x+co[1])*x+co[0])
    # Turning points are retained as candidates as well, including nearly multiple roots.
    candidates = set(points)
    for l,h in zip(points[:-1],points[1:]):
        f,g = derivative(l),derivative(h)
        if (f < 0 < g) or (g < 0 < f):
            candidates.add(brentq(derivative,l,h,xtol=5e-324,rtol=1e-15,maxiter=256))
    return sorted(candidates)


def quartic_step(model,t,state,direction,scale,*,residual_offset=None,cap=1.,domain_floor=0.):
    """X-lambda*d, returning a directly validated decrease or None, with diagnostic receipt.

    Requires affine model.bc and the original undivided fixed-metric q151 Lobatto residual.
    Excludes strict D-boundary roots numerically and checks every chosen trial by actual assemble.
    A supplied offset is constant throughout the current residual homotopy level.
    """
    if not (0 < cap <= 1 and domain_floor >= 0 and np.isfinite(domain_floor)):
        raise ValueError('Invalid domain floor or Newton segment')
    state,direction = np.asarray(state),np.asarray(direction)
    if state.shape != direction.shape or not np.isfinite(direction).all():
        raise ValueError('Invalid full nodal direction')
    F,D0 = assemble(model,t,state,scale)
    off = 0. if residual_offset is None else np.asarray(residual_offset).reshape(F.shape)
    r = F-off
    if not np.isfinite(r).all() or D0 <= domain_floor:
        raise ValueError('Infeasible or nonfinite original center')
    y,v = np.split(state,2,axis=1)
    dy,dv = np.split(direction,2,axis=1)
    h = np.diff(t)
    tmid = (t[:-1]+t[1:])/2
    ym,vm = interpolated(y,v,h,.5)
    dym,dvm = interpolated(dy,dv,h,.5)
    Ln,Qn,right = terms(model,t,y,v,dy,dv,cap,domain_floor)
    Lm,Qm,right = terms(model,tmid,ym,vm,dym,dvm,right,domain_floor)
    left,last = model.bc_jac(y[0],y[-1])
    bc = left@dy[0]+last@dy[-1]
    L = np.c_[Ln,np.vstack((Lm,bc))].ravel()
    Q = np.c_[Qn,np.vstack((Qm,np.zeros_like(bc)))].ravel()
    if not np.isfinite(L).all() or not np.isfinite(Q).all():
        raise FloatingPointError('Nonfinite linear or quadratic original coefficient')
    # D=domain_floor is an open boundary. A small explicit interior margin yields a compact feasible segment.
    bound = right
    if bound < cap:
        bound *= 1-1e-10
    elif right == cap:
        _,end_domain = assemble(model,t,state-cap*direction,scale)
        if not end_domain > domain_floor:
            bound *= 1-1e-10
    scale_res = max(maximum(r),maximum(L),maximum(Q),np.finfo(float).tiny)
    before = float(np.dot(r/scale_res,r/scale_res))
    info = dict(requested_cap=cap,domain_floor=domain_floor,center_domain=D0,quadratic_domain_endpoint=right,
                feasible_cap=bound,scale=scale_res,initial_scaled_squared_norm=before,
                original_direction_residual=maximum(L-r),candidates=[])
    if bound <= 0 or before == 0.:
        return None,info
    best = before
    chosen = None
    for l in all_candidates(r,L,Q,bound):
        if l == 0.:
            continue
        test = state-l*direction
        val,dom = assemble(model,t,test,scale)
        actual = val-off
        predicted = r-l*L+(l*l)*Q
        difference = maximum(actual-predicted)
        denom = max(1.,maximum(r),l*maximum(L),l*l*maximum(Q),maximum(val),
                    maximum(F),maximum(np.asarray(off)) if np.ndim(off) else 0.)
        if not np.isfinite(difference) or difference > 2e-9*denom:
            raise ArithmeticError('Original residual failed the frozen quadratic identity')
        score = float(np.dot(actual/scale_res,actual/scale_res))
        info['candidates'].append(dict(step=float(l),scaled_squared_norm=score,domain=dom,
                                       original_norm=maximum(actual),quadratic_replay_error=difference))
        if dom>domain_floor and score<best:
            best = score
            chosen = test
            info.update(step=float(l),new_original_norm=maximum(actual),new_domain=dom,
                        new_scaled_squared_norm=score)
    return chosen,info

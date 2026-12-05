"""Small active-row spatial minimax solver on the fixed R1324 metric and material."""
import importlib

import numpy as np
from scipy.ndimage import maximum_filter
from scipy.optimize import minimize

flat = importlib.import_module('199e704e_normal_flat_target')
v = flat.v


def maxima(field, limit, count, mask):
    scalar = np.where(mask, field, -np.inf)
    ij = np.flatnonzero((scalar >= maximum_filter(scalar, size=(5, 5), mode='nearest')) & (scalar > limit))
    if len(ij) > count:
        ij = ij[np.argsort(scalar.ravel()[ij], kind='stable')[-count:]]
    return ij


def add_cuts(points, tensor, family, factor, cuts):
    """Record a Rayleigh direction at each violated station; retain earlier directions."""
    if not len(points):
        return
    vals, dirs = np.linalg.eigh(tensor)
    for k, idx in enumerate(points):
        branch = int(np.argmax(abs(vals[k]))) if family == 'gram' else 0
        # Sign orients the derivative of an absolute eigenvalue, or a lower curvature wall.
        sign = float(np.sign(vals[k, branch])) if family == 'gram' else -1.
        d = dirs[k, :, branch]
        if d[np.argmax(abs(d))] < 0:
            d = -d
        key = (family, int(idx), factor, sign, *np.round(d, 5))
        cuts[key] = (family, int(idx), factor, sign, d.copy())


def simplex_model(cuts, x, w, t, u, basis, peak, trust):
    sites = np.unique([c[1] for c in cuts.values()])
    i, j = np.unravel_index(sites, w.shape[:2])
    I, B, di, db, dr = v.jacobian(x[:,i,j], w[i,j], basis.cardinal(t,u,i,j))
    di = np.stack([q[:,basis.indices].toarray() for q in di], axis=1) * trust
    db = np.stack([q[:,basis.indices].toarray() for q in db], axis=1) * trust
    dr = dr[:,basis.indices].toarray() * trust
    metric, offsets, geom, margins = [], [], [], []
    for family, site, factor, sign, direction in cuts.values():
        k = np.searchsorted(sites, site)
        if family == 'radius':
            row = dr[k]
            margin = v.RWALL**2 - np.dot(x[0,i[k],j[k]], x[0,i[k],j[k]])
        else:
            a, b = direction
            weights = np.array([a*a,2*a*b,b*b])
            if family == 'gram':
                metric.append(sign*(weights@di[k]) / peak)
                offsets.append(sign*(direction@(I[k]-np.eye(2))@direction) / peak)
                continue
            row = -(weights@(v.KWALL*di[k] + factor*db[k]))
            margin = direction@(v.KWALL*I[k]+factor*B[k])@direction
        scale = max(np.linalg.norm(row), abs(margin), 1e-12)
        geom.append(row/scale)
        margins.append(margin/scale)
    G = np.asarray(metric)
    H = np.vstack([G, *geom])
    h = np.r_[offsets, -np.asarray(margins)]
    # Eliminate all physical coefficients. Only the metric multipliers sum to one.
    # The other nonnegative multipliers impose linear curvature and radius walls.
    lam = max(.025, .08*np.max(np.sum(G*G,axis=1)))
    D = H@H.T / lam
    m = len(G)
    one = np.r_[np.ones(m),np.zeros(len(geom))]
    start = np.zeros(len(h))
    start[np.argmax(offsets)] = 1.
    def objective(z):
        return .5*z@D@z - h@z, D@z-h
    res = minimize(objective,start,jac=True,method='SLSQP',bounds=[(0.,None)]*len(h),
                   constraints=[dict(type='eq',fun=lambda z:one@z-1.,jac=lambda z:one)],
                   options=dict(ftol=1e-11,maxiter=300))
    if not res.success:
        raise ArithmeticError(('small dual solver',res.message))
    dz = -H.T@res.x/lam
    dz /= max(1.,max(abs(dz)))
    out = np.zeros(basis.size)
    out[basis.indices] = trust*dz
    return out, float(max(np.asarray(offsets)+G@dz)*peak), int(np.sum(res.x>1e-8))


def step(t,u,X,W,basis,trust,power,waves):
    modes = len(basis.indices)
    mask = np.broadcast_to(((t>=basis.active_min)&(t<=basis.active_max))[:,None],W.shape[:2])
    ev,cur,rad = v.Frame.values(X,W)
    E = np.max(abs(ev),axis=0)
    peak = float(E.max())
    cuts = {}
    delta = np.zeros(basis.size)
    pred = peak
    for wave in range(waves):
        trial = X+basis.jets(t,u,delta) if wave else X
        ev,cur,rad = v.Frame.values(trial,W)
        E = np.max(abs(ev),axis=0)
        for family, xfield, limit, count in [('gram',E,(.90*peak if wave==0 else pred+2e-8),25 if wave==0 else 10),
                                             ('curv',cur,(3.88 if wave==0 else v.KWALL+2e-8),12 if wave==0 else 6),
                                             ('radius',rad,(v.RWALL-2e-5 if wave==0 else v.RWALL+1e-9),6)]:
            points = maxima(xfield,limit,count,mask)
            if not len(points):
                continue
            i,j = np.unravel_index(points,E.shape)
            if family == 'radius':
                for p in points:cuts[('radius',int(p))] = ('radius',int(p),0.,0.,None)
                continue
            I,B,*_ = v.local_matrices(trial[:,i,j],W[i,j])
            if family == 'gram':
                add_cuts(points,I-np.eye(2),family,1.,cuts)
            else:
                for sign in (-1.,1.):
                    tensor = v.KWALL*I + sign*B
                    small = np.linalg.eigvalsh(tensor)[:,0] < (.025 if wave==0 else 2e-7)
                    add_cuts(points[small],tensor[small],family,sign,cuts)
        if not any(z[0]=='gram' for z in cuts.values()):
            raise ArithmeticError('peak is outside the spatial search support')
        delta,pred,support = simplex_model(cuts,X,W,t,u,basis,peak,trust)
        er,kr,rr = v.Frame.values(X+basis.jets(t,u,delta),W)
        v.report('small_spatial_dual',wave=wave,rows=len(cuts),columns=modes,multipliers=support,
                 old=peak,model=pred,true=float(np.max(abs(er))),curvature=float(kr.max()),radius=float(rr.max()))
        if np.max(abs(er))<=pred+2e-8 and kr.max()<=v.KWALL+2e-8 and rr.max()<=v.RWALL+1e-9:
            break
    return delta


if __name__ == '__main__':
    flat.main(step)

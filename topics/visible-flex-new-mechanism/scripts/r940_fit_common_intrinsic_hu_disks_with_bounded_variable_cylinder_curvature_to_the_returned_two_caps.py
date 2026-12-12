"""Fit nonplanar, exactly flat-metric disk cores to the returned Hu construction."""
import json
from pathlib import Path
import sys

import numpy as np

import r940_fit_common_affine_material_disk_cores_to_both_real_hu_shapes_and_remeasure_the_whole_perturbed_initial_metric as plane

avg, reg = plane.avg, plane.reg
node, weight = np.polynomial.legendre.leggauss(32)
node, weight = (node + 1) / 2, weight / 2


def restore(c, folder, make):
    original, orbit, base = plane.restore(c, folder, make)
    reports = list(folder.rglob('common-affine-cores-on-the-conditioned-hu-worlds-and-their-actual-initial-metrics.json'))
    if len(reports) != 1:
        raise ArithmeticError(('expected one saved plane fit', reports))
    data = json.loads(reports[0].read_text())
    ready = [a for a in data['independent'] if a['sections'] and a['sections'][0]['t'] == 0 and a['sections'][-1]['t'] == 1]
    if not ready:
        raise ArithmeticError('no full time plane candidate')
    def prices(a):
        g, f, d = (max(z[k] for z in a['sections']) for k in ('gram', 'focal', 'ordinary'))
        return max(g, f - 1, d - 1), g + .01 * (f + d)
    best = min(ready, key=prices)
    disks = data['disks']
    def physical(r, nu, density, t):
        z = original(r, nu, density, t)
        w = z.copy()
        cart = avg.repair.cartesian(r, nu)
        for site, gain in zip(disks, best['coefficients']):
            if gain:
                ix, v = plane.patch(z, r, nu, cart, site)
                w[:, ix] += gain * v
        return w
    return physical, orbit, best, disks


def local(z, r, nu, cart, site, direction):
    radius, h = site['radius'], site['width']
    a = round(nu * site['angular_fraction'])
    if abs(a - nu * site['angular_fraction']) > 1.e-8:
        raise ArithmeticError('missing actual center meridian')
    j = int(avg.true_indices(r, np.array([radius]))[0]) * nu + a % nu
    H = np.asarray(site['H'])
    p = cart[0] - site['center']
    ix = np.flatnonzero(np.sum(p*p, axis=1) < h*h)
    T = plane.frame(z, j, r, nu)
    Q = np.linalg.solve(plane.root(T@T.T), T)
    d = np.array([np.cos(direction), np.sin(direction)])
    e = d @ Q
    n = np.cross(Q[0], Q[1])
    row = plane.root(H) @ d
    mat = cart[:, ix]
    V = mat @ row
    V[0] = p[ix] @ row
    cap = 1.34999 - h*np.sqrt(np.trace(H))
    center = z[0, j] * min(1., cap / max(1.e-30, np.linalg.norm(z[0, j])))
    span = h*np.linalg.norm(row)
    if span<=0 or cap<=0:raise ArithmeticError('positive span and initial radius budget required')
    return ix, V, e, n, center, span


def fit_profile(z, r, nu, cart, site, direction, tube):
    ix, V, e, n, center, span = local(z, r, nu, cart, site, direction)
    v = V[0]
    # Fit normal heights and both polar slopes to a single shared curvature field.
    # The protected peak curvature is imposed on the two endpoint values.
    uv = np.linalg.norm(cart[0, ix] - site['center'], axis=1) / site['width']
    scale = (1 - uv*uv)**2
    rrow = np.repeat(r, nu)[ix]
    ww = np.concatenate((scale, .4*span*scale, .4*span*scale/rrow))
    H = np.column_stack((v*v/2, v**3/(6*span)))
    J = np.column_stack((v, v*v/(2*span)))
    A = np.vstack((H, J*V[1, :, None], J*V[2, :, None])) * ww[:, None]
    b = np.concatenate(((z[0, ix]-center) @ n, z[1, ix] @ n, z[2, ix] @ n)) * ww
    coeff = np.linalg.lstsq(A, b, rcond=1.e-10)[0]
    coeff *= min(1., (.96/tube)/max(1.e-15, sum(abs(coeff))))
    err = np.linalg.norm(A@coeff-b)**2 / max(1.e-12, sum(scale**2))
    return [float(coeff[0]), float(coeff[1]/span)], float(err)


def bend(V, e, n, a, b):
    v = V[0]
    theta = a*v + .5*b*v*v
    ang = a*v[:, None]*node + .5*b*(v[:, None]*node)**2
    correction = np.empty((*V.shape, 3))
    correction[0] = (v*((-2*np.sin(ang/2)**2)@weight))[:,None]*e + (v*(np.sin(ang)@weight))[:,None]*n
    first = (-2*np.sin(theta/2)**2)[:,None]*e + np.sin(theta)[:,None]*n
    second = (a+b*v)[:,None]*(-np.sin(theta)[:,None]*e + np.cos(theta)[:,None]*n)
    correction[1:] = V[1:,:,None]*first
    for j,(i,k) in enumerate(((1,1),(1,2),(2,2))):
        correction[j+3] += (V[i]*V[k])[:,None]*second
    return correction


def patch(z, r, nu, cart, site, profile, t):
    ix, val = plane.patch(z, r, nu, cart, site)
    idx, V, e, n, center, span = local(z, r, nu, cart, site, profile['angle'])
    if not np.array_equal(idx, ix):
        raise ArithmeticError('material supports differ')
    a, b = [np.interp(t, profile['times'], q) for q in np.array(profile['curvatures']).T]
    correction = bend(V, e, n, a, b)
    mat = cart[:, ix]
    p = mat[0]-site['center']
    h = site['width']
    low = (.33*h)**2
    den = h*h-low
    u = np.clip((np.sum(p*p,axis=1)-low)/den, 0., 1.)
    chi = 1-u**3*(10-15*u+6*u*u)
    first = -30*u*u*(1-u)**2/den
    second = -60*u*(1-u)*(1-2*u)/den**2
    d = 2*np.einsum('ipd,pd->ip',mat[1:3],p)
    dd = 2*np.einsum('ipd,pd->ip',mat[3:],p)
    val += chi[None,:,None]*correction
    val[1:3] += (first*d)[:,:,None]*correction[0]
    for j,(i,k) in enumerate(((1,1),(1,2),(2,2))):
        dd[j] += 2*np.sum(mat[i]*mat[k],axis=1)
        val[j+3] += ((second*d[i-1]*d[k-1]+first*dd[j])[:,None]*correction[0]
                      +(first*d[i-1])[:,None]*correction[k]+(first*d[k-1])[:,None]*correction[i])
    core = np.flatnonzero(np.sum(p*p,axis=1) < low)
    if core.size:
        new = z[:,ix[core]] + val[:,core]
        material = mat[1:3,core].transpose(1,0,2)
        H = np.asarray(site['H'])
        target = material @ H @ material.swapaxes(1,2)
        T = new[1:3].transpose(1,0,2)
        W = np.linalg.inv(np.linalg.cholesky(target))
        defect = np.linalg.eigvalsh(W@(T@T.swapaxes(1,2)-target)@W.swapaxes(1,2))
        norm = np.cross(T[:,0],T[:,1]);norm /= np.linalg.norm(norm,axis=1)[:,None]
        II = np.einsum('ipd,pd->pi',new[3:],norm)[:,[0,1,1,2]].reshape(-1,2,2)
        curv = np.linalg.eigvalsh(W@II@W.swapaxes(1,2))
        expected = abs(a+b*V[0,core])
        error = np.max(abs(np.max(abs(curv),axis=1)-expected))
        if max(np.max(abs(defect)),error)>2.e-8:
            raise ArithmeticError(('rolled Hu core two-jet',np.max(abs(defect)),error))
    return ix, val


def run(c, parent, make, geom, saved):
    position, orbit, old, disks = restore(c, parent, make)
    tube = c['tube'];steps = 3*abs(orbit[0])
    hot = [max(old['sections'],key=lambda x:x[k])['t'] for k in ('gram','focal','ordinary','opposite','rim')]
    def radii(n):
        q = np.unique(np.r_[saved, reg.rad, np.linspace(.002,1.059,n),np.asarray(c['Plate'].SPANS).ravel(),[s['radius'] for s in disks]])
        return q[(q>.001)&(q<1.05995)]
    r = radii(67);nu = 64;cart=avg.repair.cartesian(r,nu)
    times = np.unique(np.rint((steps/3)*np.r_[hot,np.linspace(0.,1.,9)]).astype(int))/(steps/3)
    work = [position(r,nu,113,float(t)) for t in times]
    profiles = []
    for site in disks:
        fits = []
        for angle in np.pi*np.arange(8)/8.:
            vals = [fit_profile(z,r,nu,cart,site,angle,tube) for z in work]
            fits.append((sum(q[1] for q in vals),dict(angle=float(angle),times=times.tolist(),curvatures=[q[0] for q in vals])))
        profiles.append(min(fits,key=lambda x:x[0])[1])
    def cost(ix,pairs,gain):
        ref = work[0][:,ix]+gain*pairs[0]
        hi = [-1.,-1.]
        for z,p in zip(work,pairs):
            g,f=plane.metrics(z[:,ix]+gain*p,ref,tube)
            hi=[max(hi[0],float(g.max())),max(hi[1],float(f.max())-1)]
        return max(hi)+.015*sum(hi)
    chosen=[]
    for site,profile in zip(disks,profiles):
        pairs=[patch(z,r,nu,cart,site,profile,t) for z,t in zip(work,times)]
        ix=pairs[0][0];ds=[q[1] for q in pairs]
        trials=[(cost(ix,ds,g),float(g)) for g in np.r_[0.,1/32,1/16,1/8,1/4,3/8,1/2,3/4,1.]]
        chosen.append(min(trials)[1])
    gains=np.array([np.zeros(len(disks)),chosen,.5*np.array(chosen),np.ones(len(disks))])
    del work
    out=c['out']/'curved-developable-hu-cores-on-the-whole-changed-initial-and-terminal-spheres.json'
    obj=dict(plane_parent=old['coefficients'],profiles=profiles,independent=[dict(coefficients=v.tolist(),sections=[]) for v in gains])
    reg.save(out,obj)
    r=radii(115);nu=192;cart=avg.repair.cartesian(r,nu)
    ref=position(r,nu,177,0.);refs=[ref.copy() for _ in gains]
    for j,(s,p) in enumerate(zip(disks,profiles)):
        ix,delta=patch(ref,r,nu,cart,s,p,0.)
        for k,g in enumerate(gains):refs[k][:,ix]+=g[j]*delta
    times=np.unique(np.rint(steps*np.r_[times,hot,np.linspace(0,1,17)]).astype(int))/steps
    for t in times:
        z=position(r,nu,177,float(t));ys=[z.copy() for _ in gains]
        for j,(s,p) in enumerate(zip(disks,profiles)):
            ix,delta=patch(z,r,nu,cart,s,p,t)
            for k,g in enumerate(gains):ys[k][:,ix]+=g[j]*delta
        for k,Y in enumerate(ys):
            row=plane.parent_law.ang.aligned.inspect(Y,refs[k],r,nu,c['flag'],tube,t==1.)
            row['t']=float(t);row['chord_debts']=plane.pair.edge_data(refs[k],Y,r,nu,tube,avg.shared)[0]
            if t==0.:row['actual_initial_metric_change']=float(plane.metrics(Y,ref,tube)[0].max())
            obj['independent'][k]['sections'].append(row)
        reg.save(out,obj)
    for q in obj['independent']:
        print('NONPLANAR COMMON HU DISKS AND COMPLETE TWO-CAP PHYSICAL METRIC',max(q['coefficients']),q['sections'][0]['actual_initial_metric_change'],plane.parent_law.peaks(q['sections']),q['sections'][-1]['signed'],flush=True)


if __name__=='__main__':
    base=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return plane.parent_law.ang.aligned.disks.actual.run(c,base,continuation=run)
    plane.parent_law.ang.aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)

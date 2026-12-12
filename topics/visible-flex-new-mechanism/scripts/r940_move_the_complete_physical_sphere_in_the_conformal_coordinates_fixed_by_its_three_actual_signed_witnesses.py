"""Change the complete physical world and reconstruct its conformal registration from three marked points."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import qr, expm, logm
from scipy.optimize import linprog, minimize
from scipy.special import elliprf, logsumexp
from scipy.spatial.transform import Rotation

import r940_change_the_physical_spheres_on_the_connected_path_using_their_hersch_centered_area_moments as sphere_chart
import r940_recover_the_actual_material_shear_on_both_complete_marked_spherical_disks as disks

import r940_release_all_six_spherical_endpoint_labels_against_the_three_actual_intrinsic_shortcut_windows as triangle_search

old = disks.old
tr = np.swapaxes


def triangle_frame(y):
    """The projective columns map [1,0],[0,1],[1,1] to the three marked rays."""
    x, v, z = y.T
    spin = np.where((z >= 0)[:, None],
                    np.stack([1 + z, x + 1j*v], axis=1),
                    np.stack([x - 1j*v, 1 - z], axis=1))
    basis = spin[:2].T
    scale = np.linalg.solve(basis, spin[2])
    return basis * scale[None, :]


sigma = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def mobius(matrix, rays):
    matrix = matrix / np.linalg.norm(matrix)
    Herm = np.eye(2)[None, :, :] + np.einsum('ni,ijk->njk', rays, sigma)
    out = matrix @ Herm @ matrix.conj().T
    den = np.trace(out, axis1=1, axis2=2).real
    vec = np.einsum('nik,jki->nj', out, sigma).real / den[:, None]
    lin = matrix @ sigma @ matrix.conj().T
    slope = np.einsum('aik,bki->ba', lin, sigma).real
    dden = np.trace(lin, axis1=1, axis2=2).real
    jac = (slope[None, :, :] - vec[:, :, None]*dden[None, None, :]) / den[:, None, None]
    return vec, jac



def parity_lengths(cross_ratio):
    """Three squared systoles of an area-one Legendre torus in its ordered parity classes."""
    z = np.array(cross_ratio, complex)
    if np.min(np.minimum(abs(z),abs(z-1)))<2e-14 or np.max(abs(z))>1e14:
        raise ValueError('a face sample is indistinguishable from a marked point')
    # The upper limiting value on a slit chooses a homology basis. Its parity is single-valued.
    slit = (z.imag==0) & ((z.real<=0)|(z.real>=1))
    z[slit] += 1j*8*np.finfo(float).eps*(1+abs(z[slit]))
    tau = 1j*elliprf(0*z,z,np.ones_like(z))/elliprf(0*z,1-z,np.ones_like(z))
    if np.any(tau.imag<=0) or not np.isfinite(tau).all():
        raise ValueError('invalid period of the ordered branch cover')
    a = np.ones_like(tau)
    b = tau.copy()
    ca, cb = np.ones(len(z),int), np.full(len(z),2,int)
    for _ in range(35):
        m = np.rint((b/a).real).astype(int)
        b -= m*a
        cb = np.bitwise_xor(cb,(m % 2)*ca)
        swap = abs(b)<(1-7e-15)*abs(a)
        if not np.any(swap):
            break
        a[swap],b[swap] = b[swap].copy(),-a[swap].copy()
        ca[swap],cb[swap] = cb[swap].copy(),ca[swap].copy()
    else:
        raise ValueError('lattice basis reduction did not finish')
    energies = np.zeros((len(z),3))
    row = np.arange(len(z))
    energies[row,ca-1] = abs(a)**2
    energies[row,cb-1] = abs(b)**2
    energies[row,np.bitwise_xor(ca,cb)-1] = np.minimum(abs(a-b)**2,abs(a+b)**2)
    return energies/tau.imag[:,None]


def marked_area_observables(n,f,yy,Ymarks,position):
    # Normalize marks to 0, infinity and 1 in the same order for every time.
    cf = sphere_chart.unit(yy[f].sum(axis=1))
    ang = mobius(np.linalg.inv(triangle_frame(Ymarks)),cf)[0]
    x,y,v = ang.T
    z = np.empty(len(x),complex)
    up = v >= 0
    z[up] = (x[up]+1j*y[up])/(1+v[up])
    z[~up] = (1-v[~up])/(x[~up]-1j*y[~up])
    val = np.log(parity_lengths(z))
    A = np.linalg.norm(np.cross(position[f[:,1]]-position[f[:,0]],
                                position[f[:,2]]-position[f[:,0]]),axis=1)
    A /= A.sum()
    # Each test has hyperbolic Lipschitz constant at most one and oscillation at most two.
    return np.concatenate([A@np.clip(val-u,0,2) for u in (-3,-2,-1,0,1,2)])

def fields(n, marks):
    E = old.lat.loop.core.frames(n)
    x, y, z = n.T
    e = np.eye(3)
    one = np.ones(len(n))
    zero = np.zeros_like(n)
    vals = np.stack([one, x, y, z, x*y, y*z, z*x, x*x-y*y, 3*z*z-1], axis=1)
    grads = np.stack([zero, zero+e[0], zero+e[1], zero+e[2],
                      x[:, None]*e[1]+y[:, None]*e[0], y[:, None]*e[2]+z[:, None]*e[1],
                      z[:, None]*e[0]+x[:, None]*e[2], 2*x[:, None]*e[0]-2*y[:, None]*e[1],
                      6*z[:, None]*e[2]], axis=1)
    # All three marked points keep both position and first differential.
    factors = -np.expm1(-np.maximum(0., 1-n@marks.T)/.16)
    mask = factors.prod(axis=1)
    dm = np.zeros_like(n)
    for i, m in enumerate(marks):
        dm -= (np.prod(np.delete(factors, i, axis=1), axis=1)*(1-factors[:, i])/.16)[:, None]*m
    dval = np.einsum('nki,nij->nkj', mask[:, None, None]*grads+vals[:, :, None]*dm[:, None, :], E)
    vals = vals*mask[:, None]
    return vals, dval, E


class Mesh:
    def __init__(self, model, level, times, marks, end_marks, guard):
        self.model, self.marks = model, marks
        self.protected = np.vstack([marks,end_marks])
        action = triangle_frame(end_marks)@np.linalg.inv(triangle_frame(marks))
        self.mark_velocity = logm(action/np.sqrt(np.linalg.det(action)))
        assert np.max(abs(self.targets(1.)-end_marks))<2e-10
        self.n, fs = old.lat.loop.joint.sphere(level)[:2]
        self.f = np.asarray(fs, int).copy()
        if np.linalg.det(self.n[self.f[0]]) < 0:
            self.f = self.f[:, [0, 2, 1]]
        self.guard = guard
        self.times = times
        self.base = {}
        self.V = fields(self.n, self.protected)[0]
        f = self.f
        sides = f[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2)
        pairs = np.lexsort((np.max(sides, axis=1), np.min(sides, axis=1))).reshape(-1, 2)
        self.edges = sides[pairs[:, 0]]
        assert np.array_equal(sides[pairs[:, 1]], self.edges[:, ::-1])
        self.adj = pairs//3
        w = np.zeros(self.V.shape[1])
        self.Y0, self.meta = self.chart(0., w)
        self.m0 = sphere_chart.triangle_map(self.n, self.f, self.Y0, marks)[0]
        self.mark_stat = marked_area_observables(self.n,self.f,self.Y0,self.m0,self.get(0.))
        self.src, self.Jsrc = sphere_chart.triangle_map(self.n, self.f, self.Y0, guard)
        self.Eg = old.lat.loop.core.frames(guard)
        base = self.world(0., guard, w)[1]
        self.wh = np.linalg.inv(np.linalg.cholesky(tr(base, 1, 2)@base))

    def targets(self,t):
        return mobius(expm(t*self.mark_velocity),self.marks)[0]

    def get(self, t):
        if t not in self.base:
            self.base[t] = np.concatenate([disks.physical(self.model, t, chunk)[0]
                                           for chunk in np.array_split(self.n, (len(self.n)+599)//600)])
        return self.base[t]

    def points(self, t, coeff):
        return self.get(t) + (self.V@coeff)[:, None]*self.n

    def world(self, t, n, coeff):
        XX, DD = [], []
        for chunk in np.array_split(n, (len(n)+599)//600):
            vals, dvals, frame = fields(chunk, self.protected)
            pos, der = disks.physical(self.model, t, chunk)
            a = vals@coeff
            da = np.einsum('nkj,k->nj', dvals, coeff)
            XX.append(pos + a[:, None]*chunk)
            DD.append(der + a[:, None, None]*frame + chunk[:, :, None]*da[:, None, :])
        return np.concatenate(XX), np.concatenate(DD)

    def moments(self, t, coeff):
        pos = self.points(t, coeff)
        tri = pos[self.f]
        normal = np.cross(tri[:,1]-tri[:,0], tri[:,2]-tri[:,0])
        twice = np.linalg.norm(normal, axis=1)
        normal /= twice[:,None]
        edge = pos[self.edges[:,1]] - pos[self.edges[:,0]]
        length = np.linalg.norm(edge, axis=1)
        na, nb = normal[self.adj].transpose(1,0,2)
        sine = np.einsum('ni,ni->n', np.cross(na,nb),edge)/length
        angle = np.arctan2(sine, np.einsum('ni,ni->n',na,nb))
        return np.array([twice.sum()/2, length@angle/2])

    def chart(self, t, coeff):
        YY, _, _, _, meta = sphere_chart.chart(self.n, self.f, self.points(t, coeff),
                                                np.empty((len(self.n),0,3)))
        if meta[1] or abs(abs(meta[0])-1)>1e-7:
            raise ValueError(('numerical uniformization folded',t,meta))
        return YY, meta

    def price(self, t, coeff, with_measures=False):
        yy, meta = self.chart(t, coeff)
        if meta[0]*self.meta[0]<0:
            raise ValueError('chart orientation changed')
        marks = sphere_chart.triangle_map(self.n,self.f,yy,self.targets(t))[0]
        M = triangle_frame(marks)@np.linalg.inv(triangle_frame(self.m0))
        n1, J1 = mobius(M, self.src)
        err = np.linalg.norm(mobius(M,self.m0)[0]-marks,axis=1).max()
        assert err<2e-11
        rays, J2 = sphere_chart.triangle_map(yy,self.f,self.n,n1)
        deriv = self.world(t,rays,coeff)[1]
        local = tr(old.lat.loop.core.frames(rays),1,2)@J2@J1@self.Jsrc@self.Eg
        full = deriv@local@tr(self.wh,1,2)
        logs = np.log(np.maximum(1e-24,np.linalg.eigvalsh(tr(full,1,2)@full)))
        extra = []
        if with_measures:
            extra = list(marked_area_observables(self.n,self.f,yy,marks,self.points(t,coeff))-self.mark_stat)
        return logs, [err, np.linalg.cond(M), *meta, np.max(np.abs(self.V@coeff)), *extra]


def optimize(mesh, times, cfg):
    n = mesh.V.shape[1]
    C = np.zeros((len(times),n))
    targets = np.array([mesh.moments(t,np.zeros(n)) for t in times])
    eye = np.eye(n)
    means = []
    for j,t in enumerate(times):
        ds = np.stack([(mesh.moments(t,cfg['difference']*v)-targets[j])/cfg['difference'] for v in eye],axis=1)
        donors = qr(ds,pivoting=True,mode='economic')[2][:2]
        means.append(donors)

    def repair(j, coeff):
        t = times[j]
        c = coeff.copy()
        ids = means[j]
        for _ in range(5):
            e = mesh.moments(t,c)-targets[j]
            if max(abs(e))<1e-10:
                return c
            D = np.stack([(mesh.moments(t,c+1e-6*eye[k])-mesh.moments(t,c))/1e-6 for k in ids],axis=1)
            c[ids] -= np.linalg.solve(D,e)
        if np.max(abs(mesh.moments(t,c)-targets[j]))>2e-8:
            raise ValueError('two discrete signed integral corrections failed')
        return c

    for iteration in range(cfg['steps']):
        for j,t in enumerate(times[1:],1):
            c = C[j]
            base = mesh.price(t,c)[0].ravel()
            free = [i for i in range(n) if i not in means[j]]
            changed = [repair(j,c+cfg['difference']*eye[i]) for i in free]
            J = np.column_stack([(mesh.price(t,k)[0].ravel()-base)/cfg['difference'] for k in changed])
            m = len(free)
            A = np.column_stack([np.r_[J,-J],-np.ones(2*len(J))])
            lp = linprog(np.r_[np.zeros(m),1.],A_ub=A,b_ub=np.r_[-base,base],
                         bounds=[(-cfg['radius'],cfg['radius'])]*m+[(0,None)],method='highs')
            step = np.zeros(n)
            if lp.success:
                step[free] = lp.x[:-1]
                peak = np.max(abs(base))
                for a in [1., .5, .25, .125, .0625]:
                    try:
                        trial = repair(j,c+a*step)
                        if max(abs(trial))>cfg['coefficient_limit']:
                            continue
                        result = np.max(abs(mesh.price(t,trial)[0]))
                    except (ValueError,np.linalg.LinAlgError) as exc:
                        print('REJECTED PHYSICAL TRIAL',iteration,j,a,str(exc),flush=True)
                        continue
                    if result<peak-1e-6:
                        C[j] = trial
                        break
            print('TRUE THREE-ANCHOR PHYSICAL STEP',iteration,j,np.max(abs(base)),
                  np.max(abs(mesh.price(t,C[j])[0])),means[j],C[j],flush=True)
    return C



def outward(mesh,t,n,c):
    pos,j = mesh.world(t,n,c)
    frame = old.lat.loop.core.frames(n)
    sign = np.sign(np.einsum('ni,ni->n',np.cross(frame[:,:,0],frame[:,:,1]),n))
    normal = np.cross(j[:,:,0],j[:,:,1])
    density = np.linalg.norm(normal,axis=1)
    return pos,j,normal*(sign/density)[:,None],density


def curv_price(mesh,t,n,weights,c,h):
    pos,dX,N,density = outward(mesh,t,n,c)
    frame = old.lat.loop.core.frames(n)
    dN = []
    for j in range(2):
        v = frame[:,:,j]
        up = outward(mesh,t,np.cos(h)*n+np.sin(h)*v,c)[2]
        dn = outward(mesh,t,np.cos(h)*n-np.sin(h)*v,c)[2]
        dN.append((up-dn)/(2*h))
    B = tr(dX,1,2)@np.stack(dN,axis=2)
    G = tr(dX,1,2)@dX
    wh = np.linalg.inv(np.linalg.cholesky(G))
    S = wh@((B+tr(B,1,2))/2)@tr(wh,1,2)
    K = np.linalg.eigvalsh(S)
    reach = .70997645
    return np.array([weights@density,.5*weights@(density*K.sum(axis=1)),
        reach*abs(K).max(),np.min(np.sum(pos*N,axis=1)-reach),
        np.abs(B-tr(B,1,2)).max(),weights@(density*np.maximum(0,K.prod(axis=1)))])


def free_registration(mesh,t,c,weights,param,full=False,cache=None):
    if cache is None:
        yy,meta = mesh.chart(t,c)
        old_marks = sphere_chart.triangle_map(mesh.n,mesh.f,yy,mesh.targets(t))[0]
        base = triangle_frame(old_marks)@np.linalg.inv(triangle_frame(mesh.m0))
        points = mesh.points(t,c)
        tri = points[mesh.f]
        pa = .5*np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)
        a,b,d = yy[mesh.f].transpose(1,0,2)
        sa = 2*np.arctan2(abs(np.linalg.det(yy[mesh.f])),1+np.sum(a*b+b*d+a*d,axis=1))
        lump = lambda A: np.bincount(mesh.f.ravel(),weights=np.repeat(A/3,3),minlength=len(yy))
        scalar = np.log(lump(pa)/lump(sa))
        cache = (yy,base,points,scalar)
    yy,base,points,scalar = cache
    # Real and imaginary traceless-Hermitian generators span the six real Lie algebra directions.
    D = expm(np.einsum('j,jab->ab',t*(param[:3]+1j*param[3:]),sigma)/2)
    M = D@base
    yp,jp = mobius(M,mesh.src)
    marked = mobius(M,mesh.m0)[0]
    targets = sphere_chart.triangle_map(yy,mesh.f,mesh.n,marked)[0]
    target_X = mesh.world(t,targets,c)[0]
    initial_X = mesh.world(0.,mesh.marks,np.zeros_like(c))[0]
    sgn = old.lat.old.signed_values(initial_X,target_X,weights)
    rays,j2 = sphere_chart.triangle_map(yy,mesh.f,mesh.n,yp)
    if full:
        J = tr(old.lat.loop.core.frames(rays),1,2)@j2@jp@mesh.Jsrc@mesh.Eg
        dX = mesh.world(t,rays,c)[1]@J@tr(mesh.wh,1,2)
        logs = np.log(np.maximum(1e-25,np.linalg.eigvalsh(tr(dX,1,2)@dX)))
        stat = marked_area_observables(mesh.n,mesh.f,yy,marked,points)-mesh.mark_stat
        return logs,sgn,targets,stat,cache
    # Cheap scalar objective on true planar element masses. The independent price uses actual XYZ derivatives.
    # The projective ambient matrix also has a radial derivative; restrict to the unit tangent planes.
    frame = old.lat.loop.core.frames(mesh.src)
    sq = np.sum((jp@frame)**2,axis=(1,2))*.5
    scale = scalar_lookup(mesh,yy,scalar,yp) + np.log(sq)
    return scale,sgn,targets,cache


def scalar_lookup(self,yy,scalar,query):
    from scipy.spatial import cKDTree
    verts = yy[self.f]
    inv = np.linalg.inv(tr(verts,1,2))
    near = cKDTree(sphere_chart.unit(verts.mean(axis=1))).query(query,k=min(28,len(verts)))[1]
    bar = np.einsum('nkij,nj->nki',inv[near],query)
    quality = bar.min(axis=2)
    which = near[np.arange(len(query)),quality.argmax(axis=1)]
    for i in np.flatnonzero(quality.max(axis=1)<-1e-10):
        all_w = inv@query[i]
        which[i] = np.argmax(all_w.min(axis=1))
        if all_w[which[i]].min()<-1e-9:
            raise ValueError('the chart does not cover this ray')
    w = np.einsum('nij,nj->ni',inv[which],query)
    return np.sum(scalar[self.f[which]]*w,axis=1)/w.sum(axis=1)


def select_registration(mesh,C,weights):
    zero = np.zeros(6)
    density0,_,_,_ = free_registration(mesh,0.,C[0],weights,zero)
    _,_,_,cache = free_registration(mesh,1.,C[-1],weights,zero)
    scores = {}
    def evalp(p):
        key = tuple(p)
        if key not in scores:
            values,sgn,_,_ = free_registration(mesh,1.,C[-1],weights,p,cache=cache)
            v = values-density0
            scores[key] = [logsumexp(14*np.r_[v,-v])/14,min(sgn)]
        return scores[key]
    threshold = 2.1305
    res = minimize(lambda p:evalp(p)[0],zero,method='SLSQP',bounds=[(-.19,.19)]*6,
                   constraints=[dict(type='ineq',fun=lambda p:evalp(p)[1]-threshold)],
                   options=dict(maxiter=18,ftol=5e-8))
    candidates = [zero] + [res.x*a for a in [1.,.75,.5,.25,.125]]
    price = []
    for p in candidates:
        logs,sgn,_,stat,_ = free_registration(mesh,1.,C[-1],weights,p,True,cache)
        price.append([abs(logs).max(),*sgn,abs(stat).max()])
    valid = [i for i,row in enumerate(price) if min(row[1:3])>=threshold]
    pick = min(valid,key=lambda i:price[i][0]) if valid else max(range(len(price)),key=lambda i:min(price[i][1:3]))
    print('FREE PHYSICAL ENDPOINT TRIANGLE AND SIX MAPPING PARAMETERS',res.success,res.message,
          price,pick,candidates[pick],flush=True)
    return candidates[pick]


def main():
    cfg = json.loads(Path(sys.argv[1]).read_text())
    root, out = Path(sys.argv[2]), Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True)
    known = parity_lengths(np.array([.5+0j,np.exp(1j*np.pi/3)]))
    assert np.max(abs(np.sort(known[0])-np.array([1.,1.,2.])))<2e-12
    assert np.max(abs(known[1]-2/np.sqrt(3)))<2e-12
    sample = sphere_chart.unit(np.array([[1.,.3,.2],[-.35,1.,-.5],[.15,-.4,1.]]))
    direction = old.lat.loop.core.frames(sample)[:,:,0]
    trial_M = np.array([[1.+.14j,.22-.12j],[-.09+.07j,1.-.05j]])
    yy,jj = mobius(trial_M,sample)
    dh = 1e-5
    numerical = (mobius(trial_M,np.cos(dh)*sample+np.sin(dh)*direction)[0]-
                 mobius(trial_M,np.cos(dh)*sample-np.sin(dh)*direction)[0])/(2*dh)
    assert np.max(abs(numerical-np.einsum('nij,nj->ni',jj,direction)))<3e-9
    print('BRANCH-COVER PERIOD AND PROJECTIVE DERIVATIVE CHECKS',known,flush=True)
    model = old.Actual(root,cfg)
    m = np.load(next(root.rglob('sparse-directed-two-step-marked-physical-witnesses.npz')))
    marks,end_marks,weights,candidates,address_grid = triangle_search.choose(model,m,cfg)
    np.savez_compressed(out/'new-distance-compatible-actual-triangle-candidates.npz',start=marks,end=end_marks,
                        weights=weights,shortlist=candidates,grid=address_grid)
    ts = np.linspace(0,1,cfg['clocks'])
    guard = old.lat.loop.joint.sphere(cfg['work_sites'])[0]@Rotation.from_rotvec([.016,.093,.057]).as_matrix()
    work = Mesh(model,cfg['work_mesh'],ts,marks,end_marks,guard)
    C = optimize(work,ts,cfg)
    np.savez_compressed(out/'three-mark-conformal-physical-sphere-steps.npz',times=ts,coefficients=C,marks=marks)
    free_param = select_registration(work,C,weights)
    interpolant = CubicSpline(ts,C,axis=0,bc_type='natural')
    np.savez_compressed(out/'three-mark-conformal-physical-sphere-steps.npz',times=ts,coefficients=C,marks=marks,free_mobius=free_param)
    rows=[]; active=[]; released=[]; released_marks=[]
    for level in cfg['verify_meshes']:
        pr = old.lat.loop.joint.sphere(cfg['verify_sites'])[0]@Rotation.from_rotvec([.054,-.071,.119]).as_matrix()
        audit_times = np.linspace(0,1,2*len(ts)-1)
        chk = Mesh(model,level,audit_times,marks,end_marks,pr)
        for t in audit_times:
            c = interpolant(t)
            zero = np.zeros_like(c)
            b,parent_meta = chk.price(t,zero,True)
            h,meta = chk.price(t,c,True)
            i,k = np.unravel_index(np.argmax(abs(h)),h.shape)
            val = [level,t,abs(b).max(),abs(h).max(),abs(h.mean(axis=1)).max(),
                   np.max(np.ptp(h,axis=1))/2,*list(chk.moments(t,c)-chk.moments(t,zero)),max(abs(np.asarray(parent_meta[-18:]))),*meta]
            rows.append(val)
            fr,signs,mt,stat,_ = free_registration(chk,t,c,weights,free_param,True)
            released.append([level,t,abs(fr).max(),*signs,*stat])
            released_marks.append(mt)
            print('INDEPENDENT RELEASED TRIANGLE',released[-1][:5],abs(stat).max(),flush=True)
            active.append(pr[i])
            print('INDEPENDENT MARK-NORMALIZED SPHERE',val,pr[i],k,flush=True)
    geo=[]
    n,w = old.lat.loop.joint.quad(cfg['geometry_order'])
    n = n@Rotation.from_rotvec([.075,-.093,.132]).as_matrix()
    for t in np.linspace(0,1,2*len(ts)-1):
        c = interpolant(t)
        for step in [0.,1.]:
            v = step*c
            g = curv_price(work,t,n,w,v,3e-5)
            d = curv_price(work,t,n,w,v,1.5e-5)
            row = [t,step,abs(v)@np.array([1,1,1,1,.5,.5,.5,1,2]),*d,*list(abs(g-d))]
            geo.append(row)
            print('TRUE SMOOTH POSITION AND FULL NORMAL DIFFERENTIAL',row,flush=True)
    np.savez_compressed(out/'three-mark-conformal-physical-sphere-steps.npz',times=ts,coefficients=C,
                        marks=marks,end_marks=end_marks,weights=weights,diagnostics=rows,active=active,geometry=geo,free_mobius=free_param,
                        released_prices=released,released_target_marks=released_marks)


if __name__ == '__main__':
    main()

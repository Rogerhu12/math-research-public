"""Project the true thick waist Newton equations onto the observed angular strain bands."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


N = module('3f95_short_waist_direct_metric_newton')
J2 = module('3f95_short_waist_exact_numeric_jets')
sha = lambda x: hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest()


class Directions(N.Physical):
    def __init__(self, space, active):
        super().__init__(space)
        mask = [i for i, (k, typ) in enumerate(self.desc) if k <= active]
        self.constraint = self.constraint.reshape(space.nr, self.n)[:, mask].ravel()
        self.desc = [self.desc[i] for i in mask]
        self.n = len(self.desc)

    def equations(self, grid, result, bands, ridge_weight, hot_weight):
        before, res, V, U, peak = result
        nu = len(grid.u)
        an = self.angular(grid.u, 0)
        au = self.angular(grid.u, 1)
        modes = []
        for k in bands:
            if k == 0:
                modes.append(np.ones(nu) / np.sqrt(nu))
            else:
                modes.extend([q(k * grid.u) * np.sqrt(2 / nu) for q in (np.cos, np.sin)])
        W = np.array(modes) * np.sqrt(ridge_weight)
        n = self.n * self.S.nr
        H = np.zeros((6*self.n, n))
        grad = np.zeros(n)
        start = 0
        for (s0, _), (s1, _) in zip(grid.B[0].factors, grid.B[1].factors, strict=True):
            rr, rs = s0.toarray(), s1.toarray()
            for i in range(len(rr)):
                sl = slice(start, start+nu)
                start += nu
                js = np.flatnonzero((rr[i] != 0) | (rs[i] != 0))
                if not len(js):
                    continue
                def columns(x, ang, rad, norm):
                    return (np.einsum('uc,ukc->uk', x, ang)[:, None, :] *
                            (norm[:, None] * rad[js][None, :])[:, :, None]).reshape(nu, -1)
                v, u = V[sl], U[sl]
                E = columns(v, an, rs[i], grid.l[sl])
                F = (columns(u, an, rs[i], grid.l[sl]) + columns(v, au, rr[i], grid.m[sl])) / np.sqrt(2)
                G = columns(u, au, rr[i], grid.m[sl])
                L = np.stack([E,F,G], axis=1)
                sw = np.sqrt(1 + hot_weight * (peak[sl]/before['peak'])**4)
                mat = (L * sw[:,None,None]).reshape(3*nu, -1)
                b = (res[sl] * sw[:,None]).ravel()
                if len(W):
                    band_mat = (W @ L.reshape(nu,-1)).reshape(-1, L.shape[2])
                    mat = np.vstack([mat, band_mat])
                    b = np.r_[b, (W @ res[sl]).ravel()]
                ix = (js[:,None]*self.n + np.arange(self.n)).ravel()
                row, col = np.tril_indices(len(ix))
                H[ix[row]-ix[col], ix[col]] += (mat.T @ mat)[row,col]
                grad[ix] += mat.T @ b
        assert start == len(V)
        return H, grad


def direction(basis, H, grad, damping):
    diag = np.sqrt(np.maximum(H[0], 1e-14))
    A = H.copy()
    A[0] = A[0]/diag**2 + damping
    for k in range(1,len(A)):
        A[k,:-k] /= diag[k:] * diag[:-k]
    fac = (cholesky_banded(A, lower=True), True)
    vec = cho_solve_banded(fac, -grad/diag)
    mark = basis.constraint/diag
    if np.any(mark):
        q = cho_solve_banded(fac, mark)
        vec -= q * (mark @ vec) / (mark @ q)
    return basis.pack((vec/diag).reshape(-1,basis.n))


def curve(g, current, dx):
    _, res, v, u, pk = current
    dv = (g.B[1] @ dx) * g.l[:,None]
    du = (g.B[2] @ dx) * g.m[:,None]
    dot = lambda a,b: np.einsum('uc,uc->u',a,b)
    lin = np.array([dot(v,dv), (dot(v,du)+dot(u,dv))/np.sqrt(2), dot(u,du)])
    quad = np.array([dot(dv,dv)/2, dot(dv,du)/np.sqrt(2), dot(du,du)/2])
    return res.T,lin,quad


def peak(proxy,a):
    v,l,q = proxy
    e,f,g = v + a*(l+a*q)
    return float(np.max(np.abs(e+g) + np.hypot(e-g, np.sqrt(2)*f)))


def main():
    p=argparse.ArgumentParser()
    for k in ('warm','reference','out'):
        p.add_argument(k,type=Path)
    p.add_argument('--active',type=int,default=13)
    p.add_argument('--steps',type=int,default=12)
    p.add_argument('--free-amplitude',action='store_true')
    p.add_argument('--rad',type=int,default=84)
    p.add_argument('--angles',type=int,default=180)
    p.add_argument('--bands',type=int,nargs='+',default=[0,3,6])
    o=p.parse_args()
    raw=np.load(o.warm)
    S=N.Eq.space(N.A,N.A.O.Outer(),int(raw['spans']),raw['ks'],int(raw['equator_multiplicity']) if 'equator_multiplicity' in raw else 1)
    c=N.Eq.load(o.warm,S);ref=N.Eq.load(o.reference,S)
    assert np.max(abs(N.D.Active(S).sym(c)-c))<3e-13 and o.angles>2*max(S.ks)
    bas=Directions(S,o.active)
    if o.free_amplitude:
        bas.constraint[:]=0.
    grids=[J2.replace(N.A.Grid(S,o.rad+d,o.angles+a,b)) for d,a,b in [(0,0,.318),(7,12,.715),(13,30,.008),(5,24,0.)]]
    for g in grids:
        N.D.install(g,ref)
    oldc=c.copy();history=[];o.out.mkdir(parents=True,exist_ok=True)
    def save():
        np.savez(o.out/'field.npz',c=c,spans=S.spans,ks=S.ks,eps=S.m.eps,roots=S.m.bs,equator_multiplicity=S.equator_mult)
        report=dict(reference=sha(np.load(o.reference)['c']),parent=sha(np.load(o.warm)['c']),field=sha(c),bands=o.bands,active=o.active,start=initial,accepted=len(history),history=history)
        (o.out/'actual.json').write_text(json.dumps(report,default=float))
    initial=[g.evaluate(c) for g in grids]
    for it in range(o.steps):
        obs=[g.evaluate(c,True) for g in grids];old=[q[0]['peak'] for q in obs];best=None;top=None
        for bw,hot in [(8.,16.),(36.,4.),(.5,100.),(0.,12.)]:
            H,b=bas.equations(grids[0],obs[0],o.bands,bw,hot)
            for damp in (2e-6,3e-4,.016,2e-8):
                dx=direction(bas,H,b,damp)
                paths=[curve(g,ob,dx) for g,ob in zip(grids,obs)]
                cand=[]
                for a in (1.,.72,.48,.32,.2,.12,.07,.04,.02,.01,.005):
                    q=[peak(z,a) for z in paths];pm=max(q)
                    if top is None or pm<top[0]:top=(pm,bw,hot,damp,a)
                    if all(y<x for x,y in zip(old,q)) and (best is None or pm<best[0]):
                        cand.append((pm,a,q))
                for pm,a,q in sorted(cand):
                    y=c+a*dx
                    rows=[g.evaluate(y) for g in grids]
                    err=max(abs(r['peak']-v) for r,v in zip(rows,q))
                    if err>2e-12: raise ArithmeticError(('physical quadratic',err))
                    if max(r['K'] for r in rows)>=2.698: continue
                    im=grids[1].compare(y)
                    if im['held_sample']>.19 and im['D_sample']<3.698:
                        best=(pm,y,dict(rows=rows,images=im,free_amplitude=o.free_amplitude,ridge=bw,hot=hot,damping=damp,scale=a,quadratic_error=err))
                        break
        if best is None:
            print('no four-grid step',it,top,old,flush=True);break
        _,c,row=best;history.append(row);save()
        print('actual selected',it+1,best[0],sha(c),row['ridge'],row['damping'],row['scale'],flush=True)
    save()
    print('final',json.dumps(dict(field=sha(c),parent=sha(oldc),reference=sha(np.load(o.reference)['c']),accepted=len(history),rows=[g.evaluate(c) for g in grids]),default=float),flush=True)


if __name__=='__main__':
    main()

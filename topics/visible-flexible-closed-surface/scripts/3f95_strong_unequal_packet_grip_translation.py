"""Full Cartesian packet solve with a shared rigid grip translation in the shell frame.

The shell is fixed in this frame. The new B-spline field is constant on the
material grip, and can otherwise vary. Composing the native grip registration
with subtraction of that single time-dependent translation fixes every point
of H. This is a different admissible position class on the same R407 metric.
"""
import argparse
import hashlib
import importlib.util
import inspect
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import bmat, block_diag, coo_matrix, eye, kron
from scipy.sparse.linalg import splu

HERE = Path(__file__).resolve().parent
SOURCE = '5fce76c2f7cb094fc61242c2aec58b63c09340ddc464187c4bf5268de33bf3fe'
ELASTIC = 'b77b51abb2248f9e6a7f552b11f4c6063789176b1ba73b712302f59cc6599a4a'
PRICES = '45f260232c60296b254d9306918b1d618ce32b072df703818ee5a5b5918d1f90'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def module(name, identity):
    p = HERE / (name + '.py')
    if sha(p) != identity:
        raise ValueError('changed source ' + name)
    s = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def equal_grip(C, free):
    held = C[~free]
    return bool(len(held)) and np.array_equal(held, np.broadcast_to(held[0], held.shape))


def grip_modes(C, free):
    if not equal_grip(C, free):
        raise ValueError('incompatible material grip coefficients')
    return C[~free][0]


def project_grip(C, free):
    v = C.copy()
    v[~free] = v[~free].mean(axis=0)
    return v


def prolong(free):
    rows = np.arange(free.size)
    active = free.ravel()
    n = int(active.sum())
    cols = np.full(len(rows), n)
    cols[active] = np.arange(n)
    if not (n and n < len(rows)):
        raise ValueError('empty grip or empty exterior')
    return coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(rows), n + 1)).tocsr()


def verify_support(b):
    """Check true partition of unity on H and the literal zero seam two-jets."""
    corners = [(-.1109999, .1109999), (.00465, .00505)]
    ix = []
    for knots, bounds in zip((b.tx, b.ty), corners):
        lo, hi = bounds
        n = len(knots) - 6
        touching = np.flatnonzero((knots[:n] < hi) & (knots[6:6+n] > lo))
        if touching.min() < 3 or touching.max() >= n - 3:
            raise ValueError('omitted Bernstein weights meet H')
        ix.append(touching - 3)
    if b.allowed[np.ix_(*ix)].any():
        raise ValueError('independent displacement inside true H')


class TranslationElastic:
    def __init__(self, b, project):
        E = module('3f95_root_packet_whole_held_green_v2', ELASTIC)
        verify_support(b)
        X, Y = E.masses(b.tx, BSpline), E.masses(b.ty, BSpline)
        self.P = prolong(b.allowed)
        self.b = b
        self.tw = 1 / (1 + .12 * np.floor((np.arange(b.shape[2]) + 1) / 2)**2)
        p2 = block_diag((self.P, self.P), format='csr')
        n = self.P.shape[0]
        A, B = kron(X[1][1], Y[0][0]), kron(X[0][0], Y[1][1])
        cross = kron(X[0][1], Y[1][0])
        hess = kron(X[2][2], Y[0][0]) + 2*kron(X[1][1], Y[1][1]) + kron(X[0][0], Y[2][2])
        self.lu, self.nz = [], []
        for width in (.0007, .003):
            h = width**2*hess + eye(n)*1e-8
            mat = bmat([[4*A+2*B+h, 2*cross], [2*cross.T, 2*A+4*B+h]], format='csc')
            self.lu.append(splu((p2.T@mat@p2).tocsc()))
            self.nz.append(splu((self.P.T@(A+B+h)@self.P).tocsc()))

    def make(self, row, weight):
        b, p = self.b, self.P
        r = row.reshape(p.shape[0], b.shape[2], 3)
        g = [p.T@r[:, :, k] for k in range(3)]
        raw = np.concatenate(g[:2], axis=0)
        red = np.zeros((p.shape[1], b.shape[2], 3))
        n = p.shape[1]
        for lu, nz in zip(self.lu, self.nz):
            v = lu.solve(raw)
            red[:, :, 0] += v[:n] * self.tw
            red[:, :, 1] += v[n:] * self.tw
            red[:, :, 2] += nz.solve(g[2]) * self.tw * 400
        d = np.stack([p@red[:, :, k] for k in range(3)], axis=-1).reshape(row.shape)
        if not equal_grip(d, b.allowed):
            raise ValueError('lost rigid grip degree')
        val = float(np.sum(row*d))
        return None if val <= 1e-18 else d*(weight/val)


def fixture():
    rng = np.random.default_rng(77819)
    def knots(l, h, grid, joins):
        inner = sorted(list(np.linspace(l,h,grid+1)[1:-1]) + list(joins)*3)
        return np.r_[[l]*6, inner, [h]*6]
    b = SimpleNamespace()
    b.tx = knots(-.42,.42,10,[-.111,.111])
    b.ty = knots(-.0388,.0388,12,[.00464,.00506])
    shape = (len(b.tx)-12, len(b.ty)-12)
    ix, iy = np.arange(shape[0])+3, np.arange(shape[1])+3
    b.allowed = ((b.tx[ix+6,None] <= -.111) | (b.tx[ix,None] >= .111)
                 | (b.ty[None,iy+6] <= .00464) | (b.ty[None,iy] >= .00506))
    b.shape = shape+(5,3)
    verify_support(b)
    v = project_grip(rng.normal(size=b.shape), b.allowed)
    v[~b.allowed] = np.arange(15).reshape(5,3)/8
    if not equal_grip(v,b.allowed):
        raise ValueError('grip projection')
    y = np.linspace(.00465,.00505,7)
    x = np.linspace(-.1109999,.1109999,11)
    def tab(t,x,d):return BSpline(t,np.eye(len(t)-6),5)(x,nu=d)[:,3:-3]
    errors = []
    for a,d in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        actual = np.einsum('xi,yj,ijtc->xytc',tab(b.tx,x,a),tab(b.ty,y,d),v)
        expected = v[~b.allowed][0] if a+d == 0 else 0
        errors.append(float(np.max(abs(actual-expected))))
    # P and P.T must retain raw covector sums for the one shared grip mode.
    p = prolong(b.allowed)
    z = rng.normal(size=(p.shape[1],5))
    r = rng.normal(size=(p.shape[0],5))
    adj = abs(float(np.sum((p@z)*r)-np.sum(z*(p.T@r))))
    rx = TranslationElastic(b,None).make(rng.normal(size=b.shape),-.01)
    if rx is None or not equal_grip(rx,b.allowed) or max(errors[:3])>2e-10 or max(errors)>1e-6 or adj>2e-12:
        raise ValueError(('pose fixture', errors, adj))
    return dict(material_xyz_six=errors,adjoint=adj,grip_columns=15,
                nonzero_pose=float(np.max(abs(grip_modes(rx,b.allowed)))))


def run(o):
    S = module('3f95_root_unequal_unrestricted_time', SOURCE)
    if sha(HERE/'3f95_root_unequal_unrestricted_pricing.py') != PRICES:
        raise ValueError('actual pricing input')
    body = inspect.getsource(S.run)
    changes = [
      ('K.Riesz = E.Elastic', 'K.Riesz = TranslationElastic'),
      ('project = lambda q: q * mask', 'verify_support(b)\n    project = lambda q: project_grip(q,b.allowed)'),
      ('np.any(c[~b.allowed])','not equal_grip(c,b.allowed)'),
      ('np.any(q[~b.allowed])','not equal_grip(q,b.allowed)'),
      ('np.any(z[~b.allowed])','not equal_grip(z,b.allowed)'),
      ("previous=previous or '', source=sha(__file__),","previous=previous or '', source=sha(__file__), pose=grip_modes(c,b.allowed),"),
      ("support='full signed x/y and unrestricted time components; only the original H is fixed'",
       "support='constant rigid translation on true H in the shell frame; native full metric and exterior unchanged'"),
      ('C0=root.field_bound(c), direction=j, alpha=alpha,','C0=root.field_bound(c), shell_relative_pose_modes=grip_modes(c,b.allowed).tolist(), direction=j, alpha=alpha,'),
      ('source=sha(__file__),whole_continuous_proof=False)', 'source=sha(__file__),shell_relative_pose_modes=grip_modes(q,b.allowed).tolist(),whole_continuous_proof=False)'),
      ('free=int(b.allowed.sum() * np.count_nonzero(b.mask))','free=int((b.allowed.sum()+1) * np.count_nonzero(b.mask))'),
    ]
    for a,c in changes:
        if body.count(a)!=1:raise ValueError(('frozen pose integration',a))
        body=body.replace(a,c)
    ns=dict(vars(S),__file__=__file__,TranslationElastic=TranslationElastic,verify_support=verify_support,
            project_grip=project_grip,equal_grip=equal_grip,grip_modes=grip_modes)
    exec(compile(body,__file__,'exec'),ns)
    ns['run'](o)


if __name__=='__main__':
    import json
    p=argparse.ArgumentParser()
    p.add_argument('--fixture',action='store_true')
    p.add_argument('--background',type=Path,nargs='+')
    p.add_argument('--current',type=Path)
    p.add_argument('--out',type=Path)
    p.add_argument('--observe-dir',type=Path)
    p.add_argument('--field-bound',type=float,default=1e-4)
    p.add_argument('--x',type=int,default=24)
    p.add_argument('--y',type=int,default=32)
    p.add_argument('--modes',type=int,default=6)
    p.add_argument('--steps',type=int,default=8)
    p.add_argument('--sites',type=int,default=18)
    p.add_argument('--rounds',type=int,default=10)
    o=p.parse_args()
    if o.fixture:print(json.dumps(fixture()),flush=True)
    if o.background and o.out:run(o)

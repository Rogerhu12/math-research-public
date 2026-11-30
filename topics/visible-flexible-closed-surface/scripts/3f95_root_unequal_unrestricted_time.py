"""Actual Cartesian continuation on the full true grip complement of seed69d.

The three immutable positive-x parents are included exactly as published.
The new tensor uses both signs of x and y, fixes only the actual original grip,
and permits every Cartesian component in every temporal slot. In particular
it imposes no reflected endpoint pair. The target remains the original exact
48-phase complete metric throughout. Finite fit-grid acceptance is followed by
an independent full-span observation; neither is a continuous certificate.
"""
import argparse
import hashlib
import importlib.util
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline

HERE = Path(__file__).resolve().parent
SEED = '69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41'
KERNEL = 'c1f78499e0d33f08854a34a073cac0e2cd6eb121f64402e5f26717aed785cce7'
BACKGROUNDS = [
    'd133c2a7753945b47078cb54aee998cb0ac0f8022ebf8dcb82679f49c231f7c0',
    'cd1e6541ba3004f9b7f4f2884008b160e31d0b089acd8738bfec5a618634a068',
    '34a265c54e87023873702caa88b617464c38b6baf35cd0679007d3196e9e6585',
]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def bases(t, x):
    f = BSpline(t, np.eye(len(t) - 6), 5, extrapolate=False)
    return [np.nan_to_num(f(x, nu=d)[:, 3:-3]) for d in range(3)]


def run(o):
    seedpath = HERE / '3f95_strong_unequal_packet_seed.py'
    kernelpath = HERE / '3f95_root_packet_full_xyz_v5.py'
    if sha(seedpath) != SEED or sha(kernelpath) != KERNEL:
        raise ValueError('changed physical input or kernel')
    root = module('true_unequal_kernel', kernelpath)
    native = module('unequal_native', seedpath)
    native.HERE = HERE if sha(HERE / '3f95_strong_packet_physical_seed.py') == '391960258c8ba130031f325af3ae610e7a11c4ce49cc977decbbc0cd0929a070' else HERE.parent / 'strong-dev'
    root.seed = native.build()
    E = module('elastic_held', HERE / '3f95_root_packet_whole_held_green_v2.py')
    K = module('signed_unequal_price', HERE / '3f95_root_unequal_unrestricted_pricing.py')
    K.progress = E.W.emit
    K.Riesz = E.Elastic
    saved = []
    for j, path in enumerate(o.background):
        if sha(path) != BACKGROUNDS[j]:
            raise ValueError('different actual physical parent')
        with np.load(path, allow_pickle=False) as z:
            if str(z['seed']) != SEED or list(map(str, z['background'])) != BACKGROUNDS[:j]:
                raise ValueError('different marked background chain')
            saved.append({k: z[k].copy() for k in ('C', 'tx', 'ty', 'modes')})
    if len(saved) != 3:
        raise ValueError('all three immutable background fields are required')

    class Basis:
        pass

    b = Basis()
    b.m = o.modes

    def knots(lo, hi, n, joins, extra):
        q = np.unique(np.round(np.r_[np.linspace(lo, hi, n + 1), extra], 15))
        inner = [float(v) for v in q if lo < v < hi and v not in joins]
        return np.r_[[lo] * 6, sorted(inner + list(joins) * 3), [hi] * 6]

    b.tx = knots(-.420, .420, o.x, [-.111, .111], [0., -.25314, .25314])
    b.ty = knots(-.0388, .0388, o.y, [.00464, .00506], root.seed.Y_KNOTS)
    b.shape = (len(b.tx) - 12, len(b.ty) - 12, 2 * b.m + 1, 3)
    # The previous XY-even/Z-odd mask forced reflected endpoint graphs.
    # Release that artificial restriction while preserving the exact same g.
    b.mask = np.ones((2 * b.m + 1, 3))
    ix, iy = np.arange(b.shape[0]) + 3, np.arange(b.shape[1]) + 3
    b.allowed = ((b.tx[ix + 6, None] <= -.111) | (b.tx[ix, None] >= .111)
                 | (b.ty[None, iy + 6] <= .00464) | (b.ty[None, iy] >= .00506))
    mask = b.allowed[:, :, None, None] * b.mask[None, None, :, :]
    project = lambda q: q * mask
    c = np.zeros(b.shape)
    if o.current:
        with np.load(o.current, allow_pickle=False) as z:
            if (str(z['seed']) != SEED or list(map(str, z['background'])) != BACKGROUNDS
                    or not np.array_equal(z['tx'], b.tx) or not np.array_equal(z['ty'], b.ty)):
                raise ValueError('different actual full-held problem')
            c = z['C'].copy()
        if c.shape != b.shape or np.any(c[~b.allowed]):
            raise ValueError('held patch or mode shape')

    def grid(which):
        xx = np.unique(np.r_[b.tx, *[z['tx'] for z in saved],
                             *[-z['tx'] for z in saved]])
        yy = np.unique(np.r_[b.ty, *[z['ty'] for z in saved]])
        x = np.unique(np.r_[np.linspace(-.42, .42, 61 + 20 * which),
                            (xx[:-1] + xx[1:]) / 2, -.111, .111,
                            root.seed.FLAT + root.seed.LENGTH * np.r_[.04, .46, .54, .96],
                            -root.seed.FLAT - root.seed.LENGTH * np.r_[.04, .46, .54, .96]])
        y = np.unique(np.r_[np.linspace(-.0388, .0388, 91 + 24 * which),
                            (yy[:-1] + yy[1:]) / 2, root.seed.Y_KNOTS,
                            .00485, -.00485, .0194, -.0194])
        nt = 24 + 7 * which
        t = np.unique(np.r_[np.pi * (np.arange(nt) + .193 * which) / nt,
                            0., np.pi, 2.653433247750411])
        if which == 0:
            x = np.unique(np.r_[np.linspace(-.42,.42,61),-.111,.111,-.25314,.25314,
                root.seed.FLAT+root.seed.LENGTH*np.r_[.04,.46,.54,.96],
                -root.seed.FLAT-root.seed.LENGTH*np.r_[.04,.46,.54,.96]])
            y = np.unique(np.r_[np.linspace(-.0388,.0388,81),root.seed.Y_KNOTS,
                .00464,.00506,.00485,-.00485,.0194,-.0194])
            t = np.unique(np.r_[np.pi*np.arange(18)/18,0.,np.pi,2.653433247750411])
        E.W.emit('prepare-unequal-full-held-grid', grid=which, axes=[len(x),len(y),len(t)])
        # Native transverse quadrature is transient. Construct it in x chunks
        # while retaining exactly the same complete observation coordinates.
        chunks = [root.Grid(b, x[j:j+16], y, t, 12) for j in range(0,len(x),16)]
        g = chunks[0]
        g.x = x
        g.X = bases(b.tx,x)
        g.target = np.concatenate([z.target for z in chunks],axis=0)
        g.W = np.concatenate([z.W for z in chunks],axis=0)
        g.base = tuple(np.concatenate([z.base[k] for z in chunks],axis=1) for k in range(6))
        del chunks
        frames = np.ones((len(x), 3))
        frames[:, 0] = np.sign(x)
        for z in saved:
            g.X, g.Y = bases(z['tx'], abs(x)), bases(z['ty'], y)
            g.T = root.time_basis(t, int(z['modes']))
            g.base = tuple(p + g.component(z['C'], dx, dy) * frames[None, :, None, :]
                           * np.sign(x)[None, :, None, None] ** dx
                           for p, (dx, dy) in zip(g.base, ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))))
        g.X, g.Y, g.T = bases(b.tx, x), bases(b.ty, y), root.time_basis(t, b.m)
        return g

    gs = [grid(1 if o.observe_dir else 0)]
    if o.observe_dir:
        candidates=[('unchanged-background',np.zeros(b.shape))]
        for path in sorted(o.observe_dir.glob('position-*.npz')):
            with np.load(path,allow_pickle=False) as z:
                if (str(z['seed'])!=SEED or list(map(str,z['background']))!=BACKGROUNDS
                    or not np.array_equal(z['tx'],b.tx) or not np.array_equal(z['ty'],b.ty)):
                    raise ValueError('independent observer input')
                q=z['C'].copy()
            if q.shape!=b.shape or np.any(q[~b.allowed]):raise ValueError('independent held support')
            candidates.append((sha(path),q))
        for identity,q in candidates:
            peak=gs[0].residual(q)[3];site=np.unravel_index(peak.argmax(),peak.shape)
            E.W.emit('independent-full-span-position',field=identity,peak=float(peak.max()),
                site=[float(gs[0].x[site[1]]),float(gs[0].y[site[2]]),float(gs[0].t[site[0]])],
                geometry=gs[0].geometry(q),additional_C0=root.field_bound(q),
                source=sha(__file__),whole_continuous_proof=False)
        return
    o.out.mkdir(parents=True, exist_ok=False)
    previous = sha(o.current) if o.current else None
    E.W.emit('actual-unequal-full-held-start', source=sha(__file__), seed=SEED,
             background=BACKGROUNDS, current=previous, pricing=sha(K.__file__),
             axes=[[len(g.x), len(g.y), len(g.t)] for g in gs],
             free=int(b.allowed.sum() * np.count_nonzero(b.mask)))
    for step in range(1, o.steps + 1):
        before = [float(g.residual(c)[3].max()) for g in gs]
        E.W.emit('begin-unrestricted-physical-step',step=step,before=before)
        dirs, reports = K.proposals(root, b, gs, c, project, o.sites, o.rounds)
        best = None
        for j, d in enumerate(dirs):
            for alpha in (1., .7, .5, .25, .125, .0625, .03125):
                z = c + alpha * d
                if root.field_bound(z) > o.field_bound or np.any(z[~b.allowed]):
                    continue
                peaks = [float(g.residual(z)[3].max()) for g in gs]
                if max(peaks) >= max(before) - 1e-14 or best and max(peaks) >= best[0]:
                    continue
                geo = [g.geometry(z) for g in gs]
                if any(v['K'] > 9.0 or v['min_projection'] < .998 for v in geo):
                    continue
                best = max(peaks), z.copy(), peaks, geo, j, alpha
        if best is None:
            E.W.emit('no-accepted-unequal-full-held-step', step=step, before=before, exchange=reports)
            break
        _, c, peaks, geo, j, alpha = best
        path = o.out / f'position-{step:02}.npz'
        with path.open('xb') as f:
            np.savez_compressed(f, C=c, tx=b.tx, ty=b.ty, modes=b.m,
                allowed=b.allowed, seed=SEED, background=BACKGROUNDS,
                previous=previous or '', source=sha(__file__),
                g_spec='native exact arithmetic mean at j*pi/48, j=0..47',
                support='full signed x/y and unrestricted time components; only the original H is fixed')
        previous = sha(path)
        E.W.emit('accepted-unequal-full-held-step', step=step, field=previous,
                 path=str(path), before=before, after=peaks, geometry=geo,
                 C0=root.field_bound(c), direction=j, alpha=alpha,
                 exchange=reports, whole_continuous_proof=False)
    E.W.emit('unequal-full-held-terminal', field=previous, source=sha(__file__))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--background', type=Path, nargs='+', required=True)
    p.add_argument('--current', type=Path)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--observe-dir', type=Path)
    p.add_argument('--field-bound', type=float, default=1e-4)
    p.add_argument('--x', type=int, default=24)
    p.add_argument('--y', type=int, default=32)
    p.add_argument('--modes', type=int, default=6)
    p.add_argument('--steps', type=int, default=8)
    p.add_argument('--sites', type=int, default=18)
    p.add_argument('--rounds', type=int, default=10)
    run(p.parse_args())

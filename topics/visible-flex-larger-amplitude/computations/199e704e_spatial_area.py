"""Actual spatial continuation with an independently integrated total-area row.

The fixed material map is the saved 68c state on the R1328 body. The target
and its exactly isometric caps do not change. This is a numerical stepper;
sampled guards are never asserted to prove a whole-surface certificate.
"""
import argparse
import hashlib
import importlib
import inspect
import json
import resource
from fractions import Fraction
from pathlib import Path

import numpy as np

mat = importlib.import_module('199e704e_material_dual')
flat = importlib.import_module('199e704e_normal_flat_target')
v = flat.v


def emit(stage, **values):
    print(json.dumps(dict(stage=stage, **values), allow_nan=False), flush=True)


class FixedMaterial:
    def __init__(self, inputs, first, spatial, material):
        self.seed = mat.Seed(inputs, first, spatial)
        self.model = self.seed.world.model
        with np.load(material, allow_pickle=False) as saved:
            self.space = mat.Space(int(saved['parameter_modes']))
            assert str(saved['design']) == mat.DESIGN
            assert str(saved['original_map']) == mat.MAP
            assert np.array_equal(saved['knots'], self.space.bs.t)
            assert str(saved['unchanged_interior_physical_parent']) == self.seed.physical_identity
            self.c = saved['coefficients'].ravel().copy()
        self.material_sha = mat.sha(material)

    def __call__(self, t, u):
        X, W = self.seed.world.physical(t, u)
        inside = t <= mat.END
        if inside.any():
            ti = t[inside]
            _, old, p = mat.frames(self.seed.f, ti, u)
            inverse = np.linalg.inv(old)
            dp = np.stack((inverse[..., 0, 0] / p[..., 2],
                           inverse[..., 0, 1] / p[..., 2],
                           inverse[..., 1, 0] / p[..., 3],
                           inverse[..., 1, 1] / p[..., 3]))
            a, at, au, bt, bu = self.space.fields(self.c, self.space.tables(ti, u))
            lat = p[..., 0] + a
            assert lat.min() > -1e-13 and lat.max() < mat.VB
            aa, rr = mat.profiles(self.seed.f, lat.ravel())
            aa, rr = aa.reshape(lat.shape), rr.reshape(lat.shape)
            vt, vu, qt, qu = dp + np.stack((at, au, bt, bu))
            assert (vt * qu - vu * qt).min() > 0
            coframe = np.stack((aa * vt, aa * vu, rr * qt, rr * qu), -1)
            W[inside] = np.linalg.inv(coframe.reshape((*lat.shape, 2, 2)))
        return X, W


def gauss(edges, order):
    x = np.unique(np.asarray(edges, float))
    x = x[(x >= 0) & (x <= 1)]
    z, w = np.polynomial.legendre.leggauss(order)
    h = np.diff(x) / 2
    return (x[:-1, None] + h[:, None] * (z + 1)).ravel(), (h[:, None] * w).ravel()


def target_area(model):
    ext = flat.extended
    edges = [0., 1., *model.ch.R.t, model.ch.hard, model.ch.transition,
             model.ch.flat, .91, ext.START, ext.EDGE]
    t, w = gauss(edges, 16)
    A, R, *_ = model.newprofiles(t)
    return float(2 * np.pi * np.dot(w, A * R))


def area_row(base, basis, z, edges, order, angles):
    """Integrate area and its full Cartesian first variation on the same body."""
    t, wt = gauss(np.r_[edges, basis.cuts], order)
    u = np.linspace(0, np.pi / 2, angles + 1)
    wu = np.full(angles + 1, np.pi / (2 * angles))
    wu[[0, -1]] *= .5
    area = 0.
    row = np.zeros((3, basis.radials, basis.modes))
    for start in range(0, len(t), 6):
        ti = t[start:start + 6]
        X, _ = base.seed.world.physical(ti, u)
        X += basis.jets(ti, u, z)
        cross = np.cross(X[1], X[2])
        measure = np.linalg.norm(cross, axis=-1)
        normal = cross / measure[..., None]
        weights = 4 * wt[start:start + 6, None] * wu[None, :]
        area += float(np.sum(weights * measure))
        dT = np.cross(X[2], normal)
        dU = np.cross(normal, X[1])
        R, A = basis.tables(ti, u)
        for axis in range(3):
            row[axis] += R[1].T @ (weights * dT[..., axis]) @ A[axis][0]
            row[axis] += R[0].T @ (weights * dU[..., axis]) @ A[axis][1]
    return area, (row.reshape(3, -1) * basis.scale).ravel()


def solver_with_area(row, gap):
    # Keep the published, actual nonlinear exchange and all curvature/radius
    # cones. Insert only one area equality into its existing trust-region QP.
    source = inspect.getsource(flat.rms_step)
    marker = 'rows=[sparse.eye(n),-sparse.eye(n)];rhs=[np.ones(n),np.ones(n)];cones=[clarabel.NonnegativeConeT(n)]*2'
    assert source.count(marker) == 1
    extra = ('\n    ar=AREA_ROW[basis.indices]*trust; norm=max(np.linalg.norm(ar),1e-12)'
             '\n    rows.append(sparse.csr_matrix((ar/norm)[None,:]))'
             '\n    rhs.append(np.array([AREA_GAP/norm]));cones.append(clarabel.ZeroConeT(1))')
    namespace = dict(flat.__dict__, AREA_ROW=row, AREA_GAP=gap)
    exec(compile(source.replace(marker, marker + extra), '<published-rms-step-with-area>', 'exec'), namespace)
    return namespace['rms_step']


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('inputs', 'first', 'spatial', 'material', 'partition', 'output'):
        p.add_argument(name, type=Path)
    p.add_argument('--order', type=int, default=7)
    p.add_argument('--angles', type=int, default=128)
    p.add_argument('--modes', type=int, default=14)
    p.add_argument('--trust', type=float, default=.0003)
    p.add_argument('--waves', type=int, default=7)
    p.add_argument('--work-stride', type=int, default=3)
    p.add_argument('--work-angles', type=int, default=93)
    p.add_argument('--start', type=Path)
    p.add_argument('--proposal', type=Path)
    p.add_argument('--station', type=float, nargs=2, action='append', default=[])
    p.add_argument('--probe', action='store_true')
    a = p.parse_args(); a.output.mkdir(parents=True, exist_ok=True)
    base = FixedMaterial(a.inputs, a.first, a.spatial, a.material)
    basis = flat.ShoulderBasis(2 * np.arange(a.modes), broad=True)
    edges = list(map(float, map(Fraction, json.loads(a.partition.read_text()))))
    edges += list(np.linspace(.993, 1., 24))
    z = np.zeros(basis.size)
    if a.start:
        with np.load(a.start, allow_pickle=False) as saved:
            assert str(saved['metric']) == mat.DESIGN
            assert str(saved['material']) == base.material_sha
            assert str(saved['physical']) == base.seed.physical_identity
            assert np.array_equal(saved['knots'], basis.spline.t)
            assert np.array_equal(saved['harmonics'], basis.harmonics)
            assert saved['coordinates'].shape == z.shape
            z = saved['coordinates'].copy()
        emit('actual_start', state_sha256=mat.sha(a.start))
    target = target_area(base.model)
    area, row = area_row(base, basis, z, edges, a.order, a.angles)
    emit('whole_area_differential', area=area, target=target, gap=target-area,
         ppm=1e6*(area/target-1), full_columns=basis.size,
         active_columns=len(basis.indices), row_norm=float(np.linalg.norm(row[basis.indices])),
         material=base.material_sha, physical=base.seed.physical_identity)
    flat.save_state(a.output/'area-row.npz', row=row, area=area, target=target,
                    knots=basis.spline.t, harmonics=basis.harmonics)
    if a.probe:
        return
    t0, u0 = v.mesh(base.model.g)
    t = np.unique(np.r_[t0[::a.work_stride], basis.cuts, (basis.cuts[:-1]+basis.cuts[1:])/2,
        base.model.g.base.ends, base.model.g.sp.t, base.model.g.conformal_breaks,
        .11464285714285716, .1351712121212121, .13534090909090907, .182957672])
    u = np.unique(np.r_[np.linspace(0,np.pi/2,a.work_angles),u0[::2],
                        .027240391996316563,.07427681551965723,.07662421106316569,.1324])
    if a.station:
        extra = np.asarray(a.station)
        assert np.all((extra[:,0] >= 0) & (extra[:,0] <= 1))
        assert np.all((extra[:,1] >= 0) & (extra[:,1] <= np.pi/2))
        t = np.unique(np.r_[t,extra[:,0]])
        u = np.unique(np.r_[u,extra[:,1]])
    emit('work_grid_start', radial=len(t), angular=len(u),
         original_grid=[len(t0),len(u0)], peak_rss_kb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    if a.proposal:
        with np.load(a.proposal, allow_pickle=False) as saved:
            assert str(saved['metric']) == mat.DESIGN
            assert str(saved['material']) == base.material_sha
            assert str(saved['physical']) == base.seed.physical_identity
            assert np.array_equal(saved['knots'], basis.spline.t)
            assert np.array_equal(saved['harmonics'], basis.harmonics)
            assert np.array_equal(saved['coordinates'], z)
            direction = saved['direction'].copy()
            assert direction.shape == z.shape and np.isfinite(direction).all()
        emit('restored_actual_proposal', sha256=mat.sha(a.proposal))
    else:
        X,W=v.fetch(base,t,u)
        X+=basis.jets(t,u,z)
        emit('work_grid_returned', peak_rss_kb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        direction=solver_with_area(row,target-area)(t,u,X,W,basis,a.trust,5.,a.waves)
        flat.save_state(a.output/'proposal.npz', direction=direction, coordinates=z, knots=basis.spline.t,
            harmonics=basis.harmonics, material=base.material_sha,
            physical=base.seed.physical_identity, metric=mat.DESIGN,
            first_variation=float(row@direction), desired_change=target-area)
        del X, W
    fractions=(0.,1.,.5,.25,.125,.0625,.025,.01)
    states=[z+f*direction for f in fractions]
    work=v.audit(base,basis,t0,u0,states)
    gt=np.unique(np.r_[t0,t0[:-1]+.213*np.diff(t0)])
    gu=np.unique(np.r_[u0,u0[:-1]+.213*np.diff(u0)])
    guard=v.audit(base,basis,gt,gu,states)
    eligible=[i for i in range(1,len(fractions))
              if v.guard(work[i],work[0]) and v.guard(guard[i],guard[0])]
    if not eligible:
        emit('no_step_on_two_grids', fractions=fractions, work=work, guard=guard)
        return
    for i in sorted(eligible, key=lambda i:max(work[i]['peak'],guard[i]['peak'])):
        actual, _=area_row(base,basis,states[i],edges,a.order+2,2*a.angles)
        if abs(actual-target) >= abs(area-target):
            continue
        dest=a.output/'physical.npz'
        flat.save_state(dest,coordinates=states[i],knots=basis.spline.t,
            harmonics=basis.harmonics,metric=mat.DESIGN,material=base.material_sha,
            physical=base.seed.physical_identity,fraction=fractions[i],
            area=actual,target=target)
        emit('actual_space_step',fraction=fractions[i],state_sha256=mat.sha(dest),
             area=actual,target=target,ppm=1e6*(actual/target-1),
             work=work[i],guard=guard[i],continuous_certificate=False)
        return
    emit('no_actual_area_improvement', eligible=eligible)


if __name__ == '__main__':
    main()

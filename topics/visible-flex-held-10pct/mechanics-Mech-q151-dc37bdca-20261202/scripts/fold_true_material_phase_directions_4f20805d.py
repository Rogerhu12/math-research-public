"""Fixed-C/S tests of every exact five-degree material snapshot against the retained Fourier shell."""
from copy import copy

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import amplitude_local_angular_order_4f20805d as angular
import amplitude_radial_equilibrium_4f20805d as radial
import single_F5_material_direction_4f20805d as single
from free_shell_4f20805d import FreeShell

require = single.require
DEGREES = tuple(range(5, 180, 5))


def material_columns(old, view, chart, q, u, side, markers=False):
    """Each column plus its legacy trial seed equals the exact material F(angle) minus A."""
    geom = old._geom
    scale = np.longdouble(old.scale * 150 / geom.height)
    base = np.asarray(geom.jets(chart, q, u, side=side, markers=markers), dtype=np.longdouble)
    result = []
    for angle in DEGREES:
        y = geom.jets(chart, q, u, alpha=np.deg2rad(angle), side=side, markers=markers)
        raw = (np.asarray(y, dtype=np.longdouble) - base) * scale
        seed = old.phase_seed(angle)
        require(np.count_nonzero(seed[:old.basis.size]) == 0, 'Nonzero bulk coefficient in original phase seed')
        for c, col in zip(seed[old.basis.size:], view.basis.extra, strict=True):
            if c != 0:
                raw -= np.multiply(c, col, dtype=np.longdouble)
        result.append(np.asarray(raw, dtype=float))
    return result


class MaterialTests(FreeShell):
    def sample(self, chart, q, u, side):
        old = self.phase_parent
        view = old.sample(chart, q, u, side)
        extra = material_columns(old, view, chart, q, u, side)
        view.basis = copy(view.basis)
        view.basis.extra = [*view.basis.extra, *(f / s for f, s in zip(extra, self.phase_units, strict=True))]
        view.size = self.size
        return view


def extend(old):
    new = copy(old)
    new.__class__ = MaterialTests
    new.phase_parent = old
    g = old.grid
    native = [np.empty_like(g.y0) for _ in DEGREES]
    visit = np.zeros(len(g.q), dtype=int)
    for side in (1, -1):
        for chart in ('shoulder', 'cap'):
            rows = np.flatnonzero((g.side == side) & ((g.dq < 0) == (chart == 'shoulder')))
            for start in range(0, len(rows), 8):
                ix = rows[start:start+8]
                view = copy(old)
                view.basis = copy(old.basis)
                view.basis.extra = [f[:, ix] for f in old.basis.extra]
                extra = material_columns(old, view, chart, g.q[ix], g.u, side)
                for f, block in zip(native, extra, strict=True):
                    f[:, ix] = block
                visit[ix] += 1
    require(np.all(visit == 1), 'Incomplete original 64-ring native charts')
    norms = np.sqrt([np.einsum('dquc,dquc,qu->', f, f, old.weights / old.area, optimize=True) for f in native])
    require(np.isfinite(norms).all(), 'Nonfinite native material snapshot displacement')
    # A coordinate unit, not a rank decision. Transfer and reference actions below determine resolution.
    units = np.maximum(norms, 1e-7)
    for f, s in zip(native, units, strict=True):
        f /= s
    new.phase_units = units
    new.basis = copy(old.basis)
    new.basis.extra = [*old.basis.extra, *native]
    new.size = old.size + len(DEGREES)
    new.s = copy(old.s)
    new.s.basis, new.s.size = new.basis, new.size + 2
    new.s.xrest = np.zeros(new.s.size)
    new.s._last = new._reference = None
    new.gauge = new.pose_rows(new.registration_weights, g.yr[0])
    new.observables = angular.material_rows(new)
    row_error = max(np.max(abs(new.gauge[:, :old.size] - old.gauge)),
                    np.max(abs(new.observables[:, :old.size] - old.observables)))
    require(row_error < 1e-9, 'Old six gauge rows or two harmonic measurements changed')
    new.gauge[:, :old.size] = old.gauge
    new.observables[:, :old.size] = old.observables
    # Compare reconstructed physical F at independent shoulder/cap samples, including polar markers.
    transfer = np.zeros((len(DEGREES), 6))
    sampler = np.zeros_like(transfer)
    for chart, side, q, u, _ in single.probe_sets(old):
        v = new.sample(chart, q, u, side)
        v0 = old.sample(chart, q, u, side)
        direct = material_columns(old, v0, chart, q, u, side, markers=True)
        for j, degree in enumerate(DEGREES):
            target = single.direct_source(old, chart, q, u, side, float(degree))
            column = v.basis.extra[len(old.basis.extra)+j]
            recovered = v0.jets(old.phase_seed(degree)) + units[j]*column
            e = np.max(abs(target-recovered), axis=(1,2,3)) / np.maximum(1., np.max(abs(target),axis=(1,2,3)))
            transfer[j] = np.maximum(transfer[j],e)
            d = direct[j] / units[j]
            ep = np.max(abs(d-column),axis=(1,2,3)) / np.maximum(1.,np.max(abs(d),axis=(1,2,3)))
            sampler[j] = np.maximum(sampler[j],ep)
    native_replay = np.zeros_like(transfer)
    jj = np.array([0, 3, 17, 41, 79, 103, 127])
    for side in (1, -1):
        for chart in ('shoulder', 'cap'):
            rows=np.flatnonzero((g.side==side)&((g.dq<0)==(chart=='shoulder')))
            ii=rows[np.linspace(0,len(rows)-1,7,dtype=int)]
            view=new.sample(chart,g.q[ii],g.u[jj],side)
            for j,f in enumerate(native):
                z=f[:,ii][:,:,jj]
                u=view.basis.extra[len(old.basis.extra)+j]
                native_replay[j]=np.maximum(native_replay[j],np.max(abs(u-z),axis=(1,2,3))/
                                             np.maximum(1.,np.max(abs(z),axis=(1,2,3))))
    require(np.max(transfer)<1e-7,'An augmented seed failed to reproduce its true marked snapshot')
    return new, dict(degrees=list(DEGREES), raw_weighted_jet_norm=norms.tolist(), coordinate_units=units.tolist(),
        retained_control_row_error=float(row_error), true_snapshot_replay_max_by_jet=transfer.tolist(),
        normalized_marker_check_by_jet=sampler.tolist(), normalized_native_replay_by_jet=native_replay.tolist(), same_material_marker_cancels_in_true_difference=True)


def coordinates(old, new, D, geometry):
    n, m = old.size, len(DEGREES)
    H = old.reference_stiffness()
    hv = new.hessian_action(np.zeros(new.size))
    e = np.zeros((new.size, m))
    e[n:] = np.eye(m)
    border = np.column_stack([hv(v) for v in e.T])
    rows = np.vstack((new.gauge, new.projected_equator(np.pi/2)[1]))
    scale = np.linalg.norm(rows[:,:n], axis=1)
    require(np.all(scale>0), 'Degenerate original C/S or body rows')
    y, _, rank, _ = np.linalg.lstsq(rows[:,:n]/scale[:,None], -rows[:,n:]/scale[:,None], rcond=None)
    require(rank==8, 'Incomplete original fixed-amplitude section')
    gd = D.T@(H@D)
    chol = cho_factor((gd+gd.T)*.5, lower=True)
    y -= D@cho_solve(chol,D.T@(H@y+border[:n]))
    old_action = H@y+border[:n]
    new_action = border[:n].T@y+border[n:]
    lifted_gram = y.T@old_action+new_action
    primary = np.vstack((y,np.eye(m)))
    # The central 85/95 chord is a linear combination of the same 35 real material fields.
    weights=np.zeros((m,m+1));weights[:,:m]=np.eye(m)
    for angle,weight in ((85,.5),(95,.5),(90,-1.)):
        j=DEGREES.index(angle);weights[j,-1]=weight*new.phase_units[j]
    V=primary@weights
    actions=np.column_stack([hv(v) for v in V.T])
    projected=D.T@actions[:n]
    leakage=cho_solve(chol,projected)
    gram=(V.T@actions); gram=(gram+gram.T)*.5
    raw=weights.T@lifted_gram@weights
    value=np.diag(gram)
    err=(abs(value-np.diag(raw)) + np.maximum(0.,np.sum(projected*leakage,axis=0))
         +128*np.finfo(float).eps*np.maximum(1.,np.linalg.norm(V,axis=0)*np.linalg.norm(actions,axis=0)))
    sampler=np.maximum(np.max(geometry['normalized_marker_check_by_jet'],axis=1),
                       np.max(geometry['normalized_native_replay_by_jet'],axis=1))
    sampler=np.r_[sampler,np.max(sampler[[DEGREES.index(i) for i in (85,90,95)]])]
    ok=(value>32*err)&(sampler<1e-7)
    unit=np.ones(len(value));unit[ok]=np.sqrt(value[ok])
    V/=unit
    controls=rows@V
    ok &= np.max(abs(controls),axis=0)<1e-8
    finite=np.isfinite(V).all() and np.isfinite(gram).all() and np.isfinite(controls).all()
    require(finite, 'Nonfinite feasible material coordinates')
    labels=[str(a) for a in DEGREES]+['85/95 central chord']
    per=[]
    for j,label in enumerate(labels):
        per.append(dict(direction=label,native_direct_curvature=float(value[j]),
            border_curvature=float(raw[j,j]),observed_reference_error=float(err[j]),
            native_reference_resolved=bool(ok[j]),normalized_marker_error=float(sampler[j]),
            constraint_inf=float(np.max(abs(controls[:,j]))),old_leakage_dual_weight=float(np.linalg.norm(leakage[:,j])/unit[j])))
    return V, ok, per, dict(native_reference_h_mm=old.h,full_prior_dimension=n,
        prior_fixed_section_dimension=D.shape[1],new_test_columns=m,
        native_residual_gram_eigenvalues=np.linalg.eigvalsh(gram[:m,:m]).tolist(),
        joint_natural_coordinate_rank_certified=False,all_legacy_directions_retained=True),border,gram

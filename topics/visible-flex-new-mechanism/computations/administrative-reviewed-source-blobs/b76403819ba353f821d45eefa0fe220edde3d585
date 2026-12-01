"""Fit the current complete endpoint distance graph and both grids through the actual positive area root."""
import numpy as np
from scipy.optimize import linprog
from r938_chord_and_area_derivatives_of_the_actual_spectral_curvature_and_two_ordered_contacts import (
    RootDifferential,profiles,time_weights,physical_rows)

def chord_differential(shells,op,pair,load,P):
    sh=shells[-1];idx={tuple(v):i for i,v in enumerate(sh.mesh.labels)}
    i,j=[idx[tuple(v)] for v in load['labels']]
    end=op.terminal()
    d=sh.end[i,0]-sh.end[j,0]+(sh.B[i,0]-sh.B[j,0])@end
    length=np.linalg.norm(d)
    if not length>0:return None
    unit=d/length
    # Direct position columns and the common linear-map columns of the current
    # transformed observer. The actual implicit chord and area root both vary.
    J=np.concatenate((np.outer(sh.B[i,0]-sh.B[j,0],unit),np.outer(d,unit)))
    local,terminal=RootDifferential(op,1.,pair).pull(J)
    return (P[:,-1,None,None]*(local+terminal)).ravel()

def direction(shells, op, pair, active, current, trust, round_id, image_load, diameter):
    active = sorted(set(float(t) for t in active if t > 0.))
    P = profiles(shells[0].nodes, active)
    P_end = P[:, -1, None, None]
    rows, tags, values, times = [], [], [], []
    for t in active:
        pull = RootDifferential(op, t, pair)
        local = (P @ time_weights(shells[0].nodes, t))[:, None, None]
        for sh in shells:
            for k, v, J, M in physical_rows(sh, op, t, pull):
                rows.append((local*J + P_end*M).ravel())
                values.append(v)
                tags.append(k)
                times.append(t)
    if image_load is not None:
        gradient=chord_differential(shells,op,pair,image_load,P)
        if gradient is not None:
            # Deleting this edge blocks this one obtained assignment only.
            # The entire material graph is independently rebuilt on an accepted trial.
            unit=max(.035*diameter,1.e-10)
            rows.append(-image_load['sign']*gradient/unit)
            tags.append(4);values.append(1.+max(0.,image_load['pair_fraction'])/unit);times.append(1.)
    mat = np.asarray(rows)
    tags, values = np.asarray(tags), np.asarray(values)
    scale = np.r_[np.maximum(current, 1.e-6),1.]
    slopes = mat / scale[tags, None]
    levels = values / scale[tags]
    # Include different times and both physical grids in the descent space.
    chosen = []
    for k in range(5):
        ids = np.flatnonzero(tags == k)
        for j in ids[np.argsort(-levels[ids])[:9]]:
            chosen.append(j)
        for t in active:
            sub = ids[np.array(times)[ids] == t]
            if len(sub):
                chosen.append(sub[np.argmax(levels[sub])])
    # Each generator is a single genuine Cartesian perturbation. Column scaling
    # tempers the large Hessians of small patches before selecting directions.
    sensitivity = np.maximum(1., np.max(np.abs(slopes), axis=0))
    bank = []
    for j in dict.fromkeys(chosen):
        v = -slopes[j] / sensitivity**2
        vnorm = np.max(np.abs(v))
        if vnorm > 1.e-16:
            bank.append(v/vnorm)
    if not bank:
        return None, dict(rows=len(tags), reason='zero true physical differential')
    bank = np.stack(bank)
    D = slopes @ bank.T
    m = len(bank)
    A = np.zeros((len(tags)+1, 2*m+5))
    A[:-1, :m] = D
    A[:-1, m:2*m] = -D
    A[np.arange(len(tags)), 2*m+tags] = -1.
    A[-1, :2*m] = 1.
    cost = np.r_[np.full(2*m, 1.e-7), [1., .045, .075, .035, .13]]
    # e[0] is always the worst fixed-g operator error. Geometry and the lower
    # eigenvalue have separate budgets so one clipped quantity cannot vanish.
    cap = [1.00001, 1.003, 1.003, 1.0015, None]
    solution = linprog(cost, A_ub=A, b_ub=np.r_[-levels, trust],
                       bounds=[(0., trust)]*(2*m)+[(0., u) for u in cap], method='highs')
    meta = dict(rows=len(tags), directions=m, frame_count=len(P),
                times=active, unlabelled_source_edge=image_load, status=int(solution.status), message=solution.message,
                source='implicit area and chord of the same position and both short-moment rules')
    if not solution.success:
        return None, meta
    small = ((solution.x[:m]-solution.x[m:2*m]) @ bank).reshape(len(P), *op.q.shape[1:])
    step = np.einsum('pf,pkd->fkd', P, small, optimize=True)
    meta.update(max_control=float(np.max(np.abs(step))),
                predicted=(solution.x[2*m:]*scale).tolist())
    return step, meta

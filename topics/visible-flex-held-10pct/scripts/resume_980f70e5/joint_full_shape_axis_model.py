"""Fit one common raw direction to the original cap and shoulder responses.

The output is only a finite linear model. Nonlinear returns on both original
sides must accept the same complete raw words before any improvement is claimed.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize


def read(path):
    return json.loads(Path(path).read_bytes())


def build(cap, shoulder, turn=None):
    assert cap['identity']['canonical_curve'] == shoulder['binding']['raw']
    c, s = cap['response'], shoulder['endpoint']
    a = c['unprojected']['actual']
    labels = c['unprojected']['labels']
    expected = ['z' + x.split('-')[1] if x.startswith('vertical-') else
                'p' + x.split('-')[1] for x in labels[6:]]
    assert expected == s['columns'] == shoulder['cone']['columns']
    variable_count = 6 + len(s['columns'])
    assert len(a['variations']) == variable_count
    units = np.array([q['z'] for q in c['units']] + [q['p'] for q in c['units']])
    assert np.array_equal(units, shoulder['axis6']['columnScale'])
    groups = []

    def add(name, base, matrix, floor=0.):
        b, A = np.atleast_1d(base).astype(float), np.atleast_2d(matrix).astype(float)
        assert A.shape == (len(b), variable_count)
        scale = max(np.linalg.norm(b), floor)
        assert scale > 0 and np.isfinite(A).all() and np.isfinite(b).all()
        groups.append(dict(name=name, base=b, matrix=A, scale=scale))

    def extended(A):
        A = np.atleast_2d(A)
        return np.hstack((np.zeros((len(A), 6)), A * units))

    for side in ['inner', 'outer']:
        b = np.array(a[side]['signed'])
        A = np.array([v[side]['signed'] for v in a['variations']]).T
        w = np.ones(len(b)) / np.sqrt(2)
        w[0] = 1
        add('cap_' + side + '_dn', b * w, A * w[:, None], 1e-11)
        if side == 'outer':
            k = 2 * np.arange(len(b))
            add('cap_outer_mixed', b * k * w, A * (k * w)[:, None], 1e-10)
    for k in range(2):
        b = [c['axis_baseline_frozen'][k]]
        A = [[row[k] for row in c['axis_polar'] + c['axis_shape']]]
        add('cap_axis_' + str(k), b, A, 1e-12)
    turn_data = turn if turn is not None else c
    if 'outer_turn_unprojected' in turn_data:
        row = turn_data['outer_turn_unprojected']
        assert len(row) == variable_count + 1
        add('cap_quarter_turn', row[:1], [row[1:]], 1e-12)
    add('shoulder_endpoint', s['base'], extended(s['J']))
    add('shoulder_mean', [s['base'][-1]], extended([s['J'][-1]]), 1e-10)
    cone = shoulder['cone']
    for name in ['M', 'N']:
        lo = 32 if name == 'M' else 33
        b = np.array(cone['base'][name][lo:])
        A = np.array(cone[name])[:, lo:].T
        add('cone_tail_' + name, b, extended(A), 1e-10)
    for name, b, A in zip(shoulder['axis6']['labels'], shoulder['axis6']['at_zero'], shoulder['axis6']['jacobian']):
        add('shoulder_' + name, [b], extended([A]), 1e-11)
    # The material gap is a lower-bound condition, not a value to drive to zero.
    # Keep this already-paid material motion essentially unchanged at this step.
    add('material_gap_change', [0], extended([s['gapJac']]), 1e-6)
    return groups, units


def fit(groups, weights, radius):
    A = np.vstack([g['matrix'] * weights.get(g['name'], 1.) / g['scale'] for g in groups])
    b = np.concatenate([g['base'] * weights.get(g['name'], 1.) / g['scale'] for g in groups])
    u, sig, vh = np.linalg.svd(A, full_matrices=False)
    rhs = u.T @ b

    def solution(lam):
        filt = np.divide(sig, sig**2 + lam, out=np.zeros_like(sig), where=(sig**2 + lam > 0))
        return -vh.T @ (filt * rhs)

    lam = 0.
    if np.linalg.norm(solution(lam)) > radius:
        high = sig[0]**2
        while np.linalg.norm(solution(high)) > radius:
            high *= 10
        lam = brentq(lambda z: np.linalg.norm(solution(z))-radius, 0., high, xtol=1e-24)
    x = solution(lam)
    rows = {}
    for g in groups:
        new = g['base'] + g['matrix'] @ x
        rows[g['name']] = dict(before=float(np.linalg.norm(g['base'])), after=float(np.linalg.norm(new)),
                               ratio=float(np.linalg.norm(new)/g['scale']), peak=float(np.max(abs(new))))
    active = [v['ratio'] for k,v in rows.items() if k != 'material_gap_change']
    return dict(coordinates=x.tolist(), norm=float(np.linalg.norm(x)), ridge=float(lam),
                maximum_group_ratio=max(active), weighted_norm=float(np.linalg.norm(A @ x+b)),
                weights=weights, radius=radius, groups=rows,
                singular_extremes=[float(sig[0]),float(sig[-1])])


def minimax(groups, radius):
    variable_count = groups[0]['matrix'].shape[1]
    raw = [(g['matrix']/g['scale'],g['base']/g['scale']) for g in groups]
    _,sig,vh=np.linalg.svd(np.vstack([A for A,b in raw]),full_matrices=False)
    T=vh.T/np.sqrt(np.maximum(sig,1e-14))
    data=[(A@T,b) for A,b in raw]
    def constraints(v):
        z,t=v[:-1],v[-1]
        return np.r_[[t-np.linalg.norm(A@z+b) for A,b in data],radius-np.linalg.norm(T@z)]
    def jacobian(v):
        z=v[:-1];out=[]
        for A,b in data:
            r=A@z+b;n=np.linalg.norm(r)
            out.append(np.r_[-A.T@r/max(n,1e-100),1.])
        x=T@z
        out.append(np.r_[-T.T@x/max(np.linalg.norm(x),1e-100),0.])
        return np.array(out)
    x0=np.r_[np.zeros(variable_count),1.1]
    opt=minimize(lambda v:v[-1],x0,jac=lambda v:np.r_[np.zeros(variable_count),1.],
                 method='SLSQP',constraints=[dict(type='ineq',fun=constraints,jac=jacobian)],
                 bounds=[(None,None)]*variable_count+[(0.,None)],
                 options=dict(maxiter=800,ftol=1e-11))
    x=T@opt.x[:-1]
    rows={g['name']:dict(before=float(np.linalg.norm(g['base'])),
                        after=float(np.linalg.norm(g['base']+g['matrix']@x)),
                        ratio=float(np.linalg.norm(g['base']+g['matrix']@x)/g['scale']),
                        peak=float(np.max(abs(g['base']+g['matrix']@x)))) for g in groups}
    return dict(coordinates=x.tolist(),norm=float(np.linalg.norm(x)),radius=radius,
                maximum_group_ratio=max(v['ratio'] for v in rows.values()),
                weighted_norm=float(np.linalg.norm([v['ratio'] for v in rows.values()])),
                method='minimax group L2 norm, complete original linear model',groups=rows,
                solver_success=bool(opt.success),solver_message=str(opt.message),
                constraint_minimum=float(constraints(opt.x).min()),iterations=int(opt.nit))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('cap', type=Path)
    p.add_argument('shoulder', type=Path)
    p.add_argument('out', type=Path)
    p.add_argument('--turn', type=Path)
    a = p.parse_args()
    cap, shoulder = read(a.cap), read(a.shoulder)
    groups, units = build(cap, shoulder, read(a.turn) if a.turn else None)
    candidates = []
    for radius in [0.25, 0.5, 1., 2., 4.]:
        for cap_weight in [.5, 1., 2., 4.]:
            weights = {g['name']:cap_weight for g in groups if g['name'].startswith('cap_')}
            weights['material_gap_change'] = 1
            candidates.append(fit(groups, weights, radius))
        candidates.append(minimax(groups,radius))
    physical_floors={'cap_inner_dn':1e-9,'cap_axis_0':1e-10,'cap_axis_1':1e-10,
                     'cap_quarter_turn':1e-9,'shoulder_radius_x':1e-9,'shoulder_radius_y':1e-9}
    physical=[{**g,'scale':max(g['scale'],physical_floors.get(g['name'],0.))} for g in groups]
    for radius in [.25,.5,1.,2.,4.]:
        for sw in [1.,2.,4.,8.]:
            weights={g['name']:sw for g in physical if g['name'].startswith('shoulder_')}
            value=fit(physical,weights,radius)
            value['normalization']='physical-small-seam-floors'
            value['physical_floors']=physical_floors
            candidates.append(value)
    candidates.sort(key=lambda v:(v['maximum_group_ratio'],v['weighted_norm']))
    out = dict(raw=shoulder['binding']['raw'], mode_order=shoulder['endpoint']['columns'], units=units.tolist(),
               polar_units=[2e-5,5e-5,5e-5,5e-5,5e-5,1e-8], cap_sha256=hashlib.sha256(a.cap.read_bytes()).hexdigest(),
               shoulder_sha256=hashlib.sha256(a.shoulder.read_bytes()).hexdigest(),
               method='complete original finite model, group-normalized least squares with an L2 trust radius',
               warning='linear prediction only; no new physical curve accepted', candidates=candidates)
    a.out.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in candidates[0].items() if k != 'coordinates'},indent=2))


if __name__ == '__main__':
    main()

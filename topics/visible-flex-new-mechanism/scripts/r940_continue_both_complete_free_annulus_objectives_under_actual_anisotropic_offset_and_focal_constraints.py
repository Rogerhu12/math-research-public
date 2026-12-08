"""Continue the two complete physical annulus objectives using the sampled focal and transverse-ray constraints."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog

from all_soft_release import FREQ, H, MODES, WAVE, direction, envelope, gate, prices
from anisotropic_ray_test import frames
from broad_profile import mul
from cubic_projected_rolling import annular_levels
from joined_material import member
from signed_support_pressure import physical_coarea_adjoint
from true_two_ends import solve

RADIUS = .934
DIAMETER = 9.34
RAY = np.array([1., .116, 4.])
SUPPORT_FLOOR = .005
WIDTH = len(MODES)
COMPONENT = np.array([m[0] for m in MODES])
WAVENUMBER = np.linalg.norm(WAVE, axis=1)


def evaluate_geometry(z, physical):
    inputs = dict(z, W6=physical)
    points, normal, curvatures, part, _, _, _ = frames(inputs)
    radius = np.linalg.norm(points, axis=1)
    support = ((points - RADIUS * normal) * normal) @ RAY
    margins = np.column_stack((1. / RADIUS - np.max(abs(curvatures), axis=1),
                               support - SUPPORT_FLOOR, DIAMETER - 2 * radius))
    if not np.isfinite(margins).all():
        raise ArithmeticError('nonfinite physical geometry')
    return normal, curvatures, part, margins


def selected_stations(z, part, margins):
    # Each angular/radial block contributes its actual worst station for each gate.
    # All stations are rechecked on every physical trial.
    chosen = []
    for number, key in enumerate(('strip_shape', 'side_shape', 'cap_shape')):
        ids = np.flatnonzero(part == number)
        shape = tuple(z[key])
        if len(shape) == 4 and np.prod(shape[:2]) == len(ids):
            nr, na = shape[:2]
            grid = ids.reshape(nr, na)
            groups = (grid[np.ix_(rows, angles)].ravel()
                      for rows in np.array_split(np.arange(nr), min(nr, 8))
                      for angles in np.array_split(np.arange(na), min(na, 16)))
        else:
            # The unstructured cap records ordinary two-jets in one flat vertex array.
            # Subdivide by its actual physical radial and azimuthal coordinates.
            X = z['W6'][ids, 0]
            angle = np.mod(np.arctan2(X[:, 2], X[:, 0]), 2*np.pi)
            radii = np.hypot(X[:, 0], X[:, 2])
            groups = (ids[rr[np.argsort(angle[rr])][aa]]
                      for rr in np.array_split(np.argsort(radii), min(8,len(ids)))
                      for aa in np.array_split(np.arange(len(rr)), min(16,len(rr))))
        for subset in groups:
            chosen.extend(subset[np.argmin(margins[subset], axis=0)])
    return np.unique(chosen)


def individual_fields(W, height):
    # Material derivatives of every scalar world field in the original two charts.
    shield = gate(W, height)
    xyz, a, b = W[:, 0], W[:, 1], W[:, 2]
    output = np.empty((len(W), 6, WIDTH))
    for m, (component, ix, iy, iz) in enumerate(MODES):
        jet = shield.copy()
        for axis, k in enumerate((ix, iy, iz)):
            if not k:
                continue
            omega = FREQ * k
            sine, cosine = np.sin(omega * xyz[:, axis]), np.cos(omega * xyz[:, axis])
            if axis == component:
                value, d1 = sine, omega * cosine
            else:
                value, d1 = cosine, -omega * sine
            d2 = -omega ** 2 * value
            f = W[:, :, axis] * d1[:, None]
            f[:, 0] = value
            for q, prod in enumerate((a[:, axis]**2, a[:, axis]*b[:, axis], b[:, axis]**2), 3):
                f[:, q] += d2 * prod
            jet = mul(jet, f)
        output[:, :, m] = jet
    return output


def geometry_rows(z, N, ids):
    W = z['W6'][ids]
    n = N[ids]
    jets = individual_fields(W, float(z['L']))
    X, E, second = W[:, 0], W[:, 1:3], W[:, 3:6]
    g = E @ E.transpose(0, 2, 1)
    l, m, k = np.einsum('nij,nj->ni', second, n).T
    B = np.empty_like(g)
    B[:, 0, 0], B[:, 0, 1], B[:, 1, 0], B[:, 1, 1] = l, m, m, k
    vals = np.empty((len(ids), 2))
    vectors = np.empty_like(g)
    for i in range(len(ids)):
        vals[i], vectors[i] = eigh(B[i], g[i], check_finite=False)
    dphi = jets[:, 1:3]
    scalar_rows, budgets = [], []
    for j in range(2):
        v = vectors[:, :, j]
        vv = np.stack((v[:, 0]**2, 2*v[:, 0]*v[:, 1], v[:, 1]**2), axis=1)
        unit = np.einsum('ni,nij->nj', v, E)
        acceleration = np.einsum('ni,nij->nj', vv, second)
        conn = np.einsum('nij,nj->ni', E, acceleration)
        christoffel = np.linalg.solve(g, conn[..., None])[..., 0]
        hess = np.einsum('ni,nij->nj', vv, jets[:, 3:6])
        hess -= np.einsum('ni,nij->nj', christoffel, dphi)
        derivative = (n[:, COMPONENT] * hess -
                      2 * vals[:, j, None] * unit[:, COMPONENT] * np.einsum('ni,nij->nj', v, dphi))
        for sign in (-1, 1):
            scalar_rows.append(sign * derivative)
            budgets.append(1 / RADIUS - sign * vals[:, j])
    w = (X - 2 * RADIUS * n) * RAY
    tangent = np.linalg.solve(g, np.einsum('nij,nj->ni', E, w)[..., None])[..., 0]
    dp = n[:, COMPONENT] * (RAY[COMPONENT] * jets[:, 0] - np.einsum('ni,nij->nj', tangent, dphi))
    support = ((X - RADIUS * n) * n) @ RAY
    scalar_rows.append(-dp)
    budgets.append(support - SUPPORT_FLOOR)
    radius = np.linalg.norm(X, axis=1)
    scalar_rows.append(2 * X[:, COMPONENT] / radius[:, None] * jets[:, 0])
    budgets.append(DIAMETER - 2 * radius)
    return np.vstack(scalar_rows), np.concatenate(budgets)


def common_step(rows, margins, works, budget):
    w = np.vstack((rows, works, (8 + WAVENUMBER)[None, :]))
    positive = np.column_stack((w, -w))
    positive[-1, WIDTH:] = positive[-1, :WIDTH]
    gamma = np.r_[np.zeros(len(rows)), -np.ones(len(works)), 0.]
    rhs = np.r_[.85 * np.maximum(margins, 0), np.zeros(len(works)), budget]
    lp = linprog(np.r_[np.zeros(2*WIDTH), 1.], np.column_stack((positive, gamma)), rhs,
                 bounds=[(0., None)]*(2*WIDTH)+[(None, None)], method='highs')
    if not lp.success:
        raise ArithmeticError(('world pressure proposal LP', lp.message))
    return lp.x[:WIDTH] - lp.x[WIDTH:2*WIDTH], float(lp.fun)


def objective_rows(z):
    V, F, u = z['W6'][:, 0], z['F'], z['u']
    s = z['s']
    period = (s[1] - s[0]) * len(s)
    GI, _, _, report = physical_coarea_adjoint(V, F, u, z['levels'], z['left'], z['right'],
                                               len(s), z['I'], 2*np.pi*H/period)
    return prices(V, float(z['L']), [z['G']/z['T'], GI/z['I']]), GI


def new_objectives(z, W):
    s = z['s']
    period = (s[1] - s[0]) * len(s)
    X = W[:, 0]
    T, info, u, adj, GT = solve(X, z['F'], len(s), 2*np.pi*H/period)
    levels, left, right, report = annular_levels(X, z['F'], u)
    return dict(W6=W, V=X, T=T, I=report['exact_PL_positive_price'], u=u, adj=adj,
                G=GT, levels=levels, left=left, right=right)

def signed_values(W, normals):
    E = W[:, 1:3]
    cross = np.cross(E[:, 0], E[:, 1])
    N = cross / np.linalg.norm(cross, axis=1)[:, None]
    N *= np.sign(np.einsum('ni,ni->n', N, normals))[:, None]
    g = E @ E.transpose(0, 2, 1)
    l, m, k = np.einsum('nij,nj->ni', W[:, 3:6], N).T
    B = np.empty_like(g)
    B[:, 0, 0], B[:, 0, 1], B[:, 1, 0], B[:, 1, 1] = l, m, m, k
    ev = np.array([eigh(x, y, eigvals_only=True, check_finite=False) for x, y in zip(B, g)])
    X = W[:, 0]
    return np.concatenate((-ev[:, 0], ev[:, 0], -ev[:, 1], ev[:, 1],
                           -((X-RADIUS*N)*N)@RAY, 2*np.linalg.norm(X, axis=1)))


def verify_linearization(z, normal, curvature, chosen, mesh):
    W = z['W6']
    eligible = chosen[np.abs(curvature[chosen, 1] - curvature[chosen, 0]) > .06]
    eligible = eligible[(np.abs(W[eligible, 0, 1]) > H+.10)]
    test = eligible[np.linspace(0, len(eligible)-1, min(19, len(eligible)), dtype=int)]
    if not len(test):
        raise ArithmeticError('no simple-curvature audit rows')
    geom, _ = geometry_rows(z, normal, test)
    generator = np.random.default_rng(20261208)
    c = generator.normal(size=WIDTH)
    c /= np.sum(abs(c))
    D = direction(W[test], float(z['L']), c)
    h = 2e-5
    fd = (signed_values(W[test]+h*D, normal[test])-signed_values(W[test]-h*D, normal[test]))/(2*h)
    err = float(np.max(abs(fd-geom@c)))
    print('INDEPENDENT_RAW_WORLD_GEOMETRY_DIFFERENCES', mesh, len(test), err, flush=True)
    if err > 8e-6:
        raise ArithmeticError(('physical derivative failed before the proposal', mesh, err))


def save(out, name, **fields):
    import os
    dest = out / (name+'.npz')
    temp = out / (name+'.tmp.npz')
    np.savez_compressed(temp, **fields)
    os.replace(temp, dest)


def main():
    cfg = json.loads(Path(sys.argv[1]).read_text())
    root, out = map(Path, sys.argv[2:4])
    out.mkdir(exist_ok=True)
    states = []
    history = []
    for j in range(2):
        path = member(root, f'whole-free-transition-ambient-physical-trial-finite_screen-{j}.npz')
        keys = ('W6','F','s','L','strip_shape','side_shape','cap_shape','u','G','T','I','levels','left','right')
        with np.load(path) as archive:
            state = {k:archive[k] for k in keys}
            if np.max(abs(archive['V']-state['W6'][:, 0]))>2e-12:
                raise ArithmeticError('parent point/jet registration')
        for k in ('L','T','I'):
            state[k] = float(state[k])
        states.append(state)
    for step in range(cfg.get('complete_physical_steps',3)):
        works, normals, selected, extras = [], [], [], [[], []]
        for j, z in enumerate(states):
            N, K, part, m = evaluate_geometry(z,z['W6'])
            if m.min() < -1e-10:
                raise ArithmeticError(('base geometry', step,j,m.min(axis=0)))
            sel = selected_stations(z,part,m)
            if step == 0:
                verify_linearization(z,N,K,sel,j)
            ww, GI = objective_rows(z)
            save(out,f'last-registered-common-shape-world-load-{j}',G=z['G'],GI=GI,works=ww,
                 T=z['T'],I=z['I'],point_count=len(z['W6']),stage=step)
            print('CURRENT_REGISTERED_CONTINUOUS_FIELDS_AND_FULL_POINTWISE_MARGINS',step,j,
                  json.dumps(dict(mesh_objectives=[z['T'],z['I']],minimum=m.min(axis=0).tolist(),
                                  source_points=len(N),initial_active=len(sel))),flush=True)
            normals.append(N)
            selected.append(sel)
            works.extend(ww)
        works=np.asarray(works)
        accepted=False
        for attempt in range(5):
            # Re-linearize only at the unchanged base while adding actual violated material labels.
            rows, margins = [], []
            for j,z in enumerate(states):
                active=np.union1d(selected[j],np.asarray(extras[j],dtype=int))
                mat, b=geometry_rows(z,normals[j],active)
                rows.append(mat)
                margins.append(b)
            coeff,slope=common_step(np.vstack(rows),np.concatenate(margins),works,
                                    cfg.get('C1_world_budget',.32))
            del rows,mat
            if slope >= -1e-9:
                history.append(dict(step=step,attempt=attempt,stop='finite proposal has no resolved joint descent',slope=slope))
                break
            D=[direction(z['W6'],z['L'],coeff) for z in states]
            bounds=envelope(coeff)
            for z,d in zip(states,D):
                n=len(z['s'])
                if max(np.max(abs(d[:n])),np.max(abs(d[-n:])))>3e-9:
                    raise ArithmeticError('an exact hard end would change')
            save(out,'last-global-linear-proposal',coeff=coeff,relative_works=works@coeff,
                 geometry_active0=np.union1d(selected[0],extras[0]),geometry_active1=np.union1d(selected[1],extras[1]),
                 bounds=bounds,current_stage=step,attempt=attempt)
            print('JOINT_REGISTERED_WORLD_WORK_AND_BILIPSCHITZ_BOUND',step,attempt,(works@coeff).tolist(),bounds,flush=True)
            added=False
            for factor in (1.,.72,.5,.32,.18,.10,.055,.03,.015,.007):
                trials=[z['W6']+factor*d for z,d in zip(states,D)]
                reports=[]
                for j,(z,w) in enumerate(zip(states,trials)):
                    _,_,_,mar=evaluate_geometry(z,w)
                    reports.append(mar.min(axis=0).tolist())
                    for k in range(3):
                        viol=np.flatnonzero(mar[:,k] < -2e-10)
                        if len(viol):
                            worst=viol[np.argsort(mar[viol,k])[:18]]
                            novel=np.setdiff1d(worst,np.union1d(selected[j],extras[j]))
                            if len(novel):
                                extras[j].extend(map(int,novel));added=True
                entry=dict(step=step,attempt=attempt,factor=factor,actual_margins=reports)
                history.append(entry)
                print('TEST_ACTUAL_NEW_BOTH_PHYSICAL_FIELDS',json.dumps(entry),flush=True)
                if min(map(min,reports)) < -2e-10:
                    if added and attempt < 3:break
                    continue
                new=[new_objectives(z,w) for z,w in zip(states,trials)]
                entry['objectives']=[[c['T'],c['I']] for c in new]
                if not all(c['T']<z['T'] and c['I']<z['I'] for c,z in zip(new,states)):
                    print('ACTUAL_BOTH_GREEN_TRIAL_WITHOUT_JOINT_DECREASE',json.dumps(entry),flush=True)
                    continue
                entry['accepted']=True
                for j,(z,c) in enumerate(zip(states,new)):
                    z.update(c)
                    save(out,f'last-complete-focal-and-ray-guarded-global-surface-{j}',**z,
                         most_recent_mode_increment=factor*coeff,accepted_step=step+1,
                         selected_radius=RADIUS,selected_diameter=DIAMETER,transverse=RAY)
                print('ACCEPTED_COMPLETE_FREE_SPHERE_STEP',json.dumps(entry),flush=True)
                accepted=True;break
            (out/'actual-physical-steps-and-all-proposal-trials.json').write_text(json.dumps(history,indent=2))
            if accepted or not added:break
        if not accepted:break
    (out/'actual-physical-steps-and-all-proposal-trials.json').write_text(json.dumps(history,indent=2))


if __name__=='__main__':
    main()

"""Natural-A Koiter quadratic energy along a saved same-thickness K25 secant."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np

TOPIC = Path('topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202')
PAIR = 'free_shell_fold_K25_lower_pair_4f20805d.json'
MANIFEST = 'free_shell_fold_K25_local_delta_1273_1333_4f20805d.json'
REPLAY = 'free_shell_fold_K25_lower_pair_readback_4f20805d.json'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def signed(path, expected):
    data = path.read_bytes()
    if sha(data) != expected:
        raise ValueError(f'SHA-256 mismatch for {path}')
    return data


def provenance(args):
    plan = json.loads(args.plan.read_bytes())
    for name, digest in plan['files'].items():
        signed(args.original / name, digest)
    for name, digest in plan['material'].items():
        signed(args.cache / name, digest)
    sys.path.insert(0, str((args.original / TOPIC / 'scripts').resolve()))
    return plan


def states(args, plan):
    pair = json.loads(signed(args.base / 'results' / PAIR, plan['frozen_pair_identity']))
    manifest = json.loads(signed(args.base / 'results' / MANIFEST, plan['frozen_manifest_identity']))
    replay = json.loads(signed(args.base / 'results' / REPLAY, plan['native_replay_file_sha256']))
    roots = pair['true_hessian_lower_side_roots']
    assert pair['original_source_sha'] == plan['revision'] and [r['order'] for r in roots] == [1302, 1314]
    assert roots[0]['key'][0] == roots[1]['key'][0]
    fields, identities = [], []
    for root in roots:
        entry = manifest['signed_local_delta']['states/' + pair['checkpoint_signature'] + '/' + root['file']]
        path = args.states / root['file']
        assert sha(path.read_bytes()) == entry['npz_sha256'] == root['sha256']
        with np.load(path, allow_pickle=False) as z:
            hashes = {name + '.npy': sha(z[name].tobytes()) for name in z.files}
            assert int(z['order']) == root['order'] and hashes == entry['raw_npy_payload_sha256']
            assert json.loads(str(z['key'])) == root['key']
            fields.append(z['x'].copy())
        identities.append(dict(order=root['order'], file=root['file'], npz_sha256=root['sha256'],
                               coefficient_sha256=hashes['x.npy']))
    return roots[0]['key'][0], fields, replay, identities


def energy(y, v, h, weight):
    from q151_ritz import E, NU, Ritz, dot, forms
    metric, _, normal, jac = forms(y)
    p, u, rr, ru, uu = y[1:]
    dp, du, drr, dru, duu = v[1:]
    dc = np.cross(dp, u) + np.cross(p, du)
    dn = (dc - normal * dot(normal, dc)[..., None]) / jac[..., None]
    de = (dot(p, dp), .5 * (dot(p, du) + dot(u, dp)), dot(u, du))
    dk = tuple(dot(dn, before) + dot(normal, step) for before, step in
               zip((rr, ru, uu), (drr, dru, duu)))
    inv = 1 / jac**2
    reference = SimpleNamespace(ai=(metric[2] * inv, -metric[1] * inv, metric[0] * inv),
                                detai=inv, weights=jac * weight)
    cm = E * h / (2 * (1 - NU**2))
    cb = E * h**3 / (24 * (1 - NU**2))
    result = [Ritz.invariant(reference, change, modulus)[0] / 1000
              for change, modulus in ((de, cm), (dk, cb))]
    if any(np.min(x) < 0 for x in result):
        raise ArithmeticError('Negative natural elastic density')
    return result


def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, allow_nan=False) + '\n')


def controls(args, h, fields, replay, identities):
    from fold_K25_secant_coordinate_4f20805d import coordinate
    coordinate(args, h, fields, replay, identities, energy, save, sha)


def light_shell(args, stamp):
    from free_shell_4f20805d import FreeShell
    shell = FreeShell.__new__(FreeShell)
    shell._source, shell._geom = args.cache, None
    shell.scale, shell.K, shell.M = 1., 25, 5
    shell.grid = SimpleNamespace(nt=128, ss=2)
    shell.enrichment = stamp['enrichment']
    path = args.work / 'coordinate.npz'
    signed(path, stamp['coordinate_archive_sha256'])
    with np.load(path, allow_pickle=False) as bank:
        shell.centroid = bank['centroid']
        shell.enrichment_coeff = {label: bank['coeff_' + label] for label in shell.enrichment}
        v = bank['v']
    shell.size = len(v)
    assert sha(v.tobytes()) == stamp['secant_raw_sha256']
    return shell, v


def shortest(edges, masses, fraction):
    # Linear mass within each meridional panel. Width minima have at least one panel-edge endpoint.
    cdf = np.r_[0., np.cumsum(masses)]
    cdf /= cdf[-1]
    p = np.unique(np.r_[0., 1-fraction, cdf, cdf-fraction])
    p = p[(0 <= p) & (p <= 1-fraction)]
    low, high = np.interp(p, cdf, edges), np.interp(p+fraction, cdf, edges)
    i = np.argmin(high - low)
    return {'from_equator_mm': float(low[i]), 'to_equator_distance_mm': float(high[i]),
            'width_mm': float(high[i] - low[i]), 'enclosed_fraction': fraction}


def level(args, stamp, nr, nt):
    from q151_ritz import L, R, HALF, D
    shell, v = light_shell(args, stamp)
    u = 2*np.pi*np.arange(nt)/nt
    nodes, weights = np.polynomial.legendre.leggauss(4)
    step = 2
    checkpoints = args.work / f"panels-{nr}-{nt}-{sha(Path(__file__).read_bytes())[:12]}-{stamp['secant_raw_sha256'][:12]}"
    checkpoints.mkdir(parents=True,exist_ok=True)
    rows = []
    for chart, end, npan in [('shoulder', L, nr), ('cap', R, max(2,(nr+5)//6))]:
        extra = [HALF-.1*D, HALF-.15*D] if chart == 'shoulder' else []
        edges = np.unique(np.r_[np.linspace(0., end, npan+1), [a for a in extra if 0<a<end]])
        chart_rows = []
        for j in range(0, len(edges)-1, step):
            receipt = checkpoints / f'{chart}-{j}.json'
            if receipt.exists():
                chart_rows.extend(json.loads(receipt.read_bytes()))
                continue
            left, right = edges[j:j+step], edges[j+1:j+step+1]
            left = left[:len(right)]
            half = (right-left)/2
            q = ((right+left)[:,None]/2 + half[:,None]*nodes).ravel()
            w = (half[:,None]*weights).ravel()
            batches = []
            for side in (1,-1):
                s = shell.sample(chart, q, u, side)
                y, dv = s.grid.y0, s.basis.apply(v)
                em, eb = energy(y, dv, stamp['h_mm'], w[:,None]*2*np.pi/nt)
                # Mean natural meridian arc increment across material azimuths. Both mirrored sides are recorded.
                ds = w * np.linalg.norm(y[1], axis=-1).mean(axis=1)
                batches.append(np.column_stack([ds.reshape(-1,4).sum(axis=1),
                                em.sum(axis=1).reshape(-1,4).sum(axis=1),
                                eb.sum(axis=1).reshape(-1,4).sum(axis=1)]))
            for lo, hi, upper, lower in zip(left, right, *batches):
                chart_rows.append(dict(chart=chart, q_low=float(lo), q_high=float(hi),
                              length_mm=float((upper[0]+lower[0])/2),
                              hemisphere_length_mismatch_mm=float(abs(upper[0]-lower[0])),
                              membrane_upper=float(upper[1]), membrane_lower=float(lower[1]),
                              bending_upper=float(upper[2]), bending_lower=float(lower[2])))
            temporary = receipt.with_suffix('.writing')
            save(temporary,chart_rows[-len(left):])
            temporary.replace(receipt)
        rows.extend(chart_rows if chart == 'shoulder' else chart_rows[::-1])
    edges = np.r_[0.,np.cumsum([r['length_mm'] for r in rows])]
    energy_kinds = ('membrane','bending','total')
    for i,r in enumerate(rows):
        r.update(s_start_mm=float(edges[i]), s_end_mm=float(edges[i+1]))
        for name in energy_kinds[:2]:
            r[name] = r[name+'_upper'] + r[name+'_lower']
        r['total'] = r['membrane'] + r['bending']
    out = dict(radial_panels=nr, angular_points=nt, actual_panels_per_hemisphere=len(rows),
               half_meridian_length_mm=float(edges[-1]),
               seam_from_equator_mm=float(sum(r['length_mm'] for r in rows if r['chart']=='shoulder')),
               mirror_max_panel_length_difference_mm=max(r['hemisphere_length_mismatch_mm'] for r in rows))
    for name in energy_kinds:
        e = np.array([r[name] for r in rows])
        total = float(e.sum())
        density = e/np.diff(edges)
        peak = int(np.argmax(density))
        upper = (sum(r[name+'_upper'] for r in rows) if name != 'total' else
                 sum(r[x+'_upper'] for r in rows for x in energy_kinds[:2]))
        shoulder = sum(r[name] for r in rows if r['chart']=='shoulder')/total
        out[name] = dict(quadratic_J_per_mm2=total, shoulder_fraction=shoulder, cap_fraction=1-shoulder,
                         upper_fraction=upper/total, lower_fraction=1-upper/total,
                         peak_density_panel_mm=edges[peak:peak+2].tolist(),
                         peak_density_J_per_mm3=float(density[peak]),
                         support_50=shortest(edges,e,.5), support_90=shortest(edges,e,.9))
    return out, rows


def comparisons(previous, fine):
    results = {}
    for name in ('membrane','bending','total'):
        a, b = previous[name], fine[name]
        pairs = [(k,a[k],b[k]) for k in ('quadratic_J_per_mm2','shoulder_fraction','cap_fraction')]
        for band in ('support_50','support_90'):
            pairs.extend((band+'_'+k,a[band][k],b[band][k]) for k in ('from_equator_mm','to_equator_distance_mm','width_mm'))
        results[name] = {k:dict(absolute=abs(x-y),relative_to_fine=abs(x-y)/abs(y) if y else None,
                                 passes_relative_2pct=abs(x-y)<=.02*abs(y) if y else None) for k,x,y in pairs}
    return results


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('base','original','cache','grid','states','plan','work','out'):
        p.add_argument('--'+name, type=Path, required=True)
    p.add_argument('--stage', choices=('coordinate','integrate','report'), required=True)
    p.add_argument('--levels', default='48,128;96,128;96,256')
    args = p.parse_args()
    plan = provenance(args)
    args.work.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    grids = [tuple(map(int,entry.split(','))) for entry in args.levels.split(';')]
    if not grids or any(len(g)!=2 or min(g)<2 for g in grids):
        p.error('Invalid quadrature level')
    if args.stage == 'coordinate':
        controls(args,*states(args,plan))
        return
    stamp = json.loads((args.work/'coordinate.json').read_bytes())
    h, _, _, identities = states(args,plan)
    assert stamp['inputs']==identities and stamp['h_mm']==h
    if args.stage == 'integrate':
        for nr, nt in grids:
            metrics, rows = level(args,stamp,nr,nt)
            save(args.work/f'level_{nr}_{nt}.json',metrics)
            with (args.work/f'panels_{nr}_{nt}.csv').open('w',newline='') as f:
                writer = csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
                writer.writeheader()
                writer.writerows(rows)
            print('Integrated',nr,nt,flush=True)
        return
    levels = [json.loads((args.work/f'level_{nr}_{nt}.json').read_bytes()) for nr,nt in grids]
    nr,nt = grids[-1]
    csv_path = args.out/'fold_K25_secant_meridian_4f20805d.csv'
    csv_path.write_bytes((args.work/f'panels_{nr}_{nt}.csv').read_bytes())
    save(args.out/'fold_K25_secant_support_4f20805d.json',
         dict(schema='q151-natural-K25-secants-v1',source_sha=plan['revision'],source_run=46931697963,
              stage='same-thickness saved secant; displacement-space, critical-thickness and physical fold convergence open',
              definition='v=(x_1314-x_1302)/(C_1314-C_1302), on the frozen native material ring at alpha=90 degrees. The positive quadratic is 0.5*v.T H_A v, linearized at the common natural stress-free H150 geometry A. Unit amplitude is 1 mm. Energies are J/mm^2 of material amplitude, not the finite saddle-minus-well energy.',
              meridian='Physical s is the azimuth-averaged natural meridian arclength measured from the equator towards either pole. Energies sum the two hemispheres after independently integrating them. Support is the shortest contiguous interval carrying 50% or 90%, with uniform energy within each integrated panel. Peak density is panel averaged. No derivative at the fold or limit in K is inferred.',
              coordinate=stamp,levels=levels,adjacent=[dict(coarse=list(a),fine=list(b),changes=comparisons(x,y))
                    for a,b,x,y in zip(grids,grids[1:],levels,levels[1:])],
              csv_sha256=sha(csv_path.read_bytes()),script_sha256=sha(Path(__file__).read_bytes()),
              plan_sha256=sha(args.plan.read_bytes())))


if __name__ == '__main__':
    main()

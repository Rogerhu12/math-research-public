"""Compare variable-coefficient physical Green bounds on the remaining northern elements."""
import argparse
import json
from pathlib import Path

import numpy as np

from material_terminal_cut_adjoint_prices import first
from material_terminal_north_robin_transport import LAST, closure, groups, physical_slots, run
from material_terminal_variable_north_robin import variable_kernels


def measure(root, out, part, parts, use_polar):
    nodes, rows, old, prior, edges, base, centered, q, extra, start = run(
        root, out, 0, spectrum=True, return_inputs=True)
    report = json.loads(first(root, 'current-positive-inventory.json').read_text())
    unresolved = np.asarray(report['over'], dtype=int)
    expected = np.r_[3915:4035, 4052:4116]
    if list(report['pending']) or not np.array_equal(unresolved, expected):
        raise ValueError('different cumulative whole-element measurements')
    with np.load(first(root, 'new-positive-prices.npz'), allow_pickle=False) as data:
        if not np.array_equal(nodes, data['nodes']) or not np.array_equal(data['indices'], np.arange(3773,4116)):
            raise ValueError('different preceding positive-element observations')
        idx = data['indices']
        old[idx] = np.minimum(old[idx], data['physical'])
    if any(i not in base or 'signedSpectrum' not in base[i] for i in range(max(start,3691),LAST)):
        raise ValueError('incomplete true 709-frequency comparison on the present collar')
    # On the far northern wing the two controls have constant physical metric
    # there. The actual six differential slots of t-s+L are in the R608
    # per-element field receipt. Compare its coefficients to the original
    # signed tape, retaining the tape's own continuous model error. On the
    # cut platform the old full-cap enclosure is kept.
    with np.load(first(root,'north-709-coefficients.npz'),allow_pickle=False) as source:
        begin = int(source['first'])
        model = source['modelError']
    for i,value in base.items():
        if i < begin or i == LAST-1 or nodes[i] < 7.11:
            continue
        b,g = rows[i]['B'],rows[i]['G']
        if g['active'] or g['shell'] or g['chi']:
            continue
        z,p,a,ss,st,tt = np.asarray(rows[i]['jets'])*1.000001
        ds = g['ds']*1.000001
        e = (1+ds)*1.000001
        # du = 0 on these constant-scale germs.
        dw=(2*z+ds*(1.54**2+.72**2)+e*((3.08+p)*p+(1.44+a)*a))*1.000001
        dJ=1.501*min(g['W'],b['Wmin'])**(-2.5)*dw
        dB=ds*np.array([b['C']+1,b['M'],b['X']+1])+e*np.array([tt,st,ss])
        dr=(g['J']*dB+dJ*np.array([b['C'],b['M'],b['X']]))*1.000001
        amp,lo,hi,fee=value['signedSpectrum']
        value['signedSpectrum']=(amp,lo,hi,np.minimum(fee,(model[i-begin]+dr)*1.000001))
    costs = old.copy()
    windows = []
    archives = {}

    def apply(left, right, targets):
        if not len(targets):
            return
        if left < start or targets[0] < left or targets[-1] >= right:
            raise ValueError(('missing true interval', left, right, targets[[0,-1]]))
        for state, bank in enumerate((base, centered)):
            answer = closure(nodes, rows, base, bank, q if state else None, extra if state else None,
                             edges, prior, costs, int(targets[0]), left, kernel=variable_kernels, right=right, diagnostics=True)
            hit = np.array([k for k,ii in enumerate(groups(left,right)) if np.any((targets>=ii[0])&(targets<=ii[-1]))],int)
            key = f'w{left}_{right}_{state}'
            archives[key+'_bounds'] = answer[5][:,hit]
            archives[key+'_modes'] = answer[6][:,hit]
            archives[key+'_first'] = answer[3][hit]
            archives[key+'_counts'] = np.array([len(groups(left,right)[k]) for k in hit])
            for k, ii in enumerate(groups(left, right)):
                inside = targets[(targets >= ii[0]) & (targets <= ii[-1])]
                for j in inside:
                    h = answer[4][k].copy()
                    if state:
                        h[:3] += q[j]['trace']
                        h[3:] += q[j]['point']
                    costs[j] = np.minimum(costs[j], physical_slots(rows[j]['G'], base[j], costs[j], h))
            windows.append([int(left), int(right), state, len(targets), int(np.count_nonzero(costs[targets].max(axis=1)<.001))])

    out.mkdir(parents=True, exist_ok=True)
    if use_polar:
        if part not in (0,1):
            raise ValueError('unknown northern Robin window')
        selected = unresolved
        for left in ((3851,4035),(3691,3987))[part]:
            left = max(start,left)
            active = selected[(selected >= left) & (costs[selected].max(axis=1) >= .001)]
            apply(left, LAST, active)
        filename = 'new-robin-prices.npz'
    else:
        files = sorted((root/'global-prices').rglob('new-robin-prices.npz'))
        if len(files) != 2:
            raise ValueError('both distinct measured northern Robin windows are required')
        for fn in files:
            with np.load(fn,allow_pickle=False) as data:
                if not np.array_equal(nodes,data['nodes']) or not np.array_equal(data['indices'], unresolved):
                    raise ValueError('different Robin interval map')
                costs[unresolved] = np.minimum(costs[unresolved],data['physical'])
        # Partition the prescribed 184 inputs. A cell already certified by
        # the preceding two jobs still belongs to its receipt but is skipped.
        blocks = np.array_split(np.unique(unresolved//12),parts)[part]
        selected = unresolved[np.isin(unresolved//12,blocks)]
        for block in blocks:
            targets = selected[(selected//12 == block) & (costs[selected].max(axis=1) >= .001)]
            if not len(targets):
                continue
            a,b = int(targets[0]),int(targets[-1])+1
            choices = set()
            for width in (12,24,48,80,128):
                left,right = max(start,a-width),min(LAST-1,b+width)
                choices.update(((left,right),(max(left,a-width//2),right),(left,min(right,b+width//2))))
            for left,right in sorted(choices,key=lambda bounds: (bounds[1]-bounds[0],bounds)):
                active = targets[costs[targets].max(axis=1) >= .001]
                if not len(active):
                    break
                apply(left,right,active)
        filename = 'interior-dirichlet-prices.npz'
    if not np.isfinite(costs[selected]).all():
        raise ValueError('missing projected pressure')
    np.savez_compressed(out/filename,nodes=nodes,indices=selected,physical=costs[selected])
    np.savez_compressed(out/'green-term-observations.npz',**archives)
    passed = selected[costs[selected].max(axis=1) < .001]
    failed = np.setdiff1d(selected,passed)
    print('NEW_VARIABLE_GREEN_PRICES', part, json.dumps(dict(cells=selected.tolist(),passed=passed.tolist(),
          exceeded=failed.tolist(),peak=costs[selected].max(axis=0).tolist(),windows=windows)),flush=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('root',type=Path)
    cli.add_argument('out',type=Path)
    cli.add_argument('--part',type=int,required=True)
    cli.add_argument('--parts',type=int,default=8)
    cli.add_argument('--polar',action='store_true')
    args = cli.parse_args()
    measure(args.root,args.out,args.part,args.parts,args.polar)

"""Add time-positive curvature rows at actual material points entering an elliptic initial mask."""
import argparse
import importlib
import os
from pathlib import Path
import sys

import numpy as np
from scipy.sparse import csr_matrix, vstack


def append_packet(stage, original, output, header, rows, bounds, provenance):
    if output.resolve() == original.resolve() or (output / 'manifest.json').exists():
        raise ValueError('a new packet directory is required')
    output.mkdir(parents=True, exist_ok=True)
    extra = vstack(rows, format='csr')
    if extra.shape != (len(bounds), header['matrix'][1]):
        raise ArithmeticError('invalid added physical rows')
    changed = dict(data=extra.data, indices=extra.indices, rhs=np.array(bounds),
                   epigraph=np.zeros(len(bounds)), indptr=extra.indptr[1:])
    hashes = header['hashes'].copy()
    for key, original_sha in header['hashes'].items():
        src, dst = (folder / (key+'.npy') for folder in (original, output))
        if stage.digest(src) != original_sha:
            raise ValueError('changed initial packet array '+key)
        if key not in changed:
            if dst.exists():
                if stage.digest(dst) != original_sha:
                    raise ValueError('invalid partial packet array '+key)
            else:
                os.link(src, dst)
            continue
        old = np.load(src, mmap_mode='r', allow_pickle=False)
        tail = changed[key]
        if key == 'indptr':
            tail = tail.astype(np.int64) + int(old[-1])
            if tail[-1] > np.iinfo(old.dtype).max:
                raise OverflowError('CSR index overflow')
        temp = dst.with_suffix('.partial')
        array = np.lib.format.open_memmap(temp, mode='w+', dtype=old.dtype,
                                          shape=(old.size+tail.size,))
        array[:old.size], array[old.size:] = old, tail
        array.flush()
        del array
        temp.replace(dst)
        hashes[key] = stage.digest(dst)
    result = dict(header, hashes=hashes, matrix=[header['matrix'][0]+len(bounds), extra.shape[1]],
                  exchange=header['exchange']+1, entering_phase_guide=provenance)
    stage.write_json(output/'manifest.json', result)
    return stage.digest(output/'manifest.json')


def run(C, args):
    stage = importlib.import_module('3f95_r262_near_physical_stage')
    mean = importlib.import_module('3f95_r262_positive_branch_mean')
    masks = importlib.import_module('3f95_r262_branch_mask_events')
    p = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    for name in ('parent','shoulder','warm'):
        p.add_argument('--'+name, type=Path, required=True)
    for name in ('spans','modes','time-degree','radial','angles','phases',
                 'exchange-radial','exchange-angles','exchange-phases'):
        p.add_argument('--'+name, type=int, required=True)
    for name in ('diameter-search','curvature-search'):
        p.add_argument('--'+name, type=float, required=True)
    a, _ = p.parse_known_args()
    header = stage.header(args.original)
    space = C.R.Space(a.shoulder,a.parent,a.spans,a.modes,a.time_degree)
    space.curvature_search, space.diameter_search = a.curvature_search, a.diameter_search
    c = C.R.load_field(a.warm, space, True)
    if C.R.sha(c) != header['field'] or space.identity() != header['identity']:
        raise ValueError('native/metric or literal field differs from packet')
    specs = [(a.radial,a.angles,a.phases,.5), (a.radial+5,a.angles+13,a.phases+2,.231),
             (a.radial+11,a.angles+25,a.phases+4,.137),
             (a.exchange_radial,a.exchange_angles,a.exchange_phases,.137)]
    grids = [C.R.B.Grid(space,v,u,h,o,'prospective-phase-'+str(i))
             for i,(v,u,h,o) in enumerate(specs)]
    if mean.grid_signature(grids) != header['grid']:
        raise ValueError('material grid differs from complete packet')
    with np.load(args.witness, allow_pickle=False) as z:
        direction = z['direction']
        if (direction.shape != c.shape or C.R.sha(c) != str(z['base']) or
                str(z['grid_sha']) != header['grid'] or C.R.sha(direction) != str(z['direction_sha'])):
            raise ValueError('changed witness, parent or material grid')
        trial = c + direction
        if C.R.sha(trial) != str(z['actual_target']):
            raise ValueError('the recentered target did not reconstruct')
    get = lambda key: stage.array(args.original, header, key)
    soft = np.flatnonzero(get('epigraph'))
    if len(soft) != 1 or abs(get('rhs')[soft[0]]+1) > 1e-12:
        raise ValueError('requires the single normalized complete squared-mean objective')
    jac = csr_matrix(tuple(get(k) for k in ('data','indices','indptr')), shape=header['matrix'],copy=False)
    mean_row = jac.getrow(int(soft[0]))
    peak, avg = header['old']
    rows, bounds, checks, sites, observed = [], [], [], [], []
    for ig,g in enumerate(grids):
        baseline, _, old = g.cone_debts(c, True)
        _, debt_trial, new = g.cone_debts(trial, True)
        born, _, _ = masks.masks(old,new)
        observed.append(baseline)
        danger = born[None] & (debt_trial >= .99*peak)
        danger[0] = False
        for ih,ix,iu in zip(*np.where(danger),strict=True):
            at = (int(ih),int(ix),int(iu))
            sign = float(new['sign'][ix,iu])
            six = C.actual_six(g,c,at)
            eig, vectors = C.principal(six)
            signed = sign*eig
            for k in np.flatnonzero(signed <= min(signed)+1e-10):
                cov, debt, pq = C.curvature_covectors(six,vectors[:,k],-sign)
                gradient = C.coefficient_row(g,at,cov)
                # The original sole soft row is d(mean)/mean. At zero all
                # new constraints are feasible, even when late-phase debt exceeds peak.
                weight = max(debt-peak,.01*peak)
                rows.append((gradient-weight*mean_row)/space.curvature_search)
                bounds.append(max(peak-debt,0.)/space.curvature_search)
                sites.append((ig,*at,sign,float(debt),float(debt_trial[at]),float(weight)))
                if len(checks) < 8:
                    dsix = C.actual_six(g,trial,at)-six
                    dt = .001
                    lo = C.curvature_functional(six-dt*dsix,pq,-sign)
                    hi = C.curvature_functional(six+dt*dsix,pq,-sign)
                    error = abs((hi-lo)/(2*dt)-float((gradient@direction.ravel())[0]))
                    if error>2e-8:
                        raise ArithmeticError(('physical late-phase derivative', error))
                    checks.append(error)
    actual = (max(x['coorientation_max_debt'] for x in observed),
              sum(x['positive_debt_sum_squared'] for x in observed) /
              sum(x['all_material_time_points'] for x in observed))
    if not np.allclose(actual, [peak,avg], rtol=1e-13,atol=1e-14):
        raise ArithmeticError('baseline physical branch changed')
    if not rows:
        raise ValueError('the witness contains no newly entered later-phase near maxima')
    info = dict(source=stage.digest(Path(__file__)), original_packet=stage.digest(args.original/'manifest.json'),
                witness=stage.digest(args.witness), parent=C.R.sha(c), actual_target=C.R.sha(trial),
                original_rows=header['matrix'][0], added_rows=len(rows), sites=sites)
    digest = append_packet(stage,args.original,args.output,header,rows,bounds,info)
    C.R.emit('actual-prospective-later-phase-physical-rows', packet=digest, field=C.R.sha(c),
             old_rows=header['matrix'][0], added_rows=len(rows), max_actual_rejected_debt=max(x[-2] for x in sites),
             largest_physical_fd_error=max(checks), original_true_maximum=peak, original_true_mean=avg)


def main():
    p = argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    p.add_argument('--original-packet',dest='original',type=Path,required=True)
    p.add_argument('--augmented-packet',dest='output',type=Path,required=True)
    p.add_argument('--recentered-witness',dest='witness',type=Path,required=True)
    args, rest = p.parse_known_args()
    entry = importlib.import_module('3f95_r262_corotating_registered')
    original_load = entry.load
    def load(name):
        module = original_load(name)
        if name == '3f95_r262_near_metric_discovery':
            original_install = module.install
            def install(C,restore,*argv,**kwargs):
                solve = original_install(C,restore,*argv,**kwargs)
                restore.main = lambda installed: run(installed,args)
                return solve
            module.install = install
        return module
    sys.argv[1:] = rest
    entry.load = load
    entry.main()


if __name__ == '__main__':
    main()

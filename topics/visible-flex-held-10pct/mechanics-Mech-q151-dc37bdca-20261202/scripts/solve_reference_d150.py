"""Independent D150 static release of natural B with the original q151 polar patches fixed.

Solve in H150 coordinate coefficients, with the physical D150 membrane factor c**2.
For the independent G4 readout, scale jets and Cartesian coefficients to real D150 mm.
The dimensionless phase, lobe amplitude, material edge locations and sheet thickness stay fixed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import clamped_revolution_audit as field_audit
import refine_reference_clamps_edge as solver
from clamped_edge_modes import edge_knots
from refine_reference_clamps import HERE, save
from refine_reference_clamps_radial import observations, read, sha
from run_held_d150 import scale_factor


STAGES = ('K72', 'K104', 'K136', 'E96', 'E192')


def validate_seed(path, k, ne):
    with np.load(path, allow_pickle=False) as archive:
        x, coeff = archive['x'], archive['coeff']
        if (int(archive['globalK']) != k or coeff.shape != (33, k + 2*(ne-2), 3)
                or not np.array_equal(archive['edgeKnotsD'], edge_knots(ne))
                or not np.array_equal(x[2:], coeff.ravel()) or not np.isfinite(x).all()):
            raise ValueError(f'Predecessor is not the requested K{k}/E{ne} field')


def first_seed(cache, request, local):
    spec = request['seed']
    if local:
        validate_seed(local, 72, 48)
        return local, dict(identity='actual local H150 K72/E48 warm start',
                           memberSHA256=sha(local))
    receipts = HERE.parent/'results'/'runs'/str(spec['run'])/spec['job']
    run = read(receipts/'run.json')
    chain = read(receipts/'C1-adjacent.json')
    if (int(run['run_id']) != spec['run'] or run['source_sha'] != spec['sourceCommit']
            or not chain['accepted'] or chain['levels'][-1]['K'] != 72
            or run['hashes'][spec['member']] != spec['memberSHA256']):
        raise ValueError('Incorrect archived H150 warm-start identity')
    path = cache/f"{spec['artifact']}.zip"
    if not path.exists():
        recover = HERE.parents[1]/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable, str(recover), '--out', str(cache), str(spec['artifact'])], check=True)
    if sha(path) != spec['archiveSHA256']:
        raise ValueError('Incorrect H150 warm-start archive')
    with ZipFile(path) as archive:
        member, = [n for n in archive.namelist() if Path(n).name == spec['member']]
        payload = archive.read(member)
    if hashlib.sha256(payload).hexdigest() != spec['memberSHA256']:
        raise ValueError('Incorrect H150 warm-start member')
    seed = cache/'H150-source-K72-E48.npz'
    seed.write_bytes(payload)
    validate_seed(seed, 72, 48)
    return seed, dict(identity='archived H150 warm start', **spec)


def physical_state(normalized, path, c):
    with np.load(normalized, allow_pickle=False) as archive:
        x = archive['x'].copy()
        x[2:] *= c
        coeff = c*archive['coeff']
        if not np.array_equal(x[2:], coeff.ravel()):
            raise ValueError('Inconsistent physical displacement coefficients')
        np.savez(path, x=x, coeff=coeff, globalK=archive['globalK'], edgeKnotsD=archive['edgeKnotsD'])


def scaled_shell_factory(c):
    original = solver.shell_for
    def build(*args, **kwargs):
        shell = original(*args, **kwargs)
        shell.Cm *= c*c
        return shell
    return build


def compare(fine, coarse, req):
    current = fine['observations']['metrics']
    old = coarse['observations']['metrics']
    if set(old) != set(current) or not all(np.isfinite(float(v)) for v in [*old.values(), *current.values()]):
        raise ValueError('Missing or nonfinite G4 observable')
    # B on the q151 fixed patches generally has nonzero fixed-side bending.
    # Retain both faces on both sides of both patch boundaries.
    if len([k for k in current if 'Trace/' in k]) != 24:
        raise ValueError('Incomplete two-sided clamp traces')
    if any(current[k] == 0. and old[k] != 0. for k in current):
        raise ValueError('A previously nonzero metric reached zero; inspect absolute change')
    ratios = {k: abs(v-old[k])/abs(v) if v else 0. for k,v in current.items()}
    limits = {k: req['energyTolerance'] if k == 'U' else req['faceCollarAndTraceTolerance'] for k in ratios}
    failed = [k for k,v in ratios.items() if v > limits[k]]
    solved = all(r['whitenedGradInf'] <= req['stationarityTarget'] for r in (fine,coarse))
    return dict(previous=coarse['stage'], relativeToFiner=ratios, thresholds=limits,
                failedMetrics=failed, bothStationary=bool(solved), accepted=bool(solved and not failed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True, help='Shared output root across ordered stages')
    parser.add_argument('--request', type=Path, default=HERE.parent/'parameters/run_request_d150_reference_clamps.json')
    parser.add_argument('--stage', choices=STAGES, required=True)
    parser.add_argument('--h150-seed', type=Path, help='Actual local H150 K72/E48 only, for replay')
    args = parser.parse_args()
    req = read(args.request)
    root, cache, stage = args.out.resolve(), args.cache.resolve(), args.stage
    dest = root/stage
    dest.mkdir(parents=True, exist_ok=True)
    cache.mkdir(parents=True, exist_ok=True)
    ledger_path = root/'d150-B-convergence.json'
    digest = sha(args.request)
    ledger = read(ledger_path) if ledger_path.is_file() else dict(requestSHA256=digest, records=[], skipped=[],
                                                                  globalAccepted=False, radialAccepted=False)
    if ledger['requestSHA256'] != digest:
        raise ValueError('Predecessor request changed')
    if stage in ledger['skipped'] or any(r['stage'] == stage for r in ledger['records']):
        return
    previous = ledger['records'][-1] if ledger['records'] else None
    executed = [r['stage'] for r in ledger['records']] + ledger['skipped']
    if set(executed) != set(STAGES[:STAGES.index(stage)]):
        raise ValueError('Ordered predecessor stage missing')
    if (stage == 'K136' and ledger['globalAccepted']) or (stage == 'E192' and ledger['radialAccepted']):
        ledger['skipped'].append(stage)
        save(ledger_path, ledger)
        print(stage, 'not required by previous comparison', flush=True)
        return
    if stage.startswith('K'):
        k, ne = int(stage[1:]), req['fixedLocalElements']
    else:
        k, ne = previous['globalK'], int(stage[1:])
        if ne not in req['localRefinements']:
            raise ValueError('Unrequested radial level')
    nr, nt = req['global_levels'][str(k)]
    level = (k, req['globalAngularOrder'], nr, nt, ne)
    lm = req['localAngularOrder']
    if previous:
        seed = root/previous['stage']/previous['normalizedState']
        if sha(seed) != previous['stateSHA256']:
            raise ValueError('D150 actual predecessor digest differs')
        validate_seed(seed, previous['globalK'], previous['localElements'])
        source = dict(identity='independently optimized normalized D150 predecessor',
                      stage=previous['stage'], memberSHA256=sha(seed))
    else:
        seed, source = first_seed(cache, req, args.h150_seed)
    save(dest/'predecessor.json', source)
    geom, c = scale_factor(cache)
    factory = scaled_shell_factory(c)
    with patch.object(solver, 'shell_for', factory):
        solver.solve(cache, dest, level, seed, lm)
        # Full sphere coefficient residual of the D150 energy, including
        # the symmetry-excluded columns, with both patches still fixed.
        full = solver.complete_check(cache, dest, level, False, lm)
    state = dest/f'C1-K{k}.npz'
    validate_seed(state, k, ne)
    with np.load(state, allow_pickle=False) as archive:
        x = archive['x']
    solve_file = dest/f'solve-C1-K{k}.json'
    solved = read(solve_file)
    base_shell = solver.shell_for(cache, level)
    unscaled = base_shell.value(x, True)
    del base_shell
    native = solved['final']
    expect = (c*c*unscaled['Um'], unscaled['Ub'])
    split_error = max(abs(expect[i]-native[key])/max(1., abs(expect[i]))
                      for i,key in enumerate(('Um','Ub')))
    if split_error > 1.e-11:
        raise ArithmeticError('D150 membrane/bending transformation failed')
    # Ritz diagnostics on normalized geometry report H150-coordinate lengths
    # and curvature strains. Only the independent physical G4 readout below
    # supplies physical D150 face and collar peaks.
    solved.update(coordinates='H150-normalized coefficients; U, Um and Ub are physical D150 N mm. '
                  'Raw face strains and distance diagnostics in initial/final use H150 coordinates.',
                  c=c, physicalEquatorR2mm=c*native['equatorR2'])
    save(solve_file, solved)
    physical_geom = SimpleNamespace(height=geom.height/c, data=geom.data, jets=geom.jets)
    with TemporaryDirectory() as tmp:
        physical = Path(tmp)/'real-D150-mm.npz'
        physical_state(state, physical, c)
        field = field_audit.audit(physical_geom, physical, nt=256, order=4)
        obs = observations(physical_geom, physical, field)
    save(dest/'physical-G4.json', field)
    decomp = dict(normalizedH150UmNmm=unscaled['Um'], normalizedH150UbNmm=unscaled['Ub'],
                  D150nativeUmNmm=native['Um'], D150nativeUbNmm=native['Ub'],
                  D150physicalG4UmNmm=field['UmNmm'], D150physicalG4UbNmm=field['UbNmm'],
                  nativeTransformRelativeError=split_error,
                  nativeToG4Relative={k: abs(native[k]-field[k+'Nmm'])/abs(field[k+'Nmm'])
                                      for k in ('Um','Ub','U')})
    if not np.isfinite(field['UNmm']) or field['minAreaRatio'] <= 0:
        raise ArithmeticError('Invalid D150 field')
    row = dict(stage=stage, globalK=k, localElements=ne, globalM=level[1], localM=lm,
               globalRadialSpans=nr, nativeAngularSamples=nt, source=source, c=c,
               physicalDmm=150., physicalHmm=150*c, physicalThicknessMm=.6,
               normalizedState=state.name, stateSHA256=sha(state), physicalG4SHA256=sha(dest/'physical-G4.json'),
               physicalEquatorR2mm=c*native['equatorR2'], whitenedGradInf=native['whitenedGradInf'],
               observations=obs, energyDecomposition=decomp, fullSphereResidual=full)
    if previous:
        row['comparison'] = compare(row, previous, req)
        name = 'globalAccepted' if stage.startswith('K') else 'radialAccepted'
        ledger[name] = row['comparison']['accepted']
    ledger['records'].append(row)
    ledger['accepted'] = ledger['globalAccepted'] and ledger['radialAccepted']
    save(dest/'stage.json', row)
    save(ledger_path, ledger)
    print(stage, 'G4 N mm', field['UNmm'], 'whitened residual', row['whitenedGradInf'],
          'global/radial acceptance', ledger['globalAccepted'], ledger['radialAccepted'], flush=True)


if __name__ == '__main__':
    main()

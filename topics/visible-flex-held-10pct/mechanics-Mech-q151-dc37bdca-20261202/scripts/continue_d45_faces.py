"""Continue the held D150 45-degree solve from an authenticated stationary archive."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile
from unittest.mock import patch

import held_peak
from check_d45_g4_basis import BatchedHeldPeakBasis

import run_d150_45_refinement as solver
from check_d45_face_peaks import compare_levels, parse_level


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_summary(path, data):
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(data, indent=2, allow_nan=False) + '\n')
    temp.replace(path)


def restore_face_reports(cache, directory, request, out):
    """Keep the actual two original G4 receipts next to the new receipts."""
    def verified_put(name, data):
        if digest(data) != request['g4_sha256'][name]:
            raise ValueError(f'Invalid original G4 report {name}')
        path = out / name
        if path.exists() and path.read_bytes() != data:
            raise ValueError(f'Conflicting continuation G4 report {name}')
        path.write_bytes(data)

    external = request.get('published_g4', {})
    for name, provenance in external.items():
        folder = solver.HERE.parent / 'results' / 'runs' / str(provenance['run']) / 'held-d150-45'
        receipt_data = (folder/'run.json').read_bytes()
        receipt = json.loads(receipt_data)
        if (digest(receipt_data) != provenance['run_receipt_sha256'] or
                int(receipt['run_id']) != provenance['run'] or receipt['source_sha'] != provenance['source_sha'] or
                receipt['job'] != 'held-d150-45' or receipt['hashes'][name] != request['g4_sha256'][name]):
            raise ValueError(f'Published preceding G4 provenance mismatch for {name}')
        verified_put(name,(folder / name).read_bytes())
    member_names = [name for name in request['g4_sha256'] if name not in external]
    if directory is not None:
        for name in member_names:
            verified_put(name, (directory / name).read_bytes())
    else:
        with ZipFile(cache / f"{request['artifact']}.zip") as z:
            for name in member_names:
                member, = [n for n in z.namelist() if Path(n).name == name]
                verified_put(name, z.read(member))


def assess_latest(memo, out):
    lo, hi = memo['levels'][-2:]
    def load(row):
        k = row['K']
        path = out / f'D150-K{k}-G4.json'
        data = path.read_bytes()
        level = parse_level(json.loads(data), dict(path=path.name, sha256=digest(data)))
        if level[0] != k:
            raise ValueError(f'Unexpected G4 input degree in {path}')
        return level

    comparison = compare_levels(load(lo), load(hi))
    envelope = hi.get('envelopeAccepted', hi['accepted'])
    hi['envelopeAccepted'] = envelope
    hi['physicalFaceComparison'] = comparison
    hi['accepted'] = bool(envelope and comparison['requestedPerFaceWithinTwoPercent'])
    memo['accepted'] = hi['accepted']
    return memo


def official_predecessor(a,spec):
    receipt_path = solver.HERE.parent / 'results' / 'runs' / str(spec['run']) / 'held-d150-45' / 'run.json'
    receipt_data = receipt_path.read_bytes()
    receipt = json.loads(receipt_data)
    if (digest(receipt_data) != spec['run_receipt_sha256'] or int(receipt['run_id']) != spec['run'] or
            receipt['source_sha'] != spec['source_sha'] or receipt['job'] != 'held-d150-45'):
        raise ValueError('The seed contract and published source run disagree')
    primary_g4 = {name:value for name,value in spec['g4_sha256'].items() if name not in spec.get('published_g4',{})}
    declared = {**primary_g4, spec['state']:spec['state_sha256'],
                'D150-45-adjacent.json':spec['summary_sha256']}
    if any(receipt['hashes'][name] != value for name, value in declared.items()):
        raise ValueError('Declared source hashes differ from the published run')
    state, seed = solver.extension_source(a.cache, a.previous_run, a.previous_directory)
    seed_k = [row['K'] for row in seed['levels'][-2:]]
    if set(spec['g4_sha256']) != {f'D150-K{k}-G4.json' for k in seed_k}:
        raise ValueError('Request must authenticate both adjacent original G4 reports')
    if digest(state.read_bytes()) != spec['state_sha256']:
        raise ValueError('Original continuation state digest mismatch')
    if a.previous_directory and digest((a.previous_directory/'D150-45-adjacent.json').read_bytes()) != spec['summary_sha256']:
        raise ValueError('Original continuation summary digest mismatch')
    restore_face_reports(a.cache, a.previous_directory, spec, a.out)
    return spec, state, seed


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--previous-run', type=Path, required=True)
    source = p.add_mutually_exclusive_group()
    source.add_argument('--previous-directory', type=Path, help='Exact original artifact unpacked locally')
    source.add_argument('--regenerated-directory', type=Path, help='Independently recomputed predecessor results')
    p.add_argument('--regenerated-coarse-g4', type=Path, help='Previous local G4 if it lives in another directory')
    p.add_argument('--scalar-g4', action='store_true', help='Use the original scalar harmonic calls only for G4 readback')
    p.add_argument('--K', type=int, choices=(160, 176, 192))
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    spec = json.loads(a.previous_run.read_text())
    if a.K is None:
        a.K = spec['nextK']
    if a.K not in (160,176,192):
        raise ValueError('Expected requested K160, K176 or K192')
    if a.K != spec['K'] + 16:
        raise ValueError('This job only accepts the immediately following degree')
    if a.regenerated_coarse_g4 and not a.regenerated_directory:
        p.error('--regenerated-coarse-g4 requires --regenerated-directory')
    directory = a.regenerated_directory or a.previous_directory
    if directory and directory.resolve() == a.out.resolve():
        raise ValueError('Use a separate output directory to preserve the original seed')
    if a.regenerated_directory:
        from d45_regenerated_seed import staged_local_predecessor
        a.previous_directory = a.regenerated_directory
        expected_scale = solver.scale_factor(a.cache)[1]
        spec, state, seed = staged_local_predecessor(a.previous_directory,a.regenerated_coarse_g4,a.out,spec,expected_scale)
    else:
        if (a.out/'D150-local-predecessor.json').exists():
            raise ValueError('Output belongs to a local recomputation')
        spec, state, seed = official_predecessor(a,spec)
    cached_seed = a.out / spec['state']
    if cached_seed.exists() and digest(cached_seed.read_bytes()) != spec['state_sha256']:
        raise ValueError('An output-directory state conflicts with the authenticated predecessor')
    summary = a.out / 'D150-45-adjacent.json'
    memo = json.loads(summary.read_text()) if summary.exists() else seed
    reference = next((row for row in memo['levels'] if row['K'] == spec['K']),None)
    if (reference is None or reference['physicalMetrics'] != seed['levels'][-1]['physicalMetrics'] or
            reference['projectedGradientInf'] != seed['levels'][-1]['projectedGradientInf']):
        raise ValueError('Existing continuation summary does not match the predecessor')
    assess_latest(memo, a.out)
    write_summary(summary, memo)
    current = memo['levels'][-1]
    if current['K'] == a.K or memo['accepted']:
        return
    levels = [lev[0] for lev in solver.LEVELS]
    if levels.index(current['K']) + 1 != levels.index(a.K):
        raise ValueError('Requested K must immediately follow the saved stationary level')
    if not current['stationarityTargetMet'] or current['projectedGradientInf'] > 2.e-5:
        raise ValueError('Cannot warm-start from a nonstationary preceding level')
    args = ['--cache',str(a.cache),'--out',str(a.out),'--previous-run',str(a.previous_run),'--K',str(a.K)]
    if a.previous_directory:
        args += ['--previous-directory',str(a.previous_directory)]
    backend = held_peak.Basis if a.scalar_g4 else BatchedHeldPeakBasis
    check_path = solver.HERE.parent/'results/d45_high_order_g4_basis_check.json'
    write_summary(a.out/'G4-readback-method.json', dict(
        method='original scalar harmonics' if a.scalar_g4 else 'batched identical harmonic lookup',
        patchedModule='held_peak.Basis', optimizerBasisModified=False,
        originalConstructionBlockRings=120, originalApplicationBlockRings=12,
        basisCheckSHA256=digest(check_path.read_bytes())))
    # Only the already separate G4 postprocessor sees this class alias.
    # Ritz and its gradient/Hessian retain q151_ritz.Basis unchanged.
    with patch.object(held_peak, 'Basis', backend):
        solver.main(args)
    memo = json.loads(summary.read_text())
    if memo['levels'][-1]['K'] != a.K:
        raise ValueError('Missing new refinement level')
    assess_latest(memo, a.out)
    write_summary(summary, memo)
    print('D150 45 PHYSICAL FACES', json.dumps(memo['levels'][-1]['physicalFaceComparison']), flush=True)


if __name__ == '__main__':
    main()

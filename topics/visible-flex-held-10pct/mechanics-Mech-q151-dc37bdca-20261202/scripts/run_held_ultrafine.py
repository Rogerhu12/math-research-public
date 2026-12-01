"""Continue the two-end controlled K64 equilibria across two truly finer grids."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
SOURCE_RUN = 46715502967
ARTIFACT = 15525146814
ARCHIVE_SHA256 = '53cdc11e163e033dc65ed211f69df3a7b6e3f0354b433098b024040e1461c2f5'
LEVELS = ((64, 16, 56, 160), (80, 18, 80, 192), (96, 20, 96, 224))


def tag(level):
    k, m, nr, nt = level
    return f'heldPathPositive-extra-s{nr}-u{nt}-k{k}-m{m}-w0.05-centralEven-fullLobe'


def state_template(directory, level):
    return directory / (tag(level) + '-forward-{deg}.npz')


def invoke(script, cache, out, *arguments):
    cmd = [sys.executable, str(HERE / script), '--cache', str(cache), '--out', str(out),
           *map(str, arguments)]
    print('RUN', ' '.join(cmd), flush=True)
    subprocess.run(cmd, check=True)


def write_json(path, value):
    temp = path.with_suffix('.partial')
    temp.write_text(json.dumps(value, indent=2) + '\n')
    temp.replace(path)


def original(cache, out):
    archive = cache / f'{ARTIFACT}.zip'
    if not archive.exists():
        subprocess.run([sys.executable, str(HERE.parents[1] / 'scripts/resume_a1252693/recover_artifacts.py'),
                        '--out', str(cache), str(ARTIFACT)], check=True)
    with archive.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    if digest != ARCHIVE_SHA256:
        raise RuntimeError(f'Unexpected held K64 archive SHA-256 {digest}')
    records = {}
    with ZipFile(archive) as bundle:
        def member(basename):
            candidates = [name for name in bundle.namelist() if Path(name).name == basename]
            if len(candidates) != 1:
                raise RuntimeError(f'Expected exactly one archived {basename}, got {len(candidates)}')
            return bundle.read(candidates[0])
        for degree in (45, 90):
            state = Path(str(state_template(cache, LEVELS[0])).format(deg=degree))
            payload = member(state.name)
            state.write_bytes(payload)
            records[state.name] = hashlib.sha256(payload).hexdigest()
        path = json.loads(member(tag(LEVELS[0]) + '.json'))
        peaks = json.loads(member('held_G4.json'))
    peak, = [row for row in peaks if '-k64-m16-' in row['input']]
    write_json(out / 'source_K64.json', {'source_run': SOURCE_RUN, 'artifact': ARTIFACT,
               'archive_sha256': digest, 'state_sha256': records, 'path': path, 'peak_G4': peak})
    return path, peak


def metrics(path, peak):
    records = {row['deg']: row for row in path['records'] if row['branch'] == 'forward'}
    return {
        'energy90_G4_Nmm': peak['UNmm'],
        'energy45_native_Nmm': records[45]['U'],
        'torque45_NmmPerRad': records[45]['torqueNmmPerRad'],
        'amplitude90_N': records[90]['amplitudeReactionN'],
        'surfaceMin90': peak['faceMin']['strain'],
        'surfaceMax90': peak['faceMax']['strain'],
        'surfaceVM90_MPa': peak['faceVmMax']['MPa'],
    }


def solve_stage(cache, out, previous_template, level):
    import numpy as np
    from held_path import HeldPath
    from q151_ritz import Ritz
    from ritz_reduced import ReducedGrid
    k, m, nr, nt = level
    shell = Ritz(ReducedGrid.from_cache(cache, nr, nt, .05, 2), k, m, 'both', 'q151', cache)
    solver = HeldPath(shell, phase_symmetry=True, fix_amplitude=True)
    data = dict(fixAmplitude=True, centralEven=True, widthD=.05, nr=nr, nt=nt, K=k, M=m,
                controlledDofs=len(solver.ind)-2, optimizationResidualTarget=2.e-5, records=[])
    for degree in (45, 90):
        with np.load(str(previous_template).format(deg=degree)) as source:
            old = source['coeff']
            state = np.zeros(shell.size)
            state[:2] = source['x'][:2]
            coeff = state[2:].reshape(shell.basis.shape)
            nh, nk = np.minimum(coeff.shape[:2], old.shape[:2])
            coeff[:nh, :nk] = old[:nh, :nk]
        trace = []
        for budget in (1600, 3200, 4800):
            state, obs = solver.step(state, np.deg2rad(degree), budget, False)
            trace.append(dict(budget=budget, iterations=obs['iterations'], U=obs['U'],
                              projectedGradientInf=obs['projectedGradientInf'], message=obs['message']))
            done = obs['projectedGradientInf'] <= data['optimizationResidualTarget']
            record = dict(branch='forward', deg=degree, **obs, optimizationPasses=list(trace),
                          residualTargetReached=done)
            data['records'] = [r for r in data['records'] if r['deg'] != degree] + [record]
            write_json(out / (tag(level) + '.json'), data)
            np.savez_compressed(str(state_template(out, level)).format(deg=degree),
                                x=state, coeff=state[2:].reshape(shell.basis.shape))
            print('MINIMIZATION', k, degree, trace[-1], flush=True)
            if done:
                break


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache', required=True, type=Path)
    p.add_argument('--out', required=True, type=Path)
    p.add_argument('--max-K', type=int, choices=(80, 96), default=96,
                   help='Stop after the first refinement if requested')
    p.add_argument('--solve-level', type=int, choices=(64, 80, 96), help=argparse.SUPPRESS)
    p.add_argument('--template', type=Path, help=argparse.SUPPRESS)
    args = p.parse_args()
    if args.solve_level:
        return solve_stage(args.cache, args.out, args.template,
                           next(level for level in LEVELS if level[0] == args.solve_level))
    args.cache.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)
    path, peak = original(args.cache, args.out)
    previous = metrics(path, peak)
    prior_dir = args.cache
    summary = {'relative_change_definition': 'abs(finer-coarser)/abs(finer)',
               'targets': {'energy_and_torque': 0.01, 'peak_strains_and_VM': 0.02},
               'levels': [{'K': 64, 'source': 'archived 900-iteration states', 'metrics': previous}]}
    summary_file = args.out / 'adjacent_refinements.json'
    write_json(summary_file, summary)
    # Polish the archived K64 states, whose two solves reached their 900-iteration limit.
    for coarse, fine in zip((LEVELS[0], *LEVELS[:-1]), LEVELS):
        k, m, nr, nt = fine
        if k > args.max_K:
            break
        subprocess.run([sys.executable, str(Path(__file__).resolve()), '--cache', str(args.cache),
                        '--out', str(args.out), '--solve-level', str(k), '--template',
                        str(state_template(prior_dir, coarse))], check=True)
        state = str(state_template(args.out, fine)).format(deg=90)
        peak_file = args.out / f'held_K{k}_G4.json'
        invoke('held_peak.py', args.cache, peak_file, '--width', '.05', '--grid', '256,96,256',
               '--source-knots', '--integrate-order', 4, '--inputs', state)
        path = json.loads((args.out / (tag(fine) + '.json')).read_text())
        peak, = json.loads(peak_file.read_text())
        current = metrics(path, peak)
        delta = {name: abs(v - previous[name]) / abs(v) for name, v in current.items()}
        acceptance = all(delta[name] <= limit for name, limit in (
            ('energy90_G4_Nmm', .01), ('energy45_native_Nmm', .01), ('torque45_NmmPerRad', .01),
            ('surfaceMin90', .02), ('surfaceMax90', .02), ('surfaceVM90_MPa', .02)))
        native = next(row['U'] for row in path['records'] if row['deg'] == 90)
        residuals = {str(row['deg']): row['projectedGradientInf'] for row in path['records']}
        solved = all(row['residualTargetReached'] for row in path['records'])
        summary['levels'].append({'K': k, 'source': 'polished archived space' if k == 64 else 'enriched space',
                    'metrics': current, 'delta_relative_to_finer': delta, 'projected_residuals': residuals,
                    'both_stationarity_targets_reached': solved,
                    'native_vs_G4_energy90_relative': abs(native - peak['UNmm']) / peak['UNmm'],
                    'all_six_adjacent_checks_within_targets': acceptance,
                    'checks_and_stationarity_within_targets': (acceptance and solved)})
        write_json(summary_file, summary)
        print('ADJACENT GRID', k, json.dumps(summary['levels'][-1]), flush=True)
        previous = current
        prior_dir = args.out


if __name__ == '__main__':
    main()

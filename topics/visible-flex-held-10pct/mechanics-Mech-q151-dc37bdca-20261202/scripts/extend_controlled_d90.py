"""Continue a D150/90 controlled C1 solve from its previous radial mesh."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

from local_replay import Inputs
from run_controlled_edge import HERE, full_trace_accepted, observation, solve_level, trace_summary, write_json

SUMMARY = 'C1-controlled-comparison.json'


def read(path):
    return json.loads(path.read_text())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def archived(cache, request, names):
    run = str(request['run'])
    receipt = read(HERE.parent/'results'/'runs'/run/'held-trace'/'run.json')
    if receipt['run_id'] != run or receipt['source_sha'] != request['source_sha']:
        raise ValueError('Unexpected E96 source run')
    if receipt['hashes'][names[0]] != request['state_sha256']:
        raise ValueError('Unexpected E96 field receipt')
    aid = str(request['artifact'])
    archive = cache/f'{aid}.zip'
    if not archive.exists():
        downloader = HERE.parents[1]/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable, str(downloader), '--out', str(cache), aid], check=True)
    with archive.open('rb') as f:
        if hashlib.file_digest(f, 'sha256').hexdigest() != request['sha256']:
            raise ValueError('Incorrect E96 archive checksum')
    directory = cache/f'D150-90-C1-input-{aid}'
    directory.mkdir(exist_ok=True)
    with ZipFile(archive) as z:
        for name in names:
            member, = [v for v in z.namelist() if Path(v).name == name]
            payload = z.read(member)
            if digest(payload) != receipt['hashes'][name]:
                raise ValueError(f'Incorrect archived member {name}')
            (directory/name).write_bytes(payload)
    return directory


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--elements', type=int, choices=(192, 384), required=True)
    p.add_argument('--request', type=Path, default=HERE.parent/'parameters/run_request_d90_e192.json')
    p.add_argument('--previous-directory', type=Path)
    p.add_argument('--check-only', action='store_true')
    a = p.parse_args()
    req = read(a.request)
    old = a.elements//2
    if (req['size'], req['phase_deg'], req['global_K'], req['global_M'], req['local_M'],
            req['previous_elements']) != ('D150', 90, 96, 20, 10, 96):
        raise ValueError('Incompatible D150/90 radial extension request')
    names = (f'C1-E{old}.npz', f'solve-C1-E{old}.json', f'C1-E{old}-peak.json', SUMMARY)
    if a.previous_directory is None and old != 96:
        p.error('E384 needs the actual E192 output via --previous-directory')
    src = a.previous_directory or archived(a.cache, req, names)
    if a.out.resolve() == src.resolve():
        raise ValueError('Use separate predecessor and output directories')
    inputs = Inputs()
    state = inputs.state(src/names[0], 96, 20, 90, elements=old)
    solve, peak, summary = [inputs.json(src/name) for name in names[1:]]
    row = summary['levels'][-1]
    accepted = full_trace_accepted(summary)
    if (summary['size'], summary['phaseDeg'], row['elements'], row['activeLocalM'],
            solve['size'], solve['globalK'], solve['M'], solve['localElements'],
            solve['activeLocalAzimuthalOrder']) != ('D150', 90, old, 10, 'D150', 96, 20, old, 10):
        raise ValueError('Incompatible size, phase or global/local space in predecessor')
    final = solve['final']
    if (solve['stationarityTargetMet'] is not True or not 0 <= row['projectedGradientInf'] <= 2.e-5
            or row['projectedGradientInf'] != final['projectedGradientInf']
            or abs(final['phaseDeg']-90) > 1.e-7 or not isinstance(accepted, bool)):
        raise ValueError('Incomplete or nonstationary predecessor')
    if (observation(peak, final) != row['metrics']
            or peak['oneSidedClampTraces'] != row['oneSidedClampTraces']
            or trace_summary(peak['oneSidedClampTraces']) != row['clampTrace']):
        raise ValueError('Previous solve, independent peak audit and comparison do not match')
    source = dict(identity='local predecessor', elements=old,
                  hashes={name:inputs.files[str((src/name).resolve())] for name in names})
    if a.previous_directory is None:
        source.update(identity='archived predecessor', run=req['run'], source_sha=req['source_sha'],
                      artifact=req['artifact'], archive_sha256=req['sha256'])
    if a.check_only:
        print(json.dumps(source, indent=2))
        return
    a.out.mkdir(parents=True, exist_ok=True)
    path = a.out/f'extension-E{a.elements}.json'
    status = dict(predecessor=source, targetElements=a.elements,
                  status='skipped-previous-pair-accepted' if accepted else 'started')
    write_json(path, status)
    if accepted:
        return
    summary.setdefault('radialExtensionSources', []).append(source)
    write_json(a.out/SUMMARY, summary)
    try:
        solve_level(a, req, a.elements, 10, state, summary['C2Global'])
    except Exception as exc:
        status.update(status='failed', error=type(exc).__name__, detail=str(exc))
        write_json(path, status)
        raise
    result = read(a.out/SUMMARY)
    status.update(status='completed', edgeTraceAccepted=result['edgeTraceAccepted'])
    write_json(path, status)


if __name__ == '__main__':
    main()

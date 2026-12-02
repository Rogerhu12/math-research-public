"""Reconstruct the frozen finite fixed-metric candidate from paid physical returns and its hexadecimal controls."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def check(path, expected):
    if digest(path) != expected:
        raise ValueError(f'Unexpected SHA256 for {path}')


def restore_controls(source, output):
    ctrl = json.loads(source.read_text())
    arr = lambda values: np.asarray([float.fromhex(v) for v in values], dtype='<f8')
    with output.open('wb') as stream:
        np.savez_compressed(stream, coefficients=np.stack([arr(row) for row in ctrl['coefficients']]),
                            cap_amplitudes=arr(ctrl['amplitudes']), knots=arr(ctrl['knots']),
                            radial_degree=ctrl['radial_degree'], angular_modes=ctrl['angular_modes'],
                            vertical=ctrl['vertical'], max_original_grid=ctrl['training_max'],
                            shoulder_band=ctrl['band'], cap_source=ctrl['cap'], shoulder_source=ctrl['shoulder'])
    check(output, ctrl['optimizer_npz'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('paid', 'geometry', 'shoulder-source', 'interior', 'tensor', 'out'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--scripts', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--skip-readback', action='store_true')
    args = parser.parse_args()
    code = Path(__file__).resolve().parent
    scripts = args.scripts.resolve()
    published = scripts / 'resume_980f70e5'
    params = published / 'parameters'
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    work = out / 'derived'
    work.mkdir(exist_ok=True)
    paid = args.paid.resolve()
    packet = paid / 'shoulder/dirichlet-001'
    annulus = paid / 'annulus/field-001.npz'
    interior = args.interior.resolve()
    controls = code / 'parameters/keep-closed-band/coupled-step-controls.json'
    check(controls, '6e427d0128aea64465172abb3e45e8ed4ff4506270c88f13e41d59b9bb1bc5ba')
    check(args.tensor, 'f1839a492d63abee6cb2ddb15f28a398f4325ca5716a9dcebf10f9fdf447f170')
    check(annulus, '7e6ea4c0747c634abebc0227fb8318ac6d27e016e76a1d1737020963687c4c0c')
    check(args.geometry, '80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30')
    check(interior / 'all-interior-directions.npz', '97c3fe7fb0a0004c5b0712c57baad19d77e96a4c11420bf77a22878cdc873bb6')
    check(interior / 'interior-return.json', '339427bda77708404f5929d26f96c0a957ad7ef89e1f68f7d2399a2c0b6f338b')
    paths = [code, published, scripts, scripts / 'resume_a1252693/geometry',
             scripts / 'resume_a1252693/twofold', scripts / 'resume_605683e0/regular_prefix']
    env = {**os.environ, 'PYTHONPATH': os.pathsep.join(map(str, paths)),
           'OPENBLAS_NUM_THREADS': '1', 'OMP_NUM_THREADS': '1'}

    def run(name, *arguments):
        file = code / (name + '.py')
        if not file.exists():
            file = published / file.name
        runner = ['-m', 'held10_portable_main'] if env.get('HELD10_CANONICAL_MATH') == '1' else []
        subprocess.run([sys.executable, *runner, file, *map(str, arguments)], check=True, env=env)

    def binary(name):
        return work / (name + '.npz')

    def receipt(name):
        return work / (name + '.json')

    common = ['--field', annulus, '--geometry', args.geometry, '--tensor', args.tensor]
    fixed = params / 'keep-shoulder/fixed-target.json'
    physical = params / 'keep-shoulder/physical.json'
    reg = params / 'keep-cartesian/registered-rim-1024.json'
    polynomial = params / 'keep-closed-band/full-band-parameters.json'
    band = binary('fixed-band')
    extended = binary('full-shoulder')
    cap = binary('cap-bend')
    sh = binary('shoulder-directions')
    core = binary('core')
    modes = binary('shoulder-modes')
    original = binary('controls')
    restore_controls(controls, original)
    run('cartesian_collar_family', *common, '--registration', reg, '--cap', params / 'keep-cap/cap.json',
        '--fixed-target', fixed, '--physical', physical, '--angles', 128, '--order', 8,
        '--spans', 240, '--parameter-polynomial', polynomial, '--out', receipt('fixed-band'))
    run('extended_band_data', '--band', band, '--tensor', args.tensor, '--physical', physical,
        '--fixed', fixed, '--spans', 705, '--out', receipt('full-shoulder'))
    run('physical_cap_bend', *common, '--band', band, '--columns', paid / 'columns',
        '--directions', '0,1,2,3,4,5', '--out', receipt('cap-bend'))
    shoulder = ['--source', args.shoulder_source, '--shoulder', packet, '--tensor', args.tensor]
    native = interior / 'all-interior-directions.npz'
    run('shoulder_cartesian_bend', *shoulder, '--directions', native,
        '--receipt', interior / 'interior-return.json', '--heights', '0,1,2,3',
        '--angular', 128, '--order', 6, '--out', receipt('shoulder-directions'))
    run('bind_shoulder_core', *shoulder, '--interior', native, '--joint', paid / 'shoulder-bound/shoulder-dn.npz',
        '--directions', sh, '--out', receipt('core'))
    run('coupled_shoulder_modes', '--band', extended, '--tensor', args.tensor, '--fixed', fixed,
        '--directions', sh, '--core', core, '--out', receipt('shoulder-modes'))
    trial = out / 'closed-metric-trial.npz'
    run('freeze_closed_metric_step', '--incumbent', original, '--original-shoulder', args.tensor,
        '--band', extended, '--cap-bend', cap, '--shoulder-bend', modes, '--physical-shoulder', sh,
        '--core', core, '--registration', reg, '--domain', params / 'keep-closed-band/full-band-domain.json',
        '--out', trial.with_suffix('.json'))
    check(trial, 'fe2622bd01ed7e75a6eb051aaa1a71ad8a4765c4bf3a4486a557c7a95d20f1f2')
    if not args.skip_readback:
        run('readback_closed_step', *common, '--trial', trial, '--params', polynomial, '--fixed', fixed,
            '--boxes', 32, '--angle-shift', .5, '--radial-sub', 2, '--batch', 4,
            '--out', out / 'independent-step-32.json')


if __name__ == '__main__':
    main()

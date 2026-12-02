"""Recover the frozen strong center and pay its own complete native and physical columns in persistent stages."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'resume_a1252693'
sys.path.insert(0, str(OLD / 'twofold'))
from e459_feedback import current_field, digest, displaced, read, run, write


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--phase', choices=('ring', 'shoulder', 'native', 'quad', 'columns', 'archive'), required=True)
    parser.add_argument('--workers', type=int, default=3)
    parser.add_argument('--checkpoint-label', default='partial')
    args = parser.parse_args()
    root = args.root.resolve()
    root.mkdir(parents=True, exist_ok=True)
    target = HERE / 'parameters/spectral-strong.json'
    assert digest(target) == '8322a3a148c324dd7cf975f701eff923ef824296774cf79f849a184a56cb5e42'
    ring = root / 'spectral-strong-return'
    shoulder = root / 'spectral-strong-shoulder/shoulder/dirichlet-001'
    native = root / 'strong-native'
    quad = root / 'strong-quad-native'
    single = root / 'strong-shoulder-only'
    bound = root / 'strong-shoulder-bound'
    columns = root / 'strong-columns'
    ledger = root / 'strong-center-commands.jsonl'

    if args.phase == 'archive':
        names = [
            'spectral-strong-return', 'spectral-strong-shoulder', 'strong-shoulder-only',
            'strong-shoulder-bound', 'strong-native', 'strong-quad-native', 'strong-columns',
            'factory', 'source-work', 'native-shoulder', 'template',
            'strong-center-commands.jsonl', 'strong-center-stages.jsonl',
            'spectral-strong-quartic.jsonl', 'rules-read-heads.txt',
        ]
        found = [name for name in names if (root / name).exists()]
        reports = {}
        for name in found:
            entry = root / name
            for path in ([entry] if entry.is_file() else entry.rglob('*.json')):
                if path.is_file() and path.stat().st_size < 100_000:
                    reports[str(path.relative_to(root))] = digest(path)
        manifest = dict(label=args.checkpoint_label, generated_utc=datetime.now(timezone.utc).isoformat(),
                        original_root=str(root), source=digest(Path(__file__)), included=found, small_receipts=reports)
        write(root / 'checkpoint-report.json', manifest)
        subprocess.run(['tar', '-I', 'gzip -1', '-cf', str(root / 'center-checkpoint.tgz'),
                        '-C', str(root), *found, 'checkpoint-report.json'], check=True)
        print('CHECKPOINT', args.checkpoint_label, digest(root / 'center-checkpoint.tgz'), flush=True)
        return

    base = root / 'reference/replay/field-021.npz'
    geometry = root / 'reference/replay/geometry-021.json'
    port = root / 'reference/port32/linear-port.json'
    anchor = root / 'fine/fixed-radial/level-04/field-000.npz'
    prior = root / 'true-cap/radial-native'
    cut = prior / 'independent-cut/boundary.npz'
    expected = {
        base: '5b492b4ea5841b54020f457b5661c1e27235af301bb8a9b428c1d48e50ac47cf',
        anchor: 'bce4e536628f2ff41c58597ec440ff1f3730e57ab071a7ae18ff3cb602604f1a',
        cut: 'f235087748ca70d54c1d297664b9ba5b581af57446a13c3d283291de134866c9',
    }
    for path, token in expected.items():
        assert digest(path) == token, str(path)
    if args.phase == 'ring' and not (ring / 'final.json').is_file():
        if ring.exists():
            displaced(ring)
        run(ledger, 'restore the frozen accepted strong annulus', HERE / 'quartic_macro_solve.py',
            '--field', base, '--geometry', geometry, '--port', port, '--restart', anchor,
            '--anchor-field', anchor, '--boundary', cut, '--target', target, '--out', ring,
            '--quartic-log', root / 'spectral-strong-quartic.jsonl', '--node-nullspace', '--check-linear',
            '--angles', 264, '--tol', 2e-9, '--step', 1, '--min-step', .0625,
            '--iterations', 15, '--max-attempts', 12)
    row, field, actual_geometry = current_field(ring, target)
    assert row['metric'] == '25b778686096cf8417a479edb23b968cc88d16c6c73f7599170d08bec1d34931'
    saved_field = 'bf01969f3d48f38790c932d3fe017a8a210a77e30c3b8f300d9af1d1ab7646af'
    assert digest(actual_geometry) == '479440e5e1e9c97875e6c11d7e55975f871c76b65142f62462d44c38107cbc0d'

    if args.phase == 'shoulder':
        if not (root / 'spectral-strong-shoulder/measured.json').is_file():
            run(ledger, 'the actual shoulder with identical prescribed height and metric',
                OLD / 'geometry/radial977_joint_return.py', '--root', root,
                '--one-shoulder', root / 'spectral-strong-shoulder', '--field', field,
                '--geometry', actual_geometry)
        if not (single / 'shoulder-only.json').is_file():
            displaced(single)
            run(ledger, 'all original one-sided shoulder columns', HERE / 'shoulder_only_dn.py', 'solve',
                '--field', field, '--geometry', actual_geometry, '--shoulder', shoulder,
                '--source', root / 'native-shoulder/bundle/topics/visible-flexible-closed-surface',
                '--workspace', root / 'strong-shoulder-factors', '--out', single)
    elif args.phase == 'native':
        matches = [p.parent for p in (root / 'template').rglob('design.json')
                   if digest(p) == '8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d']
        assert len(matches) == 1
        run(ledger, 'the complete original nonlinear root and final F/J at this field', HERE / 'new_affine_native.py',
            '--ring', ring, '--target', target, '--base-field', base, '--anchor-field', anchor,
            '--port', port, '--prior', prior, '--template', matches[0],
            '--factory', root / 'factory/bundle/topics/visible-flexible-closed-surface',
            '--chord', root / 'source-work/chord-source', '--out', native,
            '--workers', args.workers, '--span', 12, '--root-only')
    elif args.phase == 'quad':
        run(ledger, 'complete high precision tangent and original physical endpoint', HERE / 'quad_affine_native.py',
            '--ring', ring, '--target', target, '--native', native, '--out', quad)
        assert read(quad / 'result.json')['reentry']['accepted']
    elif args.phase == 'columns':
        if not (bound / 'shoulder-dn.json').is_file():
            displaced(bound)
            run(ledger, 'bind the original shoulder to the actual high precision outer response',
                HERE / 'shoulder_only_dn.py', 'bind', '--field', field, '--geometry', actual_geometry,
                '--shoulder', shoulder, '--one-sided', single / 'shoulder-only.npz', '--native', quad, '--out', bound)
        if not (columns / 'receipt.json').is_file():
            displaced(columns)
            run(ledger, 'all 13 metric and 32 height directions at the new actual center', HERE / 'new_physical_columns.py',
                '--field', field, '--geometry', actual_geometry, '--history', ring / 'history.json',
                '--native', quad, '--shoulder', shoulder, '--shoulder-dn', bound / 'shoulder-dn.npz', '--out', columns)
        report = read(columns / 'receipt.json')
        assert report['shape'] == [98, 45] and report['cases'] == 45
        assert report['field'] == digest(field) and report['true_cut'] == read(quad / 'result.json')['cut']

    record = dict(phase=args.phase, utc=datetime.now(timezone.utc).isoformat(), source=digest(Path(__file__)),
                  field=digest(field), geometry=digest(actual_geometry), metric=row['metric'],
                  frozen_target=digest(target), previous_host_field=saved_field,
                  field_bytes_reproduced=digest(field) == saved_field)
    with (root / 'strong-center-stages.jsonl').open('a') as handle:
        handle.write(json.dumps(record) + '\n')
    print('STRONG_CENTER_STAGE', json.dumps(record), flush=True)


if __name__ == '__main__':
    for variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ.setdefault(variable, '1')
    main()

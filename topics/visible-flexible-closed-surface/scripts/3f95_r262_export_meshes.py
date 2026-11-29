#!/usr/bin/env python3
"""Export three actual R262-lineage meshes, recording exact historical matches.

This runs the original material-angle STL generator in the declared C2 basis.
No continuous certificate is inferred from these finite meshes.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys

for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'

HISTORICAL = '5778bee4c19c6f878e2039876a9b250e940b7b4d0d9f949b1982bf6cebf5a5b8'
STL = {
    '0': '35ae84ff330d0cdcfc7db6f241410f843c3221d175521df670847f50abf09aef',
    '1/4': '6d94e6f957a050fbb9585cf985881c8225bec0b999507c63957f41ade2a70318',
    '1/2': 'e90790e3e31d669c81129b34d4ee73225b9a4130b6ff0cfec0447f0912d5778d',
}


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scripts', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--work', type=Path, required=True, help='Four-field replay root')
    parser.add_argument('--field-dir', type=Path, help='Alternate numerical child (default G12 parent)')
    parser.add_argument('--out', type=Path, required=True, help='Fresh mesh directory')
    args = parser.parse_args()
    scripts, work = args.scripts.resolve(), args.work.resolve()
    field_dir = (args.field_dir or work / 'h2-c2-m48-g12-04r1').resolve()
    grid, report = field_dir / 'grid.json', field_dir / 'exact-tail-queries.json'
    result, field = field_dir / 'result.json', field_dir / 'result.json.field.npz'
    knots = json.loads(grid.read_text())['unit_knots']
    entry = load(scripts / '6a65-m12-entire-half-closed-stl.py')
    trig = load(scripts / '2ecf-m12-h2-cached-direct-lm-v2.py')
    c2 = load(scripts / '2ecf-m12-h2-c2-direct-lm.py')
    original = entry.load
    def mesh_load(label, path):
        module = original(label, path)
        if label == 'closed_stl_whole':
            trig.cache_tail_apply(module.TailQueries, [])
            factory = module.basis_for
            def basis(joint, mesh, order, chart):
                return c2.checked_basis(factory, joint, mesh, order, chart, knots)
            module.basis_for = basis
        return module
    entry.load = mesh_load
    mesh = args.out.resolve() / 'mesh-manifest.json'
    if mesh.exists() or any(mesh.parent.glob('entire-half-t*.stl')):
        raise FileExistsError('Choose a fresh mesh directory')
    sys.argv = list(map(str, [entry.__file__, '--scripts', scripts,
        '--data', work / 'm12-prefix-data.npz.gz', '--grid', grid, '--query-report', report,
        '--query-cache', str(report) + '.npz', '--field', field, '--result', result,
        '--angular', 216, '--prefix-intervals', 64, '--tail-intervals', 32, '--out', mesh]))
    entry.main()
    manifest = json.loads(mesh.read_text())
    actual = {row['timeExact']: sha(mesh.parent / row['file']) for row in manifest['meshFiles']}
    recorded = {row['timeExact']: row['sha256'] for row in manifest['meshFiles']}
    if set(actual) != set(STL) or actual != recorded or manifest['fieldSHA256'] != sha(field):
        raise ValueError('Mesh export identity mismatch')
    summary = {'field_sha256': sha(field), 'historical_field_equal': sha(field) == HISTORICAL,
        'mesh_sha256': actual, 'historical_mesh_equal': {t: actual[t] == STL[t] for t in STL},
        'fixed_vertices': manifest['fixedVertices'], 'topology': manifest['topology'],
        'mesh_bytes': {row['timeExact']: row['bytes'] for row in manifest['meshFiles']},
        'mesh_manifest_sha256': sha(mesh), 'continuous_metric_reach_claim_from_mesh': False}
    (mesh.parent / 'identity.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary), flush=True)


if __name__ == '__main__':
    main()

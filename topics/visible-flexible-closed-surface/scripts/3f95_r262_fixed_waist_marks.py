"""Enclose the four native marked normals and endpoint chords of a fixed R453 field."""
import argparse
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


def local(name):
    spec = spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    obj = module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def packet(path, actual_archive, expected_coefficients):
    raw = Path(path).read_bytes()
    if sha256(raw).hexdigest() != actual_archive:
        raise ValueError('physical archive changed during marker proof')
    with np.load(path, allow_pickle=False) as field:
        values = np.ascontiguousarray(field['c'], dtype='<f8')
        d, n, a, xyz = values.shape
        shape = (int(field['time_degree']) + 1, int(field['spans']),
                 2 * int(field['modes']) + 1, 3)
        if (values.shape != shape or xyz != 3 or not np.isfinite(values).all()
                or sha256(values.tobytes()).hexdigest() != expected_coefficients):
            raise ValueError('different physical coefficient table')
        roots = field['roots'].tolist()
        if len(roots) != 2 or roots[0].hex() != '-0x1.8d9f4b293ea6fp-2':
            raise ValueError('different canonical R447 meridian')
        return dict(phase_end=float(field['phase_end']), rotation_rate=float(field['basis_rotation_rate']),
                    spans=n, modes=(a-1)//2, time_degree=d-1, root_outer=roots[0], roots=roots,
                    archive=actual_archive, field=expected_coefficients, coefficients=values.ravel().tolist())


def main(args):
    exact = local('3f95_r262_fixed_waist_exact_sum')
    geometry = local('3f95_r262_fixed_waist_certify')
    _, values, identity = exact.load(args.factory, args.exterior, args.reference,
                                     args.discovery, args.fixed)
    metric = identity['fixed_metric']
    native = identity['native_physical']
    if (metric != args.expected_metric or
        native != '0d57aa078722ddc8b0f5c5e89859d3dfbf16a02efdbdd091d932ac515743f0ad'):
        raise ValueError('different R447 physical base or fixed R453 metric')
    full = dict(native_physical=native, corotation_rate=1, canonical_basis=identity['basis'],
                shape=list(values.shape), exact_controls=geometry.control_digest(values))
    physical = sha256(json.dumps(full, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    discovery = packet(args.discovery, identity['discovery_archive'], identity['discovery_coefficients'])
    fixed = packet(args.fixed, identity['fixed_archive'], identity['fixed_increment'])
    payload = dict(discovery=discovery, fixed=fixed, identity=identity, physical=physical)
    worker = Path(__file__).with_suffix('.cjs')
    with TemporaryDirectory() as tmp:
        source = Path(tmp)/'actual-position.json'
        source.write_text(json.dumps(payload, allow_nan=False, separators=(',', ':')))
        proc = subprocess.run(['node', str(worker), str(source)], text=True, check=True,
                              capture_output=True)
    result = json.loads(proc.stdout)
    if (result['physical'] != physical or result['fixed_metric'] != metric or
        result['fixed_archive'] != identity['fixed_archive'] or
        result['discovery_archive'] != identity['discovery_archive']):
        raise ValueError('marker proof bound different complete physical inputs')
    print(json.dumps(result, allow_nan=False, separators=(',', ':')), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    for name in ('factory', 'exterior', 'reference', 'discovery', 'fixed'):
        parser.add_argument('--'+name, required=True, type=Path)
    parser.add_argument('--expected-metric', required=True)
    main(parser.parse_args())

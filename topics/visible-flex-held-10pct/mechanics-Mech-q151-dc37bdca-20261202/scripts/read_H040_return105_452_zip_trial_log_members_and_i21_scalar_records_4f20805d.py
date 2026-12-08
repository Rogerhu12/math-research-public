"""Inspect the signed 452 ZIP and its i21 scalar records without material evaluation."""
import argparse
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import read_H040_fixed_sync_return105_material_progress_and_saved_650_directions_after_the_measured_restart_4f20805d as reader

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-return105-452-archive-and-i21-record-probe-v1'
OUT = 'H040_return105_452_archive_log_presence_and_i21_records.json'
SOURCE = ['scripts/read_H040_fixed_sync_return105_material_progress_and_saved_650_directions_after_the_measured_restart_4f20805d.py',
          '07ba59eb4a1a8f57ff356a490d7e879108a5fa67ca4476ac60e9166933e7b0a6']
LOG = 'positive_source_trials.jsonl'
check = reader.check


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()


def fraction(value):
    return dict(numerator=str(value.numerator), denominator=str(value.denominator))


def run(a):
    p = reader.signed([str(a.plan), a.plan_sha256])
    check(p['schema'] == SCHEMA and p['entry'] == [str(HERE.relative_to(BASE)), digest(HERE)] and
          p['transport_reader'] == SOURCE and digest(BASE / SOURCE[0]) == SOURCE[1] and
          (BASE / SOURCE[0]).resolve() == Path(reader.__file__).resolve(), 'Different signed archive probe')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    arc = p['archive']
    result = dict(schema=SCHEMA, entry=p['entry'], request=[str(a.plan.resolve().relative_to(BASE)), a.plan_sha256],
                  archive=arc, original_failed_readback=p['original_failed_readback'],
                  source_integrations_performed=0, equilibrium_solves_performed=0,
                  original_reader_modified=False, probe_complete=False)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        pack = Path(tmp) / 'actual.zip'
        reader.earlier.prior.transport.archive_download(arc, pack)
        check(pack.stat().st_size == arc['archive_bytes'] and digest(pack) == arc['archive_sha256'],
              'Different physical ZIP')
        with ZipFile(pack) as z:
            names = z.namelist()
            check(len(names) == len(set(names)), 'Duplicate physical archive member')
            result['central_directory'] = dict(member_count=len(names),
                sorted_names_sha256=sha256(encoded(sorted(names))).hexdigest(),
                log_present=(LOG in names),
                jsonl_names=sorted(n for n in names if n.endswith('.jsonl')))
            docs = {}
            signed = {}
            for label, spec in p['signed_members'].items():
                data = z.read(spec['member'])
                check(len(data) == spec['bytes'] and sha256(data).hexdigest() == spec['sha256'],
                      'Different signed scalar record ' + label)
                docs[label] = json.loads(data)
                signed[label] = spec
            result['signed_scalar_records'] = signed
            m, arrays, ref = reader.bank(z, 'return105_direction_history/21/direction.npz',
                dict(x=(657,), d=(2,), gradient=(650,), delta=(650,)))
            check({k:v for k,v in m.items() if k != 'payload'} == docs['direction'] and m['i'] == 21 and
                  (m['x'], m['d'], m['gradient'], m['delta']) ==
                  tuple(reader.raw(arrays[k]) for k in ('x', 'd', 'gradient', 'delta')),
                  'Different original i21 direction metadata')
            summaries = {}
            for key, value in arrays.items():
                nonzero = np.abs(value[value != 0])
                summaries[key] = dict(shape=list(value.shape), dtype=value.dtype.str,
                    raw_sha256=reader.raw(value), finite=bool(np.isfinite(value).all()),
                    nonzero_min_abs=float(nonzero.min()) if nonzero.size else None,
                    nonzero_max_abs=float(nonzero.max()) if nonzero.size else None)
            result['original_arrays'] = dict(direction=ref, payload=m['payload'], arrays=summaries)
            parent_name = 'material_fields/' + m['x'] + '_' + m['d'] + '/g5t1024_measured.json'
            result['measured_parent_force'] = dict(parent_record_name=parent_name,
                parent_record_present=(parent_name in names), expected_raw_sha256=m['gradient'],
                force_member_present=False)
            if parent_name in names:
                parent_data = z.read(parent_name)
                parent = json.loads(parent_data)['orders']['8']
                deps = parent['arrays']['projected_total']
                check((parent['actual']['x_sha256'], parent['actual']['d_sha256'],
                       parent['actual']['operator_identity']) == (m['x'], m['d'], m['operator']) and
                      deps['raw_sha256'] == m['gradient'], 'Different parent force declaration')
                check('..' not in Path(deps['path']).parts and not Path(deps['path']).is_absolute(),
                      'Unexpected saved force path')
                force_name = parent_name.removesuffix('_measured.json') + '/order_8/' + deps['path']
                result['measured_parent_force'].update(
                    parent_record=dict(member=parent_name, bytes=len(parent_data),
                                       sha256=sha256(parent_data).hexdigest()),
                    force_member_name=force_name, force_member_present=(force_name in names))
                if force_name in names:
                    force_data = z.read(force_name)
                    check(sha256(force_data).hexdigest() == deps['npz_sha256'], 'Different original force bytes')
                    with np.load(BytesIO(force_data), allow_pickle=False) as f:
                        force = f['values'].copy()
                    check(force.shape == tuple(deps['shape']) == (650,) and np.isfinite(force).all() and
                          reader.raw(force) == deps['raw_sha256'] == m['gradient'] == reader.raw(arrays['gradient']),
                          'Different original measured parent force')
                    result['measured_parent_force']['verified_member'] = dict(member=force_name,
                        bytes=len(force_data), sha256=sha256(force_data).hexdigest(),
                        raw_sha256=reader.raw(force), shape=list(force.shape))
            dec = docs['decision']
            obs = docs['trial_measurement']['orders']['8']['actual']
            result['direction_metadata'] = docs['direction']
            result['saved_decision'] = dec
            result['trial_actual'] = obs
            result['original_scalar_comparisons'] = dict(
                identity=(dec['i'], dec['mode'], dec['parent_x'], dec['x'], dec['d'], dec['delta'], dec['alpha']) ==
                         (21, m['mode'], m['x'], obs['x_sha256'], obs['d_sha256'], m['delta'], 1.),
                parent=(dec['parent_Nmm'] == m['energy_Nmm']),
                difference=(dec['difference_Nmm'] == dec['measured_Nmm'] - dec['parent_Nmm']),
                measured_energy=(abs(dec['measured_Nmm'] / 1000 - obs['total_potential_J']) < 1e-12),
                balance=(dec['balance'] == obs['projected_inf']),
                saved_direction_target=(dec['armijo_work_Nmm'] == 1.e-4 * dec['alpha'] * m['slope_Nmm']),
                accepted_type=(type(dec['accepted']) is bool),
                original_armijo=(dec['accepted'] == bool(obs['proper_pose'] and
                    obs['constraint_residual'] < 1.e-7 and dec['difference_Nmm'] <= dec['armijo_work_Nmm'])))
            products = [Fraction.from_float(float(x)) * Fraction.from_float(float(y))
                        for x, y in zip(arrays['delta'], arrays['gradient'], strict=True)]
            result['exact_scalar_inputs'] = dict(terms=len(products),
                vector_pair=dict(member=ref, names=['delta', 'gradient'],
                                 raw_sha256=[reader.raw(arrays['delta']), reader.raw(arrays['gradient'])]),
                current_runtime_numpy_dot_Nmm=float(arrays['delta'] @ arrays['gradient']),
                numpy_version=np.__version__,
                dot=fraction(sum(products, Fraction())),
                sum_absolute_products=fraction(sum((abs(v) for v in products), Fraction())),
                scope='Exact rational summaries of the signed binary64 vectors only; no tolerance or acceptance change.')
            result['trial_log'] = None
            if LOG in names:
                data = z.read(LOG)
                matches = []
                for lineno, line in enumerate(data.splitlines(), 1):
                    if not line.strip():
                        continue
                    row = json.loads(line)
                    if (row.get('i'), row.get('alpha'), row.get('x'), row.get('d')) == (
                            dec['i'], dec['alpha'], dec['x'], dec['d']):
                        matches.append(dict(line=lineno, record=row))
                result['trial_log'] = dict(member=LOG, bytes=len(data), sha256=sha256(data).hexdigest(),
                                           i21_matching_records=matches)
            result['probe_complete'] = True
    data = encoded(result)
    check(len(data) < 100000, 'Large archive-probe receipt')
    (a.out / OUT).write_bytes(data)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'out', 'grid-dir'):
        cli.add_argument('--' + key, required=True, type=Path)
    cli.add_argument('--plan-sha256', required=True)
    run(cli.parse_args())

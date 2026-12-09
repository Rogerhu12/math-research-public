"""Copy the signed free-M20 A and H0 inputs from a preserved synchronous ZIP.

The original byte-chunk materializer is reused with one explicit H080 registration.
Only A and H0 are read. No field, W, equilibrium, material integration, or solver
is reconstructed. Every output carries its actual extraction producer.
"""
import argparse
from hashlib import sha256
from copy import deepcopy
from io import BytesIO
import importlib.util
import json
import os
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import traceback
from types import FunctionType
from zipfile import ZipFile

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
SCHEMA = 'q151-H080-free-M20-A-H0-signed-byte-copy-v1'
CASE = 'read-H080-free-M20-A-H0-from-preserved-sync-bytes'
OUTPUT = 'H080_free_M20_copied_A_H0_inputs.json'
PROOF = 'H080_sync_M20_original_ZIP_materialization.json'
STOP = 'H080_free_M20_A_H0_input_copy_stop.json'
MATERIALIZER = [
    'scripts/materialize_preserved_H040_original_archives_from_signed_byte_chunks_4f20805d.py',
    'f691520e8493956b8e9fba2d3df3818e20430771b9fe49d96ad29982ae8969b0']
PRESERVATION_REQUEST = [
    'parameters/preserve_H080_sync_M20_original_15826895782_with_identical_H0_bytes_4f20805d.json',
    '00240e6c4baadd8f3d8846c5d8abc8ba4c1c934aa962467c3ae0c6267c1f2d62']
ORIGINAL = dict(run_id=47303600032,
    source_commit='ca4a6f3813828663e9d7f92f3e84183d75e25095',
    archive_id=15826895782,
    archive_name='q151-extension-47303600032-1-contact-H080-fixed-sync-return310-kp256-M16-to-M20',
    archive_bytes=107978860,
    archive_sha256='4c66f99aada874ccf75bb6bd895ed00cc28ded7141e9d67469945a1d414eafaa')
A_RAW = '2e60a1c55a77b62acff1e46257c33f89f437964fea3900d8733e10c302195d6d'
H0_RAW = '748229e48a9c0e6537552689b7c35c2dfa074fc8beed18bbfa16174db9847123'
DIMENSION = 2967
CLONED = ('original_identity', 'settings', 'check_backup', 'materialize')
GLOBAL_REPLACEMENTS = ('HERE', 'SCHEMA', 'ORIGINALS', 'REQUESTS')


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return sha256(data).hexdigest()


def save(path, value):
    data = (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')
    check(len(data) < 90000, 'Large complete input-copy receipt')
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix('.partial')
    temporary.write_bytes(data)
    temporary.replace(path)


def write_exact(path, body):
    check(0 < len(body) < 5000000, 'Oversized input container')
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        check(path.is_file() and not path.is_symlink() and path.read_bytes() == body,
              'Different previously copied input')
        return
    temporary = path.with_suffix('.partial')
    temporary.write_bytes(body)
    temporary.replace(path)


def reference(path, root):
    body = path.read_bytes()
    return [path.relative_to(root).as_posix(), len(body), sha(body)]


def load_materializer():
    path = (BASE / MATERIALIZER[0]).resolve()
    check(path.is_relative_to(BASE) and sha(path.read_bytes()) == MATERIALIZER[1],
          'Different signed byte-chunk materializer')
    spec = importlib.util.spec_from_file_location('_q151_H080_A_H0_byte_materializer', path)
    check(spec is not None and spec.loader is not None, 'Missing signed materializer module')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def registered_materializer(module):
    # Clone only the registration-sensitive functions. Their code is unchanged.
    # The original module and its three H040 registrations remain untouched.
    namespace = dict(module.__dict__, HERE=HERE, SCHEMA=SCHEMA,
                     ORIGINALS={ORIGINAL['archive_id']: dict(ORIGINAL)},
                     REQUESTS={ORIGINAL['archive_id']: list(PRESERVATION_REQUEST)})
    for name in CLONED:
        original = getattr(module, name)
        copied = FunctionType(original.__code__, namespace, original.__name__,
                              original.__defaults__, original.__closure__)
        copied.__kwdefaults__ = original.__kwdefaults__
        namespace[name] = copied
    return namespace


def request(a):
    path = a.plan.resolve()
    check(path.is_relative_to(BASE) and sha(path.read_bytes()) == a.plan_sha256,
          'Different signed input-copy request')
    p = json.loads(path.read_bytes())
    entry = [HERE.relative_to(BASE).as_posix(), sha(HERE.read_bytes())]
    check(p['schema'] == SCHEMA and p['entry'] == entry and p['case'] == CASE and
          os.environ.get('CASE') == CASE and p['materializer'] == MATERIALIZER,
          'Different actual input-copy producer')
    check(p['bindings'][0]['original'] == ORIGINAL and
          p['bindings'][0]['preservation_request'] == PRESERVATION_REQUEST,
          'Different preserved synchronous M20 input')
    expected = p['expected_free']
    check(expected['A'] == dict(shape=[6, DIMENSION], raw_sha256=A_RAW) and
          expected['H0'] == dict(shape=[DIMENSION, DIMENSION], raw_sha256=H0_RAW),
          'Different requested free-M20 matrices')
    blocks = expected['H0_blocks']
    check(len(blocks) == 12 and all(
        b['start'] == start and b['shape'] == [min(256, DIMENSION-start), DIMENSION] and
        re.fullmatch('[0-9a-f]{64}', b['raw_sha256']) is not None
        for b, start in zip(blocks, range(0, DIMENSION, 256), strict=True)),
        'Different original free-M20 row partition')
    donor = p['donor_inputs']
    check(donor['A']['member'] == 'reference_arrays/A.npz' and donor['A']['shape'] == [7, DIMENSION] and
          len(donor['H0']) == 24 and all(
              row['member'] == 'reference_arrays/H0_rows_%d.npz' % start and
              row['start'] == start and row['shape'] == [min(128, DIMENSION-start), DIMENSION]
              for row, start in zip(donor['H0'], range(0, DIMENSION, 128), strict=True)),
          'Different signed synchronous row partition')
    plan_ref = [path.relative_to(BASE).as_posix(), a.plan_sha256]
    job_path = path.with_name(path.stem + '_job.json')
    job_body = job_path.read_bytes()
    task = json.loads(job_body)
    check(task['name'] == CASE and task['script'] == HERE.name and task['args'] ==
          ['--plan', '{task}/' + plan_ref[0], '--plan-sha256', plan_ref[1],
           '--grid-dir', '{grid}', '--out', '{out}'], 'Different actual input-copy job')
    run = os.environ.get('GITHUB_RUN_ID', '')
    attempt = os.environ.get('GITHUB_RUN_ATTEMPT', '')
    source = os.environ.get('GITHUB_SHA', '')
    check(run.isdigit() and attempt.isdigit() and int(run) > 0 and int(attempt) > 0 and
          re.fullmatch('[0-9a-f]{40}', source) is not None, 'Missing actual extraction execution')
    producer = dict(entry=entry, request=plan_ref,
        job=[job_path.relative_to(BASE).as_posix(), sha(job_body)],
        execution=dict(run_id=int(run), run_attempt=int(attempt), source_commit=source, case=CASE))
    return p, plan_ref, producer


def raw_values(module, data, row):
    check(len(data) == row['bytes'] and sha(data) == row['sha256'],
          'Different original numerical container bytes')
    with ZipFile(BytesIO(data)) as packed:
        check(packed.namelist() == ['values.npy'], 'Different original numerical container members')
        maximum = 8 * row['shape'][0] * row['shape'][1] + 65536
        check(packed.getinfo('values.npy').file_size <= maximum, 'Oversized original array payload')
        dtype, shape, payload = module.npy(packed.read('values.npy'))
    check(dtype == '<f8' and list(shape) == row['shape'] and
          len(payload) == 8 * row['shape'][0] * row['shape'][1] and
          sha(payload) == row['raw_sha256'], 'Different original float64 C-order payload')
    return payload


def original_matrix(module, archive, row):
    data = module.read_member(archive, row['member'], row['bytes'], row['sha256'], 5000000)
    return data, raw_values(module, data, row)


def new_A_container(values, path):
    # Only a row slice is encoded; all actual array bytes are verified again.
    import numpy as np
    array = np.frombuffer(values, dtype='<f8').reshape((6, DIMENSION)).copy()
    with BytesIO() as stream:
        np.savez_compressed(stream, values=array)
        data = stream.getvalue()
    write_exact(path, data)
    return data


def run(a):
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    result = dict(schema=SCHEMA, stage='validate the signed input request', complete=False,
        A_H0_verified=False, complete_frame_verified=False, W_read=False,
        original_zip_matrix_members_read=0,
        new_integrations=0, new_equilibria=0, materializer_implementation=MATERIALIZER,
        registration_sensitive_functions=list(CLONED),
        registration_globals_replaced=list(GLOBAL_REPLACEMENTS),
        H0=dict(verified=False, copied_donor_blocks=[], original_free_blocks=[]),
        A=dict(verified=False, output=None))
    output = a.out / OUTPUT
    try:
        p, plan_ref, producer = request(a)
        result.update(producer=producer, original_source_tables=p['source_tables'],
                      original_archive=ORIGINAL)
        save(output, result)
        module = load_materializer()
        before = {name: deepcopy(getattr(module, name)) for name in GLOBAL_REPLACEMENTS}
        namespace = registered_materializer(module)
        result['stage'] = 'restore the byte-identical original synchronous ZIP'
        save(output, result)
        with TemporaryDirectory(prefix='H080_M20_A_H0_', dir=a.grid_dir) as td:
            target = Path(td) / '15826895782.zip'
            delivery = namespace['materialize'](plan_ref, ORIGINAL, target,
                                               a.grid_dir / 'preserved_M20_backup')
            check(all(getattr(module, name) == value for name, value in before.items()),
                  'The original materializer registration was modified')
            check(delivery['original_zip_bytes_verified'] is True and
                  delivery['actual_container_verified'] is True and
                  delivery['original'] == ORIGINAL, 'Original ZIP recovery was incomplete')
            delivery.update(materializer_implementation=MATERIALIZER,
                            registration_sensitive_functions=list(CLONED),
                            registration_globals_replaced=list(GLOBAL_REPLACEMENTS),
                            original_module_globals_unchanged=True,
                            extraction_producer=producer)
            save(a.out / PROOF, delivery)
            result['original_zip_recovery'] = reference(a.out / PROOF, a.out)
            with ZipFile(target) as archive:
                names = archive.namelist()
                check(len(names) == len(set(names)), 'Duplicate original ZIP member')
                whole = sha256()
                free_block = sha256()
                block_index = 0
                rows_seen = 0
                for row in p['donor_inputs']['H0']:
                    result['stage'] = 'copy signed H0 rows starting at %d' % row['start']
                    data, payload = original_matrix(module, archive, row)
                    result['original_zip_matrix_members_read'] += 1
                    check(row['start'] == rows_seen, 'Changed original H0 row order')
                    destination = a.out / 'H080_M20_copied_inputs' / row['member']
                    write_exact(destination, data)
                    result['H0']['copied_donor_blocks'].append(dict(
                        donor_member=[row['member'], row['bytes'], row['sha256']],
                        output=reference(destination, a.out), shape=row['shape'], dtype='<f8',
                        raw_sha256=row['raw_sha256'], donor_npz_bytes_preserved=True))
                    whole.update(payload)
                    free_block.update(payload)
                    rows_seen += row['shape'][0]
                    expected = p['expected_free']['H0_blocks'][block_index]
                    end = expected['start'] + expected['shape'][0]
                    check(rows_seen <= end, 'A donor block crossed the original free row boundary')
                    if rows_seen == end:
                        observed = free_block.hexdigest()
                        matched = observed == expected['raw_sha256']
                        result['H0']['original_free_blocks'].append(dict(
                            start=expected['start'], shape=expected['shape'],
                            expected_raw_sha256=expected['raw_sha256'],
                            actual_raw_sha256=observed, byte_identical=matched,
                            original_free_npz_packaging_recreated=False))
                        save(output, result)
                        check(matched, 'Different original free-M20 H0 block payload')
                        block_index += 1
                        free_block = sha256()
                    else:
                        save(output, result)
                actual_h0 = whole.hexdigest()
                check(rows_seen == DIMENSION and block_index == 12 and actual_h0 == H0_RAW,
                      'Different complete original free-M20 H0')
                result['H0'].update(verified=True, shape=[DIMENSION, DIMENSION],
                    raw_sha256=actual_h0, donor_npz_count=24, original_free_block_count=12,
                    assembly='Original C-order row bytes, without matrix arithmetic.')
                result['stage'] = 'verify the six original upper-control rows'
                save(output, result)
                row = p['donor_inputs']['A']
                _, payload = original_matrix(module, archive, row)
                result['original_zip_matrix_members_read'] += 1
                sliced = payload[:6 * DIMENSION * 8]
                observed = sha(sliced)
                matched = observed == A_RAW
                result['A'].update(donor_member=[row['member'], row['bytes'], row['sha256']],
                    donor_shape=row['shape'], donor_raw_sha256=row['raw_sha256'],
                    shape=[6, DIMENSION], selected_rows=[0, 6],
                    expected_raw_sha256=A_RAW, actual_raw_sha256=observed,
                    byte_identical=matched, original_free_npz_packaging_recreated=False)
                save(output, result)
                check(matched, 'The synchronous top-six row bytes do not match the original free-M20 A')
                destination = a.out / 'H080_M20_copied_inputs' / 'A_from_sync_top_six_rows.npz'
                data = new_A_container(sliced, destination)
                actual = dict(bytes=len(data), sha256=sha(data), shape=[6, DIMENSION],
                              raw_sha256=A_RAW)
                check(raw_values(module, data, actual) == sliced, 'Different saved sliced control rows')
                result['A'].update(verified=True, output=reference(destination, a.out),
                                   dtype='<f8', new_npz_container=True)
        result.update(stage='the two signed inputs were copied and verified', complete=True,
                      A_H0_verified=True)
        save(output, result)
    except Exception as exc:
        result.update(complete=False, A_H0_verified=False,
                      error_type=type(exc).__name__, error=str(exc))
        save(output, result)
        save(a.out / STOP, dict(type=type(exc).__name__, error=str(exc),
            trace=traceback.format_exc(), stage=result['stage'],
            producer=result.get('producer'), H0_verified=result['H0']['verified'],
            A_verified=result['A']['verified'], complete_frame_verified=False,
            new_integrations=0, new_equilibria=0))
        raise


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'grid-dir', 'out'):
        cli.add_argument('--' + key, required=True, type=Path)
    cli.add_argument('--plan-sha256', required=True)
    run(cli.parse_args())

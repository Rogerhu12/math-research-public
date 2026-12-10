"""Preload exact H080 native inputs at their original registered reader paths.

The token-enabled input stage downloads only the genuine preservation archive.
After ordinary Git text restoration, the second stage materializes an original
ZIP from that verified local archive. Step7 runs the unchanged numerical worker.
No numerical module, API replacement, or alternative producer is installed.
"""
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import time

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
REQUEST = ['parameters/preload_preserved_H080_native_inputs_at_registered_paths_4f20805d.json', 'a5e7d8a222723e305ca809667a879fbbb9e160de3fa1eea017bb940a6c622e18']
STORAGE = 'preserved_H080_native_storage'
PREPARED = 'H080_preserved_native_input_storage.json'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def local(ref):
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE), 'Native-input registration leaves the engineering directory')
    data = path.read_bytes()
    check(digest(data) == ref[1], 'Different native-input source ' + ref[0])
    return path, data


def signed(ref):
    return json.loads(local(ref)[1])


def save(path, record):
    data = (json.dumps(record, separators=(',', ':'), allow_nan=False) + '\n').encode()
    check(len(data) < 20000, 'Unexpectedly large native-input receipt')
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.writing')
    tmp.write_bytes(data)
    tmp.replace(path)


def selected():
    # Manual source recovery without a workflow case retains its old behavior.
    if not os.environ.get('CASE') or not os.environ.get('TASK'):
        return None
    check(Path(os.environ['TASK']).resolve() == BASE, 'Different workflow task')
    name = os.environ.get('REQUEST', 'extension_jobs_4f20805d.json')
    check(Path(name).name == name and name.endswith('.json'), 'Different workflow request filename')
    path = BASE / 'parameters' / name
    body = path.read_bytes()
    jobs = [j for j in json.loads(body)['jobs'] if j['name'] == os.environ['CASE']]
    check(len(jobs) == 1, 'Workflow case has no unique registered job')
    job = jobs[0]
    config = signed(REQUEST)
    check(config['schema'] == 'q151-preserved-H080-native-preload-paths-v1',
          'Different native-input path registration')
    matches = [row for row in config['cases'] if Path(row['worker'][0]).name == job['script']]
    if not matches:
        return None
    check(len(matches) == 1, 'Ambiguous native-input worker')
    row = matches[0]
    local(row['worker'])
    local(config['source_reader'])
    for ref in row['path_sources']:
        local(ref)
    args = job['args']
    def argument(key):
        check(args.count(key) == 1, 'Missing original physical argument ' + key)
        i = args.index(key)
        check(i + 1 < len(args), 'Incomplete original physical argument')
        return args[i + 1]
    check(argument('--grid-dir') == '{grid}' and argument('--out') == '{out}' and
          argument('--cache') == '{cache}', 'Different original physical work directories')
    plan = argument('--plan')
    check(plan.startswith('{task}/'), 'Different original physical plan path')
    plan_ref = [plan[7:], argument('--plan-sha256')]
    local(plan_ref)
    native = signed(row['native_registration'][:2])[row['native_registration'][2]]
    check(native == row['original'], 'Different exact original native archive registration')
    relative = PurePosixPath(row['grid_relative'])
    check(not relative.is_absolute() and '..' not in relative.parts and
          relative.name == str(native['artifact_id']) + '.zip',
          'Different original native ZIP location')
    tmp = Path(os.environ['RUNNER_TEMP']).resolve()
    binding = dict(request=REQUEST, worker=row['worker'], physical_plan=plan_ref, job=job,
        workflow_request=[str(path.relative_to(BASE)), digest(body)], native_registration=row['native_registration'],
        original=native, grid_relative=row['grid_relative'], path_sources=row['path_sources'],
        original_source_reader=config['source_reader'])
    return config, row, tmp, binding


def materializer(config):
    path, _ = local(config['materializer'])
    spec = importlib.util.spec_from_file_location('_q151_registered_native_input_materializer', path)
    check(spec is not None and spec.loader is not None, 'Cannot load the native-input materializer')
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def geometry_capture(row):
    registration = row.get('geometry_capture')
    if registration is None:
        return None
    ref = registration['registration']
    capture = signed(ref[:2])[ref[2]]
    original = dict(run_id=int(capture['run']), source_commit=capture['source_sha'],
        archive_id=capture['artifact_id'],
        archive_name='q151-extension-' + capture['run'] + '-1-' + capture['case'],
        archive_bytes=capture['zip_bytes'], archive_sha256=capture['zip_sha256'])
    relative = PurePosixPath(registration['grid_relative'])
    check(not relative.is_absolute() and '..' not in relative.parts and
          relative.name == str(original['archive_id']) + '.zip',
          'Different original geometry ZIP location')
    helper = materializer(registration)
    scope = helper.bound_materializer().__globals__
    original = scope['original_identity'](original)
    binding = scope['settings'](registration['plan'], original)
    backup = scope['check_backup'](binding['backup'])
    check(binding['receipt'] is not None, 'Unbound original geometry preservation receipt')
    return registration, original, helper, scope, backup


SYNC310_CASE = "H080-return310-twelve-steps-781-tiles-preserved-M20-frame-and-phase"
SYNC310_GEOMETRY = ["scripts/preload_H080_return310_preserved_geometry_at_the_original_M24_consumer_4f20805d.py","5216ca07f39d22421a5155d55a7ffcebf2d1056268d4054620305cb9c1859b14"]


def sync310_geometry(stage, cache=None):
    if os.environ.get('CASE') != SYNC310_CASE:
        return False
    helper = materializer(dict(materializer=SYNC310_GEOMETRY))
    selector = [str(HERE.relative_to(BASE)), digest(HERE.read_bytes())]
    helper.run(stage, cache, BASE, selector, local, geometry_capture, save, digest, check, STORAGE)
    return True


CONTINUED_588_CASES = [
    "H040-return105-continue-588-field-with-preserved-synchronous-frame",
    "H040-soft-free270-continue-588-field-with-original-spline-cache",
    "H080-return310-continue-588-field-with-preserved-M20-frame-and-phase",
    "H040-return105-continue-the-601-field-with-preserved-inputs",
    "H040-soft-free270-continue-with-original-Fourier-tables",
    "H040-return105-keep-the-74-step-field-then-positive-TOTAL-blocks",
    "H040-soft-free270-continue-619-field-with-verified-64-angle-geometry",
    "H040-soft-free270-after-16-accepted-and-1689-retained-material-tiles"
]
CONTINUED_588_HELPER = ["scripts/preload_the_retained_inputs_for_the_three_588_continuations_4f20805d.py","1cca8dc5d14c1c67c0d72e6323fc3773b672775d93bb99110c9b23fd436dc160"]


def continued_588_inputs(stage, cache=None):
    if os.environ.get('CASE') not in CONTINUED_588_CASES:
        return False
    helper = materializer(dict(materializer=CONTINUED_588_HELPER))
    selector = [str(HERE.relative_to(BASE)), digest(HERE.read_bytes())]
    helper.run(stage, cache, BASE, selector, local, geometry_capture, save, digest, check, STORAGE)
    return True


def prepare(cache):
    if continued_588_inputs('prepare', cache):
        return
    if sync310_geometry('prepare', cache):
        return
    selection = selected()
    if selection is None:
        return
    config, row, tmp, binding = selection
    cache = Path(cache).expanduser().resolve()
    check(cache == tmp / 'q151-cache', 'Different workflow source-cache directory')
    helper = materializer(config)
    # This signed configuration is available before old run text restoration.
    # registration(), which reads the full original preservation run, belongs to
    # the later materialization stage, after the existing restoration has run.
    p = json.loads(helper.checked_bytes(helper.relative_file(helper.REQUEST[0]), None, helper.REQUEST[1]))
    check(p['schema'] == 'q151-four-preserved-H080-original-ZIP-materializer-v1',
          'Different preservation archive configuration')
    packed, reused, waited = helper.backup_file(p, cache / STORAGE, time.time() + 3600.)
    source = p['backup_archive']
    helper.checked_bytes(packed, source['archive_bytes'], source['archive_sha256'])
    record = dict(schema='q151-preserved-native-input-preparation-v1',
        selector=[str(HERE.relative_to(BASE)), digest(HERE.read_bytes())], binding=binding,
        backup_archive=source, storage_file=packed.name, storage_verified=True,
        storage_reused=reused, actual_rate_wait_seconds=waited,
        original_zip_materialized=False, new_integrations=0, new_equilibria=0,
        finished_utc=datetime.now(timezone.utc).isoformat())
    geometry = geometry_capture(row)
    if geometry is not None:
        registration, original, geometry_helper, scope, backup = geometry
        work = cache / STORAGE / ('geometry_capture_' + str(original['archive_id']))
        packed_geometry, delivery, waited_geometry = scope['backup_file'](backup, work)
        record['geometry_capture'] = dict(registration=registration, original=original,
            backup_archive=backup, storage_file=packed_geometry.name, storage_verified=True,
            backup_delivery=delivery, actual_rate_wait_seconds=waited_geometry,
            original_zip_materialized=False)
    save(tmp / 'q151-output' / PREPARED, record)
    print('Prepared the signed H080 native-input storage for ' + row['worker'][0], flush=True)


def install():
    if continued_588_inputs('install'):
        return
    if sync310_geometry('install'):
        return
    selection = selected()
    if selection is None:
        return
    config, row, tmp, binding = selection
    out, cache = tmp / 'q151-output', tmp / 'q151-cache' / STORAGE
    prepared = json.loads((out / PREPARED).read_bytes())
    check(prepared['binding'] == binding and prepared['storage_verified'] is True and
          prepared['selector'] == [str(HERE.relative_to(BASE)), digest(HERE.read_bytes())],
          'Different prepared native-input job or selector')
    helper = materializer(config)
    p, rows, _ = helper.registration()
    check(prepared['backup_archive'] == p['backup_archive'], 'Different prepared storage archive')
    packed = cache / ('preserved-storage-' + str(p['backup_archive']['archive_id']) + '.zip')
    # Fail here if the input step did not supply the exact archive. This stage
    # does not initiate a download or obtain a token.
    helper.checked_bytes(packed, p['backup_archive']['archive_bytes'], p['backup_archive']['archive_sha256'])
    native = row['original']
    original, = [x['original'] for x in rows if x['original']['archive_id'] == native['artifact_id']]
    check((original['run_id'], original['source_commit'], original['archive_bytes'], original['archive_sha256'],
          ) == (int(native['run']), native['source_sha'], native['zip_bytes'], native['zip_sha256']),
          'Different decoded native ZIP owner')
    target = tmp / 'q151-grid' / row['grid_relative']
    result = helper.materialize(original, target, cache_dir=cache)
    save(out / ('H080_original_native_input_' + str(original['archive_id']) + '.json'),
         dict(schema='q151-original-native-input-preload-v1',
              selector=[str(HERE.relative_to(BASE)), digest(HERE.read_bytes())],
              binding=binding, preparation_file=PREPARED,
              preparation_sha256=digest((out / PREPARED).read_bytes()),
              materialization=result,
              original_reader_unchanged=True, numerical_worker_and_arguments_unchanged=True))
    print('Restored the exact native input at ' + row['grid_relative'], flush=True)

    geometry = geometry_capture(row)
    if geometry is not None:
        registration, original, geometry_helper, scope, backup = geometry
        stored = prepared.get('geometry_capture')
        name = 'backup_' + str(backup['archive_id']) + '.zip'
        check(isinstance(stored, dict) and stored['registration'] == registration and
              stored['original'] == original and stored['backup_archive'] == backup and
              stored['storage_file'] == name and stored['storage_verified'] is True,
              'Different prepared original geometry input')
        work = cache / ('geometry_capture_' + str(original['archive_id']))
        packed_geometry = work / name
        # The token-enabled prepare stage must have supplied these exact bytes.
        # A missing backup stops here, before materialize can request a download.
        check(packed_geometry.is_file() and
              packed_geometry.stat().st_size == backup['archive_bytes'] and
              scope['digest'](packed_geometry) == backup['archive_sha256'],
              'Missing or different prepared geometry backup ZIP')
        target_geometry = tmp / 'q151-grid' / registration['grid_relative']
        result_geometry = geometry_helper.materialize(
            registration['plan'], original, target_geometry, work)
        save(out / ('H080_original_geometry_capture_input_' + str(original['archive_id']) + '.json'),
             dict(schema='q151-original-geometry-capture-input-preload-v1',
                  selector=[str(HERE.relative_to(BASE)), digest(HERE.read_bytes())],
                  registration=registration, preparation_file=PREPARED,
                  preparation_sha256=digest((out / PREPARED).read_bytes()),
                  materialization=result_geometry, original_reader_unchanged=True,
                  numerical_worker_and_arguments_unchanged=True))
        print('Restored the exact geometry input at ' + registration['grid_relative'], flush=True)

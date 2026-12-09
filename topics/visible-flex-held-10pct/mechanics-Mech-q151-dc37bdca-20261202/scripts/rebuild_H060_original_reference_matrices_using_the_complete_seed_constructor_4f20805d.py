"""Restore the registered H060 reference matrices without solving an old field.

Only the frozen natural geometry, original FreeShell reference tangent and signed
nested coordinate maps are evaluated. Every accepted matrix is checked against
the original whole-array and row-array digests. New containers carry their own
identities; this program does not reconstruct or impersonate an expired ZIP.
"""
import argparse
import ast
from contextlib import contextmanager
from hashlib import sha256
import hashlib
from importlib import import_module
import io
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import sys
import tempfile
import time
import traceback
import urllib.error
import urllib.request
from zipfile import ZipFile

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H060-original-reference-matrix-recovery-v1'
CATALOG = 'H060_reference_matrix_recovery.json'
STOP = 'H060_reference_matrix_recovery_stop.json'
RUNTIME = 'H060_reference_matrix_runtime.json'
SEED_REPORT = 'H060_original_seed_constructor_observation.json'
WORK = 'reference_frames'
MAX_TEXT = 100000
MAX_ARRAY_FILE = 5000000
ROW_CHUNK = 128


def check(value, message):
    if not value:
        raise ValueError(message)


def digest(path):
    h = sha256()
    with Path(path).open('rb') as stream:
        for part in iter(lambda: stream.read(1 << 20), b''):
            h.update(part)
    return h.hexdigest()


def raw(value):
    import numpy as np
    return sha256(np.ascontiguousarray(value).tobytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'),
                       allow_nan=False) + '\n').encode()


def save(path, value):
    data = canonical(value)
    check(len(data) < MAX_TEXT, 'Matrix recovery text exceeds the whole-file limit')
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    pending = path.with_name(path.name + '.writing')
    pending.write_bytes(data)
    pending.replace(path)


def source(ref):
    check(isinstance(ref, (list, tuple)) and len(ref) in (2, 3),
          'Missing exact reference-matrix source')
    name, expected = ref[0], ref[-1]
    path = (BASE / name).resolve()
    check(path.is_relative_to(BASE) and path.is_file(), 'Missing source ' + name)
    data = path.read_bytes()
    check(len(data) < MAX_TEXT and sha256(data).hexdigest() == expected and
          (len(ref) != 3 or len(data) == ref[1]), 'Different source ' + name)
    return path


def document(ref):
    return json.loads(source(ref).read_bytes())


def module(ref):
    path = source(ref)
    value = import_module(path.stem)
    check(Path(value.__file__).resolve() == path, 'Different loaded source ' + ref[0])
    return value


def file_record(path, out):
    return dict(file=str(Path(path).relative_to(out)),
                bytes=Path(path).stat().st_size, sha256=digest(path))


def execution():
    return dict(run_id=os.environ.get('GITHUB_RUN_ID'),
                attempt=os.environ.get('GITHUB_RUN_ATTEMPT'),
                source_commit=os.environ.get('GITHUB_SHA'),
                case=os.environ.get('CASE'),
                job_id=None)


def core_contract(p):
    # A continuation changes only its input bundle and its real execution.
    names = ('schema', 'entry', 'frozen_manifest', 'freeze', 'radial_registration',
             'angular_registration', 'angular_module', 'numeric_environment',
             'transport', 'rate', 'rows_per_new_member', 'scope', 'failed_predecessor')
    return {name: p[name] for name in names}


def request(ref):
    p = document(ref)
    check(p['schema'] == SCHEMA and p['entry'] ==
          [str(HERE.relative_to(BASE)), digest(HERE)], 'Different recovery producer')
    check(p['rows_per_new_member'] == ROW_CHUNK, 'Different output row partition')
    check(p['scope'] == 'reference matrices only; no equilibrium or material-source work',
          'Different input-only scope')
    for name in ('frozen_manifest', 'freeze', 'radial_registration',
                 'angular_registration', 'angular_module', 'transport', 'rate'):
        source(p[name])
    return p


def archive_source(name):
    path = PurePosixPath(name)
    check(not path.is_absolute() and '..' not in path.parts and
          path.as_posix() == name and bool(path.parts), 'Unsafe matrix archive member')
    return path


def member(z, names, spec, limit):
    name = spec['file']
    archive_source(name)
    check(name in names and names.count(name) == 1, 'Missing or duplicate member ' + name)
    info = z.getinfo(name)
    check(not info.is_dir() and info.file_size == spec['bytes'] and
          0 < info.file_size < limit, 'Different member size ' + name)
    data = z.read(name)
    check(len(data) == spec['bytes'] and sha256(data).hexdigest() == spec['sha256'],
          'Different member bytes ' + name)
    return data


def download_archive(p, spec, target, guard, remaining):
    if target.is_file():
        check(target.stat().st_size == spec['archive_bytes'] and
              digest(target) == spec['archive_sha256'], 'Different existing recovery archive')
        return
    guard()
    transport = source(p['transport'])
    rate = module(p['rate'])
    recovery_path = BASE.parent / 'scripts/resume_a1252693/recover_artifacts.py'
    check(digest(recovery_path) == rate.ORIGINAL_SHA256, 'Different original downloader')
    old_path = list(sys.path)
    sys.path.insert(0, str(recovery_path.parent))
    try:
        recover = import_module('recover_artifacts')
        check(Path(recover.__file__).resolve() == recovery_path.resolve(),
              'Different imported original downloader')
    finally:
        sys.path[:] = old_path
    tree = ast.parse(transport.read_text())
    nodes = [node for node in tree.body if isinstance(node, ast.FunctionDef)
             and node.name in ('require', 'archive_download')]
    check([node.name for node in nodes] == ['require', 'archive_download'],
          'Different original archive transport interface')
    scope = dict(recover=recover, urllib=urllib, hashlib=hashlib)
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(transport), 'exec'), scope)
    original_open = urllib.request.OpenerDirector.open
    waiter = rate.RateWait(original_open, time.time() +
                           min(rate.WAIT_BUDGET_SECONDS, max(0., remaining())))
    def limited_open(opener, fullurl, *args, **kwargs):
        return waiter.open(opener, fullurl, *args, **kwargs)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent, prefix='matrix-download-') as tmp:
        pending = Path(tmp) / 'archive.zip'
        try:
            urllib.request.OpenerDirector.open = limited_open
            scope['archive_download'](spec, pending)
        finally:
            urllib.request.OpenerDirector.open = original_open
        check(pending.stat().st_size == spec['archive_bytes'] and
              digest(pending) == spec['archive_sha256'], 'Different downloaded matrix archive')
        pending.replace(target)


def put_original(out, name, data):
    archive_source(name)
    dest = out / name
    check(dest.resolve().is_relative_to(out.resolve()), 'Matrix output escapes its directory')
    if dest.exists():
        check(dest.is_file() and dest.read_bytes() == data,
              'Refusing to replace different recovery work ' + name)
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    pending = dest.with_name(dest.name + '.restoring')
    pending.write_bytes(data)
    pending.replace(dest)


def restore_bundle(a, p, contract, guard, remaining):
    prior = p['continued']
    if prior is None:
        return None
    old = request(prior['request'])
    check(core_contract(old) == core_contract(p), 'Different prior matrix-recovery contract')
    spec = prior['archive']
    check(all(spec.get(k) is not None for k in
              ('archive_id', 'archive_name', 'archive_bytes', 'archive_sha256',
               'run_id', 'source_commit', 'job_id')),
          'Missing actual previous matrix-bundle identity')
    target = a.grid_dir / 'reference_matrix_bundles' / (str(spec['archive_id']) + '.zip')
    download_archive(p, spec, target, guard, remaining)
    with ZipFile(target) as z:
        names = z.namelist()
        check(len(names) == len(set(names)), 'Duplicate recovery archive members')
        check(prior['catalog']['file'] == CATALOG, 'Different prior recovery catalog')
        data = member(z, names, prior['catalog'], MAX_TEXT)
        catalog = json.loads(data)
        check(catalog['schema'] == SCHEMA and catalog['contract'] == contract and
              catalog['request'] == prior['request'] and catalog['entry'] == p['entry'],
              'Different prior recovery catalog source')
        e = catalog['execution']
        check(str(e['run_id']) == str(spec['run_id']) and
              e['source_commit'] == spec['source_commit'],
              'Different previous recovery execution')
        for row in catalog['stages']:
            index_data = member(z, names, row['index'], MAX_TEXT)
            index = json.loads(index_data)
            check(index['contract'] == contract and index['stage'] == row['stage'],
                  'Different prior matrix-stage owner')
            prefix = WORK + '/' + row['stage'] + '/'
            check(row['index']['file'] == prefix + 'index.json',
                  'Different matrix-stage path')
            for item in index['matrices'].values():
                for part in item['parts']:
                    check(part['file'].startswith(prefix) and part['file'].endswith('.npz'),
                          'Unexpected prior matrix payload path')
                    payload = member(z, names, part, MAX_ARRAY_FILE)
                    put_original(a.out, part['file'], payload)
            put_original(a.out, row['index']['file'], index_data)
    return dict(archive=spec, catalog=prior['catalog'], request=prior['request'],
                restored_stages=len(catalog['stages']))


def array_observation(name, value, target):
    import numpy as np
    n, allowed = target['size'], target['allowed']
    shape = {'A': (6, n), 'W': (n, allowed), 'H0': (n, n)}[name]
    actual = raw(value)
    expected = target.get(name)
    record = dict(shape=list(value.shape), dtype=value.dtype.str, raw_sha256=actual,
                  expected_sha256=expected, original_rows=[])
    same = (value.shape == shape and value.dtype == np.dtype('float64') and
            np.isfinite(value).all() and (expected is None or actual == expected))
    if name in ('W', 'H0') and target.get('blocks'):
        stride = target['source_rows_per_member']
        check([r[0] for r in target['blocks']] == list(range(0, n, stride)),
              'Incomplete original row-matrix registration')
        column = 1 if name == 'W' else 2
        for row in target['blocks']:
            first = row[0]
            got = raw(value[first:min(n, first + stride)])
            equal = got == row[column]
            record['original_rows'].append([first, got, row[column], bool(equal)])
            same = same and equal
    else:
        check(expected is not None, 'No original full or row digest for ' + name)
    record['matches_original'] = bool(same)
    return record


class MatrixMismatch(ValueError):
    def __init__(self, message, observations):
        self.observations = observations
        super().__init__(message)


def require_original(name, value, target):
    seen = array_observation(name, value, target)
    if not seen['matches_original']:
        raise MatrixMismatch('Rebuilt reference matrix differs from its original: ' + name, seen)
    return seen


class Checkpoint:
    def __init__(self, out, contract, request_ref, entry, current_execution):
        self.out = out
        self.contract = contract
        self.request_ref = request_ref
        self.entry = entry
        self.current_execution = current_execution
        self.indices = {}
        self.restored = None

    def open(self, stage, target):
        path = self.out / WORK / stage / 'index.json'
        if path.is_file():
            index = json.loads(path.read_bytes())
            check(index['schema'] == SCHEMA and index['stage'] == stage and
                  index['contract'] == self.contract and index['target'] == target,
                  'Different existing matrix stage')
        else:
            index = dict(schema=SCHEMA, contract=self.contract, stage=stage,
                         target=target, matrices={}, complete=False,
                         algebra_observations=None, generation=None)
        self.indices[stage] = index
        return index

    def catalog(self, failure=None):
        rows = []
        for stage, index in self.indices.items():
            path = self.out / WORK / stage / 'index.json'
            if path.is_file():
                rows.append(dict(stage=stage, complete=index['complete'],
                                 index=file_record(path, self.out),
                                 matrices={k: v['raw_sha256']
                                           for k, v in index['matrices'].items()}))
        complete = len(rows) == 9 and all(row['complete'] for row in rows)
        value = dict(schema=SCHEMA, contract=self.contract,
                     entry=self.entry, request=self.request_ref,
                     execution=self.current_execution, continued_source=self.restored,
                     stages=rows, all_original_reference_frames_verified=complete,
                     final_M28_frame=(rows[-1] if complete else None),
                     new_equilibria=0, new_material_source_tiles=0,
                     old_endpoint_recomputed=False, original_zip_recovered=False,
                     original_compressed_members_reproduced=False,
                     failure=failure)
        save(self.out / CATALOG, value)
        return value

    def flush(self, stage):
        save(self.out / WORK / stage / 'index.json', self.indices[stage])
        self.catalog()

    def get(self, stage, name, target):
        import numpy as np
        index = self.indices[stage]
        spec = index['matrices'].get(name)
        if spec is None:
            return None
        shape = spec['shape']
        n = shape[0]
        check([p['first'] for p in spec['parts']] == list(range(0, n, ROW_CHUNK)),
              'Incomplete new matrix storage rows')
        result = np.empty(shape, dtype=np.float64)
        for part in spec['parts']:
            path = self.out / part['file']
            check(path.is_file() and 0 < path.stat().st_size < MAX_ARRAY_FILE and
                  path.stat().st_size == part['bytes'] and digest(path) == part['sha256'],
                  'Changed matrix payload ' + part['file'])
            with np.load(path, allow_pickle=False) as ar:
                check(set(ar.files) == {'metadata', 'values'}, 'Different matrix NPZ members')
                m = json.loads(ar['metadata'].item())
                v = ar['values'].copy()
            first, stop = part['first'], min(n, part['first'] + ROW_CHUNK)
            owner = dict(schema=SCHEMA, contract=self.contract, stage=stage,
                         matrix=name, first=first, stop=stop, shape=list(v.shape),
                         raw_sha256=part['raw_sha256'])
            check(m == owner and v.shape == (stop - first, shape[1]) and
                  v.dtype == np.dtype('float64') and np.isfinite(v).all() and
                  raw(v) == part['raw_sha256'], 'Different raw matrix rows')
            result[first:stop] = v
        check(raw(result) == spec['raw_sha256'], 'Different assembled matrix digest')
        require_original(name, result, target)
        return result

    def put(self, stage, name, value, target, runtime):
        import numpy as np
        observation = require_original(name, value, target)
        index = self.indices[stage]
        if name in index['matrices']:
            previous = self.get(stage, name, target)
            check(raw(previous) == raw(value), 'Different repeated matrix value')
            return
        folder = self.out / WORK / stage
        folder.mkdir(parents=True, exist_ok=True)
        parts = []
        for first in range(0, len(value), ROW_CHUNK):
            stop = min(len(value), first + ROW_CHUNK)
            block = np.ascontiguousarray(value[first:stop])
            m = dict(schema=SCHEMA, contract=self.contract, stage=stage, matrix=name,
                     first=first, stop=stop, shape=list(block.shape), raw_sha256=raw(block))
            dest = folder / (name + '_rows_' + str(first) + '.npz')
            if dest.exists():
                with np.load(dest, allow_pickle=False) as old:
                    check(set(old.files) == {'metadata', 'values'} and
                          json.loads(old['metadata'].item()) == m and
                          raw(old['values']) == raw(block), 'Different unfinished matrix rows')
            else:
                with tempfile.NamedTemporaryFile(dir=folder, delete=False) as stream:
                    pending = Path(stream.name)
                    np.savez_compressed(stream, metadata=canonical(m).decode(), values=block)
                    stream.flush()
                    os.fsync(stream.fileno())
                check(pending.stat().st_size < MAX_ARRAY_FILE,
                      'Reference payload exceeds one small binary container')
                pending.replace(dest)
            parts.append(dict(file_record(dest, self.out), first=first, stop=stop,
                              raw_sha256=raw(block)))
        index['matrices'][name] = dict(shape=list(value.shape), raw_sha256=raw(value),
                                      original=observation, parts=parts,
                                      generation=dict(request=self.request_ref,
                                                      execution=self.current_execution,
                                                      runtime=runtime))
        self.flush(stage)

    def finish(self, stage, observations):
        index = self.indices[stage]
        check(set(index['matrices']) == {'A', 'W', 'H0'}, 'Incomplete reference frame')
        index['complete'] = True
        index['algebra_observations'] = observations
        index['generation'] = dict(request=self.request_ref, execution=self.current_execution)
        self.flush(stage)


def radial_frame(stage, previous, coarse, fine, Aold, Wold, Hold, D, registry):
    import numpy as np
    source(stage['worker'])
    p = document(stage['request'])
    control = p['anchor']['registered_control']
    check((control['K'], control['M'], p['target_K']) ==
          (previous['k'], 8, stage['target']['k']) and
          control['A_sha256'] == previous['A'] and control['W_sha256'] == previous['W'],
          'Different original radial request')
    for name, value in (('A', Aold), ('W', Wold), ('H0', Hold)):
        require_original(name, value, previous)
    indices = module(stage['indices'])
    op = module(stage['map'])
    shared = source(registry['shared_map_primitives'])
    check(all(Path(f.__code__.co_filename).resolve() == shared
              for f in (op._raw, op._relative, op.embed)), 'Different radial arithmetic primitives')
    oldA = coarse.frame(((coarse.grid.d <= .1 * D) & (coarse.grid.side > 0))[:, None])
    current_H = coarse.reference_stiffness()
    rows = np.linalg.norm(oldA - Aold, axis=1) / np.linalg.norm(Aold, axis=1)
    change = current_H - Hold
    metric = np.linalg.norm(Wold.T @ change @ Wold, 2) / max(
        1., np.linalg.norm(Wold.T @ Hold @ Wold, 2))
    check(max(rows) < 2.e-10 and metric < 2.e-4 and
          np.linalg.norm(change) < 2.e-8 * np.linalg.norm(Hold),
          'Different original radial reference restriction')
    kept, added = indices.coordinate_indices(coarse, fine)
    A = fine.frame(((fine.grid.d <= .1 * D) & (fine.grid.side > 0))[:, None])
    W, inclusion = op.nested_tangent(coarse, fine, Aold, Wold, A, kept, added)
    H = fine.reference_stiffness()
    seen = dict(worker=stage['worker'], request=stage['request'], map=stage['map'],
                parent_A_relative_rows=rows.tolist(), parent_H0_projected_relative=float(metric),
                inclusion=inclusion)
    for name, value in (('A', A), ('W', W), ('H0', H)):
        seen[name] = require_original(name, value, stage['target'])
    return A, W, H, seen


def runtime_info():
    import numpy as np
    import scipy
    result = dict(python=sys.version.split()[0], numpy=np.__version__, scipy=scipy.__version__,
                  environment={k: os.environ.get(k) for k in
                    ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
                     'BLIS_NUM_THREADS', 'OPENBLAS_CORETYPE', 'NPY_DISABLE_CPU_FEATURES')})
    try:
        from threadpoolctl import threadpool_info
        result['libraries'] = [{k: item.get(k) for k in
                               ('internal_api', 'prefix', 'version', 'num_threads', 'architecture')}
                              for item in threadpool_info()]
    except ImportError:
        result['libraries'] = None
    return result


def failed_predecessor(p):
    item = p['failed_predecessor']
    old = document(item['request'])
    run = document(item['run_receipt'])
    catalog = document(item['catalog'])
    stop = document(item['stop'])
    source(item['entry'])
    arc = item['archive']
    check(old['entry'] == item['entry'] and
          str(run['run_id']) == str(arc['run_id']) and run['source_sha'] == arc['source_commit'] and
          run['case'] == item['case'] and run['solver_step'] == 'failure' and
          run['script_sha256'] == item['entry'][1] and
          run['job']['script'] == Path(item['entry'][0]).name and
          run['job']['args'][:4] == ['--plan', '{task}/' + item['request'][0],
                                    '--plan-sha256', item['request'][1]] and
          arc['archive_name'] == 'q151-extension-' + str(arc['run_id']) + '-1-' + item['case'],
          'Different actually failed input-recovery producer')
    check(catalog['entry'] == item['entry'] and catalog['request'] == item['request'] and
          catalog['execution']['run_id'] == str(arc['run_id']) and
          catalog['execution']['source_commit'] == arc['source_commit'] and
          catalog['execution']['case'] == item['case'] and catalog['stages'] == [] and
          catalog['all_original_reference_frames_verified'] is False and catalog['failure'] == stop and
          stop['type'] == 'MatrixMismatch' and stop['stage'] == 'K12_M8' and
          stop['observations']['shape'] == [6, 627] and stop['observations']['matches_original'] is False,
          'Different zero-stage seed-matrix failure')
    for name, ref in ((CATALOG, item['catalog']), (STOP, item['stop'])):
        check(run['outputs'][name] == dict(bytes=ref[1], sha256=ref[2]),
              'Different original failed recovery output ' + name)
    return dict(source=item, observed_failure=stop, reused_matrix_count=0,
                original_archive_downloaded=False)


def original_seed_frame(a, radial, target, factory, known, request_ref, entry, failed, frozen):
    import numpy as np
    from contact_cycle_4f20805d import Contact, Experiment
    source(radial['seed']['original_worker'])
    control = argparse.Namespace(**radial['original_parameters'])
    check((control.h, control.gap, control.end, control.nr, control.nt, control.K, control.M,
           control.contact_radial, control.contact_angular, control.penalty, control.gtol) ==
          (.6, 'fixed', 'free', 16, 128, 12, 8, 48, 1536, 128., 2.e-5),
          'Different original seed constructor parameters')
    # The first fresh seed follows the original order, including the explicit
    # geometry assignment performed by factory after FreeShell construction.
    fine = factory(control.K, control.M, control)
    contact = Contact(fine, control.contact_radial, control.contact_angular, control.radius)
    if known['H0'] is not None:
        fine._reference = known['H0']
    actual_whitener = fine.whitener
    profile = None

    def capture_A(A, constructor_complete):
        nonlocal profile
        profile = runtime_info()
        phase = ('original seed constructor returned' if constructor_complete else
                 'original Experiment supplied constraint_rows to its whitener')
        save(a.out / RUNTIME, dict(schema=SCHEMA, entry=entry, request=request_ref,
             execution=execution(), phase=phase, current_runtime=profile))
        observed = array_observation('A', A, target)
        owner = dict(schema=SCHEMA, entry=entry, request=request_ref, execution=execution(),
                     stage='K12_M8', role='actual seed observation; not a verified checkpoint',
                     phase=phase, expected_raw_sha256=target['A'], raw_sha256=raw(A),
                     shape=list(A.shape), dtype=A.dtype.str)
        folder = a.out / 'input_recovery_observations'
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / 'original_seed_A.npz'
        with tempfile.NamedTemporaryFile(dir=folder, delete=False) as stream:
            pending = Path(stream.name)
            np.savez_compressed(stream, metadata=canonical(owner).decode(), values=A)
            stream.flush()
            os.fsync(stream.fileno())
        check(pending.stat().st_size < MAX_ARRAY_FILE, 'Seed observation exceeds one binary container')
        pending.replace(path)
        report = dict(schema=SCHEMA, entry=entry, request=request_ref, execution=execution(),
                      constructor_order=['FreeShell', 'Q151Geometry assignment', 'Contact', 'Experiment',
                                         'constraint_rows/W/reference_stiffness'],
                      constructor_complete=bool(constructor_complete),
                      original_worker=radial['seed']['original_worker'],
                      parameters=radial['original_parameters'], parameter_source=radial['seed']['source'],
                      parameter_location='stream_performance.identity.source.parameters',
                      current_runtime=profile, historical_runtime=radial['historical_runtime'],
                      A=observed, actual_A_member=file_record(path, a.out),
                      previous_failed_A_raw_sha256=failed['observed_failure']['observations']['raw_sha256'],
                      matches_previous_failed_A=(raw(A) == failed['observed_failure']['observations']['raw_sha256']),
                      old_array_elementwise_difference_available=False,
                      observed_sequence_difference_is_not_a_proven_cause=True,
                      restored_matrices=[name for name in ('A', 'W', 'H0') if known[name] is not None],
                      new_equilibria=0, new_material_source_tiles=0,
                      old_endpoint_recomputed=False, original_zip_recovered=False,
                      observation_is_not_a_verified_reference_frame=True)
        save(a.out / SEED_REPORT, report)

    def recorded_whitener(rows):
        # Preserve the actual constraint array even if the subsequent original
        # reference assembly or eigensolver fails. No row is changed here.
        capture_A(rows, False)
        if known['W'] is not None:
            require_original('A', rows, target)
            return known['W']
        return actual_whitener(rows)
    fine.whitener = recorded_whitener
    try:
        experiment = Experiment(fine, contact, control)
    finally:
        del fine.whitener
    A, W, H = experiment.constraint_rows, experiment.W, fine.reference_stiffness()
    capture_A(A, True)
    seen = dict(seed_worker=radial['seed']['original_worker'],
                seed_source=radial['seed']['source'], frozen=frozen,
                original_constructor_observation=file_record(a.out / SEED_REPORT, a.out),
                no_equilibrium_or_contact_value_evaluation=True)
    return fine, dict(A=A, W=W, H0=H), seen, profile


@contextmanager
def frozen_model(a, p, radial):
    manifest = document(p['frozen_manifest'])
    check(manifest['source_fields_sha256'] == radial['original_geometry'],
          'Different original geometry registration')
    for name, expected in manifest['source_fields_sha256'].items():
        check(digest(a.cache / name) == expected, 'Different original geometry ' + name)
    names = [Path(name).stem for name in manifest['source_files_sha256']
             if name.endswith('.py')]
    check(not any(name in sys.modules for name in names),
          'Original numerical modules were loaded before the frozen input source')
    freeze = module(p['freeze']).freeze
    before = list(sys.path)
    with tempfile.TemporaryDirectory(dir=a.grid_dir, prefix='original-reference-source-') as tmp:
        frozen, upstream = freeze(Path(tmp), manifest)
        sys.path.insert(0, str(frozen.resolve()))
        try:
            from contact_cycle_4f20805d import FreeShell
            from q151_geometry import Q151Geometry
            from q151_ritz import D
            for name, expected in manifest['source_files_sha256'].items():
                if name.endswith('.py'):
                    mod = sys.modules.get(Path(name).stem)
                    if mod is not None:
                        path = Path(mod.__file__).resolve()
                        check(path == (frozen / Path(name).name).resolve() and digest(path) == expected,
                              'Different imported original coefficient source ' + name)
            geom = None
            def factory(k, m, seed_parameters=None):
                nonlocal geom
                if seed_parameters is None:
                    shell = FreeShell(a.cache, 16, 128, k, m, .6, grid_dir=a.grid_dir)
                else:
                    control = seed_parameters
                    shell = FreeShell(a.cache, control.nr, control.nt, control.K, control.M,
                                      control.h, grid_dir=a.grid_dir)
                if geom is None:
                    geom = Q151Geometry.from_cache(a.cache)
                shell._geom = geom
                check(shell.size == 3 * (2 * m + 1) * k + 15 and
                      len(shell.enrichment) == 15 and tuple(shell.angles) ==
                      tuple(radial['model']['phase_degrees']),
                      'Different original F15 physical coefficient space')
                return shell
            yield factory, D, dict(commit=manifest['source_commit'],
                                   sources=manifest['source_files_sha256'], upstream=upstream)
        finally:
            sys.path[:] = before


def run(a):
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    ref = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    p = request(ref)
    check(a.minutes > 0, 'Invalid input-recovery time budget')
    deadline = time.monotonic() + 60. * a.minutes
    def remaining():
        return deadline - time.monotonic()
    def guard():
        if remaining() <= 0:
            raise TimeoutError('Verified reference-matrix stages are saved')
    for key, value in p['numeric_environment'].items():
        if value is None:
            os.environ.pop(key, None)
        else:
            os.environ[key] = value
    # No NumPy or SciPy import precedes the registered thread environment.
    import numpy as np
    save(a.out / RUNTIME, dict(schema=SCHEMA, entry=p['entry'], request=ref,
         execution=execution(), phase='runtime initialized before any matrix restore',
         current_runtime=runtime_info()))
    radial = document(p['radial_registration'])
    angular = document(p['angular_registration'])
    failed = failed_predecessor(p)
    check(radial['schema'] == 'q151-H060-original-F15-radial-reference-chain-v1' and
          angular['schema'] == 'q151-H060-original-F15-angular-frame-chain-v1',
          'Different reference matrix chain')
    targets = [radial['seed']] + [s['target'] for s in radial['stages']]
    targets += [dict(s['target'], k=24) for s in angular['stages']]
    check([(t['k'], t['m'], t['size']) for t in targets] ==
          [(12,8,627),(16,8,831),(20,8,1035),(24,8,1239),
           (24,12,1815),(24,16,2391),(24,20,2967),(24,24,3543),(24,28,4119)],
          'Different original nested matrix stages')
    contract = sha256(canonical(core_contract(p))).hexdigest()
    cp = Checkpoint(a.out, contract, ref, p['entry'], execution())
    cp.restored = restore_bundle(a, p, contract, guard, remaining)
    for target in targets:
        cp.open('K%d_M%d' % (target['k'], target['m']), target)
    cp.catalog()
    active = None
    try:
        with frozen_model(a, p, radial) as (factory, D, frozen):
            profile = runtime_info()
            save(a.out / RUNTIME, dict(schema=SCHEMA, entry=p['entry'], request=ref,
                 execution=execution(), phase='frozen sources loaded before matrix checks',
                 current_runtime=profile))
            angles = module(p['angular_module'])
            parent = None
            previous = None
            coarse = None
            for i, target in enumerate(targets):
                active = 'K%d_M%d' % (target['k'], target['m'])
                guard()
                data = {name: cp.get(active, name, target) for name in ('A', 'W', 'H0')}
                if all(value is not None for value in data.values()):
                    if not cp.indices[active]['complete']:
                        cp.finish(active, dict(recovered_all_raw_matrices=True))
                    parent = data
                    previous = target
                    coarse = None
                    continue
                if i == 0:
                    fine, seed, seen, profile = original_seed_frame(
                        a, radial, target, factory, data, ref, p['entry'], failed, frozen)
                    for name in ('A', 'H0', 'W'):
                        cp.put(active, name, seed[name], target, profile)
                    cp.finish(active, seen)
                    parent, previous, coarse = seed, target, fine
                    print(json.dumps(dict(stage=active, original_matrix_digests_matched=True,
                                          remaining_seconds=max(0., remaining()))), flush=True)
                    continue
                fine = factory(target['k'], target['m'])
                if data['A'] is None:
                    data['A'] = fine.frame(((fine.grid.d <= .1 * D) &
                                            (fine.grid.side > 0))[:, None])
                    cp.put(active, 'A', data['A'], target, profile)
                if data['H0'] is None:
                    guard()
                    data['H0'] = fine.reference_stiffness()
                    cp.put(active, 'H0', data['H0'], target, profile)
                else:
                    fine._reference = data['H0']
                guard()
                # The original radial producers and M12/M16/M20 producers
                # assemble a fresh coarse natural matrix. Only the original
                # M24/M28 maps explicitly preload the signed parent H0.
                coarse = factory(previous['k'], previous['m'])
                if i <= 3:
                    A, W, H, seen = radial_frame(radial['stages'][i-1], previous,
                        coarse, fine, parent['A'], parent['W'], parent['H0'], D, radial)
                else:
                    A, W, H, seen = angles.stage_frame(target['m'], coarse, fine,
                        parent['A'], parent['W'], parent['H0'], D, p['angular_registration'])
                check(raw(A) == raw(data['A']) and raw(H) == raw(data['H0']),
                      'Original map changed its separately verified A or H0')
                data['W'] = W
                seen['coarse_reference_construction'] = dict(
                    raw_sha256=raw(coarse.reference_stiffness()),
                    signed_parent_sha256=raw(parent['H0']),
                    policy=('signed_parent_as_original_producer'
                            if i in (7, 8) else 'fresh_original_natural_assembly'))
                cp.put(active, 'W', data['W'], target, profile)
                cp.finish(active, seen)
                parent, previous, coarse = data, target, fine
                print(json.dumps(dict(stage=active, original_matrix_digests_matched=True,
                                      remaining_seconds=max(0., remaining()))), flush=True)
            final = cp.catalog()
            check(final['all_original_reference_frames_verified'],
                  'The original M28 reference matrix chain is incomplete')
            return 0
    except Exception as exc:
        evidence = dict(type=type(exc).__name__, error=str(exc), stage=active,
                        observations=getattr(exc, 'observations', None),
                        trace=[dict(file=Path(item.filename).name, line=item.lineno,
                                    function=item.name)
                               for item in traceback.extract_tb(exc.__traceback__)[-8:]])
        save(a.out / STOP, evidence)
        cp.catalog(evidence)
        raise


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'cache', 'grid-dir', 'out'):
        p.add_argument('--' + key, type=Path, required=True)
    p.add_argument('--plan-sha256', required=True)
    p.add_argument('--minutes', type=float, default=270.)
    a = p.parse_args()
    try:
        return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True, exist_ok=True)
        if not (a.out / STOP).is_file():
            save(a.out / STOP, dict(type=type(exc).__name__, error=str(exc),
                 observations=getattr(exc, 'observations', None),
                 trace=[dict(file=Path(item.filename).name, line=item.lineno, function=item.name)
                        for item in traceback.extract_tb(exc.__traceback__)[-8:]]))
        raise


if __name__ == '__main__':
    sys.exit(main())

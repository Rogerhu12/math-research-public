"""Record the original H060 seed constructor outputs before its unchanged matrix checks."""
import ast
from contextlib import contextmanager, redirect_stdout
from hashlib import sha256
import importlib
from importlib.machinery import SourceFileLoader
from io import StringIO
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
from types import FunctionType
from unittest.mock import patch

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
ORIGINAL = ["scripts/rebuild_H060_original_reference_matrices_using_the_complete_seed_constructor_4f20805d.py","12aca39a777be4c3cabbeebf0fc6c4ae949f7ddcb3efd8e3e11f642859b5ed7d"]
INNER_REQUEST = ["parameters/rebuild_H060_original_reference_matrices_using_the_complete_seed_constructor_4f20805d.json","a9a41080c7a97f79516bd2ed33d8a28aae355a2aef46fbcefb5b5cdd71110d5e"]
ENTRY_SCHEMA = 'q151-H060-original-seed-matrices-and-runtime-v1'
OBSERVATION = 'H060_original_seed_matrices_before_validation.json'
SOURCE_REPORT = 'H060_original_seed_loaded_sources_and_runtime.json'


def digest(path):
    value = sha256()
    with Path(path).open('rb') as stream:
        for piece in iter(lambda: stream.read(1 << 20), b''):
            value.update(piece)
    return value.hexdigest()


path = BASE / ORIGINAL[0]
if digest(path) != ORIGINAL[1]:
    raise ValueError('Different registered original seed recovery driver')
original = importlib.import_module(path.stem)
if Path(original.__file__).resolve() != path:
    raise ValueError('Different imported original seed recovery driver')
SCHEMA, CATALOG, WORK = original.SCHEMA, original.CATALOG, original.WORK
MAX_TEXT, MAX_ARRAY_FILE = original.MAX_TEXT, original.MAX_ARRAY_FILE
Checkpoint, require_original = original.Checkpoint, original.require_original
check, save, file_record = original.check, original.save, original.file_record
member, put_original = original.member, original.put_original
canonical, document, core_contract = original.canonical, original.document, original.core_contract


def self_ref():
    return [str(HERE.relative_to(BASE)), digest(HERE)]


def request(ref):
    q = document(ref)
    check(q['schema'] == ENTRY_SCHEMA and q['entry'] == self_ref() and
          q['inner_request'] == INNER_REQUEST and q['inner_worker'] == ORIGINAL,
          'Different input-only observation producer')
    native = original.request(INNER_REQUEST)
    # The original parent remains the signed constructor and the actual plan
    # has its own entry, continuation and source for the observed 528 failure.
    return dict(native, entry=self_ref(), continued=q['continued'], failed_predecessor=q['observed_528'])


def predecessor(p):
    item = p['failed_predecessor']
    commits = set()
    def ensure_commit(commit):
        check(isinstance(commit, str) and len(commit) == 40 and
              all(ch in '0123456789abcdef' for ch in commit), 'Different fixed 528 Git commit')
        if commit in commits:
            return
        git = ['git', '-C', str(BASE)]
        obj = commit + '^{commit}'
        if subprocess.run([*git, 'cat-file', '-e', obj], stderr=subprocess.DEVNULL).returncode:
            subprocess.run([*git, 'fetch', '--no-write-fetch-head', '--no-tags', '--depth=1',
                            '--filter=blob:none', 'origin', commit], check=True)
        resolved = subprocess.check_output([*git, 'rev-parse', '--verify', obj], text=True).strip()
        check(resolved == commit, 'Different fetched 528 Git commit')
        commits.add(commit)
    def immutable(ref):
        commit = item['run_commit'] if ref == item['run_receipt'] else item['reports_commit']
        if ref == item['request']:
            return document(ref)
        check(len(ref) == 3 and ref[1] < MAX_TEXT and Path(ref[0]).as_posix() == ref[0] and
              not Path(ref[0]).is_absolute() and '..' not in Path(ref[0]).parts,
              'Different original 528 receipt registration')
        ensure_commit(commit)
        data = subprocess.check_output(['git', '-C', str(BASE), 'show', commit + ':./' + ref[0]])
        check(len(data) == ref[1] and sha256(data).hexdigest() == ref[2],
              'Different original 528 receipt ' + ref[0])
        return json.loads(data)
    fn = original.failed_predecessor
    failure = FunctionType(fn.__code__, dict(fn.__globals__, document=immutable))(p)
    report, profile = immutable(item['seed_observation']), immutable(item['runtime'])
    run = immutable(item['run_receipt'])
    for name, spec in ((original.SEED_REPORT, item['seed_observation']), (original.RUNTIME, item['runtime'])):
        check(run['outputs'][name] == dict(bytes=spec[1], sha256=spec[2]),
              'Different 528 runtime observation registration')
    check(item['entry'] == ORIGINAL and item['request'] == INNER_REQUEST and
          report['entry'] == ORIGINAL and report['request'] == INNER_REQUEST and
          report['constructor_complete'] is True and report['current_runtime'] == profile['current_runtime'] and
          report['A'] == failure['observed_failure']['observations'] and
          report['actual_A_member']['sha256'] == item['archive_A_npz_sha256'] and
          report['execution']['source_commit'] == item['archive']['source_commit'],
          'Different full-constructor 528 seed observation')
    return failure


def cloned(fn, **updates):
    value = FunctionType(fn.__code__, dict(fn.__globals__, **updates),
                         fn.__name__, fn.__defaults__, fn.__closure__)
    value.__kwdefaults__ = fn.__kwdefaults__
    return value


def optional(call):
    try:
        return call()
    except Exception as err:
        return dict(unavailable=type(err).__name__, detail=str(err)[:240])


def package_config(pkg):
    text = StringIO()
    with redirect_stdout(text):
        try:
            result = pkg.show_config(mode='dicts')
        except TypeError:
            result = pkg.show_config()
    return dict(returned=json.loads(json.dumps(result, default=str)), stdout=text.getvalue())


def cpu_info():
    conf = {'machine': platform.machine(), 'platform_system': platform.system(),
            'kernel_release': platform.release(), 'python_build': list(platform.python_build())}
    cpu = {}
    path = Path('/proc/cpuinfo')
    if path.is_file():
        sample = path.read_text(errors='replace').split('\n\n', 1)[0]
        for line in sample.splitlines():
            key, sep, val = line.partition(':')
            if sep and key.strip() in ('vendor_id', 'cpu family', 'model', 'model name', 'stepping',
                                       'flags', 'Features', 'CPU implementer', 'CPU part'):
                cpu[key.strip()] = val.strip()
    conf['processor'] = cpu
    conf['available_cpu_count'] = len(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else os.cpu_count()
    core = sys.modules.get('numpy._core._multiarray_umath')
    conf['numpy_simd'] = None if core is None else {
        key: getattr(core, key, None) for key in ('__cpu_baseline__', '__cpu_dispatch__', '__cpu_features__')}
    return conf


def numeric_libraries():
    files = {}
    maps = Path('/proc/self/maps')
    if maps.is_file():
        for line in maps.read_text(errors='replace').splitlines():
            cols = line.split(None, 5)
            if len(cols) != 6 or not cols[-1].startswith('/'):
                continue
            path = Path(cols[-1])
            name = path.name.lower()
            if '.so' in name and any(t in name for t in
                    ('blas', 'lapack', 'mkl', 'blis', 'gomp', 'libomp', 'iomp', 'gfortran')):
                files.setdefault(str(path), set()).add('/proc/self/maps')
    for name in ('numpy._core._multiarray_umath', 'numpy.linalg._umath_linalg', 'scipy.linalg._fblas',
                 'scipy.linalg._flapack', 'scipy.linalg.cython_blas', 'scipy.linalg.cython_lapack'):
        mod = sys.modules.get(name)
        if mod is not None and getattr(mod, '__file__', None):
            files.setdefault(str(Path(mod.__file__).resolve()), set()).add(name)
    return [dict(file=f, loaded_via=sorted(owners),
                 bytes=Path(f).stat().st_size if Path(f).is_file() else None,
                 sha256=digest(f) if Path(f).is_file() else None) for f, owners in sorted(files.items())]


class LoadedSources:
    def __init__(self, p):
        declaration = document(p['frozen_manifest'])
        self.names = declaration['source_files_sha256']
        tree = ast.parse(original.source(p['freeze']).read_text())
        assigns = [n for n in tree.body if isinstance(n, ast.Assign) and
                   any(isinstance(t, ast.Name) and t.id == 'UPSTREAM' for t in n.targets)]
        check(len(assigns) == 1, 'Missing registered freeze upstream paths')
        self.upstream = list(ast.literal_eval(assigns[0].value))
        self.basenames = {Path(name).name for name in (*self.names, *self.upstream) if name.endswith('.py')}
        self.modules = {}

    def collect(self, mod, where):
        name = getattr(mod, '__name__', None)
        location = getattr(mod, '__file__', None)
        if isinstance(name, str) and isinstance(location, (str, os.PathLike)) and Path(location).name in self.basenames:
            path = str(Path(location).resolve())
            self.modules.setdefault((name, path), set()).add(where)

    @contextmanager
    def observe(self):
        previous = SourceFileLoader.exec_module
        def original_import(loader, mod):
            result = previous(loader, mod)
            self.collect(mod, 'SourceFileLoader.exec_module returned')
            return result
        with patch.object(SourceFileLoader, 'exec_module', original_import):
            yield

    def record(self, frozen):
        for mod in list(sys.modules.values()):
            if mod is not None:
                self.collect(mod, 'sys.modules at constructor return')
        # The signed original frozen_model has already checked this module's
        # absolute path against the directory returned by its own freeze().
        root = Path(sys.modules['contact_cycle_4f20805d'].__file__).resolve().parents[1]
        expected = {('frozen', k): (root / k, h) for k, h in self.names.items()}
        expected.update({('upstream', k): (root.parent / 'scripts' / k, h)
                         for k, h in frozen['upstream'].items()})
        check(set(self.upstream) == set(frozen['upstream']), 'Different registered upstream inventory')
        labels = {str(p.resolve()): [kind, name] for (kind, name), (p, _) in expected.items()}
        copied = []
        for (kind, name), (f, h) in sorted(expected.items()):
            path = str(f.resolve())
            actual = digest(f) if f.is_file() else None
            copied.append(dict(kind=kind, registration=name, resolved_file=path, sha256=actual,
                               frozen_sha256=h, registered_bytes_equal=(actual == h),
                               observed_loaded_module_names=sorted(k for (k, real) in self.modules if real == path)))
        observed = []
        for (name, path), where in sorted(self.modules.items()):
            observed.append(dict(module=name, actual_file=path, sha256=digest(path) if Path(path).is_file() else None,
                                 exact_frozen_registration=labels.get(path), observed_via=sorted(where)))
        return dict(frozen_commit=frozen['commit'], files=copied, observed_loaded_modules=observed,
                    registered_but_unobserved_means='file present only; actual module load was not observed')


def write_array(out, name, value, owner):
    import numpy as np
    folder = out / 'input_recovery_observations'
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / ('original_seed_' + name + '.npz')
    with tempfile.NamedTemporaryFile(dir=folder, delete=False) as stream:
        pending = Path(stream.name)
        try:
            np.savez_compressed(stream, metadata=canonical(owner).decode(), values=value)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            pending.unlink(missing_ok=True)
            raise
    try:
        check(pending.stat().st_size < MAX_ARRAY_FILE, 'Seed observation exceeds one binary member')
        pending.replace(path)
    finally:
        pending.unlink(missing_ok=True)
    return file_record(path, out)


def verify_observed_member(out, spec, owner, name, value):
    import numpy as np
    path = out / spec['file']
    check(file_record(path, out) == spec and 0 < spec['bytes'] < MAX_ARRAY_FILE, 'Different observed seed container')
    with np.load(path, allow_pickle=False) as data:
        m = json.loads(data['metadata'].item())
        v = data['values']
        check(set(data.files) == {'metadata', 'values'} and
              m['entry'] == owner['entry'] and m['request'] == owner['request'] and
              m['stage'] == 'K12_M8' and m['raw_sha256'] == owner['raw_sha256'] and
              m['expected_raw_sha256'] == owner['expected_raw_sha256'] and
              (name == 'A' or m['matrix'] == name) and
              v.shape == value.shape and v.dtype == value.dtype and original.raw(v) == owner['raw_sha256'],
              'Different observed seed payload ' + name)


def observed_constructor(watch, p, a, radial, target, factory, known, ref, entry, failed, frozen):
    import numpy as np
    import scipy
    fine, matrices, seen, profile = original.original_seed_frame(
        a, radial, target, factory, known, ref, entry, failed, frozen)
    # All three values already exist. In particular, the original Experiment
    # has completed its whitener and reference tangent before this capture.
    native = json.loads((a.out / original.SEED_REPORT).read_bytes())
    measured = {}
    for name in ('A', 'W', 'H0'):
        v = matrices[name]
        observation = original.array_observation(name, v, target)
        owner = dict(schema=ENTRY_SCHEMA, stage='K12_M8', matrix=name, entry=entry,
                     request=ref, execution=original.execution(), shape=list(v.shape),
                     dtype=v.dtype.str, raw_sha256=observation['raw_sha256'],
                     expected_raw_sha256=target[name], use='observed constructor output only')
        spec = native['actual_A_member'] if name == 'A' else write_array(a.out, name, v, owner)
        verify_observed_member(a.out, spec, owner, name, v)
        measured[name] = dict(observed=observation, member=spec, reused_verified_input=(known[name] is not None))
    sources = watch.record(frozen)
    runtime = dict(schema=ENTRY_SCHEMA, producer=entry, request=ref, execution=original.execution(),
                   actual_constructor_complete=True, loaded_sources=sources, original_runtime=radial['historical_runtime'],
                   current_runtime=profile, numpy_config=optional(lambda: package_config(np)),
                   scipy_config=optional(lambda: package_config(scipy)),
                   cpu=optional(cpu_info), mapped_numeric_libraries=optional(numeric_libraries))
    evidence = canonical(runtime)
    if len(evidence) <= 32000:
        save(a.out / SOURCE_REPORT, runtime)
    else:
        # An unusually large optional build report is kept whole in a binary
        # artifact rather than exceeding the repository's single-text limit.
        path = a.out / 'input_recovery_observations' / 'seed_runtime_evidence.npz'
        with path.open('wb') as stream:
            np.savez_compressed(stream, utf8_json=np.frombuffer(evidence, dtype=np.uint8))
        with np.load(path, allow_pickle=False) as ar:
            check(set(ar.files) == {'utf8_json'} and ar['utf8_json'].tobytes() == evidence,
                  'Different preserved runtime observation')
        check(0 < path.stat().st_size < MAX_ARRAY_FILE, 'Runtime evidence exceeds the binary member limit')
        save(a.out / SOURCE_REPORT, dict(schema=ENTRY_SCHEMA, producer=entry, request=ref,
             execution=original.execution(), full_evidence_member=file_record(path, a.out),
             full_json_bytes=len(evidence), full_json_sha256=sha256(evidence).hexdigest(),
             encoding='utf8_json: uint8 array of complete UTF-8 JSON',
             frozen_files=len(sources['files']), observed_loaded_modules=len(sources['observed_loaded_modules']),
             numerical_configuration_recorded=True))
    report = dict(schema=ENTRY_SCHEMA, entry=entry, request=ref, execution=original.execution(),
                  previous_actual_stop=p['failed_predecessor']['stop'], measured=measured,
                  original_observation=file_record(a.out / original.SEED_REPORT, a.out),
                  runtime_and_loaded_sources=file_record(a.out / SOURCE_REPORT, a.out),
                  reference_matrix_stage_committed_by_observation=False,
                  new_equilibria=0, new_material_source_tiles=0)
    save(a.out / OBSERVATION, report)
    return fine, matrices, seen, profile


def run(a):
    ref = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    settings = request(ref)
    watch = LoadedSources(settings)
    def seed(*args):
        return observed_constructor(watch, settings, *args)
    # Only test the original raw digests through the original cp.put calls.
    # Length/hash/shape evidence is already on disk when a mismatch is raised.
    restore = cloned(original.restore_bundle, request=request)
    calculate = cloned(original.run, request=request, failed_predecessor=predecessor,
                       restore_bundle=restore, original_seed_frame=seed)
    with watch.observe():
        return calculate(a)


if __name__ == '__main__':
    sys.exit(cloned(original.main, run=run)())

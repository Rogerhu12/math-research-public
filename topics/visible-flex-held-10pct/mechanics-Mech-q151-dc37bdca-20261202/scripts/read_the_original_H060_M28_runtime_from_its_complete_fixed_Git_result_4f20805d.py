"""Read the saved M28 runtime and frozen source identities without numerical work."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
import time
import traceback

HERE = Path(__file__).resolve()
BASE = HERE.parent.parent
SCHEMA = 'q151-H060-original-M28-recorded-runtime-readback-v1'
OUTPUT = 'H060_original_M28_recorded_numerical_runtime_and_frozen_sources.json'
STOP = 'H060_original_M28_runtime_readback_stop.json'
TOPIC = 'topics/visible-flex-held-10pct'
TASK = TOPIC + '/mechanics-Mech-q151-dc37bdca-20261202'
HEX = set('0123456789abcdef')


def require(value, message):
    if not value:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git_blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()


def hex_id(value, length):
    return isinstance(value, str) and len(value) == length and set(value) <= HEX


def safe(value):
    require(isinstance(value, str) and value and '\\' not in value and '\0' not in value,
            'Invalid fixed Git path')
    p = PurePosixPath(value)
    require(not p.is_absolute() and '..' not in p.parts and str(p) == value,
            'Unsafe fixed Git path')
    return value


def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + '\n').encode('utf-8')


def save(path, value):
    data = encode(value)
    require(len(data) < 100000, 'Semantic report exceeds the small JSON limit')
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.partial')
    with temporary.open('wb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)


def document(data):
    def invalid(value):
        raise ValueError('Non-finite JSON literal ' + value)
    return json.loads(data, parse_constant=invalid)


class FixedGit:
    def __init__(self):
        self.repo = Path(subprocess.check_output(
            ['git', '-C', str(BASE), 'rev-parse', '--show-toplevel'], text=True).strip()).resolve()
        require(BASE.resolve().relative_to(self.repo).as_posix() == TASK,
                'Different checked-out engineering task')
        self.commits = set()
        self.files = {}

    def call(self, args, timeout=180):
        return subprocess.check_output(['git', '-C', str(self.repo), *args],
                                       stderr=subprocess.PIPE, timeout=timeout)

    def commit(self, ref):
        require(hex_id(ref, 40), 'Expected a complete immutable Git commit')
        if ref in self.commits:
            return
        # A missing promisor object can make cat-file -e fetch implicitly.
        # Fetch each immutable commit explicitly, with bounded transport retries.
        for attempt, delay in enumerate((0, 5, 15, 30)):
            if delay:
                time.sleep(delay)
            try:
                self.call(['fetch', '--no-write-fetch-head', '--no-tags', '--depth=1',
                           '--filter=blob:none', 'origin', ref])
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
                if attempt == 3:
                    raise
            else:
                break
        require(self.call(['rev-parse', ref + '^{commit}']).decode().strip() == ref,
                'Different fixed Git commit')
        self.commits.add(ref)

    def read(self, ref, path, expected=None):
        self.commit(ref)
        path = safe(path)
        key = ref, path
        if key not in self.files:
            blob = self.call(['rev-parse', ref + ':' + path]).decode().strip()
            require(hex_id(blob, 40) and self.call(['cat-file', '-t', blob]).strip() == b'blob',
                    'Fixed Git member is not a blob')
            size = int(self.call(['cat-file', '-s', blob]).strip())
            require(0 < size < 1000000, 'Unexpected input size for this bounded readback')
            data = self.call(['cat-file', 'blob', blob])
            require(len(data) == size and git_blob(data) == blob,
                    'Whole fixed Git blob verification failed')
            identity = dict(commit=ref, path=path, bytes=size, sha256=digest(data), git_blob=blob)
            self.files[key] = data, identity
        data, identity = self.files[key]
        if expected is not None:
            require(set(expected) == {'commit', 'path', 'bytes', 'sha256', 'git_blob'},
                    'Incomplete registered whole-file identity')
            require(identity == expected, 'Different registered Git input ' + path)
        return data, dict(identity)

    def registered(self, spec):
        return self.read(spec['commit'], spec['path'], spec)


def runtime(record):
    require(isinstance(record, dict), 'Missing saved loaded_modules')
    answer = {}
    for name in ('python', 'numpy', 'scipy'):
        value = record.get(name)
        require(value is None or isinstance(value, str), 'Invalid saved runtime version')
        answer[name] = value
    threads = record.get('thread_settings')
    require(threads is None or isinstance(threads, dict), 'Invalid saved thread settings')
    answer['thread_settings'] = threads
    libraries = record.get('loaded_numeric_libraries')
    require(libraries is None or isinstance(libraries, list), 'Invalid saved numerical library list')
    answer['loaded_numeric_libraries'] = libraries
    return answer


def fixed_sources(git, manifest, freezer_data, recorded, current_owner, current_registration):
    tree = ast.parse(freezer_data.decode('utf-8'))
    assignments = [node for node in tree.body if isinstance(node, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == 'UPSTREAM' for t in node.targets)]
    require(len(assignments) == 1, 'Different original freezer UPSTREAM registration')
    upstream = ast.literal_eval(assignments[0].value)
    require(isinstance(upstream, tuple) and len(upstream) == 14 and len(set(upstream)) == 14,
            'Expected fourteen original frozen transitive sources')
    source_files = manifest['source_files_sha256']
    require(isinstance(source_files, dict) and len(source_files) == 9,
            'Expected nine registered original frozen files')
    loaded = recorded['files']
    require(isinstance(loaded, dict) and loaded, 'Missing original loaded source rows')
    rows = []
    for label, row in sorted(loaded.items()):
        require(isinstance(label, str) and isinstance(row, dict), 'Invalid original source row')
        actual, signed = row.get('actual_sha256'), row.get('signed_sha256')
        require(hex_id(actual, 64) and hex_id(signed, 64), 'Incomplete original loaded source signature')
        rows.append(dict(label=label, module=row.get('module'),
                         basename=Path(row['loaded_file']).name,
                         frozen_basename=Path(row['frozen_file']).name,
                         actual_sha256=actual, signed_sha256=signed,
                         matches_signed=actual == signed))
    ref = manifest['source_commit']
    nine, fourteen = [], []
    for path, h in sorted(source_files.items()):
        require(hex_id(h, 64), 'Invalid original source SHA-256')
        data, spec = git.read(ref, TASK + '/' + safe(path))
        require(spec['sha256'] == h, 'Changed frozen file ' + path)
        observed = [r for r in rows if r['basename'] == PurePosixPath(path).name]
        nine.append(dict(**spec, registered_sha256=h,
                         registered_match=True,
                         loaded_rows=[r['label'] for r in observed],
                         all_recorded_loaded_rows_match=(all(r['actual_sha256'] == h for r in observed)
                                                         if observed else None)))
    for path in upstream:
        data, spec = git.read(ref, TOPIC + '/scripts/' + safe(path))
        observed = [r for r in rows if r['basename'] == PurePosixPath(path).name]
        fourteen.append(dict(**spec, loaded_rows=[r['label'] for r in observed],
                             all_recorded_loaded_rows_match=(
                                 all(r['actual_sha256'] == spec['sha256'] for r in observed)
                                 if observed else None)))
    # Compare the original complete file signature, not a reserialization.
    actual_manifest = current_owner['frozen_model']
    require(isinstance(actual_manifest, list) and len(actual_manifest) == 2,
            'Missing current registered frozen manifest')
    freezer = ['scripts/contact_resume_4f20805d.py', digest(freezer_data)]
    require(freezer in current_registration['implementations'],
            'Current registration does not use the same complete original freezer')
    return dict(original_frozen_commit=ref,
                nine_registered_frozen_files=nine, fourteen_transitive_frozen_files=fourteen,
                original_recorded_loaded_files=rows,
                original_all_recorded_loaded_files_match=all(r['matches_signed'] for r in rows),
                original_actual_files_match_signed_record=recorded.get('actual_files_match_signed'),
                original_preexisting_schema_modules=recorded.get('preexisting_schema_modules'),
                same_freezer_in_actual_natural_owner_registration=freezer,
                current_registered_manifest=actual_manifest,
                transitive_actual_loaded_hashes_not_recorded_remain_null=True)


def run(a):
    require(digest(a.plan.read_bytes()) == a.plan_sha256, 'Different reader request')
    p = document(a.plan.read_bytes())
    require(p['schema'] == SCHEMA and p['entry'] == [
        HERE.relative_to(BASE).as_posix(), digest(HERE.read_bytes())], 'Different readback source')
    case = os.environ['CASE']
    require(case == p['reader_case'], 'Different readback case')
    master = document((BASE/'parameters/extension_jobs_4f20805d.json').read_bytes())
    selected = [j for j in master['jobs'] if j['name'] == case]
    relative = a.plan.resolve().relative_to(BASE).as_posix()
    expected_args = ['--plan', '{task}/' + relative, '--plan-sha256', a.plan_sha256,
                     '--out', '{out}']
    require(len(selected) == 1 and selected[0]['script'] == HERE.name
            and selected[0]['args'] == expected_args, 'Different actual reader job')
    require(p['current_runtime'] is None, 'This request has no verified current H6 runtime receipt')
    git = FixedGit()
    inputs, identities = {}, {}
    for name, spec in p['inputs'].items():
        inputs[name], identities[name] = git.registered(spec)
    old = document(inputs['original_detail'])
    receipt = document(inputs['original_run'])
    summary = document(inputs['original_summary'])
    default = document(inputs['original_default'])
    manifest = document(inputs['frozen_manifest'])
    current = document(inputs['current_natural_readback'])
    current_registration = document(inputs['current_physical_registration'])
    require(receipt['run_id'] == '47213375578'
            and receipt['source_sha'] == '7c4c1360fe5800b57f072cd615f4410c2ccdc658'
            and receipt['case'] == 'contact-H060-fixed-free-80-K24-M24-to-M28'
            and receipt['solver_step'] == 'success', 'Different original completed M28 execution')
    producer = '6b5654ed33af71d1444b1ce2ee1a7f61de2b675ffad45e18b4097180cb056f74'
    require(receipt['script_sha256'] == summary['producer_sha256'] == old['producer_sha256'] == producer,
            'Different original M28 producer')
    body = identities['original_detail']
    require(receipt['outputs']['ritz_result.json'] == dict(bytes=body['bytes'], sha256=body['sha256'])
            and summary['detailed_sha256'] == body['sha256']
            and summary['parent'] == old['parent'] and summary['stage'] == old['stage'] == 'complete',
            'Different original complete detail or summary')
    require(default['frozen_model_manifest_sha256'] == identities['frozen_manifest']['sha256']
            and default['frozen_model_manifest'] == 'parameters/contact_resume_parents_4f20805d.json'
            and receipt['source_fields_sha256'] == manifest['source_fields_sha256'],
            'Different original geometry or frozen manifest')
    require(current['complete'] and current['done'] == current['total'] == 84
            and current['owner']['frozen_model'] == [
                default['frozen_model_manifest'], identities['frozen_manifest']['sha256']],
            'Different completed current natural-reference registration')
    registration_identity = identities['current_physical_registration']
    require(current['owner']['physical_registration'] == [
                registration_identity['path'][len(TASK) + 1:], registration_identity['sha256']],
            'Different actual natural-owner physical registration')
    recorded = old['loaded_modules']
    source_report = fixed_sources(git, manifest, inputs['freezer'], recorded,
                                  current['owner'], current_registration)
    require(source_report['current_registered_manifest'] == [
                default['frozen_model_manifest'], identities['frozen_manifest']['sha256']],
            'Different current frozen source identity')
    requested = {}
    for line in inputs['original_requirements'].decode('utf-8').splitlines():
        if '==' in line:
            key, value = line.split('==', 1)
            requested[key] = value
    workflow = inputs['original_workflow'].decode('utf-8')
    require("python-version: '3.12'" in workflow, 'Different original Python request')
    for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        require(name + ": '1'" in workflow, 'Different original thread request')
    report = dict(schema=SCHEMA, semantic_readback_complete=True,
                  execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),
                                 run_attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
                                 source_commit=os.environ['GITHUB_SHA'], case=case,
                                 reader=p['entry'], request=[relative, a.plan_sha256],
                                 job=selected[0]),
                  verified_inputs=identities,
                  original_execution=dict(run_id=int(receipt['run_id']),
                                          attempt=int(receipt['attempt']),
                                          source_commit=receipt['source_sha'],
                                          case=receipt['case'], producer_sha256=producer),
                  original_recorded_runtime=runtime(recorded),
                  original_configuration=dict(python_request='3.12', requirements=requested,
                                              thread_requests={k: '1' for k in (
                                                  'OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS')}),
                  current_runtime=None, current_runtime_comparison=None,
                  current_runtime_unknown_reason='The registered 574 H6 natural-reference receipt contains no actual runtime record.',
                  source_comparison=source_report,
                  original_natural_H0_sha256=summary['target_frame_identity']['H0_sha256'],
                  current_natural_H0_sha256=current['final_raw'],
                  natural_array_error_bound=None,
                  old_control_rows_recovered=False, old_natural_matrix_recovered=False,
                  materials_traversed=0, new_equilibria=0,
                  scientific_acceptance_changed=False,
                  large_input_body_written_to_output=False)
    save(a.out/OUTPUT, report)
    return 0


def cli():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--plan', type=Path, required=True)
    p.add_argument('--plan-sha256', required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    try:
        return run(a)
    except Exception as exc:
        save(a.out/STOP, dict(schema=SCHEMA, type=type(exc).__name__, message=str(exc),
                             frames=[dict(file=Path(f.filename).name, line=f.lineno, function=f.name)
                                     for f in traceback.extract_tb(exc.__traceback__)[-8:]],
                             semantic_readback_complete=False,
                             materials_traversed=0, new_equilibria=0))
        raise


if __name__ == '__main__':
    sys.exit(cli())

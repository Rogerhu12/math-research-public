"""Continue the original H040 fine-Gram search with its exact signed native cycle from fixed Git."""
import argparse
import ast
import builtins
from copy import copy
from hashlib import sha1, sha256
import importlib
import inspect
import json
import os
from pathlib import Path
import subprocess
import sys
import traceback
from textwrap import dedent
from unittest.mock import patch

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
ROOT = BASE.parents[2]
INNER = ['scripts/contact_held_surface_curvature_trial_directions_with_the_registered_fine_natural_gram_4f20805d.py',
         '184a1ac6161fd9bc39219b08fdd496f4e2269482cf46dccfe111ab4040f40f75']
LOADER = ['scripts/contact_measured_fine_pad_terminal_4f20805d.py',
          '1b57f2e45254b43d3499113428bc9e316c9911b136b4416397010b0ce9b1b754']
SOURCE_READER = ['scripts/contact_source_path_inputs_4f20805d.py',
                 '04032c60877504d2e6661f46707563b93b7eaae929a7fc927cbc115ddfcfe3e7']
NATIVE_PLAN = ['parameters/contact_H040_soft_i54_K16_fine_pad_4f20805d.json',
               '7d052fa6d0c01b2466f84cc20733588a4e6e5901624635a74afc7475195068d1']
CYCLE = dict(ref='0e0bf9f3394e0d001f684325bc3c05c84f7b593b',
             path='results/runs/46926975423/extension-1-contact-h040-compliant-free-L2/output/cycle.json',
             bytes=581730, git_blob='c6105ff1a0bc08ab2197c4d017e2cb6b375fd73c')
ORIGIN = 'H040_fine_gram_cycle_source_origin.json'
CYCLE_RECEIPT = 'H040_verified_original_cycle_from_git.json'
TARGET = Path(LOADER[0]).stem
FIRST_PRODUCER = ["scripts/contact_H040_soft_free270_fine_gram_with_the_original_cycle_from_fixed_git_4f20805d.py","c0f5922d76c5835aef02f35f5cd68ace5d37f435e2a43fde2c1253ea4efb1681"]
FIRST_READER = ["scripts/read_H040_soft_free270_fine_gram_field_after_the_original_cycle_from_fixed_git_4f20805d.py","a27f2c84c8eb8475e1077b6d0e8c0ad9f63bb1e84094bf90ce8871ab835209f1"]
SOURCE_FUNCTIONS = ('archive_binding', 'saved_identity', 'verify_evidence', 'validate_outer_producer')


def check(ok, why):
    if not ok:
        raise ValueError(why)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def save(path, value):
    raw = canonical(value) + b'\n'
    check(len(raw) < 20000, 'Unexpectedly large source receipt')
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix('.tmp')
    temporary.write_bytes(raw)
    temporary.replace(path)


def signed(ref):
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path) == ref[1], 'Different registered input ' + ref[0])
    return json.loads(path.read_bytes())


def inner_module():
    check(digest(BASE / INNER[0]) == INNER[1], 'Different original fine-Gram worker')
    module = importlib.import_module(Path(INNER[0]).stem)
    check(Path(module.__file__).resolve() == (BASE / INNER[0]).resolve(), 'Different loaded original worker')
    return module


def expected_origin(plan_ref):
    """Pure registration shared with the archive reader; this imports no shell geometry."""
    p = signed(plan_ref)
    check(p['schema'] == 'q151-H040-fine-gram-signed-cycle-continuation-v2' and
          p['previous_reader'] == FIRST_READER and
          p['entry'] == [str(HERE.relative_to(BASE)), digest(HERE)] and
          p['inner_worker'] == INNER and p['transport_loader'] == LOADER and
          p['source_reader'] == SOURCE_READER and p['native_source_plan'] == NATIVE_PLAN and
          p['cycle_git'] == CYCLE and
          p['numeric_options'] == dict(tile_rings=4, minutes=270., kernel_cache_mib=0.),
          'Different registered transport or original numerical options')
    native = signed(NATIVE_PLAN)['original']
    check(native == p['native_source'] and native['artifact_id'] == 15700952625 and
          native['run'] == '46926975423' and native['case'] == 'contact-h040-compliant-free-L2' and
          native['receipt_sha256'] == '314394c4fe9d62e148e783115ef9aa59f3b4a1fa8e183f446fc8759fc7b5ada2',
          'Different original native producer')
    check(p['inner_request'] is not None, 'Bind a signed continuation request before running')
    body = signed(p['inner_request'])
    check(all(body.get(key) for key in ('continued_archive','continued_receipt','continued_restore')),
          'Bind the actual continued archive, measured field and restore receipt')
    check(body['primary'] == body['uniform_rule'] == 'g5t4096', 'Different original material rule')
    core = inner_module()
    return dict(schema='q151-H040-fine-gram-signed-cycle-git-origin-v2',
        previous_reader=FIRST_READER, prior_producers=[FIRST_PRODUCER,p['entry']],
        entry=p['entry'], request=plan_ref, inner_worker=INNER, inner_request=p['inner_request'],
        inner_origin=core.origin(body), native_source_plan=NATIVE_PLAN, native_source=native,
        cycle_git=CYCLE, transport_loader=LOADER, source_reader=SOURCE_READER,
        forwarded_numeric_args=['--tile-rings', '4', '--minutes', '270', '--kernel-cache-mib', '0'])


def source_implementation(entry):
    """Resolve either of the two physical entry signatures used by this continuation."""
    if entry == [str(HERE.relative_to(BASE)), digest(HERE)]:
        return sys.modules[__name__]
    check(entry == FIRST_PRODUCER and digest(BASE / entry[0]) == entry[1],
          'Different prior Git-cycle physical producer')
    module = importlib.import_module(Path(entry[0]).stem)
    check(Path(module.__file__).resolve() == (BASE / entry[0]).resolve(),
          'Different loaded first Git-cycle producer')
    return module


def verified_source_request(receipt):
    """Validate the actual prior job, Git-cycle transport and signed inner material request."""
    implementation = source_implementation(receipt['fine_gram_producer']['entry'])
    path = BASE / FIRST_READER[0]
    check(digest(path) == FIRST_READER[1], 'Different original two-source archive reader')
    # Load only the signed source-proof functions. Physical startup retains its original
    # geometry and numerical imports, including the native fine-pad callback timing.
    tree = ast.parse(path.read_bytes(), filename=str(path))
    nodes = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in SOURCE_FUNCTIONS]
    check([node.name for node in nodes] == list(SOURCE_FUNCTIONS), 'Different source-proof functions')
    scope = dict(Path=Path, transport=implementation, producer=inner_module(), BASE=BASE,
                 check=check, sha256=sha256, json=json)
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path)+'::source_identity', 'exec'), scope)
    return scope['validate_outer_producer'](receipt)


def continuation_constructor(core):
    """Retain the original constructor with its two direct-producer checks bound to the real wrapper."""
    original = core.Continuation.__init__
    source = inspect.getsource(original)
    source = core.replace_once(source, "            body=signed(producer['physical_request'])", "            body=verified_source_request(r)")
    source = core.replace_once(source,
        "                  ownjob['script']==Path(__file__).name and ownjob['args'][:4]==['--request',\n                  '{task}/'+producer['physical_request'][0],'--request-sha256',producer['physical_request'][1]] and",
        "                  ownjob['script']==Path(producer['entry'][0]).name and")
    scope = dict(original.__globals__, verified_source_request=verified_source_request)
    exec(compile(dedent(source), str(BASE / INNER[0])+'::signed_cycle_producer', 'exec'), scope)
    return scope['__init__']


def git_blob(data):
    return sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def exact_cycle_bytes():
    local = BASE / CYCLE['path']
    if local.is_file() and local.stat().st_size == CYCLE['bytes']:
        data = local.read_bytes()
        if git_blob(data) == CYCLE['git_blob']:
            return data, 'working_tree_matching_the_fixed_git_blob'
    full_path = (BASE.relative_to(ROOT) / CYCLE['path']).as_posix()
    command = ['git', '-C', str(ROOT), 'show', CYCLE['ref'] + ':' + full_path]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        fetched = subprocess.run(['git', '-C', str(ROOT), 'fetch', '--no-tags', '--filter=blob:none',
                                  'origin', CYCLE['ref']], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        check(fetched.returncode == 0, 'Unable to fetch the fixed native-cycle commit')
        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    check(result.returncode == 0, 'Unable to read the fixed native-cycle Git member')
    data = result.stdout
    check(len(data) == CYCLE['bytes'] and git_blob(data) == CYCLE['git_blob'],
          'Different fixed Git cycle bytes')
    return data, 'git_show_fixed_commit'


class SingleCycleMember:
    """Only the exact cycle member is supplied; this object does not represent the original ZIP."""
    def __init__(self, data, record, path):
        self.data, self.record, self.path = data, record, path
        self.closed = False

    def __enter__(self):
        check(not self.closed, 'Cycle member already closed')
        return self

    def __exit__(self, exc_type, exc, tb):
        self.closed = True
        return False

    def read(self, name):
        check(not self.closed and name == 'cycle.json', 'Only the registered original cycle member is available')
        self.record['member_read_count'] += 1
        self.record['delivered_members'] = ['cycle.json']
        save(self.path, self.record)
        return self.data


def run(a):
    plan_ref = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    p = signed(plan_ref)
    registration = expected_origin(plan_ref)
    check(dict(tile_rings=a.tile_rings, minutes=a.minutes, kernel_cache_mib=a.kernel_cache_mib) ==
          p['numeric_options'], 'Changed forwarded original numerical options')
    a.out.mkdir(parents=True, exist_ok=True)
    save(a.out / ORIGIN, dict(registration=registration,
         execution=dict(run_id=os.environ.get('GITHUB_RUN_ID'), source_commit=os.environ.get('GITHUB_SHA'),
                        attempt=os.environ.get('GITHUB_RUN_ATTEMPT'))))
    core = inner_module()
    child = copy(a)
    child.request = BASE / p['inner_request'][0]
    child.request_sha256 = p['inner_request'][1]
    installed = []

    def install(module):
        if installed:
            check(module is installed[0][0], 'Different repeated native-cycle loader')
            return
        check(Path(module.__file__).resolve() == (BASE / LOADER[0]).resolve() and
              digest(BASE / LOADER[0]) == LOADER[1] and
              digest(BASE / SOURCE_READER[0]) == SOURCE_READER[1],
              'Different original source loader')
        original_archive = module.archive
        check(Path(original_archive.__code__.co_filename).resolve() == (BASE / SOURCE_READER[0]).resolve()
              and original_archive.__name__ == 'archive', 'Different original archive function')

        def with_exact_cycle(rec, folder):
            if rec.get('artifact_id') != p['native_source']['artifact_id']:
                return original_archive(rec, folder)
            check(rec == p['native_source'], 'Changed original native archive registration')
            official = BASE / rec['receipt_path']
            check(digest(official) == rec['receipt_sha256'], 'Different signed original run receipt')
            run_info = json.loads(official.read_bytes())
            check(run_info['run_id'] == str(rec['run']) and run_info['case'] == rec['case'] and
                  run_info['source_sha'] == rec['source_sha'] and run_info['solver_step'] == 'success',
                  'Different original native producer or unsuccessful result')
            data, read_from = exact_cycle_bytes()
            spec = run_info['outputs']['cycle.json']
            check(len(data) == spec['bytes'] == CYCLE['bytes'] and sha256(data).hexdigest() == spec['sha256']
                  and git_blob(data) == CYCLE['git_blob'], 'Git cycle differs from the original signed member')
            record = dict(schema='q151-H040-exact-original-cycle-from-git-v1',
                registration_sha256=sha256(canonical(registration)).hexdigest(),
                native_source=rec,
                original_manifest=dict(path=rec['receipt_path'], bytes=official.stat().st_size,
                                       sha256=rec['receipt_sha256']),
                original_output_spec=spec,
                immutable_member=dict(CYCLE, sha256=spec['sha256']),
                read_from=read_from, delivered_members=[], member_read_count=0,
                old_zip_recovered=False, old_zip_hash_verified=False,
                new_integrations_in_transport=0, new_equilibria_in_transport=0)
            save(a.out / CYCLE_RECEIPT, record)
            return run_info, SingleCycleMember(data, record, a.out / CYCLE_RECEIPT)

        module.archive = with_exact_cycle
        installed.append((module, original_archive, with_exact_cycle))

    original_import = builtins.__import__

    def delayed_import(name, globals=None, locals=None, fromlist=(), level=0):
        result = original_import(name, globals, locals, fromlist, level)
        if level == 0 and name == TARGET:
            install(sys.modules[TARGET])
        return result

    # The normal parent assembly determines when its frozen geometry is imported.
    # Patch only the loaded fine-pad module's one archive lookup, after that normal import.
    try:
        with patch.object(builtins, '__import__', delayed_import):
            if TARGET in sys.modules:
                install(sys.modules[TARGET])
            with patch.object(core.Continuation, '__init__', continuation_constructor(core)):
                return core.run(child)
    finally:
        if installed:
            module, previous, current = installed[0]
            check(module.archive is current, 'Native-cycle source override changed during execution')
            module.archive = previous


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'cache', 'grid-dir', 'out'):
        cli.add_argument('--' + key, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    cli.add_argument('--tile-rings', type=int, default=4)
    cli.add_argument('--minutes', type=float, default=270.)
    cli.add_argument('--kernel-cache-mib', type=float, default=0.)
    args = cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        args.out.mkdir(parents=True, exist_ok=True)
        save(args.out / 'fine_gram_material_search_stop.json',
             dict(type=type(exc).__name__, error=str(exc), trace=traceback.format_exc()[-6000:],
                  outer_entry=str(HERE.relative_to(BASE)), outer_entry_sha256=digest(HERE)))
        raise

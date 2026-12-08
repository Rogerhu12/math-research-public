"""Supply the exact original H040 synchronous cycle at its registered input boundary.

This is an input-access context, not a physical worker. It returns the actual
signed native run and its one immutable cycle member. It neither constructs nor
claims to verify the original ZIP. All other archive registrations retain the
original reader, including the independent captured-frame arrays.
"""
import builtins
from contextlib import contextmanager
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
TASK = 'topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202'
TARGET = 'contact_source_path_inputs_4f20805d'
SCHEMA = 'q151-H040-fixed-sync105-original-native-cycle-access-v1'
REQUEST = ['parameters/access_H040_fixed_sync105_original_native_cycle_from_fixed_git_4f20805d.json',
           '9f4f82ca5db777cbb1d0ca42b038c077fab83191dcc4e53fcb7927de2c8b9083']
DELIVERY = 'H040_fixed_sync105_original_native_cycle_delivery.json'


def check(value, message):
    if not value:
        raise ValueError(message)


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def git_blob(data):
    return sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def local(name):
    name = Path(name)
    check(not name.is_absolute() and '..' not in name.parts, 'Unexpected original input path')
    path = (BASE / name).resolve()
    check(path.is_relative_to(BASE), 'Original input escapes this engineering directory')
    return path


def fixed(ref):
    path = local(ref[0])
    check(digest(path) == ref[1], 'Different signed input-access source ' + ref[0])
    return path


def save(path, record):
    data = encoded(record)
    check(len(data) < 25000, 'Large native-cycle delivery record')
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.writing')
    temporary.write_bytes(data)
    temporary.replace(path)


def matches(data, spec):
    return (len(data) == spec['bytes'] and sha256(data).hexdigest() == spec['sha256'] and
            git_blob(data) == spec['git_blob'])


def exact_git_member(spec):
    """Use matching local bytes or the exact fixed Git object; never an old-ID API."""
    path = local(spec['path'])
    if path.is_file() and path.stat().st_size == spec['bytes']:
        data = path.read_bytes()
        if matches(data, spec):
            return data, 'working_tree_matching_the_fixed_git_blob'
    root = next((p for p in BASE.parents if (p / '.git').exists()), None)
    check(root is not None and BASE.relative_to(root).as_posix() == TASK,
          'Different engineering repository location')
    name = (BASE.relative_to(root) / spec['path']).as_posix()
    command = ['git', '-C', str(root), 'show', spec['ref'] + ':' + name]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        fetched = subprocess.run(
            ['git', '-C', str(root), 'fetch', '--no-tags', '--filter=blob:none', 'origin', spec['ref']],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        check(fetched.returncode == 0, 'Unable to fetch the fixed original native-history commit')
        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    check(result.returncode == 0 and matches(result.stdout, spec),
          'Different or unavailable fixed Git member')
    return result.stdout, 'git_show_fixed_commit'


def cycle_contract():
    """Bind this sole original registration before installing any callback."""
    p = json.loads(fixed(REQUEST).read_bytes())
    check(p['schema'] == SCHEMA and p['member'] == 'cycle.json' and
          p['native_source']['artifact_id'] == 15726823904 and
          p['native_source']['run'] == '47094511658' and
          p['native_source']['case'] == 'contact-h040-fixed-sync-L2-actual90-resume',
          'Different registered H040 synchronous native input')
    spec = p['source_registration']
    data = local(spec['path']).read_bytes()
    check(matches(data, spec), 'Different original native registration bytes')
    registration = json.loads(data)
    check(registration['native_cycle'] == p['native_source'] and
          registration['native_cycle_sha256'] == p['immutable_member']['sha256'] and
          p['original_manifest']['path'] == p['native_source']['receipt_path'] and
          p['original_manifest']['sha256'] == p['native_source']['receipt_sha256'] and
          Path(p['immutable_member']['path']) ==
          Path(p['original_manifest']['path']).parent / 'output/cycle.json' and
          p['original_manifest']['ref'] == p['immutable_member']['ref'] ==
          'faae9a4bc7dc1fb6b368711ca0eb79b81b1d8c3f',
          'Different native cycle, run or fixed original location')
    check(fixed(p['source_reader']).stem == TARGET, 'Different original archive module')
    fixed(p['actual_consumer'])
    return p


class SingleCycleMember:
    """Only read('cycle.json') is available; this object does not represent a ZIP."""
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
        check(not self.closed and name == 'cycle.json', 'Only the original cycle member is available')
        self.record['member_read_count'] += 1
        self.record['delivered_members'] = ['cycle.json']
        save(self.path, self.record)
        return self.data


@contextmanager
def original_cycle_access(out):
    """Patch the actual archive module only while the original worker executes.

    Installation follows the original import when the module is not yet loaded,
    so this helper does not advance any NumPy, geometry or shell import. The
    original consumer's function-local import obtains this exact scoped callback.
    """
    p = cycle_contract()
    out = Path(out)
    installed = []
    record = None
    active = True

    def install(loader):
        if installed:
            check(loader is installed[0][0], 'Different repeated original archive module')
            return
        source = fixed(p['source_reader'])
        check(Path(loader.__file__).resolve() == source, 'Different original archive module location')
        old_archive = loader.archive
        check(Path(old_archive.__code__.co_filename).resolve() == source and
              old_archive.__name__ == 'archive' and old_archive.__globals__ is loader.__dict__,
              'Different original native-history archive callback')

        def archived_cycle(rec, folder):
            nonlocal record
            if not active or not isinstance(rec, dict) or rec.get('artifact_id') != p['native_source']['artifact_id']:
                return old_archive(rec, folder)
            check(rec == p['native_source'], 'Changed original native archive registration')
            receipt_bytes, receipt_from = exact_git_member(p['original_manifest'])
            info = json.loads(receipt_bytes)
            check(info['run_id'] == str(rec['run']) and info['case'] == rec['case'] and
                  info['source_sha'] == rec['source_sha'] and info['solver_step'] == 'success',
                  'Different original native producer or unsuccessful result')
            data, read_from = exact_git_member(p['immutable_member'])
            spec = info['outputs']['cycle.json']
            check(spec == dict(bytes=p['immutable_member']['bytes'],
                               sha256=p['immutable_member']['sha256']),
                  'Fixed Git cycle differs from the original signed output')
            if record is None:
                record = dict(schema=SCHEMA, entry=[str(HERE.relative_to(BASE)), digest(HERE)],
                    request=REQUEST, source_registration=p['source_registration'],
                    source_reader=p['source_reader'], actual_consumer=p['actual_consumer'],
                    native_source=rec, original_manifest=p['original_manifest'],
                    original_output_spec=spec, immutable_member=p['immutable_member'],
                    delivered_members=[], member_read_count=0, archive_access_count=0,
                    old_zip_recovered=False, old_zip_hash_verified=False,
                    independent_captured_frame_anchor_bypassed=False,
                    new_integrations_in_transport=0, new_equilibria_in_transport=0)
            record['archive_access_count'] += 1
            record['read_from'] = read_from
            record['manifest_read_from'] = receipt_from
            record['requested_cache_folder'] = str(folder)
            save(out / DELIVERY, record)
            return info, SingleCycleMember(data, record, out / DELIVERY)

        loader.archive = archived_cycle
        installed.append((loader, old_archive, archived_cycle))

    old_import = builtins.__import__

    def delayed_import(name, globals=None, locals=None, fromlist=(), level=0):
        result = old_import(name, globals, locals, fromlist, level)
        if level == 0 and name == TARGET:
            install(sys.modules[TARGET])
        return result

    try:
        with patch.object(builtins, '__import__', delayed_import):
            if TARGET in sys.modules:
                install(sys.modules[TARGET])
            yield
    finally:
        active = False
        if installed:
            loader, old_archive, replacement = installed[0]
            check(loader.archive is replacement, 'Native-cycle callback changed during execution')
            loader.archive = old_archive

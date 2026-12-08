"""Restore one immutable native cycle in the worktree before existing readers."""
from hashlib import sha1, sha256
import json
from pathlib import Path
import stat
import subprocess

TASK = 'topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202'
BASE = Path(__file__).resolve().parents[1]
TABLE = 'parameters/original_H080_soft_free_native_cycle_location_4f20805d.json'
TABLE_BYTES = 1113
TABLE_SHA256 = 'bbf295c4f10a5945ed6305e11da3ab752765304f6098bf3d35eeb580afad20b8'
SOURCE = 'd9d68d59678623fe5844816c75c4a94d96af09ac'
CYCLE = 'results/runs/46926975423/extension-1-contact-h080-compliant-free-L2/output/cycle.json'
ORIGINAL_BYTES = 573920
ORIGINAL_BLOB = 'fa5d903faede9970ed33215736aa35bab95ff95a'
ORIGINAL_SHA256 = '64a99acc356827b98dd91e24672e2c17d945716f3fdc738c12d9fd636b2cba1a'


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def identity(data):
    return dict(bytes=len(data), sha256=sha256(data).hexdigest(),
                git_blob=sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


def ordinary(path, maximum):
    require(path.is_file() and not path.is_symlink(), 'Missing or nonregular registered file')
    mode = path.stat().st_mode
    require(stat.S_ISREG(mode) and not mode & 0o111 and path.stat().st_size <= maximum,
            'Different original/location file mode or size')
    for parent in path.parents:
        if parent == BASE:
            break
        require(parent.is_dir() and not parent.is_symlink(), 'Different registered parent directory')
    return path.read_bytes()


def git(root, *args):
    return subprocess.check_output(['git', *args], cwd=root)


def run(args=None):
    raw = ordinary(BASE / TABLE, 10000)
    require(len(raw) == TABLE_BYTES and sha256(raw).hexdigest() == TABLE_SHA256,
            'Different signed native-cycle location table')
    record = json.loads(raw)
    require(record['schema'] == 'q151-one-native-cycle-location-table-v1' and
            record['task'] == TASK and record['source'] == SOURCE and record['path'] == CYCLE and
            record['original'] == dict(bytes=ORIGINAL_BYTES, sha256=ORIGINAL_SHA256, git_blob=ORIGINAL_BLOB),
            'Different immutable native-cycle registration')
    root = Path(git(BASE, 'rev-parse', '--show-toplevel').decode().strip()).resolve()
    require(BASE.relative_to(root).as_posix() == TASK, 'Different engineering task directory')
    path = BASE / CYCLE
    relative = TASK + '/' + CYCLE
    before = git(root, 'ls-files', '--stage', '--', relative)
    require(bool(before), 'Native cycle is not in the existing Git index')
    current = identity(ordinary(path, ORIGINAL_BYTES))
    exact = current['bytes'] == ORIGINAL_BYTES and current['git_blob'] == ORIGINAL_BLOB and current['sha256'] == ORIGINAL_SHA256
    if not exact:
        require(current == record['location'],
                'Local cycle differs from both the immutable original and its signed location')
        exists = subprocess.run(['git', 'cat-file', '-e', SOURCE + '^{commit}'], cwd=root,
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if exists.returncode:
            git(root, 'fetch', '--filter=blob:none', '--depth=1', '--no-tags', 'origin', SOURCE)
        require(git(root, 'rev-parse', SOURCE + ':' + relative).decode().strip() == ORIGINAL_BLOB and
                int(git(root, 'cat-file', '-s', ORIGINAL_BLOB)) == ORIGINAL_BYTES,
                'Different immutable Git path, object or length')
        require(identity(ordinary(path, ORIGINAL_BYTES)) == record['location'],
                'Location changed before worktree restoration')
        git(root, 'restore', '--source=' + SOURCE, '--worktree', '--', relative)
        current = identity(ordinary(path, ORIGINAL_BYTES))
        require(current['bytes'] == ORIGINAL_BYTES and current['git_blob'] == ORIGINAL_BLOB and current['sha256'] == ORIGINAL_SHA256,
                'Git did not restore the exact original native cycle')
    require(git(root, 'ls-files', '--stage', '--', relative) == before,
            'Native-cycle restoration changed the Git index')
    print(json.dumps(dict(event='original_H080_soft_free_native_cycle_available', source=SOURCE, path=CYCLE,
        actual=current, restored_files=int(not exact), unchanged_index=True,
        original_sha256_source=record['original_sha256_source'],
        scope='Exact Git blob, length and registered SHA256 restored; the existing signed run and consumer retain their original checks.',
        new_integrations=0, new_equilibria=0), separators=(',', ':')))


if __name__ == '__main__':
    run()

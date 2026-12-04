"""Capture a previously generated 48-by-128 shell grid with recorded material coordinates."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import sys
import zipfile

import numpy as np
import scipy


GRID_FIELDS = 'q w d dq dqq side polar polq polqq y0 yr samples'.split()
DEFAULT_PLAN = 'parameters/capture_W1_original_native_material_grid_4f20805d.json'
PLAN_SHA256 = '585cec7b519aac424b5a12f86526f0e9df4f28810b564a755437992ca2550bda'


def file_sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def array_sha(array):
    return hashlib.sha256(np.ascontiguousarray(array, dtype='<f8')).hexdigest()


def signed(path, expected):
    if file_sha(path) != expected:
        raise ValueError(f'Different signed document {path.name}')
    return json.loads(path.read_bytes())


def inspect_grid(path, grid_dir, out, origin, meridians, plan, can_copy):
    item = dict(relative_path=str(path.relative_to(grid_dir)), bytes=path.stat().st_size,
                cache_sha256=file_sha(path))
    with np.load(path, allow_pickle=False) as data:
        if set(data.files) != set(GRID_FIELDS):
            return dict(item, outcome='unexpected archive fields')
        q, sides, slopes = (data[k] for k in ('q', 'side', 'dq'))
        samples = data['samples']
        nt = plan['angular_nodes']
        count = sum(meridians[k]['native_rows'] for k in plan['required_groups'])
        if (q.shape != (count,) or sides.shape != q.shape or slopes.shape != q.shape
                or samples.shape != (6, count, nt*plan['oversample'], 3)):
            return dict(item, outcome='different physical grid')
        charts = {}
        for key in plan['required_groups']:
            chart, side = key.split('/')
            ids = np.flatnonzero((sides == int(side)) & ((slopes < 0) == (chart == 'shoulder')))
            payload, coordinates = array_sha(samples[:,ids]), array_sha(q[ids])
            charts[key] = dict(material=payload, q=coordinates, rows=len(ids),
                material_exact=payload == origin[key]['original_sha256'],
                q_exact=coordinates == meridians[key]['native'] and len(ids) == meridians[key]['native_rows'])
        item['charts'] = charts
        # The native driver writes twelve numeric arrays and reconstructs u at load time.
        audit = {k:array_sha(samples if k == 'samples' else data[k]) for k in GRID_FIELDS}
        audit['u'] = array_sha(np.arange(nt)*2*np.pi/nt)
        item['candidate_native_13_sha256'] = audit
        item['u_origin'] = 'reconstructed using the original Grid angular formula'
        if not all(v['q_exact'] and v['material_exact'] for v in charts.values()):
            return dict(item, outcome='different measured material identities')
    if not can_copy:
        return dict(item, outcome='all four original material identities matched, another matching grid was archived')
    stored = out / plan['grid_filename']
    tmp = stored.with_suffix('.tmp')
    shutil.copyfile(path, tmp)
    if file_sha(tmp) != item['cache_sha256']:
        tmp.unlink(missing_ok=True)
        raise OSError('Source grid changed during copying')
    tmp.replace(stored)
    return dict(item, outcome='all four material fields and radial coordinates matched',
                archive_member=stored.name, archive_bytes=stored.stat().st_size,
                archive_sha256=item['cache_sha256'])


def persist(out, record):
    tmp = out / 'capture.tmp'
    tmp.write_text(json.dumps(record, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    tmp.replace(out/'capture.json')


def processor_info():
    from numpy._core import _multiarray_umath
    path = Path('/proc/cpuinfo')
    model = None
    if path.is_file():
        model = next((line.partition(':')[2].strip() for line in path.read_text().splitlines()
                      if line.startswith('model name')), None)
    return dict(model=model, numpy_active=[name for name, active in _multiarray_umath.__cpu_features__.items()
                                          if active])


def capture(base, grid_dir, out, plan_path, expected):
    out.mkdir(exist_ok=True, parents=True)
    record = dict(plan_sha256=expected, entry_sha256=file_sha(Path(__file__)),
                  producing_run=os.environ.get('GITHUB_RUN_ID'), attempt=os.environ.get('GITHUB_RUN_ATTEMPT'),
                  job=os.environ.get('GITHUB_JOB'), case=os.environ.get('CASE'), source_sha=os.environ.get('GITHUB_SHA'),
                  runtime_scope='These runtime settings belong to the capture interpreter. A subprocess that generated this cache may have selected a different CPU dispatch.',
                  runtime=dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                      machine=platform.machine(), cpu=processor_info(), runner_os=os.environ.get('RUNNER_OS'),
                      image_version=os.environ.get('ImageVersion'), core=os.environ.get('OPENBLAS_CORETYPE'),
                      numpy_disabled_cpu_features=os.environ.get('NPY_DISABLE_CPU_FEATURES')),
                  cases=[], captured=False, new_equilibria=0, new_integrations=0)
    try:
        plan = signed(base/plan_path, expected)
        doc = signed(base/plan['signed_carrier'], plan['carrier_sha256'])
        origin = doc['rebuilt_native_source']
        meridians = doc['representation']['exact_material_q_groups']
        if (set(origin) != set(plan['required_groups']) or len(origin) != 4
                or not all(v['same'] and v['original_sha256'] == v['recomputed_sha256'] for v in origin.values())):
            raise ValueError('Original K41 record does not identify four fields')
        record.update(original_carrier_sha256=plan['carrier_sha256'], grid=plan['grid_filename'],
                      scope='Historical equality is tested on the four material arrays and their radial nodes. Other cache identities are newly measured.')
        for path in sorted(grid_dir.rglob(plan['grid_filename'])):
            if path.is_symlink() or not path.is_file():
                continue
            try:
                item = inspect_grid(path, grid_dir, out, origin, meridians, plan, not record['captured'])
            except (ValueError, KeyError, OSError, EOFError, zipfile.BadZipFile) as exc:
                item = dict(relative_path=str(path.relative_to(grid_dir)), outcome='could not read grid', error=str(exc))
            record['cases'].append(item)
            record['captured'] |= 'archive_member' in item
            persist(out, record)
    except Exception as exc:
        record['capture_error'] = dict(type=type(exc).__name__, detail=str(exc))
        return 1
    finally:
        persist(out, record)
    return 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--grid-dir', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--plan', type=Path, default=Path(DEFAULT_PLAN))
    parser.add_argument('--plan-sha', default=PLAN_SHA256)
    args = parser.parse_args()
    sys.exit(capture(args.base, args.grid_dir, args.out, args.plan, args.plan_sha))

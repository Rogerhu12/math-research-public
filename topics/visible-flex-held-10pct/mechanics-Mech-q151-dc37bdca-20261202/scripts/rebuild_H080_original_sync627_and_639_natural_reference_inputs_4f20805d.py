"""Rebuild only two registered natural input matrices, without accepted fields.

The original 627 constructor is copied verbatim from the signed producer.
The original twelve-column natural border is evaluated by its signed function.
Only matching original raw arrays are labelled recovered; new NPZ containers
always retain this run's own identity. No optimizer or material-source work runs.
"""
import argparse
import ast
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
import os
from pathlib import Path, PurePosixPath
import re
import signal
import subprocess
import sys
import tempfile
import textwrap
import time
import traceback
from types import ModuleType, SimpleNamespace
from zipfile import ZipFile

for _name in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS', 'BLIS_NUM_THREADS'):
    os.environ[_name] = '1'

import numpy as np
from scipy.linalg import eigh, lstsq

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H080-original-sync627-639-natural-input-recovery-v1'
CASE = 'rebuild-H080-original-sync627-and-639-natural-inputs'
REPORT = 'H080_original_sync627_and_639_natural_input_recovery.json'
STOP = 'H080_original_natural_input_recovery_stop.json'
EXPECTED = {
    'A627': 'fd01f19d2163c35d61d76691220195548afbc50170c79499c8551093d87b3699',
    'H627': '4c31afbf1d7b853ad86e2bfda3293cc616b767196c1a6d624d20fead709f7e07',
    'A639': 'dfc81819ff392796f4e3ce9e9a28ff94c9298407deaddc0b939dcf309792018e',
    'H639': '8f0bcf70b082094f6c3421b860d8e7e238e34e4978fad7bf5f5454f4ed46e610'}
SOURCES = {
    'producer627': '9fa46443a6079be417040a5bc8d112b364a6a8aefbc54a96816dca05fd90ca7f',
    'producer639': 'f49af0bc3e1923be66d8e5f5facb6b29553cb39c7c8fbff5c34ae6e716979b4d',
    'freeze': '568040f50e6ad9d3f4b41917fb1f43285489abb738967ad0be2894c7e408d4c7',
    'default': '81ebef66da369966586e0a75e03f3655ea6cf83afa3e396470091b6392615ef3',
    'manifest': '761faf751922a01555dd26e94760d409fb72555779c6400b00e9802c4b3dbaae',
    'loaded_sources': '2ad95f338e762dfc8ebd8e3cdf01616ebad7981c66a0cea9ef7c0b7289d87210',
    'shared': '0ed47fd24da0de712c694d1a3823393b3d35912147988fc12b00877e48c6c5ae',
    'phase': '5f67dafa80a576746212e409a0d7d229c95bc10148c53f347c85912bd908d1c4',
    'reference': 'ff30f6c9c7c009c7d993a8d052563c2884dd4e4ca8f790ec9375f7e482e78ad4',
    'materializer': '348b590906e519198b048f92cf5b05c6b49cb034d706d5d7825fcb942340e2ed',
    'materializer_plan': '038ccbcc84057e5407dbdc8afec7579d7dbe3f81b58a1fb4f78d5b9855502846',
    'summary627': '47c7347bd8fb10b2beab51a655e98b2f10a6188d3c80141a0b97cde5396d46ff',
    'frame639': 'a36223dbcb52b0cf69840bd4696c4218ad2a084ddd59f7b1c687c2c731bcdc3f',
    'native_run': '4d68fb985f7b62df5297399d69ed5575ed8f9cd66c15c52d2ea7f6babde9c51d'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def raw(value):
    return digest(np.ascontiguousarray(value).tobytes())


def plain(value):
    if isinstance(value, np.generic):
        return plain(value.item())
    if isinstance(value, np.ndarray):
        return plain(value.tolist())
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [plain(v) for v in value]
    return value


def encoded(value):
    return (json.dumps(plain(value), sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    require(not path.is_symlink(), 'Refuse a symlink output')
    tmp = path.with_name(path.name + '.partial')
    tmp.write_bytes(data)
    tmp.replace(path)


def save(path, value):
    data = encoded(value)
    require(len(data) < 100000, 'Oversized whole input-recovery receipt')
    write(path, data)


def source_text(spec):
    """Read one exact small UTF-8 original; an archived current locator is not input."""
    name = spec['path']
    p = PurePosixPath(name)
    require(not p.is_absolute() and '..' not in p.parts and p.as_posix() == name and
            re.fullmatch('[0-9a-f]{40}', spec['commit']) and 0 < spec['bytes'] < 100000,
            'Invalid fixed original source location')
    path = BASE / name
    data = path.read_bytes() if path.is_file() and not path.is_symlink() else b''
    if len(data) != spec['bytes'] or digest(data) != spec['sha256']:
        repo = Path(subprocess.check_output(['git', '-C', BASE, 'rev-parse', '--show-toplevel'], text=True).strip())
        git = ['git', '-C', str(repo)]
        ref = spec['commit']
        if subprocess.run([*git, 'cat-file', '-e', ref + '^{commit}'], stderr=subprocess.DEVNULL).returncode:
            subprocess.run([*git, 'fetch', '--no-write-fetch-head', '--no-tags', '--depth=1',
                            '--filter=blob:none', 'origin', ref], check=True)
        full = (BASE.relative_to(repo) / name).as_posix()
        data = subprocess.check_output([*git, 'show', ref + ':' + full])
    require(len(data) == spec['bytes'] and digest(data) == spec['sha256'], 'Different original text ' + name)
    return data.decode('utf-8')


def definitions(source, path, names, scope, observations):
    parsed = ast.parse(source, filename=str(path))
    nodes = [n for n in parsed.body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names]
    require([n.name for n in nodes] == list(names), 'Different original definition layout')
    observations.update({n.name: digest(ast.get_source_segment(source, n).encode()) for n in nodes})
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path), 'exec'), scope)


def original_block(source, first, last, path, scope):
    require(source.count(first) == source.count(last) == 1, 'Ambiguous original constructor boundary')
    start = source.index(first)
    stop = source.index(last, start) + len(last)
    block = textwrap.dedent(source[start:stop])
    exec(compile(block, str(path) + '::original_input_constructor', 'exec'), scope)
    return digest(block.encode())


def inventory(shell):
    arrays = {}
    for name, value in vars(shell.grid).items():
        if isinstance(value, np.ndarray):
            arrays['grid.' + name] = value
    for name in ('B', 'H', 'extra'):
        for i, value in enumerate(getattr(shell.basis, name)):
            arrays['basis.' + name + '.' + str(i)] = value
    for object_name, obj in (('shell', shell), ('s', shell.s)):
        for name in ('weights', 'normal', 'normal0', 'jac', 'inverse_metric', 'Cm', 'Cb'):
            value = getattr(obj, name, None)
            if isinstance(value, np.ndarray):
                arrays[object_name + '.' + name] = value
    return {k: dict(shape=list(v.shape), dtype=v.dtype.str, raw_sha256=raw(v)) for k, v in arrays.items()}


def array_file(out, name, value, owner, expected=None):
    value = np.ascontiguousarray(value)
    require(value.dtype == np.dtype('float64') and np.isfinite(value).all(), 'Nonfinite or non-binary64 matrix')
    meta = dict(owner, matrix=name, expected_original_raw=expected, actual_raw_sha256=raw(value),
                original_raw_verified=(expected is not None and raw(value) == expected))
    stream = BytesIO()
    np.savez_compressed(stream, metadata=np.array(encoded(meta).decode()), values=value)
    data = stream.getvalue()
    require(0 < len(data) < 5000000, 'Matrix exceeds the artifact member limit')
    with np.load(BytesIO(data), allow_pickle=False) as check:
        require(set(check.files) == {'metadata', 'values'} and json.loads(check['metadata'].item()) == plain(meta) and
                check['values'].dtype == value.dtype and check['values'].shape == value.shape and
                raw(check['values']) == raw(value), 'Different matrix round trip')
    member = 'original_natural_inputs/' + name + '.npz'
    write(out / member, data)
    return dict(member=member, bytes=len(data), sha256=digest(data), shape=list(value.shape),
                dtype=value.dtype.str, raw_sha256=raw(value), original_raw_verified=meta['original_raw_verified'])


def run(a, report):
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    require(0 < a.minutes <= 270, 'Invalid input-only time budget')
    request_data = a.plan.read_bytes()
    require(0 < len(request_data) < 100000 and digest(request_data) == a.plan_sha256, 'Different request bytes')
    p = json.loads(request_data)
    entry = [HERE.relative_to(BASE).as_posix(), digest(HERE.read_bytes())]
    request = [a.plan.resolve().relative_to(BASE).as_posix(), a.plan_sha256]
    require(p['schema'] == SCHEMA and p['entry'] == entry and p['case'] == CASE == os.environ['CASE'] and
            p['expected_raw'] == EXPECTED and set(p['sources']) == set(SOURCES) and
            all(p['sources'][k]['sha256'] == v for k, v in SOURCES.items()), 'Different registered input-only task')
    report.update(schema=SCHEMA, entry=entry, request=request,
        execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']), source_commit=os.environ['GITHUB_SHA'],
                       attempt=int(os.environ['GITHUB_RUN_ATTEMPT']), case=CASE),
        sources=p['sources'], stage='reading exact original inputs', arrays={}, recovered={},
        expected_raw=EXPECTED, new_material_source_integrations=0, new_equilibria=0,
        accepted_field_arrays_loaded=False, accepted_fields_evaluated=0,
        original_compressed_matrix_bytes_reconstructed=False, original_archive_reconstructed=False,
        complete_original_84_array_manifest=None, complete_original_84_array_identity_verified=False)
    flush = lambda: save(a.out / REPORT, report)
    flush()
    texts = {k: source_text(v) for k, v in p['sources'].items()}
    summary, frame, native_run, manifest, default = (json.loads(texts[k]) for k in
        ('summary627', 'frame639', 'native_run', 'manifest', 'default'))
    require(summary['producer_sha256'] == SOURCES['producer627'] and summary['stage'] == 'complete' and
            'resume' not in summary and summary['reference_arrays']['A']['raw_sha256'] == EXPECTED['A627'] and
            summary['reference_arrays']['H0']['raw_sha256'] == EXPECTED['H627'] and
            frame['owner']['parent_matrices']['H0'] == EXPECTED['H627'] and
            frame['owner']['parent_matrices']['A_sync'] == EXPECTED['A627'] and
            frame['arrays']['H0']['raw_sha256'] == EXPECTED['H639'] and
            frame['arrays']['A_sync']['raw_sha256'] == EXPECTED['A639'], 'Different historical natural matrix registration')
    require(default['frozen_model_manifest'] == p['sources']['manifest']['path'] and
            default['frozen_model_manifest_sha256'] == SOURCES['manifest'] and
            manifest['source_commit'] == '8107bf2058b0a19ba98825ade2fe11a7da122696' and
            manifest['source_fields_sha256'] == frame['owner']['geometry'], 'Different original frozen geometry')
    for name, expected in manifest['source_fields_sha256'].items():
        require(digest((a.cache / name).read_bytes()) == expected, 'Different original geometry ' + name)
    mat = ModuleType('_q151_H080_original_native_materializer')
    mat.__file__ = str(BASE / p['sources']['materializer']['path'])
    exec(compile(texts['materializer'], mat.__file__, 'exec'), mat.__dict__)
    require(mat.REQUEST == [p['sources']['materializer_plan']['path'], SOURCES['materializer_plan']],
            'Different preserved native materializer request')
    original = p['original_native_archive']
    require(original['archive_id'] == 15734418475 and original['archive_bytes'] == 1349631 and
            original['archive_sha256'] == '140c4179e40cb5fe302c5d13d83c0ef188565464f8fed9cc03d0196da730ce0c' and
            original['run_id'] == int(native_run['run_id']) == 46926975423 and
            original['source_commit'] == native_run['source_sha'] == manifest['source_commit'],
            'Different original native parameter archive')
    archive = a.grid_dir / 'original_native_sync_L2.zip'
    delivered = mat.materialize(original, archive, cache_dir=a.grid_dir / 'preserved_native',
                               receipt_path=a.out / 'H080_original_native_parameter_delivery.json')
    cycle_spec = native_run['outputs']['cycle.json']
    require(cycle_spec == p['original_cycle'], 'Different original native cycle member')
    with ZipFile(archive) as z:
        require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate original native member')
        info = z.getinfo('cycle.json')
        require(not info.is_dir() and not info.flag_bits & 1 and info.file_size == cycle_spec['bytes'],
                'Different original cycle size or kind')
        cycle_body = z.read(info)
    require(digest(cycle_body) == cycle_spec['sha256'], 'Different original native cycle bytes')
    cycle = json.loads(cycle_body)
    model = cycle['model_source_sha256']
    require(all(manifest['source_files_sha256'].get('scripts/' + k) == h for k, h in model.items()),
            'Different original native model sources')
    physical = argparse.Namespace(**cycle['parameters'])
    require((physical.h, physical.gap, physical.end, physical.K, physical.M, physical.nr, physical.nt,
             physical.contact_radial, physical.contact_angular, physical.penalty, physical.radius,
             physical.finger_stiffness, physical.gtol) ==
            (.8, 'compliant', 'sync', 12, 8, 16, 128, 48, 1536, 128., 10., 1., 2e-5),
            'Different original shell or fixture parameters')
    report['native_parameters'] = dict(parameters=cycle['parameters'], model=model, original_cycle=cycle_spec,
        rest_centers_mm=cycle['rest_centers_mm'], natural_projected_C_mm=cycle['natural_projected_C_mm'],
        delivery=delivered)
    report['historical_runtime'] = summary['actual_model_files']
    report['stage'] = 'constructing the original 627 natural input'
    flush()
    deadline = time.monotonic() + a.minutes * 60
    def guard():
        if time.monotonic() >= deadline:
            raise TimeoutError('Input-only natural-matrix budget exhausted; completed matrices are preserved')
    def alarm(signum, current_frame):
        raise TimeoutError('Input-only natural-matrix budget exhausted; completed matrices are preserved')
    previous_handler = signal.signal(signal.SIGALRM, alarm)
    signal.setitimer(signal.ITIMER_REAL, a.minutes * 60)
    owner = dict(schema=SCHEMA + '/array', entry=entry, request=request, execution=report['execution'],
                 sources=p['sources'], generated_by_this_run=True, historical_npz_identity_claimed=False)
    try:
        freeze_module = ModuleType('_q151_original_sync_freeze')
        freeze_module.__file__ = str(BASE / p['sources']['freeze']['path'])
        exec(compile(texts['freeze'], freeze_module.__file__, 'exec'), freeze_module.__dict__)
        before = [Path(n).stem for n in model if Path(n).stem in sys.modules]
        require(not before, 'Original model was imported before freezing')
        with tempfile.TemporaryDirectory(prefix='original-H080-sync-inputs-', dir=a.grid_dir) as tmp:
            frozen, upstream = freeze_module.freeze(Path(tmp), manifest)
            sys.path.insert(0, str(frozen.resolve()))
            try:
                from contact_cycle_4f20805d import FreeShell, Contact, Experiment
                from q151_geometry import Q151Geometry
                from q151_ritz import D
                scope = dict(np=np, inspect=inspect, os=os, Path=Path, sys=sys,
                             digest=lambda f: digest(Path(f).read_bytes()))
                hashes = {}
                definitions(texts['loaded_sources'], BASE / p['sources']['loaded_sources']['path'],
                            ('loaded_sources',), scope, hashes)
                runtime = scope['loaded_sources'](frozen, model, (FreeShell, Contact, Experiment, Q151Geometry), before)
                require(runtime['actual_files_match_signed'] and all(Path(v['loaded_file']).is_relative_to(frozen)
                        for v in runtime['files'].values()), 'Different loaded frozen model implementation')
                report.update(runtime=runtime, frozen_upstream=upstream, function_hashes=hashes,
                              dispatch={k: os.environ.get(k) for k in ('OPENBLAS_CORETYPE', 'NPY_DISABLE_CPU_FEATURES',
                                  'NPY_ENABLE_CPU_FEATURES', 'MKL_DEBUG_CPU_TYPE', 'BLIS_ARCH_TYPE', 'BLIS_NUM_THREADS')})
                flush()
                grid627 = Path(tmp) / 'grid627'
                grid627.mkdir()
                context = dict(a=SimpleNamespace(cache=a.cache, grid_dir=grid627), p=physical,
                    Q151Geometry=Q151Geometry, FreeShell=FreeShell, Contact=Contact, Experiment=Experiment)
                report['constructor627_sha256'] = original_block(texts['producer627'],
                    '        geo=Q151Geometry.from_cache(a.cache)', '        R=ex.Wrel',
                    BASE / p['sources']['producer627']['path'], context)
                sh, cp, ex = (context[k] for k in ('sh', 'cp', 'ex'))
                A627, H627 = context['A'], context['H']
                report['actual_627_inputs'] = inventory(sh)
                report['actual_627_grid'] = {k: raw(getattr(sh.grid, k)) for k in frame['owner']['old_grid']}
                report['generated_627_W_raw'] = raw(context['W'])
                report['generated_627_W_matches_historical'] = raw(context['W']) == summary['frame']['W_sha256']
                report['arrays']['H627'] = array_file(a.out, 'H627', H627, owner, EXPECTED['H627'])
                report['arrays']['A627'] = array_file(a.out, 'A627', A627, owner, EXPECTED['A627'])
                report['actual_627_observations'] = dict(natural_projected_C_mm=sh.natural_C,
                    rest_centers_mm=cp.rest_centers, shape=[sh.size, ex.W.shape[1]])
                flush()
                require(H627.shape == (627, 627) and A627.shape == (7, 627) and
                        raw(H627) == EXPECTED['H627'] and raw(A627) == EXPECTED['A627'],
                        'Rebuilt original 627 natural matrix or pose rows differ in raw identity')
                require(report['actual_627_grid'] == frame['owner']['old_grid'] and
                        np.allclose(cp.rest_centers, cycle['rest_centers_mm'], rtol=1e-10, atol=1e-9) and
                        np.isclose(sh.natural_C, cycle['natural_projected_C_mm'], rtol=1e-10, atol=1e-10),
                        'Different original native geometry or contact fixture')
                report['recovered'].update(H627=report['arrays']['H627'], A627=report['arrays']['A627'])
                report['stage'] = '627 original raw identities verified; constructing original twelve-column border'
                flush()
                guard()
                shared = dict(np=np, copy=copy)
                definitions(texts['shared'], BASE / p['sources']['shared']['path'],
                            ('TiledGeometry', 'shared_shell'), shared, hashes)
                phase = dict(np=np)
                from types import MethodType
                phase['MethodType'] = MethodType
                definitions(texts['phase'], BASE / p['sources']['phase']['path'],
                            ('physical_delta', 'native_delta', 'build'), phase, hashes)
                grid639 = Path(tmp) / 'grid639'
                grid639.mkdir()
                context = dict(a=SimpleNamespace(cache=a.cache, grid_dir=grid639),
                    Q151Geometry=Q151Geometry, FreeShell=FreeShell, TiledGeometry=shared['TiledGeometry'],
                    shared_shell=shared['shared_shell'], build=phase['build'], guard=guard,
                    F={'H0': H627}, check=require)
                report['constructor639_sha256'] = original_block(texts['producer639'],
                    '        geom=Q151Geometry.from_cache(a.cache);old=FreeShell(',
                    "        check((old.size,fine.size)==(627,639) and len(chart['appended_order'])==12,'Different retained material chart')",
                    BASE / p['sources']['producer639']['path'], context)
                old, fine, chart = (context[k] for k in ('old', 'fine', 'chart'))
                report['actual_639_old_grid'] = {k: raw(getattr(old.grid, k)) for k in frame['owner']['old_grid']}
                report['actual_phase_coefficients'] = {k: raw(fine.enrichment_coeff[k]) for k in chart['appended_order']}
                report['actual_639_inputs'] = inventory(fine)
                report['chart'] = chart
                flush()
                require(report['actual_639_old_grid'] == frame['owner']['old_grid'] and
                        report['actual_phase_coefficients'] == frame['owner']['new_chart'],
                        'Different original native grid or twelve phase coefficients')
                reference = dict(np=np, eigh=eigh, lstsq=lstsq, check=require, raw=raw)
                definitions(texts['reference'], BASE / p['sources']['reference']['path'],
                            ('phase_reference',), reference, hashes)
                guard()
                extended, checks = reference['phase_reference'](old, fine, H627, {})
                require(extended == {}, 'Unexpected allowed-frame construction')
                H639 = fine.reference_stiffness()
                top, low = (fine.frame(((fine.grid.d <= .1 * D) & (fine.grid.side == sgn))[:, None])
                            for sgn in (1, -1))
                A639 = np.vstack((top, low[-1]))
                report['natural_reference'] = checks
                report['arrays']['H639'] = array_file(a.out, 'H639', H639, owner, EXPECTED['H639'])
                report['arrays']['A639'] = array_file(a.out, 'A639', A639, owner, EXPECTED['A639'])
                report['reference_scope'] = dict(original_twelve_natural_actions=True,
                    original_two_reference_action_checks=True, allowed_frames_empty=True,
                    original_W_construction_executed=False, old_W_extraction_is_separate=True,
                    normalized_source_probes_reexecuted=False,
                    exact_signed_grid_and_phase_coefficients_verified=True)
                flush()
                require(H639.shape == (639, 639) and A639.shape == (7, 639) and
                        np.array_equal(H639[:627, :627], H627) and
                        raw(H639) == EXPECTED['H639'] and raw(A639) == EXPECTED['A639'],
                        'Rebuilt original 639 natural matrix or pose rows differ in raw identity')
                report['recovered'].update(H639=report['arrays']['H639'], A639=report['arrays']['A639'])
                report.update(stage='both original natural matrices and pose rows verified', complete=True,
                              original_four_raw_identities_verified=True)
                flush()
            finally:
                sys.path.remove(str(frozen.resolve()))
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous_handler)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'cache', 'grid-dir', 'out'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--minutes', type=float, default=20.)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    observed = {}
    try:
        run(args, observed)
    except Exception as error:
        observed.update(complete=False, stopped_type=type(error).__name__, stopped_message=str(error))
        save(args.out / REPORT, observed)
        save(args.out / STOP, dict(type=type(error).__name__, message=str(error),
             trace=traceback.format_exc()[-6000:], verified_matrices=observed.get('recovered', {}),
             new_equilibria=0, accepted_fields_evaluated=0))
        raise

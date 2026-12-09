"""Supply the original K12 controls needed by the verified free50 K32 reader.

The original K32 force endpoint and the subsequent physical operators are read
by the existing solver. The original 639-coordinate endpoint is historical.
"""
from contextlib import contextmanager
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H080-free50-measured-K32-parent-control-access-v1'
REPORT = 'H080_free50_measured_K32_reference_and_native_controls.json'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def local(ref):
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE), 'Different reference path')
    return path


def digest(data):
    return sha256(data).hexdigest()


def data(ref, frozen=None):
    path = local(ref)
    if path.is_file():
        body = path.read_bytes()
        if digest(body) == ref[1]:
            return body
    check(frozen is not None, 'Different registered input ' + ref[0])
    root = Path(subprocess.check_output(
        ['git', '-C', str(BASE), 'rev-parse', '--show-toplevel'], text=True).strip())
    command = ['git', '-C', str(root)]
    if subprocess.run(command + ['cat-file', '-e', frozen+'^{commit}'],
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
        subprocess.run(command + ['fetch', '--no-tags', '--no-write-fetch-head', '--depth=1',
                                  '--filter=blob:none', 'origin', frozen], check=True)
    # ref is the registered canonical path, even if the current working tree
    # uses a byte-preserving symlink or a historical locator.
    relative = (BASE / ref[0]).relative_to(root).as_posix()
    body = subprocess.check_output(command + ['show', frozen+':'+relative])
    check(len(body) < 100000 and digest(body) == ref[1], 'Different historical input '+ref[0])
    return body


def signed_module(ref):
    data(ref)
    mod = importlib.import_module(Path(ref[0]).stem)
    check(Path(mod.__file__).resolve() == local(ref), 'Different loaded reference module')
    return mod


def one(text, before, after):
    check(text.count(before) == 1, 'Different original K32 reference access point')
    return text.replace(before, after)


def document(ref, frozen=None):
    return json.loads(data(ref, frozen))


def capture(reg, capture_reg, folder, spec):
    fixture = document(spec['fixture'])
    check(reg == fixture['parent'] and capture_reg == fixture['geometry_capture'],
          'Different original fixture or captured geometry')
    owner = document([reg['receipt_path'], reg['receipt_sha256']])
    check(owner['run_id'] == str(reg['run']) and owner['source_sha'] == reg['source_sha'] and
          owner['case'] == reg['case'] and owner['solver_step'] == 'success' and
          owner['script_sha256'] == reg['producer_sha256'] and
          all(owner['outputs'][k]['sha256'] == h for k,h in reg['members'].items()),
          'Different historical 639-coordinate producer or original registered members')
    terminal = document(spec['terminal'], spec['frozen'])
    frame = document(spec['native_frame'], spec['frozen'])
    replay = document(spec['historical_replay'], spec['frozen'])
    prefix = 'fields/h080-fixed-free-10/'
    old_point = [reg['x_sha256'], reg['d_sha256']]
    check(reg['members']['frames.json'] == spec['native_frame'][1] and
          reg['members'][prefix+'terminal.json'] == spec['terminal'][1] and
          terminal['stage'] == 'complete' and terminal['final']['projected_inf'] <= 2.e-5 and
          terminal['spectrum_head']['classification'] == 'resolved_positive' and
          terminal['spectrum_sha256'] == reg['members'][prefix+'spectrum.json'] and
          terminal['endpoint_sha256'] == reg['members'][prefix+terminal['endpoint']] and
          [terminal['final'][k+'_sha256'] for k in ('x','d')] == old_point == [replay['x'], replay['d']] and
          replay['parent'] == reg['zip_sha256'] and replay['native_capture'] == capture_reg['members']['captured_native/capture.json'] and
          max(replay['upper_rows_relative']) < 2.e-10 and replay['upper_times_W_inf'] < 1.e-7,
          'Different historical endpoint registration or its measured native replay')
    check(all(owner['outputs'][prefix+v['path']]['sha256'] == v['npz_sha256']
              for v in terminal['gradient_arrays'].values()), 'Different historical force registration')
    reader = signed_module(spec['raw_reader'])
    run, packed = reader.archive(capture_reg, folder/'material')
    with packed as z:
        name = 'captured_native/capture.json'
        native = json.loads(reader.member(z, run, name))
        check(run['outputs'][name]['sha256'] == capture_reg['members'][name],
              'Different measured geometry capture')
        historical = frame['owner']
        donor = native['owner']
        check(donor['coordinates'] == historical['coordinates'] and
              donor['phase']['native_coefficients'] == historical['phase']['native_coefficients'] and
              native['enrichment_order'] == historical['phase']['retained']+historical['phase']['added'] and
              donor['source_geometry'] == historical['source_geometry'] == owner['source_fields_sha256'] ==
              run['source_fields_sha256'] == fixture['source_geometry'] and frame['source_check']['passed'],
              'Different physical geometry or normalized phase columns')
        arrays = {}
        for key, item in native['arrays'].items():
            path = item['path']
            value = reader.raw_arrays(z, run, path)['values']
            check(run['outputs'][path]['sha256'] == item['npz_sha256'] and
                  reader.raw(value) == item['raw_sha256'] and list(value.shape) == item['shape'],
                  'Different original captured array '+key)
            arrays[key] = value
    return dict(arrays=arrays, native=native, geometry=owner['source_fields_sha256'],
                capture_sha256=capture_reg['members'][name], old_point=old_point,
                original_frame=frame, historical_replay=replay)


def restricted_frame(p, F, registration, spec):
    import numpy as np
    reader = signed_module(spec['raw_reader'])
    expected = document(spec['K32_request'])
    check(registration == expected, 'Different parent of the K36 physical calculation')
    reference = expected['reference_field']
    A, W, H = F['A_free'], F['W_free'], F['H0']
    sizes = [639,843,1047,1251,1455,1659]
    check(A.shape == (6,1659) and W.shape == (1659,1653) and H.shape == (1659,1659),
          'Different measured K32 dimensions')
    # Relative restrictions were computed from the prior full A in each
    # chart. Restricting a matrix to a subset cannot increase its Frobenius norm.
    actual_A = A
    ids = np.arange(1659)
    old_w = p['original_frame']['files']['W_free']['raw_sha256']
    error = 0.
    evidence = []
    all_records = [document(ref, spec['frozen']) for ref in spec['radial_frames']]
    check(spec['radial_frames'][-1][1] == reference['members']['natural_radial_frame.json'] and
          all_records[-1]['A'] == reader.raw(A) and all_records[-1]['W'] == reader.raw(W) and
          all_records[-1]['H0'] == reader.raw(H), 'Different independent K32 source')
    for i in reversed(range(5)):
        fit = all_records[i]
        inc = fit['physical_inclusion']
        coarse, fine = sizes[i:i+2]
        check(inc['old_coordinates'] == coarse and inc['fine_coordinates'] == fine and
              inc['old_columns_retained_exact'] and inc['old_W_sha256'] == (all_records[i-1]['W'] if i else old_w)
              and inc['fine_W_sha256'] == fit['W'], 'Different nested source or allowed-column history')
        chart = signed_module(spec['coordinate_maps'][i])
        kept, added = chart.coordinate_map()
        check(kept.shape == (coarse,) and added.shape == (fine-coarse,) and
              np.array_equal(np.sort(np.r_[kept,added]), np.arange(fine)), 'Invalid original coordinate map')
        actual_A = actual_A[:,kept]
        ids = ids[kept]
        observed = float(inc['relative_A_restriction'])
        check(np.isfinite(observed) and 0 <= observed < 1.e-11, 'Different recorded control restriction')
        unit = np.finfo(float).eps
        tiny = np.finfo(float).tiny
        count = 6*fine
        rounding = (8*count+32)*unit
        r = np.nextafter(observed*(1.+rounding), np.inf)
        norm = float(np.linalg.norm(actual_A))
        # Aold occurs in the original denominator. Bound its norm with the
        # actual restricted norm and the accumulated difference. Account for
        # reduction and underflow even when the original observed ratio is 0.
        cap = (error+r*max(norm*(1.+rounding),tiny)+np.sqrt(count*tiny))/(1.-r)
        error = float(np.nextafter(cap*(1.+rounding), np.inf))
        evidence.append(dict(source=spec['radial_frames'][i], coordinate_map=spec['coordinate_maps'][i],
            dimensions=[coarse,fine], measured_relative_Frobenius=observed,
            restricted_norm_Frobenius=norm, accumulated_absolute_Frobenius=error))
    W0 = np.ascontiguousarray(W[ids,:633])
    H0 = np.ascontiguousarray(H[np.ix_(ids,ids)])
    fr = p['original_frame']['files']
    check(reader.raw(W0) == fr['W_free']['raw_sha256'] and reader.raw(H0) == fr['H0']['raw_sha256'] and
          not np.any(W[np.setdiff1d(np.arange(1659),ids),:633]),
          'Different original 633 allowed columns or natural matrix')
    p['frame'] = dict(W_free=W0,H0=H0)
    p['restriction'] = np.ascontiguousarray(actual_A)
    p['restriction_budget'] = error
    p['proof'] = dict(physical_parent=reference['receipt_sha256'], source_matrix=[reader.raw(A),reader.raw(W),reader.raw(H)],
        historical_frame=spec['native_frame'], original_A_registration=fr['A_free']['raw_sha256'],
        K32_to_native_rows=reader.raw(ids), true_native_W=reader.raw(W0), true_native_H0=reader.raw(H0),
        measured_restrictions=evidence, K32_restricted_A=reader.raw(p['restriction']),
        historical_endpoint=spec['terminal'], historical_sample=spec['historical_replay'],
        historical_x_d=p['old_point'], historical_x_d_arrays_read=False, historical_gradients_reread=False)


def measured_rows(a, p):
    import numpy as np
    V = p['restriction']
    norm = np.linalg.norm(a, axis=1)
    vnorm = np.linalg.norm(V, axis=1)
    check(a.shape == V.shape == (6,639) and np.all(np.isfinite(a)) and np.all(norm > 0),
          'Invalid measured native control rows')
    rounding = (8*a.shape[1]+32)*np.finfo(float).eps
    difference = np.linalg.norm(a-V, axis=1)
    # Subtraction gets an absolute allowance; norm, sum and denominator
    # reductions get their own upward/downward rounding allowance.
    arithmetic = 4*np.finfo(float).eps*(norm+vnorm) + np.sqrt(a.shape[1]*np.finfo(float).tiny)
    bound = ((difference+arithmetic)*(1.+rounding)+p['restriction_budget'])*(1.+rounding)/(norm*(1.-rounding))
    p['proof'].update(actual_native_control=signed_module(p['reader_ref']).raw(a),
        actual_row_norms=norm.tolist(), actual_row_difference_from_K32=difference.tolist(),
        arithmetic_allowance=arithmetic.tolist(), original_row_relative_upper_estimates=bound.tolist(),
        historical_A_array_read=False, historical_A_raw_matches_actual=(signed_module(p['reader_ref']).raw(a) ==
            p['original_frame']['files']['A_free']['raw_sha256']),
        estimate_scope='Finite-arithmetic control-row consistency budget in the original 2e-10 check')
    return bound


def measured_sample(p, shell, reg, spec, folder, request):
    original = signed_module(spec['phase_parent'])
    body = inspect.getsource(original.sample_check)
    body = one(body, "relative=np.linalg.norm(a-F['A_free'],axis=1)/np.linalg.norm(a,axis=1)",
                     "relative=measured_rows(a,p)")
    body = one(body, "x=raw(p['x']),d=raw(p['d']),upper_rows_relative=relative.tolist()",
                     "historical_x=p['old_point'][0],historical_d=p['old_point'][1],upper_rows_relative_estimate=relative.tolist()")
    env = dict(original.sample_check.__globals__, measured_rows=measured_rows)
    exec(compile(body, original.__file__+'::K32_measured_control_rows', 'exec'), env)
    p['reader_ref'] = spec['raw_reader']
    replay = env['sample_check'](p,shell,reg)
    check(replay['native_coordinate_hashes'] == p['historical_replay']['native_coordinate_hashes'],
          'Different actual native grid')
    proof = dict(schema=SCHEMA, registration=request, run_id=int(os.environ['GITHUB_RUN_ID']),
        source_commit=os.environ['GITHUB_SHA'], run_attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
        verified_reference=True, measured_sample=replay, **p['proof'])
    folder.mkdir(parents=True, exist_ok=True)
    tmp = (folder/REPORT).with_suffix('.writing')
    tmp.write_text(json.dumps(proof,allow_nan=False,indent=2)+'\n')
    tmp.replace(folder/REPORT)
    return replay


@contextmanager
def source_access(request, output):
    """Translate only the real f4a0 call that reads the signed f12ea function."""
    spec = document(request)
    check(spec['schema'] == SCHEMA, 'Different K32 reference registration')
    for key in ('K36_consumer','K32_solver','phase_parent','raw_reader','inclusion_map','relative_norm'):
        data(spec[key])
    original_source = inspect.getsource
    owner_path = local(spec['K32_solver'])
    consumer_path = local(spec['K36_consumer'])

    def replacement(fn):
        text = original_source(fn)
        if not (inspect.isfunction(fn) and fn.__name__ == 'execute' and
                Path(fn.__code__.co_filename).resolve() == owner_path):
            return text
        caller = sys._getframe(1)
        if not (caller.f_code.co_name == 'run' and Path(caller.f_code.co_filename).resolve() == consumer_path):
            return text
        parent_module = sys.modules.get(owner_path.stem)
        consumer_module = sys.modules.get(consumer_path.stem)
        check(parent_module is not None and parent_module.execute is fn and consumer_module is not None and
              caller.f_code is consumer_module.run.__code__, 'Different signed reference constructor caller')
        text = one(text, "    p=parent(q['parent'],q['geometry_capture'],a.grid_dir/'parent')",
                   "    from "+HERE.stem+" import take_capture, take_restriction, take_sample\n"
                   "    p=take_capture(q['parent'],q['geometry_capture'],a.grid_dir/'parent')")
        text = one(text, "        geom=Q151Geometry.from_cache(a.cache);native=install(a.cache,a.grid_dir/'captured-native',p,geom)",
                   "        take_restriction(p,F,registration)\n"
                   "        geom=Q151Geometry.from_cache(a.cache);native=install(a.cache,a.grid_dir/'captured-native',p,geom)")
        return one(text, "sample_check(p,native,q['parent'])", "take_sample(p,native,q['parent'])")

    this_module = sys.modules[__name__]
    check(this_module is sys.modules.get(HERE.stem), 'Different K32 input access module')
    with patch.object(this_module, 'take_capture', lambda r,c,f:capture(r,c,f,spec), create=True), \
         patch.object(this_module, 'take_restriction', lambda p,F,r:restricted_frame(p,F,r,spec), create=True), \
         patch.object(this_module, 'take_sample', lambda p,s,r:measured_sample(p,s,r,spec,output,request), create=True), \
         patch.object(inspect, 'getsource', replacement):
        yield


def check_receipt(proof, request, archive):
    """Read the measured input identity and its six local controls without quadrature."""
    import math
    spec = document(request)
    original = document(spec['native_frame'],spec['frozen'])
    terminal = document(spec['terminal'],spec['frozen'])
    reference = document(spec['K32_request'])['reference_field']
    last = document(spec['radial_frames'][-1],spec['frozen'])
    replay = proof['measured_sample']
    bounds = proof['original_row_relative_upper_estimates']
    check(proof['schema'] == SCHEMA and proof['registration'] == request and
          proof['run_id'] == archive['run_id'] and proof['source_commit'] == archive['source_commit'] and
          proof['run_attempt'] > 0 and archive['archive_name'].startswith(
              'q151-extension-%s-%s-'%(proof['run_id'],proof['run_attempt'])) and proof['verified_reference'] is True and
          proof['physical_parent'] == reference['receipt_sha256'] and proof['source_matrix'] == [last[k] for k in ('A','W','H0')] and
          proof['historical_frame'] == spec['native_frame'] and proof['original_A_registration'] == original['files']['A_free']['raw_sha256'] and
          [proof[k] for k in ('true_native_W','true_native_H0')] == [original['files'][k]['raw_sha256'] for k in ('W_free','H0')] and
          proof['historical_A_array_read'] is False and proof['historical_endpoint'] == spec['terminal'] and
          proof['historical_x_d'] == [terminal['final'][k+'_sha256'] for k in ('x','d')] and
          proof['historical_x_d_arrays_read'] is False and proof['historical_gradients_reread'] is False and
          proof['historical_sample'] == spec['historical_replay'] and
          [x['source'] for x in proof['measured_restrictions']] == spec['radial_frames'][::-1] and
          [x['coordinate_map'] for x in proof['measured_restrictions']] == spec['coordinate_maps'][::-1] and
          len(bounds) == 6 and all(math.isfinite(v) and 0 <= v < 2.e-10 for v in bounds) and
          replay['upper_rows_relative_estimate'] == bounds and 0 <= replay['upper_times_W_inf'] < 1.e-7 and
          [replay['historical_x'],replay['historical_d']] == proof['historical_x_d'] and
          replay['shell_size'] == 639 and replay['allowed'] == 633 and len(replay['independent_native_jet_samples']) == 4,
          'Different completed native-reference source, producer or measured control result')

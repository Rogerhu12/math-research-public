"""Compare the 644- and 650-coordinate fixed return at 105 degrees on identical material and face rules."""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
from shutil import copyfile
import sys
import traceback
from unittest.mock import patch
from zipfile import ZipFile


HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
CASE = 'H040-return105-644-coordinates-on-six-positive-material-windows'
ORIGIN = 'H040_return105_644_positive_material_origin.json'
INITIAL = 'H040_return105_644_four_sources_and_faces_at_the_original_point.json'
COMPARISON = 'H040_return105_644_and_650_on_the_same_six_windows.json'
STOP = 'H040_return105_644_positive_material_stop.json'
PEAKS = ('middle_max_abs_strain', 'exterior_max_abs_strain', 'interior_max_abs_strain')
SCALARS = ('membrane_J', 'bending_J', 'shell_J', 'contact_J', 'finger_J',
           'total_potential_J', 'amplitude_ratio', 'upper_drive_torque_Nm',
           'lower_drive_torque_Nm', 'drive_torque_Nm')


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text(json.dumps(value, allow_nan=False, separators=(',', ':')) + '\n')
    tmp.replace(path)


def path_for(ref):
    name, expected = ref
    p = (BASE / name).resolve()
    check(p.is_relative_to(BASE) and digest(p) == expected, 'Changed signed input ' + name)
    return p


def module(ref):
    p = path_for(ref)
    m = importlib.import_module(p.stem)
    check(Path(m.__file__).resolve() == p, 'Different imported source ' + ref[0])
    return m


def signed(ref):
    return json.loads(path_for(ref).read_bytes())


def source_copy(path, target, arc):
    check(path.is_file() and path.stat().st_size == arc['archive_bytes'] and
          digest(path) == arc['archive_sha256'], 'Different whole source archive')
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        check(target.is_file() and digest(target) == arc['archive_sha256'], 'Different archive already at consumer')
    else:
        tmp = target.with_name(target.name + '.tmp')
        copyfile(path, tmp)
        check(digest(tmp) == arc['archive_sha256'], 'Different copied archive')
        tmp.replace(target)


def supply_archives(a, p, physical, child, pad):
    originals = signed(p['curvature_request'])
    prior = signed(originals['parent_plan'])
    sources = [(originals['archive'], child.grid_dir / 'accepted_644.zip'),
               (prior['archive'], child.grid_dir / 'retained_frame_644' / 'measured_638.zip')]
    check([v['archive_id'] for v, _ in sources] == [15992318704, 15986889742], 'Different space ancestry')
    for arc, target in sources:
        out = a.out / 'original_archives' / (str(arc['archive_id']) + '.zip')
        out.parent.mkdir(parents=True, exist_ok=True)
        if not out.is_file():
            tmp = a.grid_dir / (str(arc['archive_id']) + '.zip')
            physical.download(arc, tmp)
            source_copy(tmp, out, arc)
        source_copy(out, target, arc)
    work = a.grid_dir / 'fine_pad_archive_cache'
    work.mkdir(parents=True, exist_ok=True)
    prepared = pad.prepare(work)
    check(prepared['source'] == pad.PRESERVED and
          digest(work / prepared['filename']) == prepared['archive']['archive_sha256'],
          'Different prepared fine-pad archive')
    return pad.install(a.grid_dir, work)


def restore(a, physical, plan_ref):
    if a.resume is None:
        check(a.resume_sha256 is None, 'Missing registered restart')
        return
    check(a.resume_sha256 and digest(a.resume) == a.resume_sha256, 'Different restart registration')
    r = json.loads(a.resume.read_bytes())
    check(r['plan'] == plan_ref and r['entry'] == [HERE.relative_to(BASE).as_posix(), digest(HERE)],
          'Different original search or plan in continuation')
    arc = r['archive']
    packed = a.grid_dir / 'previous_positive_search.zip'
    physical.download(arc, packed)
    check(packed.stat().st_size == arc['archive_bytes'] and digest(packed) == arc['archive_sha256'],
          'Different continuation archive')
    with ZipFile(packed) as z:
        names = z.namelist()
        check(len(names) == len(set(names)), 'Duplicate continuation members')
        owner = json.loads(z.read(ORIGIN))
        check(owner['plan'] == plan_ref and owner['entry'] == r['entry'] and
              owner['case'] == CASE and owner['execution']['run'] == str(arc['run_id']) and
              owner['execution']['source'] == arc['source_commit'], 'Different saved producer')
        for name in names:
            parts = Path(name).parts
            check(parts and not Path(name).is_absolute() and '..' not in parts, 'Invalid restart path')
            keep = (name in {INITIAL, 'accepted_material_field.npz', 'positive_source_trials.jsonl'} or
                    (parts[0] in {'material_fields', 'positive_search_directions'} and
                     Path(name).suffix in {'.json', '.npz'}) or
                    name in {'original_archives/15992318704.zip', 'original_archives/15986889742.zip'})
            if keep:
                dst = a.out / name
                data = z.read(name)
                dst.parent.mkdir(parents=True, exist_ok=True)
                if dst.exists():
                    check(dst.read_bytes() == data, 'Conflicting saved state ' + name)
                else:
                    dst.write_bytes(data)


def compare_fields(coarse, fine, compare):
    material = {}
    for order in (3, 5):
        tag = 'g%dt1024' % order
        for n in ('4', '8'):
            low = coarse['rules'][tag]['orders'][n]['actual']
            high = fine['rules'][tag]['orders'][n]['actual']
            check(low['x_sha256'] == coarse['x'] and high['x_sha256'] == fine['x'] and
                  low['d_sha256'] == high['d_sha256'] == fine['d'] == coarse['d'],
                  'Different held point in quadrature comparison')
            row = {k: compare(low[k], high[k], near_zero=k.endswith('_Nm')) for k in SCALARS}
            row['finger_N'] = [compare(l, h) for l, h in zip(low['finger_N'], high['finger_N'], strict=True)]
            material[tag + '_rect' + n] = row
    face = {grid: {k: compare(coarse['faces'][grid]['envelope'][k], fine['faces'][grid]['envelope'][k])
                   for k in PEAKS} for grid in ('48x512', '48x1024')}
    return dict(material=material, surface_peaks=face,
                both_grids_within_two_percent=all(v['within_two_percent'] for d in face.values() for v in d.values()))


def numerical_solver(physical, p, fine):
    import numpy as np
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    from contact_F15_held_face_peaks_4f20805d import read_level, envelope

    def report(a, ctrl, guard, origin, x, d, primary, lower, name, stage, faces=None):
        if faces is None:
            stats = ctrl.cp.value(x, ctrl.theta, d, ctrl.p.penalty)[-1]
            faces = {}
            for nr, nt in p['face_grids']:
                guard()
                row = read_level(ctrl.shell, [('loaded', origin['index'], stats, x, d)], nr, nt)[0]
                faces['%dx%d' % (nr, nt)] = dict(envelope=envelope(row), coordinates=row['extrema'])
        def four(data):
            return {n: dict(actual=r['actual'], stationary=bool(r['allowed']), arrays=r['arrays'])
                    for n, r in data['orders'].items()}
        rules = dict(g5t1024=dict(orders=four(primary)), g3t1024=dict(orders=four(lower)))
        stationary = all(v['stationary'] for rule in rules.values() for v in rule['orders'].values())
        low = dict(stage=stage, x=physical.raw(x), d=physical.raw(d), operator=ctrl.operator_identity,
                   spaces=[644,650], physical_sizes=[651,657], rules=rules, faces=faces,
                   all_four_stationary=stationary, fine_field=fine['x'])
        comparison = compare_fields(low, fine, compare)
        low['comparison'] = comparison
        low['stationary_space_comparison_available'] = stationary
        save(a.out / name, low)
        return low

    def saved_direction(a, ctrl, i, x, d, matrix, g, radius, direction):
        folder = a.out / 'positive_search_directions' / ('%04d' % i)
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / 'direction.npz'
        owner = dict(plan=a.plan_sha256, operator=ctrl.operator_identity, W=physical.raw(ctrl.W),
                     x=physical.raw(x), d=physical.raw(d), i=i, g=physical.raw(g), radius=radius,
                     source='g5t1024_rect8')
        if not path.exists():
            delta, shift = direction(matrix, g, radius)
            slope = float(delta @ g)
            check(delta.shape == (644,) and np.isfinite(delta).all() and np.isfinite(shift) and
                  np.isfinite(slope) and slope < 0, 'Invalid original positive-source direction')
            data = dict(delta=delta, gradient=g, shift=np.asarray(shift), slope=np.asarray(slope),
                        matrix_sha256=np.frombuffer(bytes.fromhex(physical.raw(matrix)), dtype=np.uint8))
            meta = dict(owner=owner, payload={k: physical.raw(v) for k, v in data.items()})
            tmp = path.with_suffix('.tmp')
            with tmp.open('wb') as handle:
                np.savez(handle, metadata=np.array(json.dumps(meta)), **data)
            tmp.replace(path)
        with np.load(path, allow_pickle=False) as f:
            m = json.loads(f['metadata'].item())
            arrays = {k: f[k].copy() for k in f.files if k != 'metadata'}
        check(m == dict(owner=owner, payload={k: physical.raw(v) for k,v in arrays.items()}) and
              set(arrays) == {'delta','gradient','shift','slope','matrix_sha256'} and
              physical.raw(arrays['gradient']) == physical.raw(g) and arrays['delta'].shape == (644,) and
              np.isfinite(arrays['delta']).all() and float(arrays['slope']) < 0,
              'Different saved positive-source direction')
        return arrays['delta'], float(arrays['shift']), float(arrays['slope'])

    def trial_point(a, ctrl, i, j, x, d, alpha, delta):
        folder = a.out / 'positive_search_directions' / ('%04d' % i)
        path = folder / ('trial_%02d.npz' % j)
        owner = dict(direction=digest(folder / 'direction.npz'), alpha=alpha, i=i, j=j,
                     x=physical.raw(x), d=physical.raw(d))
        if not path.exists():
            xx, dd = ctrl.trial(x,d,alpha*delta)
            payload = [physical.raw(xx), physical.raw(dd)]
            tmp = path.with_suffix('.tmp')
            with tmp.open('wb') as handle:
                np.savez(handle, metadata=np.array(json.dumps(dict(owner=owner,payload=payload))), x=xx, d=dd)
            tmp.replace(path)
        with np.load(path, allow_pickle=False) as f:
            m, xx, dd = json.loads(f['metadata'].item()), f['x'].copy(), f['d'].copy()
        check(m == dict(owner=owner, payload=[physical.raw(xx), physical.raw(dd)]) and
              xx.shape == (651,) and dd.shape == (2,) and not dd.any(), 'Different original material trial')
        return xx, dd

    body = inspect.getsource(physical.after)
    first = "                if raw(x)==raw(x0) and order==5:"
    last = "                else:radial(folder,ctrl,x,d,rule,origin)"
    check(body.count(first) == body.count(last) == 1, 'Different historical uniform source binding')
    old_bind = body[body.index(first):body.index(last) + len(last)]
    edits = [
        (old_bind, "                radial(folder,ctrl,x,d,rule,origin)"),
        ("    if p['correct']:", """    if not (a.out/INITIAL).is_file():
        check(raw(x)==raw(x0) and raw(d)==raw(d0) and not result['accepted_updates'],'Missing initial same-point measurement')
        initial_lower,_=measure(x,d,3)
        report(a,ctrl,guard,origin,x,d,data,initial_lower,INITIAL,'original 644 point')
    if p['correct']:"""),
        ("            delta,shift=direction(hc,v[1],radius)\n            slope=float(delta@v[1])",
         "            delta,shift,slope=saved_direction(a,ctrl,it,x,d,hc,v[1],radius,direction)"),
        ("                nx,nd=ctrl.trial(x,d,alpha*delta)",
         "                nx,nd=trial_point(a,ctrl,it,j,x,d,alpha,delta)"),
        ("    if ctrl.allowed(v[2]):\n        stats=ctrl.cp.value", """    if raw(x)==raw(x0) and raw(d)==raw(d0):
        first_observation=json.loads((a.out/INITIAL).read_bytes())
        check((first_observation['x'],first_observation['d'])==(raw(x),raw(d)), 'Different initial face observation')
        result['faces']=first_observation['faces']
    elif ctrl.allowed(v[2]):
        stats=ctrl.cp.value"""),
        ("    save(output,result)\n    return result",
         "    save(output,result)\n    return result,x,d,data,lower"),
    ]
    for old, new in edits:
        check(body.count(old) == 1, 'Different registered positive material corrector')
        body = body.replace(old, new)
    scope = dict(physical.after.__globals__, saved_direction=saved_direction, trial_point=trial_point,
                 report=report, INITIAL=INITIAL)
    exec(compile(body, str(HERE) + '::original_positive_corrector', 'exec'), scope)
    return scope['after'], report

def run(a):
    plan_ref = [a.plan.resolve().relative_to(BASE).as_posix(), a.plan_sha256]
    cfg = signed(plan_ref)
    self_ref = [HERE.relative_to(BASE).as_posix(), digest(HERE)]
    check(cfg['entry'] == self_ref and cfg['case'] == os.environ['CASE'] == CASE and
          (a.minutes, a.tile_rings, a.kernel_cache_mib) == (270., 4, 0.), 'Different numerical job')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    physical = module(cfg['positive_corrector'])
    panel = module(cfg['integration'])
    check(physical.panels is panel, 'Different positive material quadrature module')
    restore(a, physical, plan_ref)
    mark = dict(entry=self_ref, plan=plan_ref, case=CASE,
                execution=dict(run=os.environ['GITHUB_RUN_ID'], attempt=os.environ['GITHUB_RUN_ATTEMPT'],
                               source=os.environ['GITHUB_SHA']),
                original_archives=[15992318704,15986889742], dimensions=[651,644])
    save(a.out / ORIGIN, mark)
    native = module(cfg['native_cycle'])
    frame = module(cfg['frame_access'])
    pad = module(cfg['fine_pad_access'])
    check(frame.native is native, 'Different fixed-frame native access')
    common = signed(cfg['positive_plan'])
    old = signed(cfg['curvature_request'])
    seed = signed(old['receipt'])
    latest = signed(cfg['frame_request'])
    actual = json.loads(native.exact_git_member(cfg['fine_actual'])[0])
    fine = actual['current']
    check(actual['accepted_steps_count'] == 79 and actual['source_read_complete'] and
          actual['physical_archive'] == actual['read_archive'] and
          actual['physical_archive']['archive_id'] == 16437720816 and
          fine['x'] == cfg['fine_x'] and fine['d'] == seed['d_sha256'] and
          all(fine['rules'][t]['orders'][n]['stationary'] for t in ('g5t1024','g3t1024') for n in ('4','8')) and
          all(set(PEAKS) <= fine['faces'][g]['envelope'].keys() for g in ('48x512','48x1024')),
          'Different accepted 650-coordinate material and face reference')
    check(old['archive']['archive_id'] == 15992318704 and seed['source_rule'] == 'g5t512' and
          seed['allowed_dimensions'] == [638,644] and seed['physical_dimensions'] == [645,651] and
          common['case'] == 'fixed_sync105' and common['fixture'] == [.4,'fixed','sync',123] and
          common['angular_background'] == 1024 and common['face_grids'] == [[48,512],[48,1024]] and
          common['panel_kernel_sha256'] == cfg['integration'][1] and
          common['W_shape'] == [657,650] and common['A_shape'] == [7,657] and
          actual['original_x'] == common['x'] and actual['original_endpoint'] == common['endpoint'] and
          latest['native_access'] == cfg['native_cycle'] and latest['frame_reader'] == cfg['frame_access'] and
          latest['preserved_input']['archive']['archive_id'] == 16331937437,
          'Different source fixture, positive integration or original frame')
    sites = common['sites']
    check([s['label'] for s in sites] == ['plus_pad','minus_pad','exterior_surface','interior_surface',
          'exterior_principal_curvature','interior_principal_curvature'], 'Different six integration windows')
    settings = dict(case=CASE, W_shape=[651,644], A_shape=[7,651], operator=seed['operator'],
                    endpoint=seed['endpoint'], x=seed['x_sha256'], d=seed['d_sha256'], sites=sites[:4],
                    fixture=common['fixture'], angular_background=1024, face_grids=common['face_grids'], correct=True)
    child = copy(a)
    child.plan, child.plan_sha256 = path_for(cfg['curvature_request']), cfg['curvature_request'][1]
    child.grid_dir = a.grid_dir / 'original_frames' / 'material_source_replay'
    child.out = a.grid_dir / 'original_644_constructor'
    child.resume = child.resume_sha256 = None
    child.grid_dir.mkdir(parents=True, exist_ok=True)
    child.out.mkdir(parents=True, exist_ok=True)
    supply_archives(a, cfg, physical, child, pad)
    active = {}
    class Measured(Exception):
        pass

    def remember(folder, ctrl, x, d, row, build):
        check(not active and ctrl.W.shape == (651,644) and
              (physical.raw(x), physical.raw(d), row) ==
              (seed['x_sha256'], seed['d_sha256'], seed['current_response']),
              'Different retained source before the 644-coordinate handoff')
        active.update(ctrl=ctrl, build=build)

    def measure(unused_args, registered, state, ctrl, rule, contract, guard, bare_contact):
        t, ptr, x, d, arrays = state
        check(registered == old and active['ctrl'] is ctrl and contract == ptr['model_contract'] and
              ctrl.operator_identity == t['operator'] == seed['operator'] and
              t['final'] == seed['current_response'] and rule.stream.foot.patches == settings['sites'] and
              [physical.raw(v) for v in (ctrl.A, ctrl.W, ctrl.shell._reference)] ==
              [contract[k] for k in ('A','W','H0')] and not ctrl.soft and ctrl.p.penalty == 256.,
              'Different true retained 644 operator, field, contact or physical supports')
        adapted = physical.replace(panel.integrate, 'stream.foot.patches==sites',
                                   '(stream.foot.patches==physical_sites and sites==integration_sites)',
                                   physical_sites=settings['sites'], integration_sites=sites)
        def six_on_four(directory, control, source, xx, dd, uniform, gradient, physical_sites, limit):
            check(control is ctrl and physical_sites == settings['sites'] and
                  source.stream.foot.patches == sites[:4], 'Different four original displacement supports')
            return adapted(directory, control, source, xx, dd, uniform, gradient, sites, limit)
        solver, report = numerical_solver(physical, settings, fine)
        with patch.object(panel, 'integrate', six_on_four):
            result, xx, dd, primary, lower = solver(a,settings,ctrl,active['build'],x,d,t['final'],
                                                    arrays['shell_gradient'],t['origin'],contract,guard,{})
        init = json.loads((a.out/INITIAL).read_bytes())
        check((init['x'],init['d'],init['fine_field']) == (settings['x'],settings['d'],fine['x']),
              'Different saved same-point comparison')
        faces = result.get('faces')
        if faces is None and physical.raw(xx) == init['x'] and physical.raw(dd) == init['d']:
            faces = init['faces']
        final = report(a,ctrl,guard,t['origin'],xx,dd,primary,lower,COMPARISON,
                       'current corrected 644 point' if result['accepted_updates'] else 'original 644 point',faces)
        final['number_of_accepted_updates'] = len(result['accepted_updates'])
        final['original_corrector_step_stop'] = result.get('step_stop')
        final['fine_source'] = cfg['fine_actual']
        final['coarse_source'] = old['archive']
        final['quadrature_registration'] = cfg['positive_plan']
        final['initial_comparison'] = [INITIAL,digest(a.out/INITIAL)]
        save(a.out / COMPARISON, final)
        raise Measured

    try:
        with native.original_cycle_access(a.out), frame.installed(a.out,latest['preserved_input']):
            owner = module(cfg['curvature_source'])
            with patch.object(owner, 'same_field_sources', remember), patch.object(owner, 'next_space', measure):
                owner.run(child)
    except Measured:
        return 0
    raise ValueError('Original signed 644 field was not reached')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for arg in ('plan','cache','grid-dir','out'):
        cli.add_argument('--' + arg, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    cli.add_argument('--minutes', type=float, default=270.)
    cli.add_argument('--tile-rings', type=int, default=4)
    cli.add_argument('--kernel-cache-mib', type=float, default=0.)
    cli.add_argument('--resume', type=Path)
    cli.add_argument('--resume-sha256')
    args = cli.parse_args()
    try:
        sys.exit(run(args))
    except Exception as exc:
        save(args.out/STOP, dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise

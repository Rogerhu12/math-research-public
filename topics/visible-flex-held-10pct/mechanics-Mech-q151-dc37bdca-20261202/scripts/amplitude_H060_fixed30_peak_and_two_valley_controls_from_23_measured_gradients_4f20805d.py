"""Continue the peak and the two sides of the measured H.6, 30-degree energy minimum."""
from copy import copy
from hashlib import sha256
import inspect
import json
from pathlib import Path, PurePosixPath
import time
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np

import amplitude_H060_fixed30_from_original_K17_to_K57_transfer_and_measured_reference_4f20805d as previous

original = previous.original
parent, radial, require = previous.parent, previous.radial, previous.require
WINDOWS = (11, 13, 0)


def registered_document(a, record):
    path = a.base / record['path']
    raw = path.read_bytes() if path.is_file() else b''
    if len(raw) != record['bytes'] or sha256(raw).hexdigest() != record['sha256']:
        raw = previous.git_member(a.base, record['ref'], record['path'])
    require(len(raw) == record['bytes'] and sha256(raw).hexdigest() == record['sha256'],
            'Different original signed document: ' + record['path'])
    return json.loads(raw)


def copy_member(z, name, target, record):
    relative = PurePosixPath(name)
    require(not relative.is_absolute() and '..' not in relative.parts
            and z.getinfo(name).file_size == record['bytes'], 'Invalid archive field ' + name)
    path = target.joinpath(*relative.parts)
    path.parent.mkdir(parents=True, exist_ok=True)
    digest = sha256()
    with z.open(name) as src, path.open('wb') as dst:
        while block := src.read(1024 * 1024):
            dst.write(block)
            digest.update(block)
    require(digest.hexdigest() == record['sha256'], 'Different archived member ' + name)


def recover(a, p, tmp, measured):
    manifest = registered_document(a, p['manifest'])
    archive = p['archive']
    require(measured['archive'] == archive and manifest['source_sha'] == archive['source_commit']
            and str(manifest['run_id']) == str(archive['run_id']) and manifest['script_sha256'] == p['previous_entry'][1]
            and manifest['job']['script'] == Path(p['previous_entry'][0]).name
            and p['previous_plan'][1] in manifest['job']['args'], 'Different original numerical job')
    physical = measured['source_contract']
    outputs = manifest['outputs']
    pack = tmp / 'original_23_measured_material_sources.zip'
    parent.archive_download(archive, pack)
    try:
        with ZipFile(pack) as z:
            names = z.namelist()
            require(len(names) == len(set(names)), 'Ambiguous original archive member')
            for name, record in outputs.items():
                parts = PurePosixPath(name).parts
                if parts[0] == 'fields' and parts[1] not in ('i00','i11','i13'):
                    continue
                if parts[0] in ('incomplete.json', 'source_short_krylov.json', 'source_trial_energy_read.json',
                                'H060_30_full_fixed_curve_adjacent_material.json', 'mapped_samples.json'):
                    continue
                copy_member(z, name, a.out, record)
    finally:
        pack.unlink(missing_ok=True)
    identity = json.loads((a.out / 'curve_identity.json').read_bytes())
    require(identity['contract'] == physical and identity['inputs']['plan'] == p['previous_plan'][1]
            and len(identity['inputs']['original_fields']) == 23, 'Different original fixed-control space')
    for tag, count in [('G3',328),('G5',556)]:
        folder = a.out / 'embedded_sources'
        receipt = json.loads((folder / (tag + '_received.json')).read_bytes())
        require(receipt['completed_blocks'] == count and len(receipt['field_records']) == 23
                and receipt['source_npz_sha256'] == outputs['embedded_sources/' + tag + '.npz']['sha256'],
                'Incomplete measured shared source ' + tag)
        with np.load(folder / (tag + '.npz'), allow_pickle=False) as data:
            require(int(data['done']) == count and str(data['contract']) == receipt['contract'],
                    'Different shared integration owner')
    for i in (11, 13):
        folder = a.out / 'fields' / ('i%02d' % i)
        last = measured['targeted_peak_and_valley_controls'][str(i)]['last_correction']
        progress = json.loads((folder / 'progress.json').read_bytes())
        cache = json.loads((folder / 'corrector_resume_cache.json').read_bytes())
        require(progress['field'] == last['field'] and progress['history'][-1]['iteration'] == 80
                and cache['iteration'] == 80 and cache['owner']['physical_state_sha256'] == last['field']['x_sha256']
                and cache['array'] == last['numerical_source_cache'] and cache['has_BFGS_inverse']
                and cache['array']['sha256'] == outputs['fields/i%02d/corrector_resume_cache.npz'%i]['sha256'],
                'Different saved field, gradient or inverse at i' + str(i))
    return physical


def translated(function, changes, **bindings):
    source = inspect.getsource(function)
    for before, after in changes:
        require(source.count(before) == 1, 'Changed registered function ' + function.__name__)
        source = source.replace(before, after)
    env = dict(function.__globals__, **bindings)
    exec(compile(source, function.__code__.co_filename+'::fixed_peak_and_valley_window','exec'), env)
    return env[function.__name__]


def search(a):
    solver = original.krylov
    longer_cg = translated(solver.krylov, [
        ('for j in range(3):', 'for j in range(24):'),
        ('if j==2 or relative<=.25:', 'if j==23 or relative<=.25:')])
    # Only a full step already accepted by the original physical line search changes
    # the next direction choice. Positive curvature, residual stopping and fallback are original.
    old = 'slow=len(previous)>=2 and max(previous[-2:])<=.125'
    new = """recent = [row for row in rec['history'][-4:] if 'accepted_step' in row]
        previous_full_cg = bool(recent and recent[-1].get('accepted_direction') == 'G3-short-PCG'
                                and recent[-1]['accepted_step'] == 1.)
        slow=(len(previous)>=2 and max(previous[-2:])<=.125) or previous_full_cg"""
    adapt = translated(solver.adapter, [
        (old, new),
        ('ordinary BFGS or up to three current-source preconditioned-CG actions',
         'ordinary BFGS or up to 24 current-source preconditioned-CG actions')
    ], krylov=longer_cg, __file__=__file__)
    return adapt(a)


def budgeted_point(corrected, original_deadline):
    solve = original.real_fixed_point(corrected)
    upcoming = set(WINDOWS)

    def point(a, folder, idx, *args):
        upcoming.discard(idx)
        # Preserve one share for each outstanding engineering control. At the last
        # point all remaining time belongs to its own actual source iterations.
        start = time.monotonic()
        a.deadline = start + max(0., original_deadline - start) / (len(upcoming) + 1)
        try:
            return solve(a, folder, idx, *args)
        finally:
            a.deadline = original_deadline
    return point


def run(args, p, tmp):
    require(list(WINDOWS) == p['selected_controls'] and
            radial.sha(Path(previous.__file__)) == p['previous_entry'][1],
            'Different measured fixed-amplitude continuation')
    original_request = json.loads(parent.bound(args, p['previous_plan']).read_bytes())
    physical_plan = json.loads(parent.bound(args, original_request['physical_plan']).read_bytes())
    require(all(radial.sha(args.base / name) == digest for name, digest in original_request['operators'].items())
            and physical_plan['h_mm'] == .6 and physical_plan['degree'] == 30,
            'Different original shell or transfer operators')
    measured = registered_document(args, p['measured'])
    physical = recover(args, p, tmp, measured)
    a = copy(args)
    a.execution_request_sha = args.plan_sha
    a.plan_sha = p['previous_plan'][1]
    a.plan = a.base / p['previous_plan'][0]
    proxy = SimpleNamespace(**vars(parent))
    proxy.original_fields = lambda aa, pp, tt: previous.corrected_fields(aa, pp, tt, original_request)

    def restore(aa, contract, tt, identity):
        saved = json.loads((aa.out / 'curve_identity.json').read_bytes())['inputs']
        different = {}
        for key in sorted(set(saved) | set(identity)):
            old = original.nested.signature({'value': saved.get(key)})
            live = original.nested.signature({'value': identity.get(key)})
            if live != old:
                different[key] = dict(original=old, current=live)
        if contract != physical or different:
            radial.save(aa.out / 'selected_window_source_mismatch.json',
                        dict(original_contract=physical, current_contract=contract, changed_components=different))
            raise ValueError('Different joined fixed-amplitude material or force-bank owner')
        if aa.resume:
            later = copy(aa)
            later.plan_sha = aa.execution_request_sha
            previous.bind(original.resume, __file__=__file__)(later, contract, tt)

    adapted = translated(original.run, [
        ("tuple(p['priority'])==PRIORITY and set(PRIORITY)==set(parent.TARGETS)",
         "tuple(p['priority'])==original_priority and set(PRIORITY)<=set(parent.TARGETS)"),
        ('resume(a,contract,tmp)', 'resume(a,contract,tmp,identity)'),
        ('for i in parent.TARGETS:\n', 'for i in PRIORITY:\n'),
        ('input_count=25,new_controls=list(parent.TARGETS)', 'input_count=25,source_controls=list(parent.TARGETS),new_controls=list(PRIORITY)'),
        ('execution_parameter_sha256=a.plan_sha', 'execution_parameter_sha256=a.execution_request_sha')
    ], parent=proxy, PRIORITY=WINDOWS, original_priority=original.PRIORITY, resume=restore,
       krylov=SimpleNamespace(adapter=search), real_fixed_point=lambda corrected: budgeted_point(corrected,a.deadline),
       __file__=__file__)
    return adapted(a, physical_plan, tmp)


if __name__ == '__main__':
    previous.bind(original.joint.main, run=run)()

"""Continue free50 with recent positive total-gradient proposals for new directions.

Old saved directions, trials, material cursors, accepted shell secants and all
physical acceptance tests retain their original implementations and identities.
"""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
from types import MethodType
from unittest.mock import patch

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
LEGACY = ['scripts/contact_H080_fixed_free50_restart_the_scaled_total_gradient_search_at_accepted_step_17_4f20805d.py',
          '4158c88fd465d6c77c02266737caf363ea918d09cb9d5cba5b0800c3d958c6fb']
HELPER = ["scripts/propose_H080_fixed_free50_from_recent_positive_total_gradient_pairs_4f20805d.py","9261e062b93a0111a7056c0b0bba46b45a457f9335033b28716d0e1a4ff91da9"]
POLICY = ["parameters/contact_H080_fixed_free50_recent_positive_total_gradient_policy_4f20805d.json","47a8986aa19a3ac5f81b1e20d31914af5dfc82f7bfeb7fba54b36f2fda72c395"]
CORE = ['scripts/contact_fixed_free_positive_material_steps_from_measured_projected_residual_secants_4f20805d.py',
        '07b6eb000596955cbe75b01ab166043334eeaad6378658a3aa90cf79e369fdb0']
PRIOR = ['scripts/contact_continue_three_held_fields_from_their_measured_positive_material_trials_4f20805d.py',
         'aa4f764c518614bbf3b23dcd74af9ef8f0bf8e84a4f1e69c88514c69908e5a6b']
PHYSICAL = ['scripts/contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d.py',
            '6cc2e81bc3e4a28fa5b027f74afabf45edda4943aa60c63ef7e60ef69f73dfed']
NATIVE = ['parameters/contact_H080_fixed_free_out50_same_phase_633_finer_fingertips_4f20805d.json',
          'dbeac809afa2e39c13344ff6657077c9dcb9020802a8ecbb33ce11e299945b8f', 'native_cycle']
NATIVE_PATH = 'original_frame/original_grid/prior_grid/retained_frame/native/15722124435.zip'
SCHEMA = 'q151-H080-free50-recent-total-gradient-physical-epoch-v1'
EPOCH = 'held_recent_positive_total_gradient_search'
MODELS = 'held_recent_positive_total_gradient_models'
ORIGIN = 'H080_free50_recent_total_gradient_epoch_origin.json'
RESTORED = 'H080_free50_recent_total_gradient_restored_inputs.json'
STOP = 'H080_free50_recent_total_gradient_epoch_stop.json'
INNER = 'H080_free50_derived_inner_material_request.json'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()


def local(ref):
    path = (BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path) == ref[1], 'Different signed input ' + ref[0])
    return path


def signed(ref):
    return json.loads(local(ref).read_bytes())


def module(ref):
    path = local(ref)
    result = importlib.import_module(path.stem)
    check(Path(result.__file__).resolve() == path, 'Different imported implementation')
    return result


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    body = encoded(value)
    check(len(body) < 100000, 'Oversize optimizer source receipt')
    temp = path.with_suffix('.writing')
    temp.write_bytes(body)
    temp.replace(path)


def entry():
    return [str(HERE.relative_to(BASE)), digest(HERE)]


def job_registration(ref):
    path = Path(ref[0])
    jobpath = path.with_name(path.stem+'_job.json')
    job = json.loads((BASE/jobpath).read_bytes())
    args = ['--plan', '{task}/'+ref[0], '--plan-sha256', ref[1], '--cache', '{cache}',
            '--grid-dir', '{grid}', '--out', '{out}', '--tile-rings', '4', '--minutes', '270']
    check(job['script'] == HERE.name and job['args'] == args, 'Different actual optimizer job')
    return [str(jobpath), digest(BASE/jobpath)], job


def accepted(doc):
    a = doc['accepted_field']
    check(doc['case'] == 'H080_free50' and doc['archive_read_complete'] is True and
          doc['current_x_d'] == [a['x'], a['d']] == a['state']['payload'][:2] and
          (not a['history'] or [a['history'][-1][k] for k in ('x', 'd')] == doc['current_x_d']),
          'Different signed accepted free50 field')
    return a


def stable_plan(p):
    return {k:v for k,v in p.items()
            if k not in ('received', 'archive', 'expected_parent_execution', 'previous_outer_request')}


def make_epoch(p, root, old_epoch):
    return dict(schema=SCHEMA, entry=entry(), inner_worker=LEGACY, inner_engine=CORE, inner_request=p['inner_request'],
                root_received=p['root_received'], root_archive=root['archive'],
                root_iteration=len(root['accepted_field']['history']), root_point=root['current_x_d'],
                policy=POLICY, proposal_helper=HELPER, namespace=EPOCH, model_namespace=MODELS,
                retained_epoch=old_epoch, native_registration=NATIVE, native_grid_relative=NATIVE_PATH)


def marker(ref, p, epoch, run, source):
    reg, job = job_registration(ref)
    check(signed(ref) == p, 'Different actual outer request')
    return dict(schema=SCHEMA, epoch=epoch, request=ref, job=reg, case=job['name'],
                run_id=int(run), source_commit=source)


def read_plan(ref):
    p = signed(ref)
    check(p['schema'] == SCHEMA and p['entry'] == entry() and p['inner_worker'] == LEGACY and
          p['proposal_helper'] == HELPER and p['policy'] == POLICY and
          p['native_registration'] == NATIVE and p['native_grid_relative'] == NATIVE_PATH,
          'Different recent-total-gradient implementation or native input')
    check(all(p.get(k) for k in ('inner_request', 'root_received', 'received', 'archive',
                                'expected_parent_execution')), 'Actual completed predecessor is required')
    legacy = module(LEGACY)
    inner, frozen, old_epoch = legacy.origin(p['inner_request'])
    root, previous = signed(p['root_received']), signed(p['received'])
    root_field, last_field = accepted(root), accepted(previous)
    reg, job = legacy.job_registration(p['inner_request'])
    expected_root = legacy.outer_marker(p['inner_request'], root['archive']['run_id'],
                                        root['archive']['source_commit'])
    check(root['producer'] == LEGACY and root['producer_request'] == p['inner_request'] and
          root['producer_job'] == reg and root['epoch_origin'] == expected_root and
          root_field['history'][:17] == frozen['accepted_field']['history'] and
          last_field['history'][:len(root_field['history'])] == root_field['history'] and
          p['archive'] == previous['archive'] and
          p['expected_parent_execution'] == [p['archive'][k] for k in ('run_id', 'job_id', 'source_commit')],
          'Different original scaled-gradient source or accepted lineage')
    helper = module(HELPER)
    policy = signed(POLICY)
    helper.validate_policy(policy)
    epoch = make_epoch(p, root, old_epoch)
    if p['previous_outer_request'] is None:
        check(p['received'] == p['root_received'] and previous == root,
              'The first new epoch must use its actual original producer')
    else:
        before = signed(p['previous_outer_request'])
        check(stable_plan(before) == stable_plan(p) and previous['producer'] == entry() and
              previous['producer_request'] == p['previous_outer_request'] and
              previous['recent_total_gradient_origin']['epoch'] == epoch,
              'Different later recent-total-gradient producer')
        expected = marker(p['previous_outer_request'], before, epoch,
                          p['archive']['run_id'], p['archive']['source_commit'])
        check(previous['recent_total_gradient_origin'] == expected and
              previous['producer_job'] == expected['job'],
              'Different actual later epoch execution')
    return p, inner, root, previous, frozen, old_epoch, epoch


def source_ref(path, folder):
    return [str(path.relative_to(folder)), path.stat().st_size, digest(path)]


def checked_member(z, ref):
    data = z.read(ref[0])
    check(len(data) == ref[1] and sha256(data).hexdigest() == ref[2], 'Different inherited member '+ref[0])
    return data


def write_exact(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix('.writing')
    temp.write_bytes(data)
    temp.replace(path)


def restore_epoch(z, folder, p, inner, root, previous, frozen, old_epoch, epoch, legacy):
    names = z.namelist()
    check(len(names) == len(set(names)), 'Duplicate physical ZIP member')
    retained = checked_member(z, root['epoch_origin_member'])
    check(json.loads(retained) == root['epoch_origin'], 'Different retained original producer marker')
    arc = p['archive']
    if p['previous_outer_request'] is None:
        check(arc == root['archive'] and ORIGIN not in names and
              arc['archive_name'] == 'q151-extension-%d-1-%s' % (arc['run_id'], root['epoch_origin']['case']),
              'Different first optimizer predecessor ZIP')
    else:
        actual = json.loads(z.read(ORIGIN))
        check(actual == previous['recent_total_gradient_origin'] and
              arc['archive_name'] == 'q151-extension-%d-1-%s' % (arc['run_id'], actual['case']),
              'Different physical outer producer in continued ZIP')
    # Only the old producer check is adapted: the old MARK is retained as an
    # inner source, while ORIGIN above names the true current outer producer.
    original = inspect.getsource(legacy.install_archive)
    before = """        arc=plan['continued_archive'];reg=outer_marker(continuation['request'],arc['run_id'],arc['source_commit'])
        check(reg==json.loads(z.read(MARK)) and reg['job']==continuation['job'] and reg['epoch']==epoch and
              arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+reg['case'],'Different later epoch producer')
"""
    after = """        check(json.loads(z.read(MARK))==retained_marker and
              retained_marker['epoch']==epoch,'Different retained original scaled-gradient origin')
"""
    check(original.count(before) == 1, 'Different signed epoch restoration boundary')
    scope = dict(legacy.install_archive.__globals__, retained_marker=root['epoch_origin'])
    exec(compile(original.replace(before, after), str(HERE)+'::retained_epoch_restore', 'exec'), scope)
    derived = dict(inner, continued_archive=arc,
                   epoch_continuation=dict(request=p['inner_request'], job=root['producer_job']))
    scope['install_archive'](z, folder, derived, frozen, old_epoch)
    write_exact(folder/legacy.MARK, retained)
    copied = []
    for name in sorted(names):
        path = Path(name)
        if path.parts[:1] not in ((EPOCH,), (MODELS,)):
            continue
        check(not path.is_absolute() and path.as_posix() == name and '..' not in path.parts and
              len(path.parts) == 3 and path.parts[1].isdigit() and path.suffix in ('.npz', '.json'),
              'Different recent-total-gradient saved-work path')
        data = z.read(name)
        write_exact(folder/path, data)
        copied.append([name, len(data), sha256(data).hexdigest()])
    current = previous['accepted_field']
    ref = current['state']['source']
    check(source_ref(folder/ref[0], folder) == ref, 'Different actual accepted predecessor bytes')
    latest = previous['search']['latest_direction']
    inherited = []
    if latest and previous['search']['latest_parent_is_current']:
        inherited = [latest['source']] + [r['source'] for r in legacy.rows(previous['search']['trials'])]
        for item in inherited:
            check(source_ref(folder/item[0], folder) == item, 'Different saved active direction or trial')
    save(folder/RESTORED, dict(schema=SCHEMA, received=p['received'], archive=arc,
         accepted_source=ref, accepted_steps=len(current['history']), current=previous['current_x_d'],
         original_epoch_marker=root['epoch_origin_member'], original_retirement_unchanged=True,
         copied_recent_members=len(copied), copied_recent_member_set_sha256=sha256(encoded(copied)).hexdigest(),
         preserved_current_search_members=inherited, new_integrations=0, new_equilibria=0))


def protect_new_mode(original):
    source = inspect.getsource(original)
    before = "if search.record['mode']=='new diagonal descent':radius="
    after = "if search.record['mode'] in ('new diagonal descent','recent positive total-gradient L-BFGS'):radius="
    check(source.count(before) == 1, 'Different signed accepted-radius protection')
    scope = dict(original.__globals__)
    exec(compile(source.replace(before, after), str(HERE)+'::original_radius_protection', 'exec'), scope)
    return scope['corrected_function']


def model_file(search, parent, inputs, record):
    np = search.np
    name = MODELS+'/'+str(parent['i'])+'/model.npz'
    path = search.folder.parent/name
    path.parent.mkdir(parents=True, exist_ok=True)
    owner = dict(schema=SCHEMA, operator=parent['operator'], parent=parent,
                 policy=POLICY, helper=HELPER, record=record)
    meta = dict(owner=owner, payload={k:search.raw(v) for k,v in inputs.items()})
    temp = path.with_suffix('.writing')
    with temp.open('wb') as f:
        np.savez_compressed(f, metadata=np.array(json.dumps(meta, separators=(',', ':'), allow_nan=False)), **inputs)
    temp.replace(path)
    return source_ref(path, search.folder.parent)


def run(a):
    ref = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    p, inner, root, previous, frozen, old_epoch, epoch = read_plan(ref)
    job_registration(ref)
    legacy, helper, core = module(LEGACY), module(HELPER), module(CORE)
    prior = core.prior
    check(Path(prior.__file__).resolve() == local(PRIOR), 'Different original material-search instance')
    policy = signed(POLICY)
    # This is an explicitly derived input to the unchanged 407 engine, not a
    # synthetic 4158 job. Its original physical request and all other numerical
    # fields retain their signed values; only the actual restore ZIP is new.
    effective = {k:v for k,v in inner.items() if k not in ('optimizer_epoch', 'epoch_continuation')}
    effective['continued_archive'] = p['archive']
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    child = copy(a)
    child.plan = a.grid_dir/INNER
    save(child.plan, effective)
    child.plan_sha256 = digest(child.plan)
    save(a.out/INNER, dict(schema=SCHEMA, engine=CORE, source_request=p['inner_request'],
         request=effective, request_sha256=child.plan_sha256,
         scope='Derived inner 407 request; the executable producer is the true outer job.'))
    save(a.out/ORIGIN, marker(ref, p, epoch, os.environ['GITHUB_RUN_ID'], os.environ['GITHUB_SHA']))
    old_copy = prior.copy_members
    fallback = legacy.diagonal_method(prior.Search.choose)
    corrected = protect_new_mode(prior.corrected_function)
    native_request = legacy.signed(inner['original_request'])
    native_received = legacy.signed(native_request['received'])
    native_plan = legacy.signed(native_received['input_parameters']['request'])
    accepted_plan = native_plan['positive_request'][1]

    def copied(z, folder, own=False):
        retained = old_copy(z, folder, own)
        if own:
            restore_epoch(z, folder, p, inner, root, previous, frozen, old_epoch, epoch, legacy)
        return retained

    def bind(original, search):
        physical = module(PHYSICAL)
        check(original.__globals__ is vars(physical), 'Different original material corrector scope')
        old_folder, new_folder = search.folder.parent/legacy.EPOCH, search.folder.parent/EPOCH
        physical_marker = search.marker
        old_marker = dict(physical=physical_marker, epoch=old_epoch)
        new_marker = dict(physical=physical_marker, epoch=epoch)

        def choose(self, ctrl, x, d, v, h, radius, i, direction):
            original_path = old_folder/str(i)/'direction.npz'
            new_path = new_folder/str(i)/'direction.npz'
            check(not (original_path.exists() and new_path.exists()),
                  'Two active direction namespaces at the same accepted iteration')
            if original_path.exists():
                self.folder, self.marker = old_folder, old_marker
                # The complete original method returns the saved delta before
                # considering a new direction, with its actual old radius.
                return fallback(self, ctrl, x, d, v, h, radius, i, direction)
            self.folder, self.marker = new_folder, new_marker
            if new_path.exists():
                value = fallback(self, ctrl, x, d, v, h, radius, i, direction)
                if self.record['mode'] == helper.MODE:
                    check(self.record['selector'] == entry() and
                          source_ref(self.folder.parent/self.record['choice']['model'][0], self.folder.parent)
                          == self.record['choice']['model'], 'Different saved recent-gradient model inputs')
                else:
                    check(self.record['mode'] == 'new diagonal descent', 'Different saved fallback direction')
                return value
            check(not ctrl.soft and ctrl.W.shape == (1875, 1869) and ctrl.p.gtol == 2.e-5 and
                  i >= len(root['accepted_field']['history']),
                  'Different free50 physical frame or new-direction boundary')
            samples = core.history_samples(self, physical, (self.raw(x), self.raw(d)), v[1], i,
                                           accepted_plan, ctrl.operator_identity)
            delta, inputs, record = helper.propose(self.np, self.raw, v[1], h, radius, samples, policy)
            if delta is None:
                result = fallback(self, ctrl, x, d, v, h, radius, i, direction)
                save(self.folder/str(i)/'proposal_choice.json',
                     dict(schema=SCHEMA, epoch=epoch, policy=POLICY, helper=HELPER,
                          actual_mode=self.record['mode'], delta=self.record['delta'], selection=record))
                return result
            raw = self.raw
            parent = dict(origin=self.marker, x=raw(x), d=raw(d), operator=ctrl.operator_identity,
                          W=raw(ctrl.W), A=raw(ctrl.A), H0=raw(ctrl.shell._reference), i=i,
                          radius=radius, projected=raw(v[1]), potential_Nmm=v[0])
            model = model_file(self, parent, inputs, record)
            meta = dict(parent, mode=helper.MODE, shift=0., delta=raw(delta),
                        slope_Nmm=float(delta @ v[1]), original_delta=None, probes=[], old_indices={},
                        selector=entry(), choice=dict(policy=POLICY, helper=HELPER, model=model))
            check(meta['slope_Nmm'] < 0 and delta.shape == (self.ndof,) and self.np.isfinite(delta).all(),
                  'Different finite recent-total-gradient descent')
            self.journal.write_arrays(new_path, meta, x=x, d=d, gradient=v[1], delta=delta)
            self.journal.save(new_folder/str(i)/'direction.json', meta)
            self.record = meta
            return delta, 0.

        search.choose = MethodType(choose, search)
        return corrected(original, search)

    with patch.object(prior, 'copy_members', copied), patch.object(prior, 'corrected_function', bind):
        return core.run(child)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'cache', 'grid-dir', 'out'):
        cli.add_argument('--'+name, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    cli.add_argument('--minutes', type=float, default=270.)
    cli.add_argument('--tile-rings', type=int, default=4)
    cli.add_argument('--kernel-cache-mib', type=float, default=0.)
    args = cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        import traceback
        save(args.out/STOP, dict(type=type(exc).__name__, error=str(exc),
                                trace=traceback.format_exc()[-6000:]))
        raise

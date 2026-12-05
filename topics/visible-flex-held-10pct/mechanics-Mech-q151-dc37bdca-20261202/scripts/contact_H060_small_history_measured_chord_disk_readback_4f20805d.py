"""Continue an actual low-dimensional H060 history with its own registered controller and current Newton search."""
import argparse
from hashlib import sha256
import importlib
import json
import os
from pathlib import Path
import subprocess
import sys
from time import monotonic
import traceback

import contact_H060_softfree_270_exact_original_pad_runtime_4f20805d as profiles

BASE = Path(__file__).resolve().parents[1]
check, save = profiles.require, profiles.publish

def digest(path):
    return profiles.digest(Path(path))
OPTIONS = {
    'H060-compliant-free': ('contact_H060_compliant_free_from_natural_A_phase635_4f20805d', 633, 2),
    'H060-fixed-sync': ('contact_H060_fixed_sync_own_geometry_from_natural_A_4f20805d', 632, 0),
}


def restore(a, plan, original):
    from contact_source_path_inputs_4f20805d import member
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive

    parent = plan['parent']
    rr, bundle = branch_archive(parent, a.grid_dir/'chronological_parent')
    with bundle as z:
        ptr = json.loads(member(z, rr, 'source_path_progress.json'))
        check(rr['script_sha256'] == plan['parent_producer'] and rr['job'] == parent['job'] and
              rr['script_sha256'] in (digest(original.__file__), digest(BASE/'scripts'/'contact_H060_small_history_from_actual_prefix_4f20805d.py'), digest(__file__)) and
              rr['outputs']['source_path_progress.json']['sha256'] == parent['pointer_sha256'] and
              ptr['request_sha256'] == a.registration_sha256 and ptr['physical_model']['fixture'] == plan['fixture'],
              'Different physical registration, producer or chronological parent')
        keys = sorted(map(int, ptr['nodes']))
        check(keys == list(range(len(keys))) and max(keys, default=-1) == parent['last_accepted_index'] and
              ptr['physical_model'] == parent['physical_model'] and
              all(int(key.split('/')[0]) <= len(keys) for key in ptr['candidates']),
              'Discontinuous source history or changed current model')
        paths = set()
        for candidate in ptr['candidates'].values():
            paths.add('path_objects/'+candidate['state'])
            if candidate.get('entry'):
                paths.add('path_objects/'+candidate['entry'])
        for rec in ptr['nodes'].values():
            paths.update('path_objects/'+rec[k] for k in ('summary','detail'))
        for name in rr['outputs']:
            key = Path(name)
            if (key.parts[0] == 'materials' and key.suffix == '.npz') or (
                    key.suffix == '.json' and name.startswith(('source_step_', 'physical_', 'node_time_'))):
                paths.add(name)
        for name in sorted(paths):
            key = Path(name)
            check(not key.is_absolute() and '..' not in key.parts, 'Invalid checkpoint path')
            contents = member(z, rr, name)
            if key.parts[0] == 'path_objects':
                check(sha256(contents).hexdigest() == key.stem, 'Changed accepted state or candidate')
            dest = a.out/key
            dest.parent.mkdir(exist_ok=True, parents=True)
            dest.write_bytes(contents)
        from contact_source_path_history_4f20805d import put
        put(a.out/'source_path_progress.json', member(z, rr, 'source_path_progress.json'))



def restore_pad_masses(cp, plan, model, folder, out):
    """Retain this fixture's center, signed exterior band and each original interior material node."""
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_source_path_inputs_4f20805d import member,raw_arrays
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    desired=model['reference_weights']
    actual=[raw(b.weights) for b in cp.bands]
    check(len(actual)==len(desired)==25 and raw(cp.rest_centers)==model['centers'],'Different receiving grid or finger centers')
    delta=[i for i in range(25) if actual[i]!=desired[i]]
    report=dict(centers=raw(cp.rest_centers),constructed=actual,registered=desired,changed=delta,restored=[])
    save(out/'actual_pad_replay.json',report)
    check(0 not in delta,'The original fixture exterior band differs')
    if delta:
        bank=plan['pad_bank']
        rr,z=branch_archive(bank,folder/'measured_H060_weights')
        with z:
            payload=member(z,rr,'exact_reference_weights.json')
            check(sha256(payload).hexdigest()==bank['index_sha256'] and rr['source_fields_sha256']==model['original_source'],'Different measured pad weight source')
            ref=json.loads(payload)['grids']['fine_weights']
            check(ref['matching'] and ref['grid']==[96,3072] and ref['actual']==ref['expected'] and
                  ref['actual'][1:]==desired[1:] and len(ref['archive_arrays'])==25,'Different original 24 interior weights')
            for i in delta:
                band=cp.bands[i];row=ref['archive_arrays'][i]
                check(row['path']=='captured_pad_weights/fine_weights/band_%02d.npz'%i and
                      rr['outputs'][row['path']]['sha256']==row['file_sha256'] and row['weights_sha256']==desired[i],
                      'Incorrect registered band owner or quadrature mass')
                values=raw_arrays(z,rr,row['path'])
                for key in ('q','u','side'):
                    check(raw(values[key])==row[key+'_sha256']==raw(getattr(band,key)),'Different material coordinate '+key)
                w=values['weights']
                check(list(w.shape)==row['shape'] and w.shape==band.weights.shape and raw(w)==desired[i] and
                      np.isfinite(w).all() and np.array_equal(w>0,band.weights>0),'Different quadrature support')
                band.weights=w.copy()
                report['restored'].append(i)
    check([raw(b.weights) for b in cp.bands]==desired,'Different complete physical pad rule')
    report['complete']=True
    save(out/'actual_pad_replay.json',report)


def follow_measured(follow,a,registration,plan,param,sh,ex,cp,W,geom,old,model_id,guard):
    from contextlib import ExitStack
    import contact_held_source_event_continuation_4f20805d as events
    from contact_639_chronological_chord_and_halfturn_4f20805d import ChronologicalSearch
    import contact_held_private_tile_transport_4f20805d as old_cache
    from contact_held_private_tile_descriptor_quota_4f20805d import attach
    from contact_held_rule_priority_disk_budget_4f20805d import RuleDiskBudget
    from contact_639_independent_source_geometry_4f20805d import IndependentGeometry
    from contact_source_predict_correct_4f20805d import ShellRule
    from contact_parent_stream_rule_4f20805d import StreamedShell
    def emit(record):
        with (a.out/'current_trials.jsonl').open('a',encoding='utf8') as output:
            output.write(json.dumps(record,allow_nan=False)+'\n')
    resource_owner=dict(accepted_count=plan['parent']['last_accepted_index']+1,zip_bytes=plan['parent']['zip_bytes'],
                        producer_output_bytes=plan['producer_output_bytes'])
    with ExitStack() as stack:
        stack.callback(setattr,events,'advance',events.advance)
        events.advance=ChronologicalSearch(events.advance,emit).advance
        budget=RuleDiskBudget(a,resource_owner,save,attach)
        independent=IndependentGeometry(budget,attach,a.grid_dir,save,stack.callback)
        independent.install(ShellRule,StreamedShell,stack,a.out)
        stack.callback(setattr,old_cache,'attach',old_cache.attach)
        old_cache.attach=budget.install
        return follow(a,registration,param,sh,ex,cp,W,geom,old,model_id,guard)

def execute(a, plan, registration, numeric_profile, original):
    import numpy as np
    import tempfile
    from contact_F15_30deg_fine_4f20805d import DEFAULT, raw
    from contact_source_path_inputs_4f20805d import archive, member, raw_arrays
    from contact_resume_4f20805d import freeze
    from contact_H060_captured_phase_free_parent_4f20805d import install

    sync = plan['fixture'] == 'H060-fixed-sync'
    a.out.mkdir(exist_ok=True, parents=True)
    a.grid_dir.mkdir(exist_ok=True, parents=True)
    restore(a, plan, original)
    prior = json.loads((a.out/'source_path_progress.json').read_bytes())['physical_model']
    frame_path = BASE/registration['shell_and_fixture']
    check(digest(frame_path) == registration['shell_and_fixture_sha256'], 'Different original frame registration')
    q = json.loads(frame_path.read_bytes())
    for name, value in {**q['implementations'], **registration['implementations']}.items():
        check(digest(BASE/'scripts'/name) == value, 'Different original shell implementation '+name)
    if sync:
        from contact_H060_fixedsync300_material_and_field_4f20805d import parent, sample_check
        field = parent(q, a.grid_dir/'original_frame')
    else:
        from contact_H060_captured_phase_free_parent_4f20805d import parent, sample_check
        field = parent(q['parent'], a.grid_dir/'original_frame')
    rr, bundle = archive(q['native_cycle'], a.grid_dir/'original_cycle')
    with bundle as z:
        check(rr['outputs']['states.npz']['sha256'] == registration['native_states_sha256'] and
              rr['outputs']['cycle.json']['sha256'] == q['native_cycle_sha256'], 'Different original chronological candidate table')
        cycle = json.loads(member(z,rr,'cycle.json'))
        old = raw_arrays(z,rr,'states.npz')
        check(old['x'].shape == (145,627) and old['d'].shape == (145,2) and
              np.array_equal(old['theta_deg'], [v['theta_deg'] for v in cycle['states']]) and
              json.loads(old['metadata'].item()) == cycle, 'Different native control history')
    param = argparse.Namespace(**cycle['parameters'])
    gap, end, na, nf = ('fixed','sync',632,0) if sync else ('compliant','free',633,2)
    check((param.h,param.K,param.M,param.nr,param.nt,param.gap,param.end,param.gtol,param.hessian_step,
           param.finger_stiffness,param.penalty,param.radius,param.contact_radial,param.contact_angular) ==
          (.6,12,8,16,128,gap,end,2e-5,2e-5,1.,128.,10.,48,1536) and
          rr['source_fields_sha256'] == field['geometry'] == q['source_geometry'] == numeric_profile['physical_geometry'],
          'Different native source or physical controls')
    config = json.loads(DEFAULT.read_bytes())
    frozen_path = BASE/config['frozen_model_manifest']
    check(digest(frozen_path) == config['frozen_model_manifest_sha256'], 'Different frozen model registration')
    manifest = json.loads(frozen_path.read_bytes())
    for filename,value in field['geometry'].items():
        check(digest(a.cache/filename) == value, 'Different canonical input '+filename)
    deadline = monotonic()+60.*a.minutes
    def guard():
        if monotonic() >= deadline:
            raise TimeoutError('The most recent accepted or unfinished chronological field is retained')
    with tempfile.TemporaryDirectory(prefix='q151-held-chronological-') as tmp:
        model = cycle['model_source_sha256']
        before = [Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_ = freeze(Path(tmp),manifest)
        sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_639_first_return_4f20805d import follow
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different in-memory shell model')
        geom = Q151Geometry.from_cache(a.cache)
        sh = install(a.cache,a.grid_dir/'captured-native',field,geom)
        save(a.out/'captured_native_replay.json',sample_check(field,sh,q['parent']))
        frame = field['frame']
        A,W = (frame['A_sync'],frame['W_sync']) if sync else (frame['A_free'],frame['W_free'])
        top = sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side==1))[:,None])
        rows = top
        if sync:
            bottom = sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side==-1))[:,None])
            rows = np.vstack((top,bottom[-1]))
        check(A.shape==(7 if sync else 6,639) and W.shape==(639,na) and
              np.max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10 and
              np.max(np.abs((rows/np.linalg.norm(rows,axis=1)[:,None])@W))<1e-7,
              'Different held coordinates or allowed frame')
        cp = Contact(sh,96,3072,param.radius)
        restore_pad_masses(cp,plan,prior,a.grid_dir,a.out)
        def white(r):
            if sync and r.shape==top.shape:
                check(np.allclose(r,top,rtol=1e-12,atol=1e-12),'Different released reference rows')
                return None
            check(r.shape==A.shape and np.allclose(r,rows,rtol=1e-12,atol=1e-12),'Different actual held rows')
            return W
        sh.whitener=white
        try:
            ex=Experiment(sh,cp,param)
        finally:
            del sh.whitener
        ex.constraint_rows=A
        ex.W=W
        ex.Wrel=None if sync else W
        model_id = dict(start='natural A',chart_source=q['parent']['receipt_sha256'],native_seed_source=q['native_cycle']['receipt_sha256'],
            original_source=rr['source_fields_sha256'],fixture=plan['fixture'],A=raw(A),W=raw(W),H0=raw(frame['H0']),
            source_rule='g5t512',centers=raw(cp.rest_centers),reference_weights=[raw(b.weights) for b in cp.bands],
            pad=[96,3072,128.,1.],shape_dimension=639,allowed_shell=na,spring_coordinates=nf,source_only_material_cache=True)
        check(model_id==prior and len(cp.bands)==25, 'Different measured geometry, source, controls, centers or fingertip weights')
        # Preserve the original request in every History pointer. The numerical kernel only selects how to reach the next state.
        return follow_measured(follow,a,dict(registration,native_cycle=q['native_cycle']),plan,param,sh,ex,cp,W,geom,old,model_id,guard)


def main(a):
    check(digest(a.plan) == a.plan_sha256, 'Different path continuation')
    plan = json.loads(a.plan.read_bytes())
    for entry, value in plan['implementations'].items():
        check(digest(BASE/'scripts'/entry) == value, 'Different registered implementation '+entry)
    # These two properties stay tied to the original reference on the full path History object.
    a.registration = BASE/plan['physical_registration']
    a.registration_sha256 = plan['physical_sha256']
    check(digest(a.registration) == a.registration_sha256 and plan['fixture'] in OPTIONS, 'Different physical plan')
    registration = json.loads(a.registration.read_bytes())
    module = OPTIONS[plan['fixture']][0]
    check(module+'.py' in plan['implementations'], 'Unregistered original controller')
    original = importlib.import_module(module)
    source = BASE/registration['pad_profile']
    check(digest(source) == registration['pad_profile_sha256'] and
          digest(profiles.__file__) == registration['implementations'][Path(profiles.__file__).name],
          'Different numeric profile probe')
    profile = json.loads(source.read_bytes())
    if a.stage == 'probe':
        return profiles.probe(a, profile)
    if a.stage == 'execute':
        a.through_index = 144
        return execute(a, plan, registration, profile, original)
    for name, overrides in [('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512}),
                            ('native',{}),('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
                            ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512})]:
        env = os.environ.copy()
        for key in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):
            env.pop(key,None)
        env.update(overrides)
        for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
            env[key]='1'
        child=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile',name]
        result=subprocess.run([*child,'--stage','probe'],env=env).returncode
        if result not in (0,3):
            return result
        if result==0:
            return subprocess.run([*child,'--stage','execute'],env=env).returncode
    # All tested profiles differ on the original witness. The child will accept only exact
    # registered original weights on matching q/u/side and this fixture's own exterior/centers.
    env=os.environ.copy()
    env.update(OPENBLAS_CORETYPE='Zen',NPY_DISABLE_CPU_FEATURES=profiles.DISABLE_AVX512)
    env.update({k:'1' for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS')})
    child=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile','source_avx2_registered_inner','--stage','execute']
    return subprocess.run(child,env=env).returncode


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--stage', choices=('select','probe','execute'), default='select')
    parser.add_argument('--profile', default='selection')
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--tile-rings', type=int, default=4)
    parser.add_argument('--kernel-cache-mib', type=float, default=14000.)
    args=parser.parse_args()
    try:
        sys.exit(main(args))
    except Exception as err:
        args.out.mkdir(exist_ok=True,parents=True)
        save(args.out/('failure_'+args.stage+'.json'),dict(error=type(err).__name__,message=str(err),trace=traceback.format_exc()[-4000:]))
        raise

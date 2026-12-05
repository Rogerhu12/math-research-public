"""Continue a measured 639-coordinate chronological path with its own predecessor states."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
import importlib
import inspect
import subprocess
import json
import os
from pathlib import Path
import sys
import traceback

BASE=Path(__file__).resolve().parents[1]
OWNERS={"contact_H060_soft_sync_natural_A_first_return_4f20805d":"135242e32a24acbe338c2261aa5db180731a3e3550abce4b27f7cf2c87ce8fb9","contact_H080_fixed_free_natural_A_phase633_4f20805d":"ccfe393a0caae38645e77e3642090912979dae4da7fc4506a062933a8068021a"}
PREVIOUS={"contact_H060_soft_sync_natural_A_first_return_4f20805d":"d50b8f4e82ba60df76ca5eb300b0445169c176aca178d20cbaf6270688d98633","contact_H080_fixed_free_natural_A_phase633_4f20805d":"d403e83ee0ee518547d26a4f468b3353f2ffd04cd03d0c8e26bbda7f2654df48"}
HELPERS={"contact_639_chronological_chord_and_halfturn_4f20805d.py":"0103ea71ddfa5fe64203ed480f4fa98e0b86305c3b91620d1f9e5749bbad4ada","contact_held_639_recent_material_search_4f20805d.py":"1f61f4c689676a5f630a6c1df490ff1a6b46ce6fea7ef5b2bbb9c42b9c802ad0","contact_held_private_tile_capacity_4f20805d.py":"ae7610560dcdc9e1aba8b59de3af49cc29e8fac39392e8c8ae8fc39a2215ab58","contact_held_source_event_continuation_4f20805d.py":"f27992ce87a62ccca5d6ce10d877414f0ec427cd8ce5279f183954881a0a3b2a"}

HELPERS.update({"contact_held_rule_priority_disk_budget_4f20805d.py":"8e540f1821d9eb7249c547b070430aef8582a29ff2546fdca9e92d5ce6d7c5c1","contact_held_private_tile_descriptor_quota_4f20805d.py":"b7bea5e647c0dbbf5bf6788aa72c6da99447afaf0e2eb2c8dfde122e3ccb43e3"})

HELPERS['contact_639_independent_source_geometry_4f20805d.py']='a51353b6981f6cf8057e80c1fd93bc6e5787a977f2c7c0f1c22146af43cacd31'

def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def check(condition, reason):
    if not condition:
        raise ValueError(reason)

def save(path, value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')

def restore_path(a, reg):
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    run,archive=branch_archive(reg,a.grid_dir/'restart')
    with archive as z:
        pointer=json.loads(member(z,run,'source_path_progress.json'))
        check(run['script_sha256']==reg['original_script_sha256'] and
              run['script_sha256'] in (OWNERS[reg['owner_module']],
                    PREVIOUS[reg['owner_module']],digest(__file__)) and
              run['job']['args'][run['job']['args'].index('--registration-sha256')+1]==a.registration_sha256 and
              pointer['request_sha256']==a.registration_sha256 and
              run['outputs']['source_path_progress.json']['sha256']==reg['pointer_sha256'],'Different completed prefix')
        indices=sorted(map(int,pointer['nodes']))
        check(indices==list(range(reg['accepted_count'])) and 0<len(indices)<145 and
              reg['allowed_shell'] in (632,633) and pointer['physical_model']['A']==reg['control_rows_sha256'] and
              pointer['physical_model']['W']==reg['allowed_frame_sha256'] and pointer['physical_model']==reg['physical_model'],'Different real path length or allowed space')
        paths={'source_path_progress.json'}
        for record in pointer['candidates'].values():
            paths.add('path_objects/'+record['state'])
            if record.get('entry'):paths.add('path_objects/'+record['entry'])
        for node in pointer['nodes'].values():
            paths.update('path_objects/'+node[key] for key in ('summary','detail'))
        for name in run['outputs']:
            path=Path(name)
            if ((path.parts[0]=='materials' and path.suffix=='.npz') or
                (name.startswith(('source_step_','physical_','node_time_')) and path.suffix=='.json')):
                paths.add(name)
        for name in sorted(paths):
            path=Path(name)
            check(not path.is_absolute() and '..' not in path.parts,'Invalid prefix member')
            target=a.out/path
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(member(z,run,name))


def execute(a, reg, owner, physical, profile, target):
    import contact_resume_4f20805d as frozen_module
    normal_freeze=frozen_module.freeze
    original_restore=owner.restore
    applied=False
    with ExitStack() as stack:
        def restore(_, original_file=None):
            if original_file is not None:check(digest(original_file)==digest(owner.__file__),'Different history entry')
            restore_path(a,reg)
        owner.restore=restore
        stack.callback(setattr,owner,'restore',original_restore)
        def after_freeze(root, manifest):
            nonlocal applied
            pair=normal_freeze(root,manifest)
            if sys._getframe(1).f_code is not target.__code__:
                return pair
            check(not applied,'The path installed its material frame twice')
            applied=True
            directory=str(pair[0])
            # Mirror the producer's next sys.path.insert before importing modules that use its frozen shell.
            sys.path.insert(0,directory)
            try:
                import contact_held_source_event_continuation_4f20805d as events
                from contact_639_chronological_chord_and_halfturn_4f20805d import ChronologicalSearch
                import contact_held_private_tile_transport_4f20805d as old_cache
                from contact_held_private_tile_descriptor_quota_4f20805d import attach
                from contact_held_rule_priority_disk_budget_4f20805d import RuleDiskBudget
                from contact_639_independent_source_geometry_4f20805d import IndependentGeometry
                from contact_source_predict_correct_4f20805d import ShellRule
                from contact_parent_stream_rule_4f20805d import StreamedShell
            finally:
                sys.path.remove(directory)
            original=events.advance
            def emit(row):
                with (a.out/'current_trials.jsonl').open('a',encoding='utf8') as out:
                    out.write(json.dumps(row,allow_nan=False)+'\n')
            search=ChronologicalSearch(original,emit)
            stack.callback(setattr,events,'advance',original)
            events.advance=search.advance
            allocation=RuleDiskBudget(a,reg,save,attach)
            secondary=IndependentGeometry(allocation,attach,a.grid_dir,save,stack.callback)
            secondary.install(ShellRule,StreamedShell,stack,a.out)
            stack.callback(setattr,old_cache,'attach',old_cache.attach)
            old_cache.attach=allocation.install
            return pair
        frozen_module.freeze=after_freeze
        stack.callback(setattr,frozen_module,'freeze',normal_freeze)
        result=target(a,physical,profile)
        check(applied,'The original physical path did not install its frozen shell')
        return result


def receiving_pads(args, plan, Contact, shell, radial, angular, radius):
    """Retain this receiver's centers and exterior band. Import only a matching material weight."""
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_source_path_inputs_4f20805d import member,raw_arrays
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive

    pad=Contact(shell,radial,angular,radius)
    expected=plan['coarse_weights' if radial==48 else 'fine_weights']
    actual=[raw(b.weights) for b in pad.bands]
    pad._original_numeric_weights=actual.copy()
    check(len(actual)==len(expected)==1+2*(angular//256) and raw(pad.rest_centers)==plan['physical_model']['centers'] and
          actual[0]==expected[0],'Different receiving centers, material partition or exterior quadrature')
    missing=[i for i,(x,y) in enumerate(zip(actual,expected)) if x!=y]
    report=dict(radial=radial,angular=angular,centers=raw(pad.rest_centers),constructed=actual,
                registered=expected,restored=[],quadrature_bank=None)
    if missing:
        bank=plan['weight_archive']
        rr,z=branch_archive(bank,args.grid_dir/'original_inner_weights')
        with z:
            raw_index=member(z,rr,'captured_pad_weights/index.json')
            check(sha256(raw_index).hexdigest()==bank['index_sha256'],'Different quadrature donor archive')
            src=json.loads(raw_index)
            selected=sorted((v for v in src['rows'] if v['radial']==radial),key=lambda v:v['index'])
            check(src['complete'] and src['source_geometry']==plan['physical_model']['original_source'] and
                  [v['index'] for v in selected]==list(range(len(expected))) and
                  [v['weight_sha256'] for v in selected[1:]]==expected[1:],'Different physical material weights')
            report['quadrature_bank']=bank['index_sha256']
            for i in missing:
                row=selected[i];band=pad.bands[i];loc=f'captured_pad_weights/r{radial}_b{i:02d}.npz'
                check(i!=0 and row['angular']==angular and row['path']==loc and
                      row['npz_sha256']==rr['outputs'][loc]['sha256'],'Different original interior band')
                arrays=raw_arrays(z,rr,loc)
                for name in ('q','u','side'):
                    now=getattr(band,name)
                    check(raw(now)==row[name+'_sha256']==raw(arrays[name]) and
                          np.array_equal(now,arrays[name]),'Different receiving material samples '+name)
                mass=arrays['weights']
                check(raw(mass)==expected[i] and mass.shape==band.weights.shape and
                      np.array_equal(mass>0,band.weights>0) and np.isfinite(mass).all() and
                      np.linalg.norm(mass-band.weights)<2e-12*max(np.linalg.norm(mass),np.finfo(float).tiny),
                      'Original quadrature support or measure differs')
                band.weights=mass.copy()
                report['restored'].append(i)
    check([raw(b.weights) for b in pad.bands]==expected and raw(pad.rest_centers)==report['centers'],
          'Inexact original receiving quadrature')
    save(args.out/('verified_source_weights_'+str(radial)+'.json'),report)
    return pad


def measured_owner(owner, plan):
    source=inspect.getsource(owner.execute)
    def change(old,new):
        nonlocal source
        check(source.count(old)==1,'Different original chronology: '+old)
        source=source.replace(old,new)
    change('cp=Contact(sh,96,3072,param.radius)',
           'cp=replay_pads(a,receiving_registration,Contact,sh,96,3072,param.radius)')
    if plan['physical_model']['fixture']=='H060-compliant-sync':
        change('co=Contact(sh,48,1536,param.radius)',
               'co=replay_pads(a,receiving_registration,Contact,sh,48,1536,param.radius)')
        # Keep the producer's independent quadrature formula on this machine and
        # compare the transported arrays with the original path's raw quadrature.
        change("check(actual==expected and np.array_equal(contact.rest_centers,skin0),",
               "check(contact._original_numeric_weights==expected and actual==receiving_registration['coarse_weights' if nr==48 else 'fine_weights'] and np.array_equal(contact.rest_centers,skin0),")
    else:
        check(plan['physical_model']['fixture']=='H080-fixed-free','Different supported receiving fixture')
    start='            declared=np.zeros(639);travel=np.zeros(2)'
    change(start,'''            check(hist.doc['physical_model']==receiving_registration['physical_model'] and hist.doc['nodes'],
                  'Different source or missing real chronological fields')
            last_index=max(map(int,hist.doc['nodes']))
            lx,ld,saved=hist.restore(last_index);bind(lx)
            control=LoadedControl(sh,ex,cp,W,param,np.deg2rad(saved['theta_deg']),identity)
            before=high.traversals
            now=control.read(high,lx,ld)[2];old_read=saved['actual']
            fields=('shell_J','total_potential_J','projected_inf','finger_N','finger_travel_mm',
                    'drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio')
            check(high.traversals==before and raw(lx)==old_read['x_sha256'] and raw(ld)==old_read['d_sha256'] and
                  control.operator_identity==saved['operator_identity'] and control.allowed(now) and
                  all(np.allclose(now[k],old_read[k],rtol=2e-7,atol=2e-8) for k in fields),
                  'The original accepted material field or control does not replay')
            save(a.out/'same_field_return_start.json',dict(index=last_index,x=raw(lx),d=raw(ld),
                     operator=control.operator_identity,original=old_read,actual=now,extra_material_traversals=0))
'''+start)
    environment=dict(owner.execute.__globals__,receiving_registration=plan,replay_pads=receiving_pads,
                     restore=lambda arg:owner.restore(arg))
    exec(compile(source,str(Path(__file__).resolve())+'::'+owner.__name__,'exec'),environment)
    return environment['execute']


def run(a):
    check(digest(a.registration)==a.registration_sha256 and digest(a.resume)==a.resume_sha256,'Different history registration')
    reg=json.loads(a.resume.read_bytes());physical=json.loads(a.registration.read_bytes())
    module=reg['owner_module']
    check(module in OWNERS and reg['source_registration_sha256']==a.registration_sha256 and
          digest(BASE/'scripts'/(module+'.py'))==OWNERS[module] and
          reg['fine_weights']==reg['physical_model']['reference_weights'],'Different original chronological state or weight identity')
    for name,expected in HELPERS.items():
        check(digest(BASE/'scripts'/name)==expected,'Different registered continuation helper '+name)
    owner=importlib.import_module(module)
    check(digest(owner.__file__)==OWNERS[module] and a.through_index==144,'Different original source or first return')
    path=BASE/physical['pad_profile']
    check(digest(path)==physical['pad_profile_sha256'] and
          digest(owner.profiles.__file__)==physical['implementations'][Path(owner.profiles.__file__).name],
          'Different geometric profile probe')
    profile=json.loads(path.read_bytes())
    if a.stage=='probe':
        return owner.profiles.probe(a,profile)
    if a.stage=='execute':
        return execute(a,reg,owner,physical,profile,measured_owner(owner,reg))
    for name,overrides in [('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':owner.profiles.DISABLE_AVX512}),
                           ('native',{}),('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
                           ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':owner.profiles.DISABLE_AVX512})]:
        env=os.environ.copy()
        for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):env.pop(k,None)
        env.update(overrides)
        env.update({k:'1' for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS')})
        child=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile',name]
        rc=subprocess.run([*child,'--stage','probe'],env=env).returncode
        if rc not in (0,3):return rc
        if rc==0:return subprocess.run([*child,'--stage','execute'],env=env).returncode
    env=os.environ.copy();env.update(OPENBLAS_CORETYPE='Zen',NPY_DISABLE_CPU_FEATURES=owner.profiles.DISABLE_AVX512)
    env.update({k:'1' for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS')})
    return subprocess.run([sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile','registered_inner','--stage','execute'],env=env).returncode

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('registration','cache','grid-dir','out','resume'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--resume-sha256',required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    args=parser.parse_args()
    try:sys.exit(run(args))
    except Exception as error:
        save(args.out/('failure_'+args.stage+'.json'),dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:]))
        raise

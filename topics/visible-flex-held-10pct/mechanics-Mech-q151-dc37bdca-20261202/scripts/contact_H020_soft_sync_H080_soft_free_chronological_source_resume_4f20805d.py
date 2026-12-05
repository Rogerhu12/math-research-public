"""Resume a measured H020 synchronous or H080 free-pole compliant first return."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
import subprocess
import sys
import traceback

import contact_H060_soft_sync_H080_fixed_free_chronological_resume_4f20805d as shared

BASE = Path(__file__).resolve().parents[1]
digest, check, save = shared.digest, shared.check, shared.save
SHARED = 'ebae8ae6169a8fd562b79a898bf1406869a806dece93159ed7eba15bd5890e0c'
PRIOR_DISK = '68fef94442ab3a99f49590e0bdfed10b6e920fdf37126dbc113701d20e196796'
OWNERS = {
    "contact_two_synchronous_histories_from_natural_A_4f20805d": "c5df379527de09e2ca81bb50ab1d6fd7156d1fcfd631b653eab152955f764eee",
    "contact_H080_compliant_natural_A_first_return_4f20805d": "87d5fe66693d8c4858f3e90fc8d7c0c4beb463be9efe7f522c80052578a98058"
}
H020 = 'contact_two_synchronous_histories_from_natural_A_4f20805d'
H080 = 'contact_H080_compliant_natural_A_first_return_4f20805d'

def restore_path(a, reg):
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    run,archive=branch_archive(reg,a.grid_dir/'restart')
    with archive as z:
        pointer=json.loads(member(z,run,'source_path_progress.json'))
        check(run['script_sha256']==reg['original_script_sha256'] and
              run['script_sha256'] in (PRIOR_DISK, digest(__file__)) and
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



def measured_owner(owner, plan):
    source = inspect.getsource(owner.execute)
    def change(old, new):
        nonlocal source
        check(source.count(old) == 1, 'Changed original chronology expression ' + old)
        source = source.replace(old, new)

    h020 = owner.__name__ == H020
    model = plan['physical_model']
    if h020:
        check(model['fixture']=='compliant-sync' and model['h_mm']==.2 and
              model['allowed_shell']==632 and plan['fine_weights']==model['bands'],
              'Different H020 synchronous fixture')
        change('def execute(a):','def execute(a, unused_registration, unused_profile):')
        change('co=Contact(sh,48,1536,param.radius)',
               'co=verified_pad(a,receiving_registration,Contact,sh,48,1536,param.radius)')
    else:
        check(owner.__name__==H080 and model['fixture']=='H080-compliant-free' and
              model['allowed_shell']==633 and plan['fine_weights']==model['reference_weights'],
              'Different H080 free-pole fixture')
        change('check(actual==expected and np.array_equal(contact.rest_centers,skin0),',
               "check(contact._original_numeric_weights==expected and actual==receiving_registration['fine_weights'] and np.array_equal(contact.rest_centers,skin0),")
    change('cp=Contact(sh,96,3072,param.radius)',
           'cp=verified_pad(a,receiving_registration,Contact,sh,96,3072,param.radius)')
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
    def verified_pad(a, receiving, Contact, shell, radial, angular, radius):
        geometry = model['source_geometry'] if h020 else model['original_source']
        pad_contract = dict(receiving, physical_model=dict(centers=model['centers'], original_source=geometry))
        return shared.receiving_pads(a, pad_contract, Contact, shell, radial, angular, radius)

    namespace = dict(owner.execute.__globals__, receiving_registration=plan, verified_pad=verified_pad,
                     restore=lambda a: owner.restore(a))
    exec(compile(source,str(Path(__file__).resolve())+'::'+owner.__name__,'exec'),namespace)
    return namespace['execute']


def run(a):
    check(digest(shared.__file__)==SHARED and digest(a.registration)==a.registration_sha256 and
          digest(a.resume)==a.resume_sha256 and a.through_index==144,
          'Different registered continuation source or path')
    receiving=json.loads(a.resume.read_bytes())
    physical=json.loads(a.registration.read_bytes())
    module=receiving['owner_module']
    check(module in OWNERS and digest(BASE/'scripts'/(module+'.py'))==OWNERS[module] and
          receiving['source_registration_sha256']==a.registration_sha256 and
          receiving['physical_model']['spring_coordinates']==2,'Different original compliant source')
    for name, expected in shared.HELPERS.items():
        check(digest(BASE/'scripts'/name)==expected, 'Different source helper '+name)
    owner=importlib.import_module(module)
    check(digest(owner.__file__)==OWNERS[module], 'Different imported physical producer')
    def calculate(profile):
        target=measured_owner(owner,receiving)
        with ExitStack() as stack:
            stack.callback(setattr,shared,'restore_path',shared.restore_path)
            shared.restore_path=restore_path
            return shared.execute(a,receiving,owner,physical,profile,target)

    if module==H020:
        check(a.stage=='select' and len(receiving['coarse_weights'])==13, 'H020 coarse reference and profile')
        return calculate(None)
    source=BASE/physical['pad_profile']
    check(digest(source)==physical['pad_profile_sha256'] and
          digest(owner.profiles.__file__)==physical['implementations'][Path(owner.profiles.__file__).name],
          'Different H080 quadrature profile')
    profile=json.loads(source.read_bytes())
    if a.stage=='probe':
        return owner.profiles.probe(a,profile)
    if a.stage=='execute':
        return calculate(profile)
    methods=[('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':owner.profiles.DISABLE_AVX512}),
             ('native',{}),('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
             ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':owner.profiles.DISABLE_AVX512})]
    for label, config in methods:
        env=os.environ.copy()
        for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):
            env.pop(k,None)
        env.update(config)
        env.update({k:'1' for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS')})
        child=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile',label]
        rc=subprocess.run([*child,'--stage','probe'],env=env).returncode
        if rc not in (0,3): return rc
        if rc==0: return subprocess.run([*child,'--stage','execute'],env=env).returncode
    env=os.environ.copy()
    env.update(methods[0][1])
    env.update({k:'1' for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS')})
    child=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile','registered_inner','--stage','execute']
    return subprocess.run(child,env=env).returncode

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

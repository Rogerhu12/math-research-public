"""Continue the measured H020 fixed/free 90 degree phase field with true-source Hessian actions."""
import argparse
import json
import os
from pathlib import Path
import traceback

for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'BLIS_NUM_THREADS'):
    os.environ[name]='1'

# The underlying producer selects the recorded CPU feature set before importing NumPy.
import contact_H020_fixed90_last_G5_secants_4f20805d as producer
from contact_source_fixed_tile_cache_4f20805d import attach

np=producer.np
check, digest, raw, save=producer.check, producer.digest, producer.raw, producer.save


def restore_later(reg, out, work, registration, registration_sha, original_sha):
    rr, pack=producer.branch_archive(reg,work)
    with pack as archive:
        def data(path):
            return json.loads(producer.member(archive,rr,path))
        argv=rr['job']['args']
        check(rr['script_sha256']==reg['producer_sha256'] and rr['script_sha256'] in ("f3074cc0c9ba416f96b0efee116248a3673f76f53b48d45ee6df8f250153ccf7",digest(__file__)) and
              argv[argv.index('--registration-sha256')+1]==registration_sha,
              'The later Newton archive belongs to another hand or solver')
        entry=data('current_tangent_entry.json')
        check(entry['registration_sha256']==registration_sha and entry['original_registration_sha256']==original_sha and
              entry['registered_x_sha256']==registration['endpoint_x_sha256'],
              'The later Newton checkpoint has another measured predecessor')
        for key,h in reg['members'].items():
            check(rr['outputs'][key]['sha256']==h,'Different measured source member '+key)
        pointer=data('field/progress.json')
        name='field/optimizer_'+pointer['x_sha256']+'_'+pointer['d_sha256']+'.npz'
        check(pointer['model_contract']==registration['model_contract'] and
              pointer['observed']['operator_identity']==registration['operator_identity'] and
              rr['outputs']['field/'+pointer['file']]['sha256']==pointer['state_sha256'] and name in rr['outputs'],
              'The later Newton checkpoint has no matching displacement and material gradient')
        check(pointer['x_sha256']==reg['x_sha256'] and pointer['d_sha256']==reg['d_sha256'] and
              pointer['state_sha256']==reg['endpoint_sha256'] and pointer['observed']['projected_inf']==reg['actual']['projected_inf'] and
              rr['outputs'][name]['npy_raw_payload_sha256']['shell_gradient.npy']==reg['shell_gradient_sha256'],
              'Different retained numerical field, residual or shell gradient')
        required={'field/progress.json','field/'+pointer['file'],name}
        required.update(k for k in rr['outputs'] if k.startswith('field/') and
                        (Path(k).suffix=='.json' or k.startswith('field/terminal_arrays/')))
        for key in sorted(required):
            path=Path(key)
            check(not path.is_absolute() and '..' not in path.parts,'Invalid later field path')
            f=out/path
            f.parent.mkdir(exist_ok=True,parents=True)
            f.write_bytes(producer.member(archive,rr,key))
        (out/'current_tangent_entry.json').write_bytes(producer.member(archive,rr,'current_tangent_entry.json'))
        return pointer


def run(a):
    check(digest(a.registration)==a.registration_sha256,'Different actual H020 Newton registration')
    q=json.loads(a.registration.read_bytes())
    original=producer.BASE/q['original_registration']
    check(digest(original)==q['original_registration_sha256'] and
          digest(producer.__file__)==q['previous']['producer_sha256'] and
          digest(Path(attach.__code__.co_filename))==q['fixed_tile_cache_sha256'],
          'Different original phase producer, G5 continuation or sample implementation')
    a.out.mkdir(parents=True,exist_ok=True)
    later=a.resume
    check(later is not None and digest(later)==a.resume_sha256,'Missing measured H020 budget endpoint')
    reg_later=json.loads(later.read_bytes())
    for name,h in reg_later['implementations'].items():
        check(digest(producer.BASE/'scripts'/name)==h,'Different measured search implementation '+name)
    original_restore=producer.restore
    original_correct=producer.correct
    target={}
    cache={}
    budget=a.kernel_cache_mib

    def restore(reg,folder,work,plan,plan_sha,own):
        if not own:
            return original_restore(reg,folder,work,plan,plan_sha,False)
        check(reg==q and plan_sha==q['original_registration_sha256'],'Different original budget owner')
        restored=original_restore(q['previous'],folder,work,plan,plan_sha,True)
        pointer=json.loads((folder/'field/progress.json').read_bytes())
        name='field/optimizer_'+pointer['x_sha256']+'_'+pointer['d_sha256']+'.npz'
        check(digest(folder/'field/progress.json')==q['pointer_sha256'] and
              pointer['x_sha256']==q['endpoint_x_sha256'] and pointer['d_sha256']==q['endpoint_d_sha256'] and
              pointer['model_contract']==q['model_contract'] and pointer['state_sha256']==q['endpoint_sha256'] and
              digest(folder/'field'/pointer['file'])==q['endpoint_sha256'] and
              name==q['optimizer_path'] and digest(folder/name)==q['optimizer_sha256'] and
              digest(folder/'material_work.npz')==q['completed_material_work_sha256'],
              'Different actual H020 90-degree field, derivative or original 2218-tile work bank')
        expected=q['shell_gradient_sha256']
        if later:
            pointer=restore_later(json.loads(later.read_bytes()),folder,work/'later',q,a.registration_sha256,plan_sha)
            name='field/optimizer_'+pointer['x_sha256']+'_'+pointer['d_sha256']+'.npz'
            expected=reg_later['shell_gradient_sha256']
        with np.load(folder/name,allow_pickle=False) as bank:
            gs=bank['shell_gradient']
            meta=json.loads(bank['metadata'].item())
            check(gs.shape==(1251,) and raw(gs)==meta['shell_gradient_sha256'] and
                  (expected is None or raw(gs)==expected) and
                  meta['owner']==[q['operator_identity'],'g5t512',pointer['x_sha256'],pointer['d_sha256']],
                  'The material derivative owner or physical dimension differs')
            target.update(x=pointer['x_sha256'],d=pointer['d_sha256'],g=raw(gs),observed=pointer['observed'])
        return restored

    def current_tangent(folder,control,rule,x,d,first,keep,record,guard):
        check(raw(x)==target['x'] and raw(d)==target['d'] and not np.any(d) and
              control.W.shape==(1251,1245) and not control.soft and
              control.p.end=='free' and control.shell.h==.2 and (control.shell.K,control.shell.M)==(24,8) and
              control.p.penalty==256. and control.operator_identity==q['operator_identity'] and
              rule.name=='g5t512' and first[1].shape==(1245,) and raw(x) in rule.values and
              raw(rule.values[raw(x)][1])==target['g'],'Different current fixed-finger Newton seed')
        before=target['observed']
        for key in ('total_potential_J','membrane_J','bending_J','contact_J','finger_N',
                    'drive_torque_Nm','amplitude_ratio','projected_inf','projected_l2'):
            check(np.allclose(first[2][key],before[key],rtol=2e-7,atol=2e-8),'Different G5 quantity '+key)
        from contact_held_private_tile_transport_4f20805d import attach as map_tiles
        from contact_H020_true_source_Krylov_direction_4f20805d import correct as projected_search
        cache['g5t512']=map_tiles(rule.stream.stream,a.grid_dir,budget,
                             dict(operator=control.operator_identity,registration=a.registration_sha256),guard)
        save(a.out/'current_tangent_entry.json',dict(registration_sha256=a.registration_sha256,
             original_registration_sha256=q['original_registration_sha256'],registered_x_sha256=q['endpoint_x_sha256'],
             x_sha256=raw(x),d_sha256=raw(d),shell_gradient_sha256=target['g'],actual=first[2],
             projected_gradient_sha256=raw(first[1]),material_gradient_reused=True,
             reason='The signed fine-rule gradient at the latest fixed-finger state enters the original current Koiter/contact Newton method.'))
        accepted_x,accepted_d,actual=projected_search(folder,control,rule,x,d,first,keep,record,guard,cache['g5t512'])
        save(a.out/'krylov_exit.json',dict(x_sha256=raw(accepted_x),d_sha256=raw(accepted_d),
              actual=actual[2],original_current_G5_tangent_needed=not control.allowed(actual[2])))
        return accepted_x,accepted_d,actual

    producer.restore=restore
    producer.correct=current_tangent
    a.plan=original
    a.plan_sha256=q['original_registration_sha256']
    a.resume=a.registration
    a.resume_sha256=a.registration_sha256
    # Use the checked compressed fixed-field cache inside the current G5 stream.
    a.kernel_cache_mib=0.
    try:
        return producer.run(a)
    finally:
        producer.restore=original_restore
        producer.correct=original_correct
        save(a.out/'newton_fixed_sample_stats.json',cache)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','registration','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--resume',type=Path)
    parser.add_argument('--resume-sha256')
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    a=parser.parse_args()
    a.verify_native_only=False
    try:
        raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-4200:]))
        raise

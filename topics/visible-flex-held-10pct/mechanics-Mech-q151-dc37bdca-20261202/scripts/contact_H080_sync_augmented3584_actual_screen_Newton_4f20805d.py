"""Resume the real H080 synchronous 3584-coordinate pressure state using its existing current-tangent Newton branch."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import traceback

for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[k]='1'

import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
import contact_H080_sync_return310_M24_pressure36_4f20805d as original
import contact_H080_sync_pressure36_stationary_4f20805d as terminal


def run(a):
    check(digest(a.registration)==a.registration_sha256,'Different restart configuration')
    q=json.loads(a.registration.read_bytes())
    for k,h in q['implementations'].items():
        check(digest(BASE/'scripts'/k)==h,'Different pressure method '+k)
    path=BASE/q['physical_plan']
    check(digest(path)==q['physical_plan_sha256'],'Different pressure-window operator')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    rr,arc=branch_archive(q['source'],a.grid_dir/'original_partial')
    with arc as z:
        def read(name):return json.loads(member(z,rr,name))
        for name,h in q['source']['members'].items():check(rr['outputs'][name]['sha256']==h,'Different actual member '+name)
        error=read('failure_small.json')
        p=read('field/progress.json')
        same=read('same_state.json')
        screen=read('screen/identity.json');reference=read('reference/identity.json')
        check('Incorrect retained pressure, direct material or real finger coordinates'==error['message'] and
              'contact_pressure_joint_gradient_descent_4f20805d.py' in error['traceback'] and
              p['model_contract']==read('pressure_summary.json')['frame'] and p['observed']==same['initial'] and
              screen['owner']==reference['owner'] and screen['owner']['plan']==q['physical_plan_sha256'] and
              read('pressure_summary.json')['producer']==rr['script_sha256']==digest(original.__file__),
              'Different shape dispatch, measured field or restored reference')
        for prefix,doc in [('screen',screen),('reference',reference)]:
            for key,r in doc['arrays'].items():
                name=prefix+'/'+r['path'];v=raw_arrays(z,rr,name)['values']
                check(rr['outputs'][name]['sha256']==r['npz_sha256'] and raw(v)==r['raw_sha256'] and list(v.shape)==r['shape'],
                      'Different measured reference or added work '+key)
        def copy_state(rr,z):
            for name in rr['outputs']:
                f=Path(name)
                if (not f.is_absolute() and '..' not in f.parts and f.suffix in ('.npz','.json') and
                    (name in ('pressure_summary.json','same_state.json') or f.parts[0] in ('reference','screen','field'))):
                    dest=a.out/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(member(z,rr,name))
        copy_state(rr,z)
    if a.resume:
        check(digest(a.resume)==a.resume_sha256,'Different subsequent continuation')
        reg=json.loads(a.resume.read_bytes())
        later,pack=branch_archive(reg,a.grid_dir/'later')
        with pack as zz:
            log=json.loads(member(zz,later,'pressure_summary.json'))
            check(later['script_sha256']==digest(__file__) and log['producer']==digest(original.__file__)
                  and log['frame']==p['model_contract'] and log['plan']==q['physical_plan_sha256'],
                  'Different subsequent physical history')
            copy_state(later,zz)
    ptr=json.loads((a.out/'field'/'progress.json').read_bytes())
    state=a.out/'field'/ptr['file']
    check(digest(state)==ptr['state_sha256'] and ptr['model_contract']==p['model_contract'] and
          ptr['origin']==p['origin'] and ptr['rule']=='g5t512','Different owned local field')
    with np.load(state,allow_pickle=False) as data:
        xx,dd=data['x'].copy(),data['d'].copy()
        check(raw(xx)==ptr['x_sha256'] and np.array_equal(dd,np.zeros(2)) and raw(dd)==ptr['d_sha256'],'Different return placement')
    gf=a.out/'field'/('saved_g5_'+raw(xx)+'.npz')
    with np.load(gf,allow_pickle=False) as d:
        gs=d['gradient'].copy();md=json.loads(d['metadata'].item())
        check(gs.shape==xx.shape==(3591,) and md['owner']==ptr['observed']['operator_identity'] and
              md['x']==raw(xx) and md['g']==raw(gs),'Different measured terminal shell gradient')
    prev=terminal.stationary_field
    def current(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes):
        # The original driver has now authenticated its six frozen model imports.
        import contact_pressure_joint_gradient_descent_4f20805d as gradient
        prior=gradient.correct
        try:
            check(ctrl.W.shape==(3591,3584) and ctrl.A.shape==(7,3591) and not ctrl.soft and
                  ctrl.p.end=='sync' and ctrl.p.gap=='fixed' and ctrl.p.penalty==256. and
                  ctrl.operator_identity==ptr['observed']['operator_identity'] and contract==ptr['model_contract'] and
                  high.name=='g5t512' and high.traversals==0,'Different loaded material or fingertip operator')
            high.bind_signed(xx,md['Nmm'],gs,md['material'])
            now=ctrl.read(high,xx,dd)
            was=ptr['observed']
            keys=('shell_J','total_potential_J','finger_N','finger_area_mm2','upper_drive_torque_Nm','lower_drive_torque_Nm',
                  'projected_inf','projected_l2','amplitude_ratio')
            check(now[1].shape==(3584,) and all(np.allclose(now[2][k],was[k],rtol=2e-7,atol=2e-8) for k in keys) and
                  high.traversals==0 and now[2]['proper_pose'] and now[2]['constraint_residual']<1e-7,
                  'The actual G5 field or both controlled moments did not replay')
            if ptr['state_sha256']==p['state_sha256']:
                check(np.allclose(now[1][3548:],same['new_work'],rtol=2e-7,atol=2e-8) and
                      np.isclose(np.max(abs(now[1][:3548])),same['original_residual_inf'],rtol=2e-7,atol=2e-8),
                      'Different registered virtual work at the original screen')
            save(a.out/'replayed_pressure_state.json',dict(original_registration=a.registration_sha256,
               source=q['source'],screen=screen['owner'],state=ptr['state_sha256'],x=raw(xx),d=raw(dd),gradient=raw(gs),
               original_added_work=same['new_work'],actual=now[2],prior_classification='unassessed at expanded nonstationary point',
               material_traversals_before_continuation=high.traversals))
            def start_newton(control,rule,x,d,at,keep,event,deadline):
                check(control is ctrl and rule is high and raw(x)==raw(xx) and raw(d)==raw(dd) and
                      np.allclose(at[1],now[1],rtol=2e-7,atol=2e-8),'Different current Newton start')
                event(dict(method='continue into the original current material and fingertip tangent',state=ptr['state_sha256']))
                return x,d,at
            gradient.correct=start_newton
            return prev(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes)
        finally:gradient.correct=prior
    terminal.stationary_field=current
    opts=argparse.Namespace(plan=path,plan_sha256=q['physical_plan_sha256'],cache=a.cache,grid_dir=a.grid_dir,out=a.out,
        read_parent_only=False,resume=None,resume_sha256=None,minutes=a.minutes,tile_rings=a.tile_rings,kernel_cache_mib=a.kernel_cache_mib)
    try:return original.run(opts)
    finally:terminal.stationary_field=prev


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('registration','cache','grid-dir','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--registration-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--tile-rings',type=int,default=4)
    ap.add_argument('--kernel-cache-mib',type=float,default=7500.);a=ap.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):ap.error('Provide both resume path and checksum')
    try:sys.exit(run(a))
    except Exception as error:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(error).__name__,message=str(error),traceback=traceback.format_exc()[-5000:]))
        raise

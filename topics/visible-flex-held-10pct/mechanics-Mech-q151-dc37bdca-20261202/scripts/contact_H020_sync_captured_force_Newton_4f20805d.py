"""Load either measured thin synchronous force field in the exact coordinates captured by its source calculation."""
import json
from hashlib import sha256

import os
for thread_variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[thread_variable]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def read(q, folder, *, materialize_native=True):
    r,pack=branch_archive(q['anchor'],folder)
    origin=q['anchor']
    with pack as z:
        for k,sha in origin['members'].items():
            check(r['outputs'][k]['sha256']==sha,'Changed signed budget member '+k)
        def doc(name):return json.loads(member(z,r,name))
        pfile=origin['pointer']
        status=doc('single_force_progress.json');p=doc(pfile)
        base=pfile.rsplit('/',1)[0]+'/'
        xstate=raw_arrays(z,r,base+p['file']);x=xstate['x'];d=xstate['d']
        meta=json.loads(xstate['metadata'].item());gfile=base+'saved_g5_'+raw(x)+'.npz'
        source=raw_arrays(z,r,gfile);g=source['gradient'];contract=p['model_contract']
        gm=json.loads(source['metadata'].item())
        obs=p['observed'];own=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        target=(contract['fixture'],contract['index'],p['origin']['direction'])
        expected={('h020-fixed-sync',54,'increasing'):(.2,'fixed',270.,'frames.json','files',0),
                  ('h020-compliant-sync',13,'increasing'):(.2,'compliant',65.,'frames.json','files',2)}
        check(target in expected,'Different synchronous hand or time branch')
        h,gap,theta,frame_file,table,nf=expected[target]
        source_frame=doc(frame_file);audit=doc('frame_identity_audit.json')
        cap=doc('captured_native/capture.json')
        check(r['solver_step']=='failure' and r['script_sha256']==origin['producer_sha256']
              and r['job']['args'][r['job']['args'].index('--plan-sha256')+1]==status['continuation_plan']==origin['producer_plan_sha256']
              and doc('failure_small.json')['error']=='TimeoutError' and status['stage']=='G5 accepted descent'
              and status['target']==q['target'] and status['active_pointer']==pfile and status['last']==obs
              and status['original_frame_sha256']==r['outputs'][frame_file]['sha256']
              and not status['frame_raw_equal'] and not audit['raw_owner_equal'] and audit['allowed_difference_classes']
              and status['capture_sha256']==audit['capture_sha256']==r['outputs']['captured_native/capture.json']['sha256']
              and cap['owner']==audit['current_owner']==contract['current_native_chart']
              and cap['owner']['source_geometry']==r['source_fields_sha256'] and len(cap['arrays'])==84,
              'Different source chart, calculation stage or budget')
        check((p['rule'],meta['rule'],contract['gap'],contract['end'],contract['contact'])==
              ('g5t512','g5t512',gap,'sync',[48,1536,128.,1.]) and
              abs(contract['theta_deg']-theta)<1e-12 and meta['origin']==p['origin'] and meta['model_contract']==contract
              and meta['observed']==obs and obs['source_rule']=='g5t512' and
              x.shape==g.shape==(639,) and d.shape==(2,) and raw(x)==p['x_sha256']==obs['x_sha256']==gm['x']
              and raw(d)==p['d_sha256']==obs['d_sha256'] and np.array_equal(d,obs['finger_travel_mm'])
              and (np.all(d>0) if nf else not np.any(d))
              and gm['owner']==own and raw(g)==gm['g']==status['gradient_sha256']==origin['shell_gradient_sha256']
              and abs(gm['Nmm']/1000.-obs['shell_J'])<1e-12 and obs['proper_pose']
              and obs['constraint_residual']<1e-7 and obs['projected_inf']>2e-5
              and origin['members'][base+p['file']]==p['state_sha256'],'Different last measured displacement, spring or physical gradient')
        material=doc('physical_frame_audit.json')
        source=doc('source_field_replay.json')
        accepted=doc('accepted_field_replay.json')
        changed={tuple(item['path']) for item in audit['differences']}
        phase=cap['owner']['phase']['added']
        check(changed=={('coordinates','y0')}|{('phase','native_coefficients',k) for k in phase}
              and len(phase)==12 and material['normalized_direct_six_jet_comparison']['passed']
              and len(material['natural_direct_separate_jets'])==4 and len(material['natural_actions'])==14
              and material['signed_A']==contract['A'] and material['signed_W']==contract['W']
              and material['signed_H0']==source_frame[table]['H0']['raw_sha256']
              and source['passed'] and source['material_gradient_size']==639 and accepted['passed']
              and accepted['proper_pose'] and accepted['normalized_control_residual']<1e-7,
              'Earlier chart replay or the seven physical controls differ')
        migration=dict(original_owner=audit['original_owner'],current_owner=audit['current_owner'],
                       changed_paths=[v['path'] for v in audit['differences']],
                       original_source_projected_force_difference_inf=source['original_W_gradient_difference_inf'],
                       maximum_control_row_relative=max(material['physical_control_row_relative']),
                       maximum_new_column_jet_relative=max(v['relative_L2'] for v in material['normalized_direct_six_jet_comparison']['columns']),
                       original_reference_files={k:r['outputs'][k]['sha256'] for k in
                       ('frame_identity_audit.json','physical_frame_audit.json','source_field_replay.json','accepted_field_replay.json')})
        if gap=='fixed':
            earlier=doc('numeric_migration.json')
            check(earlier['current_contract']==contract and earlier['source_check_sha256']==migration['original_reference_files']['source_field_replay.json']
                  and earlier['endpoint_check_sha256']==migration['original_reference_files']['accepted_field_replay.json']
                  and earlier['natural_and_control_check_sha256']==migration['original_reference_files']['physical_frame_audit.json'],
                  'Different migration of the earlier fixed-gap iterate')
            migration['earlier_fixed_iterate']=r['outputs']['numeric_migration.json']['sha256']
        def arr(ref):
            vv=raw_arrays(z,r,ref['path'])['values']
            check(raw(vv)==ref['raw_sha256'] and list(vv.shape)==ref['shape']
                  and r['outputs'][ref['path']]['sha256']==ref['npz_sha256']
                  and ('dtype' not in ref or vv.dtype.str==ref['dtype']),'Different raw archived array '+ref['path'])
            return vv
        frame={k:arr(source_frame[table][k]) for k in ('H0','A_sync','W_sync')}
        check((frame['H0'].shape,frame['A_sync'].shape,frame['W_sync'].shape)==((639,639),(7,639),(639,632))
              and raw(frame['A_sync'])==contract['A'] and raw(frame['W_sync'])==contract['W'],
              'Different native material reference or seven controlled rows')
        values={}
        for name,ref in cap['arrays'].items():
            v=arr(ref)
            if materialize_native:
                values[name]=v
            del v
        measured=dict(registration=origin,fixture=contract['fixture'],original_stage=status['stage'],initial=status['start'],
                      last=obs,owner=own,field_sha256=p['state_sha256'],material_gradient_sha256=raw(g),raw_geometry_arrays=len(cap['arrays']),
                      frame={k:dict(shape=list(v.shape),raw_sha256=raw(v)) for k,v in frame.items()},
                      actual_theta_deg=contract['theta_deg'],remaining_stationarity=obs['projected_inf'],allowed=632+nf,
                      equilibrium_accepted=False,source_integrations=0,producer_chart_replay=migration)
    return dict(arrays=values,native=cap,frame=frame,x=x,d=d,g=g,header=gm,origin=p['origin'],contract=contract,
                observed=obs,receipt=measured,h=h,gap=gap,owner=own,geometry=r['source_fields_sha256'])


def main():
    import argparse
    from pathlib import Path
    import traceback
    from contact_F15_30deg_fine_4f20805d import digest,save
    import contact_two_sync_budget_measured_Newton_4f20805d as core

    ap=argparse.ArgumentParser(description=__doc__)
    for option in ('cache','out','grid-dir','plan'):
        ap.add_argument('--'+option,required=True,type=Path)
    ap.add_argument('--plan-sha256',required=True)
    ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--minutes',type=float,default=270.)
    ap.add_argument('--kernel-cache-mib',type=float,default=7000.);ap.add_argument('--tile-rings',type=int,default=4)
    ap.add_argument('--verify-only',action='store_true');ap.add_argument('--replay-only',action='store_true')
    a=ap.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):ap.error('Incomplete partial archive registration')

    def restore(args):
        if not args.resume:return
        check(digest(args.resume)==args.resume_sha256,'Changed partial registration')
        registration=json.loads(args.resume.read_bytes())
        record,pack=branch_archive(registration,args.grid_dir/'partial')
        with pack as z:
            progress=json.loads(member(z,record,'sync_newton_progress.json'))
            # The workflow records this thin reader as its entry. The shared solver records its own source.
            check(record['script_sha256']==digest(__file__) and progress['producer_sha256']==digest(core.__file__)
                  and record['job']['args'][record['job']['args'].index('--plan-sha256')+1]==progress['plan_sha256']==args.plan_sha256,
                  'Different thin workflow, shared Newton solver, or signed physical parent')
            for name in record['outputs']:
                rel=Path(name)
                if rel.is_absolute() or '..' in rel.parts or rel.suffix not in ('.json','.npz'):continue
                if name=='sync_newton_progress.json' or rel.parts[0]=='field':
                    dest=args.out/rel
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    dest.write_bytes(member(z,record,name))

    default_reader,default_recover=core.read,core.recover
    core.read,core.recover=read,restore
    try:return core.run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc)[:500],trace=traceback.format_exc()[-2200:]))
        raise
    finally:core.read,core.recover=default_reader,default_recover


if __name__=='__main__':
    raise SystemExit(main())

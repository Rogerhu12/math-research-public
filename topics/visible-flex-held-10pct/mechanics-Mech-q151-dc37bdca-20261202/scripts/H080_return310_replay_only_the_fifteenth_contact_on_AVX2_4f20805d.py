"""Compare the known 4096 shell gradient to the original contact reaction."""
import argparse
from io import BytesIO
import json
import os
from pathlib import Path
import time
import traceback
from types import SimpleNamespace
from unittest.mock import patch
import urllib.request
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
os.environ['OPENBLAS_CORETYPE']='Zen'
os.environ['NPY_DISABLE_CPU_FEATURES']='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
FRAME=["scripts/restore_H080_return310_measured_windows_and_proposal_coordinates_4f20805d.py","50e1a03c63e529b54d4b51b571ea023daa4473555c117b82da1724a08b3e509c"]
PRESSURE=["parameters/H080_return310_match_original_pressure_blocks_on_retained_M24_4f20805d.json","a7f997a744b65ccfe6d77ee2bc56598e0157a6c4356686071b7a1283321d0b14"]
PHYSICAL=["parameters/contact_H080_return310_continue_the_saved_physical_trial_in_reconstructed_pressure_coordinates_4f20805d.json","e37c980b3ea589944dc31b4c2c42580aefd0f35f8288d328f7a270a669efdac9"]
OUT='actual_H080_return310_step15_original_contact_and_columns.json'
src=io.module(FRAME)
probe=io.module(src.OBSERVER)
provider=io.module(probe.PROVIDER)
direct=io.module(probe.DIRECT)
check=io.require
raw=probe.raw


def read_archive(a,binding,members,label):
    path=provider.archive_to(binding,a.grid_dir/label)
    out={}
    with ZipFile(path) as bank:
        check(len(set(bank.namelist()))==len(bank.namelist()),'Repeated archive path')
        for name,ref in members.items():
            body=provider.read_member(bank,ref)
            with np.load(BytesIO(body),allow_pickle=False) as f:
                check(set(f.files)==set(ref['arrays']),'Different array set')
                values={}
                for k,meta in ref['arrays'].items():
                    v=f[k].copy()
                    check(v.dtype==np.float64 and list(v.shape)==meta['shape'] and
                          raw(v)==meta['raw'] and np.isfinite(v).all(),'Different array '+name+':'+k)
                    values[k]=v
                out[name]=values
    return out


def original_pressure(a,q):
    r=io.doc(q['observed'])
    arc=q['archive']
    plan=io.doc(r['plan'])
    check(r['plan']==PRESSURE and plan['target_run']==47455070554 and
          str(arc['run_id'])==r['run'] and arc['archive_name']=='q151-extension-%d-1-%s'%(
              arc['run_id'],plan['case']) and r['material_border_equal'] and r['cache_ready']
          and r['expected']==r['actual'] and all(r['equal'].values()) and
          r['derived']['common_native_metric'] and set(r['retained'])=={'cross','small','top','local'},
          'Original 36-direction blocks not recovered')
    records=read_archive(a,q,r['retained'],'pressure36_zip')
    values={k:m['values'] for k,m in records.items()}
    check({k:raw(v) for k,v in values.items()}==r['expected'],'Different original pressure blocks')
    return values


def fill(frame,blocks,result):
    A=frame.ctrl.ex.constraint_rows
    W=frame.ctrl.W.copy()
    H=frame.model_H.copy()
    W[:3555,3548:3584]=blocks['top']
    W[3555:3591,3548:3584]=blocks['local']
    H[:3555,3555:3591]=blocks['cross']
    H[3555:3591,:3555]=blocks['cross'].T
    H[3555:3591,3555:3591]=blocks['small']
    prior=direct.signed(direct.FIRST)
    result['original_matrices']=ids=direct.matrix_ids((A,W,H))
    check(ids=={k:prior['fine_direction_model'][k] for k in ids} and
          [ids['A'],ids['W']]==prior['frame_A_W'] and
          raw(W[:3591,:3584])=='d499946dac780e8aa34261476f3ebe6fe63e29eeb351d04d48909d18609ec9ad'
          and not np.any(W[3591:,:3584]) and not np.any(W[3603:,:3596]),
          'Whole original control, directions or natural matrix differs')
    result['normalized_control_defect']=float(np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W)))
    check(result['normalized_control_defect']<1e-7,'Original pose leakage')
    return W

def observables(row):
    q=row['quadrature_strain_extrema']
    v={k:row[k] for k in ('membrane_J','bending_J','shell_J')}
    v.update({k+'_max_abs_strain':max(abs(q[k+'_min']),abs(q[k+'_max'])) for k in ('middle','exterior','interior')})
    return v


def read_accepted_endpoint(a,p):
    import hashlib
    ref=p['fifteenth']
    doc=io.doc(ref['observation'])
    authority=io.doc(ref['reader_request'])
    arc=ref['archive']
    check(authority['archive']==arc and authority['physical_plan']==PHYSICAL and
          doc['total_physical_updates']==15 and doc['inherited_physical_prefix']==14 and
          len(doc['accepted_updates'])==1 and doc['current']==doc['new_coordinate_current'] and
          doc['primary']==doc['new_coordinate_primary'],'Different continuation')
    last=doc['accepted_updates'][0]
    obs=doc['current']
    r=doc['primary']
    check(last['i']==14 and last['x']==r['x']==obs['x_sha256'] and
          last['d']==r['d']==obs['d_sha256'] and obs['source_rule']==r['rule']=='g5t4096'
          and obs['constraint_residual']<1.e-7 and obs['proper_pose'] and
          last['residual']==obs['projected_inf']<2.e-5,'Different physical correction')
    path=provider.archive_to(ref,a.grid_dir/'trial_field_zip')
    with ZipFile(path) as bank:
        check(len(set(bank.namelist()))==len(bank.namelist()),'Repeated archived member')
        def member(name,limit):
            z=bank.getinfo(name)
            check(0<z.file_size<limit,'Oversized physical member')
            return bank.read(z)
        rec=member('return310_current_measured_physical_field.json',100000)
        check(hashlib.sha256(rec).hexdigest()==ref['observation'][1],'Different actual source report')
        head='new_proposal_coordinates/'
        b=member(head+'accepted_material_field.npz',5000000)
        with np.load(BytesIO(b),allow_pickle=False) as f:
            x,d=f['x'].copy(),f['d'].copy()
            meta=json.loads(f['metadata'].item())
            check(meta['payload'][:2]==[raw(x),raw(d)]==[last['x'],last['d']] and
                  [meta['history'][-1][key] for key in ('x','d')]==meta['payload'][:2]
                  and x.shape==(3606,) and not np.any(d),'Changed accepted point')
        root=head+'fields/'+raw(x)+'_'+raw(d)+'/g5t4096/'
        reported=json.loads(member(root+'observed.json',100000))
        check(reported['actual']==obs and reported['arrays']==r['arrays'],'Different signed observation')
        def vector(key,n):
            ref=r['arrays'][key]
            check(io.safe(ref['path']).parts[0]=='reference_arrays','Unexpected saved force location')
            payload=member(root+ref['path'],5000000)
            check(hashlib.sha256(payload).hexdigest()==ref['npz_sha256'],'Changed saved array')
            with np.load(BytesIO(payload),allow_pickle=False) as f:y=f['values'].copy()
            check(y.shape==(n,) and y.dtype==np.float64 and np.isfinite(y).all() and
                  raw(y)==ref['raw_sha256'],'Different saved gradient')
            return y
        gs=vector('shell_gradient',3606)
        pp=vector('projected_total',3599)
    return x,d,gs,pp,doc


def measure(a,p,result):
    physical=io.doc(PHYSICAL)
    mode=p['mode']
    check(mode=='g5t4096','Different original rule')
    result.update(mode=mode,threshold=p['threshold'],field=p['fifteenth'],accepted=15)
    for key,ref in p['implementation'].items():
        io.signed(ref)
    x,d,g,recorded,doc=read_accepted_endpoint(a,p)
    old=doc['current']
    result.update(point=[raw(x),raw(d)],shell_gradient_4096=raw(g),
                  stored_projection=raw(recorded),retained_field_verified=True)
    blocks=original_pressure(a,p['reference'])
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>deadline:raise TimeoutError('Matched independent rule stopped')
    stage=SimpleNamespace(cache=a.cache,grid_dir=a.grid_dir/'build',out=a.grid_dir/'build'/'output',
                          minutes=a.minutes,tile_rings=4,kernel_cache_mib=0.)
    stage.out.mkdir(exist_ok=True,parents=True)
    with src.measured_frame(stage,physical['measured_archive'],guard) as frame:
        ctrl=frame.ctrl
        check(raw(ctrl.W)==doc['entry']['actual_W'] and
              raw(frame.model_H)==doc['entry']['proposal_metric'] and
              ctrl.operator_identity==old['operator_identity'] and not ctrl.soft,
              'Different physical proposal coordinates')
        W=fill(frame,blocks,result)
        from contact_F15_native_frame_replay_4f20805d import preserve_arrays
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_H040_strain_peak_material_windows_4f20805d import compare
        import contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d as common
        order,nt,cap=dict(g5t4096=(5,4096,32),g5t2048=(5,2048,32),g3t2048=(3,2048,16))[mode]
        rule=frame.make(order,nt,cap,0.)
        control=ctrl.W
        ctrl.W=W
        target=a.out/'sources'/mode
        target.mkdir(parents=True,exist_ok=True)
        try:
            check([rule.stream.rule[k] for k in ('order','nt','cap_panels')]==[order,nt,cap] and
                  rule.name==mode,'Different quadrature')
            if mode=='g5t4096':
                rule.bind_signed(x,1000*old['shell_J'],g,old)
            else:
                common.radial(target,ctrl,x,d,rule,frame.origin)
            _,proj,obs=ctrl.read(rule,x,d)
            force=rule(x)[1]
            check(rule.traversals==int(mode!='g5t4096') and obs['x_sha256']==raw(x) and
                  obs['d_sha256']==raw(d) and obs['source_rule']==mode and
                  proj.shape==(3599,) and np.isfinite(proj).all(),'Different field source')
        finally:
            rule.stream.close()
        def peak(z):return float(np.max(abs(z)))
        ec,gc,gd,mo,stats=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
        total=force+gc
        check(raw(W.T@total)==raw(proj) and abs(ec/1000-obs['contact_J'])<1.e-14,
              'Inconsistent physical projection')
        retained=np.r_[0:3548,3584:3599]
        refs=preserve_arrays(target,dict(shell_gradient=force,contact_gradient=gc,
                             total=total,projected_total=proj))
        result.update(new_shell_integrations=rule.traversals,observation=obs,arrays=refs,
                      projected=raw(proj),governing_index=int(np.argmax(abs(proj))),index_origin=0,
                      governing_signed=float(proj[np.argmax(abs(proj))]),
                      original_3599_inf=peak(proj),original_36_inf=peak(proj[3548:3584]),
                      original_3563_inf=peak(proj[retained]),stationary_on_this_rule=ctrl.allowed(obs))
        result['versus_4096']={k:compare(observables(obs)[k],v) for k,v in observables(old).items()}
        result['reactions']={k:compare(obs[k],old[k],near_zero=True) for k in
                             ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')}
        result['passes_this_source']=bool(ctrl.allowed(obs) and
              all(r['within_two_percent'] is True for r in result['versus_4096'].values()) and
              all(r['within_two_percent'] is not False for r in result['reactions'].values()))
        if mode=='g5t4096':
            replay=control.T@total
            check(raw(force)==raw(g) and raw(proj[retained])==raw(replay[retained]),
                  'Changed recorded gradient or unchanged columns')
            result.update(known_3563_identical=raw(recorded[retained])==raw(proj[retained]),
                          known_3563_max_abs=peak(proj[retained]-recorded[retained]),
                          proposal_replay_max_abs=peak(replay-recorded),
                          contact_energy_difference_J=ec/1000-old['contact_J'],
                          replay_identical=raw(recorded)==raw(replay))
            result['passes_this_source'] &= (result['replay_identical'] and
                     abs(result['contact_energy_difference_J'])<=1.e-14)
            first=io.doc(p['observed_faces'])
            check(first['complete'] and first['mode']==mode and first['stationary_on_this_rule']
                  and first['point']==result['point'] and first['field']==p['fifteenth']
                  and first['shell_gradient_4096']==raw(force)
                  and first['stored_projection']==raw(recorded)
                  and first['original_matrices']==result['original_matrices']
                  and first['face_comparison']['passes'],'Different stored physical field or face grids')
            result.update(faces=first['faces'],face_comparison=first['face_comparison'],
                          face_source=p['observed_faces'],new_face_evaluations=0)
        result['complete']=True


def run(a):
    plan=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(plan)
    check(p['entry']==[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)] and
          p['case']==os.environ['CASE'] and p['threshold']==2.e-5 and p['physical']==PHYSICAL and p['frame']==FRAME,'Changed authority for matching reference')
    a.out.mkdir(parents=True,exist_ok=True)
    a.minutes=270.
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    ft=np._core._multiarray_umath.__cpu_features__
    report=dict(plan=plan,run=os.environ['GITHUB_RUN_ID'],native={k:bool(ft.get(k)) for k in
                ('AVX512F','AVX2','FMA3')},blas=os.getenv('OPENBLAS_CORETYPE'),
                numpy=os.getenv('NPY_DISABLE_CPU_FEATURES'),equilibrium_solves=0,
                new_shell_integrations=0,new_accepted_steps=0,complete=False,passes_this_source=None,
                threshold=p['threshold'],source=os.environ['GITHUB_SHA'])
    transport=io.module(provider.TRANSPORT)
    limits=io.module(provider.RATE)
    check(io.digest(Path(transport.recover.__file__))==limits.ORIGINAL_SHA256,
          'Different original transport')
    waiter=limits.RateWait(urllib.request.OpenerDirector.open,time.time()+limits.WAIT_BUDGET_SECONDS)
    def limited(opener,fullurl,*args,**kw):
        return waiter.open(opener,fullurl,*args,**kw)
    try:
        with patch.object(urllib.request.OpenerDirector,'open',limited):
            measure(a,p,report)
    except Exception as exc:
        report.update(reason=str(exc),trace=traceback.format_exc()[-3100:])
        raise
    finally:
        probe.save(a.out/OUT,report)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())

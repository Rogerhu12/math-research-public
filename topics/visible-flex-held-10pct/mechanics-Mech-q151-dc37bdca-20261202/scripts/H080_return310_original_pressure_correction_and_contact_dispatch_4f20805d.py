"""Project a saved physical g5t4096 field on all original 3599 directions.

Keep the measured 2048 control rows and both inherited peak extensions. Replace
only the four 36-column arrays, verify the entire old W and H0, and check the
original stored projections on all 3563 unchanged columns. No shell traversal.
"""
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
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
FRAME=["scripts/restore_H080_return310_measured_windows_and_proposal_coordinates_4f20805d.py","50e1a03c63e529b54d4b51b571ea023daa4473555c117b82da1724a08b3e509c"]
PRESSURE=["parameters/H080_return310_match_original_pressure_blocks_on_retained_M24_4f20805d.json","a7f997a744b65ccfe6d77ee2bc56598e0157a6c4356686071b7a1283321d0b14"]
PHYSICAL=["parameters/contact_H080_return310_continue_the_saved_physical_trial_in_reconstructed_pressure_coordinates_4f20805d.json","e37c980b3ea589944dc31b4c2c42580aefd0f35f8288d328f7a270a669efdac9"]
OUT='actual_H080_return310_original_3599_directions.json'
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

def measure(a,p,result):
    physical=io.doc(PHYSICAL)
    saved=io.doc(p['readback'])
    check(saved['physical_plan']==PHYSICAL==saved['origin']['plan'] and
          physical['entry']==saved['origin']['entry'] and saved['archive_read_complete'] and
          saved['origin']['run_id']==saved['archive']['run_id'] and
          saved['archive']['source_commit']==saved['origin']['source_commit'] and
          saved['original_trial_decision']['accepted'] and saved['physical_accepted_count']==14,
          'Expected original accepted physical transition from step 13')
    now=saved['committed_new_search']
    ref=saved['original_trial_decision']['arrays']
    arrays=read_archive(a,saved,dict(field=ref),'trial_field_zip')['field']
    x,d,g,recorded=(arrays[k] for k in ('x','d','shell_gradient','new_projected_total'))
    check(now['current_point']==[raw(x),raw(d)]==saved['current_point'] and
          raw(g)==now['shell_gradient_raw'] and raw(recorded)==now['projected_total_raw'] and
          g.shape==x.shape==(3606,) and recorded.shape==(3599,) and not np.any(d) and
          now['actual']['source_rule']=='g5t4096','Different literal accepted field')
    result.update(point=now['current_point'],accepted=saved['physical_accepted_count'],
                  shell_gradient=raw(g),stored_projection=raw(recorded))
    blocks=original_pressure(a,p['reference'])
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>deadline:raise TimeoutError('Restoring the measured frame')
    stage=SimpleNamespace(cache=a.cache,grid_dir=a.grid_dir/'build',out=a.grid_dir/'build'/'output',
                          minutes=a.minutes,tile_rings=4,kernel_cache_mib=0.)
    stage.out.mkdir(exist_ok=True,parents=True)
    with src.measured_frame(stage,physical['measured_archive'],guard) as frame:
        ctrl=frame.ctrl
        before=saved['coordinate_frame']
        check(raw(ctrl.W)==before['references']['actual_W'] and
              raw(frame.model_H)==before['references']['proposal_metric'] and
              ctrl.operator_identity==before['operator'] and not ctrl.soft,
              'Different physical proposal coordinates')
        W=fill(frame,blocks,result)
        ec,gc,gd,mo,_=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
        total=g+gc
        check(np.isfinite(total).all() and total.shape==x.shape,'Invalid resultant')
        replay=ctrl.W.T@total
        projected=W.T@total
        retained=np.r_[0:3548,3584:3599]
        def peak(z):return float(np.max(abs(z)))
        check(np.isfinite(projected).all() and np.isfinite(replay).all(),'Invalid projection')
        same=raw(replay)==raw(recorded)
        untouched=raw(projected[retained])==raw(recorded[retained])
        result.update(contact_raw=raw(gc),total_raw=raw(total),contact_J=float(ec/1000),
            contact_energy_difference_J=float(ec/1000-now['actual']['contact_J']),
            actual_projection=raw(projected),replayed_projection=raw(replay),
            replay_identical=same,known_3563_identical=untouched,
            proposal_replay_max_abs=peak(replay-recorded),
            known_3563_max_abs=peak(projected[retained]-recorded[retained]),
            delta_unchanged_reprojection=peak(projected[retained]-replay[retained]),
            old_36_signed=projected[3548:3584].tolist(),
            original_36_inf=peak(projected[3548:3584]),
            proposal_36_inf=peak(recorded[3548:3584]),
            original_3563_inf=peak(projected[retained]),original_3599_inf=peak(projected),
            governing_index=int(np.argmax(abs(projected))),index_origin=0,
            governing_signed=float(projected[np.argmax(abs(projected))]))
        # Read a second, independent value of the very small correction. Never
        # overwrite the original projection or use this estimate as a pass.
        col=slice(3548,3584)
        wx=W[:,col]
        px=ctrl.W[:,col]
        diff=wx.astype(np.longdouble)-px
        adjust=diff.T@total.astype(np.longdouble)
        anchored=recorded[col].astype(np.longdouble)+adjust
        values=np.array([np.sum(np.abs(diff[:,j]*total),dtype=np.longdouble)
                         for j in range(36)])
        diag=dict(width_of_longdouble=int(np.finfo(np.longdouble).nmant),
                  old36_delta_column_inf=peak(diff),old36_delta_column_L2=peak(np.linalg.norm(diff,axis=0)),
                  old36_largest_absolute_sum=peak(values),
                  old36_delta_dot_current_force=peak(adjust),
                  anchored_original36_inf=peak(anchored),
                  anchored_vs_recomputed_original36=peak(anchored-projected[col]),
                  retained_3563_peak=peak(recorded[retained]),
                  retained_max_coordinate=int(retained[np.argmax(abs(recorded[retained]))]),
                  use_for_stationarity=False)
        check(peak(recorded[retained])>p['threshold'] or saved['physical_accepted_count']>14,
              'Changed 14th step evidence')
        result['comparison']=diag
        if result.get('accepted')==14:
            prior=io.doc(p['earlier_read'])
            check(prior['original_matrices']==result['original_matrices'] and
                  prior['point']==result['point'] and prior['shell_gradient']==result['shell_gradient']
                  and prior['stored_projection']==result['stored_projection'],'Different field')
            result['earlier_read_values']=dict(contact_raw_equal=prior['contact_raw']==raw(gc),
                absolute_energy_change_J=abs(prior['contact_J']-result['contact_J']),
                pressure36_change=peak(np.asarray(prior['old_36_signed'])-projected[col]),
                stationary_measure_change=abs(prior['original_3599_inf']-peak(projected)))
        check(same and untouched and abs(result['contact_energy_difference_J'])<=1.e-14,
              'Contact or projection replay differed; do not accept this read')
        result.update(complete=True,passes_this_source=peak(projected)<=p['threshold'])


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
    prev=io.doc(p['earlier_read'])
    check(prev['plan']==p['earlier_request'] and prev['accepted']==14 and
          prev['native']['AVX2'] and not prev['native']['AVX512F'] and
          prev['delta_unchanged_reprojection']==0 and not prev['complete'],
          'Different original dual-coordinate comparison')
    report['previous_read']=p['earlier_read']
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

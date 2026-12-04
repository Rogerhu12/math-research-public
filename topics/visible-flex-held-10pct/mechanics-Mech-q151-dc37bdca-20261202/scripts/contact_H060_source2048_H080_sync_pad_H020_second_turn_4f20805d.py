"""Reconcile the actual 2048-angle .6 mm field, the .8 mm synchronous finer-pad replay, and the .2 mm soft/free second turn."""
import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np


def check(test,message):
    if not test:raise ValueError(message)


def sha(b):return hashlib.sha256(b).hexdigest()
def raw(v):return sha(np.ascontiguousarray(v).tobytes())


def read(a,key):
    reg=a['sources'][key];folder=Path(a['archive_directory'])
    runpath=Path(a['project_directory'])/reg['receipt_path'];rb=runpath.read_bytes()
    check(sha(rb)==reg['receipt_sha256'],'Different official receipt')
    rr=json.loads(rb);p=folder/(str(reg['artifact_id'])+'.zip')
    check(p.stat().st_size==reg['zip_bytes'] and sha(p.read_bytes())==reg['zip_sha256'] and
          rr['source_sha']==reg['source_sha'] and rr['case']==reg['case'] and rr['run_id']==reg['run'] and
          rr['solver_step']=='success','Wrong actual run or ZIP')
    def member(z,k):
        b=z.read(k);i=rr['outputs'][k]
        check(sha(b)==i['sha256'] and len(b)==i['bytes'],'Different actual member '+k)
        return b
    with ZipFile(p) as z:
        doc=json.loads(member(z,'native_second_cycle_summary.json'));fixture=doc['continuing_fixture'];c=doc['cases'][fixture]
        rows=list(csv.DictReader(io.StringIO(member(z,c['table']).decode())))
        check(fixture==reg['fixture'] and c['stage']=='completed actual second cycle' and len(rows)==144
              and c['computed_or_restored']==144,'Different second turn')
        previous=None;last_x=c['first_terminal_x_sha256'];last_d=c['first_terminal_travel_sha256']
        status=Counter();source=Counter();stationary=0;nearby=[];exact=[];press=[];force=[];angles=[];moments=[]
        for i,q in enumerate(rows,1):
            f=q['field'];b=member(z,'transitions/'+fixture+'/'+f)
            check(f=='%03d-%s.npz'%(i,sha(b)),'Wrong signed transition')
            with np.load(io.BytesIO(b),allow_pickle=False) as field:
                x,d=field['x'],field['d'];r=json.loads(field['record'].item())
            owner=r['owner'];current=r['current']
            check(owner['fixture']==fixture and owner['index']==i==int(q['index']) and
                  owner['previous_state']==previous and owner['initial_x_sha256']==last_x and owner['initial_d_sha256']==last_d
                  and raw(x)==r['x_sha256'] and raw(d)==r['d_sha256'] and x.shape==(627,)
                  and d.shape==(2,) and np.isfinite(d).all() and np.array_equal(d,[f['center_travel_mm'] for f in current['fingers']]) and owner['theta_deg']==float(q['theta_deg']),
                  'Different chronological transition '+str(i))
            source[owner['producer_sha256']]+=1;status[q['native_spectrum']]+=1
            stationary+=q['stationary']=='True'
            if q['same_at_native_local_resolution']=='True':nearby.append(i)
            if q['exact_state']=='True':exact.append(i)
            force.append(max(float(q['plus_force_N']),float(q['minus_force_N'])))
            angles.append(np.deg2rad(float(q['theta_deg'])));moments.append(float(q['torque_Nm']));press.append(float(q['potential_J']))
            last_x,last_d,previous=raw(x),raw(d),f
        end=c['second_terminal_comparison_to_actual_initial_i144']
        check(end['comparison_indices']['first_cycle']==end['comparison_indices']['second_cycle']==144
              and len(source)==2 and source[rr['script_sha256']]==144-reg['inherited_prefix']==144-doc['original_prefix_end'] and source.total()==144,'Different inherited or new transition count')
        parent=c['first_source'];first_zip=folder/(str(parent['artifact_id'])+'.zip')
        receipt=(Path(a['project_directory'])/parent['receipt_path']).read_bytes()
        check(sha(receipt)==parent['receipt_sha256'] and first_zip.stat().st_size==parent['zip_bytes'] and
              sha(first_zip.read_bytes())==parent['zip_sha256'],'Different first cycle')
        rr0=json.loads(receipt)
        with ZipFile(first_zip) as p0:
            c0=p0.read('cycle.json');s0=p0.read('states.npz')
            check(sha(c0)==rr0['outputs']['cycle.json']['sha256'] and sha(s0)==rr0['outputs']['states.npz']['sha256'],
                  'Different original cycle or terminal arrays')
            with np.load(io.BytesIO(s0),allow_pickle=False) as ar:
                check(raw(ar['x'][144])==c['first_terminal_x_sha256'] and
                      raw(ar['d'][144])==c['first_terminal_travel_sha256'],'Different initial second-turn state')
        originals=json.loads(c0)['states'];oldend=originals[144]
        check(len(originals)==145 and oldend['theta_deg']==0 and
              np.allclose(np.deg2rad([q['theta_deg'] for q in originals[1:]]),angles,rtol=0.,atol=2.e-14),'Different loading schedule')
        work_first=float(np.trapezoid([q['drive_torque_Nm'] for q in originals],x=[0.]+angles))
        work_second=float(np.trapezoid([oldend['drive_torque_Nm']]+moments,x=[0.]+angles))
        return dict(run=reg,fixture=fixture,original_first_turn_zip=c['first_source'],first_terminal_x=c['first_terminal_x_sha256'],
             physical_steps=144,source_counts=dict(source),stationary_states=stationary,native_spectrum_status=dict(status),
             first_consecutive_nearby_indices=c['first_two_consecutive_nearby_indices'],nearby_indices=nearby,exact_indices=exact,
             maximum_finger_reaction_N=max(force),maximum_abs_common_moment_Nm=max(abs(t) for t in moments),
             maximum_total_potential_J=max(press),first_turn_trapezoidal_common_moment_work_J=work_first,
             second_turn_trapezoidal_common_moment_work_J=work_second,second_terminal_minus_start_potential_J=press[-1]-oldend['total_potential_J'],
             work_scope='Native five-degree angle steps. This line integral is not a resolved physical energy loss.',
             terminal=c['last_two'][-1],terminal_shape_and_contact=end,
             scope='Native discrete shell, original two independent 1 N/mm finger springs, lower polar yaw free. The actual trajectory was continued through step 144. Numerical endpoint recurrence does not establish higher-space, source or time-dependent cyclic response.')


def physical(plan,which):
    p=plan['sources'][which];rb=(Path(plan['project_directory'])/p['receipt_path']).read_bytes();rr=json.loads(rb)
    zp=Path(plan['archive_directory'])/(str(p['artifact_id'])+'.zip')
    check(sha(rb)==p['receipt_sha256'] and rr['case']==p['case'] and rr['source_sha']==p['source_sha']
          and rr['run_id']==p['run'] and rr['solver_step']=='success' and zp.stat().st_size==p['zip_bytes']
          and sha(zp.read_bytes())==p['zip_sha256'],'Wrong measured case')
    with ZipFile(zp) as z:
        def member(k):
            data=z.read(k);t=rr['outputs'][k];check(t['bytes']==len(data) and t['sha256']==sha(data),'Wrong actual member '+k);return data
        name={'pressure2048':'footprint_angular_summary.json','synchpad':'finer_pad_summary.json'}[which]
        s=json.loads(member(name));ptr=json.loads(member('progress.json'));f=s['final']
        with np.load(io.BytesIO(member(s['endpoint'])),allow_pickle=False) as ar:
            x,d=ar['x'],ar['d'];m=json.loads(ar['metadata'].item())
        check(s['producer_sha256']==rr['script_sha256'] and s['endpoint']==ptr['file'] and ptr['state_sha256']==rr['outputs'][s['endpoint']]['sha256']
              and ptr['observed']==m['observed']==f and ptr['origin']==m['origin']==s['parent'] and
              ptr['model_contract']==m['model_contract'] and raw(x)==f['x_sha256']==ptr['x_sha256']
              and raw(d)==f['d_sha256']==ptr['d_sha256'] and np.array_equal(d,np.zeros(2)) and f['proper_pose'] and f['projected_inf']<=2.e-5,
              'Wrong physical endpoint or controls')
        def array(desc):
            with np.load(io.BytesIO(member(desc['path'])),allow_pickle=False) as ar:v=ar['values']
            check(list(v.shape)==desc['shape'] and raw(v)==desc['raw_sha256'],'Different physical derivative')
            return v
        for desc in s['terminal_arrays'].values():array(desc)
        keys=['x_sha256','d_sha256','total_potential_J','contact_J','finger_J','membrane_J','bending_J','shell_J','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','finger_N','finger_travel_mm','amplitude_ratio','projected_C_mm','projected_S_mm','projected_inf','constraint_residual','proper_pose']
        ret=dict(archive=p,official_summary=name,summary_sha256=rr['outputs'][name]['sha256'],producer_sha256=rr['script_sha256'],
                 stage=s['stage'],original=s['parent'],actual_field={k:f[k] for k in keys},endpoint=s['endpoint'],endpoint_sha256=ptr['state_sha256'],
                 contact_comparison=s['hand_adjacent'],surface_comparison=s['face_adjacent'],terminal_derivatives=s['terminal_arrays'])
        if which=='synchpad':
            sp=json.loads(member('finer_pad_spectrum.json'))['spectrum']
            check(s['stage']=='complete' and x.shape==(1815,) and s['coordinates']==[1815,1808,0] and s['new_pad']==[96,3072] and
                  s['parent']['index']==82 and len(sp['sorted_eigenvalues'])==sp['dimension']==1808
                  and np.all(np.diff(sp['sorted_eigenvalues'])>=0) and all(sp[k]==v for k,v in s['spectrum_head'].items())
                  and rr['outputs']['finer_pad_spectrum.json']['sha256']==s['spectrum_sha256'],'Wrong synchronous pad or complete spectrum')
            ret.update(original_and_finer_pad=[s['old_pad'],s['new_pad']],matched_face_rule=s['common_face_grid'],whole_quantities=s['quantities_adjacent'],
                       independent_source={k:{n:a[n] for n in ('projected_inf','stationary')} for k,a in s['source_axes'].items()},
                       face_read_axes={k:{n:a[n] for n in ('failed','passes')} for k,a in s['face_sampling'].items()},
                       spectrum=s['spectrum_head'],spectrum_sha256=s['spectrum_sha256'],doubled_penalty_same_field=s['same_field_doubled_penalty'],
                       scope='Same K24/M12 and both prescribed polar yaws. Separate penalty and displacement-space comparisons are not included in this fine-pad result.')
        else:
            t=s['independent']['g5t4096'];readings={}
            for rule,v in s['independent'].items():
                check(v['observed']['x_sha256']==raw(x) and v['observed']['d_sha256']==raw(d),'Different independent integration state')
                readings[rule]={k:v[k] for k in ('stationary','physics')};readings[rule]['projected_inf']=v['observed']['projected_inf']
            gg=array(t['arrays']['g5t4096_projected_total']);gs=array(t['arrays']['g5t4096_shell_gradient'])
            check(gg.shape==(4149,) and gs.shape==(4155,) and x.shape==(4155,) and np.max(abs(gg))==t['observed']['projected_inf']
                  and t['stationary']==False and s['new_displacement_columns']==0 and s['source_rule']=='g5t2048',
                  'Different measured 4096 gradient or displacement space')
            desc=json.loads(member('actual_contact_indentation.json'))
            check(desc['x_sha256']==raw(x) and desc['finger_travel_sha256']==raw(d) and s['local_indentation_sha256']==rr['outputs']['actual_contact_indentation.json']['sha256'],'Different physical exterior field')
            ret.update(actual_rule=s['source_rule'],matched_face_rule=s['face_grid'],whole_quantities=s['stationary_1024_to_2048'],
                       independent=readings,next_gradient_files=t['arrays'],prior_spectrum=s['old_spectrum'],
                       scope=s['current_spectrum_scope'],local_indentation_definition=desc['definition'],
                       local_indentation_sha256=s['local_indentation_sha256'],local_chord_and_rings=[v['measurements']['64'] for v in desc['fingers']])
        return ret


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','archives','output'):ap.add_argument('--'+name,type=Path,required=True)
    args=ap.parse_args()
    plan=dict(sources=json.loads(args.plan.read_bytes()),archive_directory=str(args.archives),project_directory=str(Path(__file__).resolve().parents[1]))
    out={k:physical(plan,k) for k in ('pressure2048','synchpad')};out['soft_free_second_turn']=read(plan,'second')
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False,allow_nan=False)+'\n')

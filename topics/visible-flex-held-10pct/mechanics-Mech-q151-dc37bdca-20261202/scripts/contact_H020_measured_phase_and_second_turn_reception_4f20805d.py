"""Receive the 839-direction phase equilibrium and every signed transition of the H.2 fixed/synchronous second turn."""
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
        if key=='phase':
            p=json.loads(member(z,'ritz_summary.json'));ptr=json.loads(member(z,'progress.json'))
            spec=json.loads(member(z,'spectrum.json'))['spectrum']
            with np.load(io.BytesIO(member(z,p['endpoint'])),allow_pickle=False) as ar:
                x,d=ar['x'],ar['d'];md=json.loads(ar['metadata'].item())
            check(p['stage']=='complete' and p['final']==ptr['observed']==md['observed'] and
                  x.shape==(843,) and d.shape==(2,) and raw(x)==ptr['x_sha256'] and raw(d)==ptr['d_sha256'] and
                  len(spec['sorted_eigenvalues'])==spec['dimension']==839 and
                  spec['classification']==p['spectrum_head']['classification'] and p['source_axes']['g3t512']['stationary']
                  and p['source_axes']['g5t256']['stationary'],'Different shape, moving fingers or equilibrium')
            fields=('drive_torque_Nm','amplitude_ratio','projected_C_mm','projected_S_mm','membrane_J','bending_J',
                    'contact_J','finger_J','total_potential_J','finger_N','finger_travel_mm','projected_inf','x_sha256','d_sha256')
            return dict(run=reg,actual_source='g5t512',history=dict(index=p['parent']['index'],direction=p['parent']['direction'],
                   theta_deg=p['parent']['theta_deg']),displacement='K16/M8 original F15 retained and 12 directly measured midpoint functions appended',
                   fixture=dict(pad=[48,1536],penalty_N_mm3=128.,spring_N_mm=1.),old_allowed=p['original_allowed'],new_allowed=p['target_allowed'],
                   old={k:p['old'][k] for k in fields},embedded_gradient_inf_added=p['embedded_actual']['new12_projected_inf'],
                   actual={k:p['final'][k] for k in fields},change_in_total_potential_J=p['true_fine_energy_relative_to_zero_extension_J'],
                   quantities=p['quantities_adjacent'],surface=p['face_adjacent'],force_and_pad=p['hand_adjacent'],
                   independent_source={k:{kk:v[kk] for kk in ('projected_inf','stationary')} for k,v in p['source_axes'].items()},
                   matched_face_grid=[48,512],independent_face_axes={k:{'passes':v['passes'],'failed':v['failed']} for k,v in p['face_sampling'].items()},
                   complete_spectrum=p['spectrum_head'],endpoint=p['endpoint'],endpoint_npz=ptr['state_sha256'],pointer_sha256=rr['outputs']['progress.json']['sha256'],
                   scope='A true equilibrium on these pads and this enriched trial space. Several changes from F15 exceed 2 percent.')
        doc=json.loads(member(z,'native_second_cycle_summary.json'));fixture=doc['continuing_fixture'];c=doc['cases'][fixture]
        rows=list(csv.DictReader(io.StringIO(member(z,c['table']).decode())))
        check(fixture=='h020-fixed-sync' and c['stage']=='completed actual second cycle' and len(rows)==144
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
                  and np.array_equal(d,np.zeros(2)) and owner['theta_deg']==float(q['theta_deg']),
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
              and len(source)==2 and source[rr['script_sha256']]==130 and source.total()==144,'Different original 14 or 130 continuation states')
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
             scope='Native discrete shell, original fixed finger separation, both polar yaws driven together. The actual trajectory was continued through step 144. Numerical endpoint recurrence does not establish higher-space, source or time-dependent cyclic response.')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','archives','output'):ap.add_argument('--'+name,type=Path,required=True)
    args=ap.parse_args();reg=json.loads(args.plan.read_bytes())
    reg.update(archive_directory=str(args.archives),project_directory=str(Path(__file__).resolve().parents[1]))
    doc=dict(schema='q151-two-actual-H020-histories-distinct-fixtures',phase_out295=read(reg,'phase'),fixed_sync_second_turn=read(reg,'second'))
    args.output.write_text(json.dumps(doc,indent=2,ensure_ascii=False,allow_nan=False)+'\n')

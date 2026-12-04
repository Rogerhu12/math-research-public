"""Select measured first-turn peaks and the largest first/second-turn shape difference for two 0.2 mm synchronous grips."""
import argparse
import csv
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path

import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def signature(item):
    return sha256(json.dumps(item,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def field(fixture,turn,record,x,d,roles,origin):
    ident=dict(fixture=fixture,turn=turn,index=record['index'],direction=record['direction'],theta_deg=record['theta_deg'],source=origin)
    return dict(**ident,control_sha256=signature(ident),x_sha256=raw(x),d_sha256=raw(d),
        finger_travel_mm=d.tolist(),roles=roles,first_targeted_read=True,
        native=dict(projected_inf=record['grad_inf_scaled'],stationary=record['stationary'],proper_pose=record['proper_pose'],
        stability_status=record['stability_status'],drive_torque_Nm=record['drive_torque_Nm'],
        upper_torque_Nm=record['upper_drive_torque_Nm'],lower_torque_Nm=record['lower_drive_torque_Nm'],
        fingers_N=[v['outward_center_force_N'] for v in record['fingers']],total_potential_J=record['total_potential_J'],
        amplitude_ratio=record['projected_amplitude_ratio']))


def run(source,folder):
    cp=BASE/source['first_closure'];check(digest(cp)==source['first_closure_sha256'],'Different first-turn endpoint inventory')
    closure=json.loads(cp.read_bytes())['cases'];cases={}
    for fixture,q in source['cases'].items():
        accepted=BASE/q['second_measured'];check(digest(accepted)==q['second_measured_sha256'],'Different second-turn receipt')
        second=json.loads(accepted.read_bytes())[q['second_summary_key']]
        check(closure[fixture]['source']==q['first'] and second['run']==q['second'] and
              second['physical_steps']==144 and second['first_terminal_x']==closure[fixture]['states']['144']['x_sha256'],
              'Second turn did not start from the signed first terminal state')
        r1,pack=archive(q['first'],folder)
        with pack as z:
            a=raw_arrays(z,r1,'states.npz');cy=json.loads(member(z,r1,'cycle.json'))
            feedback=[r for r in csv.DictReader(StringIO(member(z,r1,'readback.csv').decode())) if r['group']=='loaded']
        xs,ds,th=a['x'],a['d'],a['theta_deg'];rows=cy['states'];p=cy['parameters'];_,gap,end=fixture.split('-')
        check(json.loads(a['metadata'].item())==cy and xs.shape==(145,627) and ds.shape==(145,2) and
              len(rows)==len(feedback)==145 and (p['h'],p['gap'],p['end'],p['nr'],p['nt'],p['K'],p['M'],p['step'])==(.2,gap,end,16,128,12,8,5.),
              'Different complete first-cycle fixture')
        for i,(r,b,x,d,theta) in enumerate(zip(rows,feedback,xs,ds,th)):
            check(i==r['index']==int(b['index']) and r['theta_deg']==theta and raw(x)==b['coefficient_raw_sha256'] and
                  r['stationary'] and r['proper_pose'] and np.array_equal(d,[f['center_travel_mm'] for f in r['fingers']]),
                  'Different first-cycle coefficient or finger placement')
        def strength(s):return max(abs(f['outward_center_force_N']) for f in s['fingers'])
        def strain(s):return max(abs(float(s[f+'_'+v+'_strain'])) for f in ('exterior','interior') for v in ('min','max'))
        imax=max(range(145),key=lambda i:strength(rows[i]));iface=max(range(145),key=lambda i:strain(feedback[i]))
        irho=min(range(145),key=lambda i:rows[i]['projected_amplitude_ratio']);imom=max(range(145),key=lambda i:abs(rows[i]['drive_torque_Nm']))
        r2,pack=archive(q['second'],folder)
        with pack as z:
            s=json.loads(member(z,r2,'native_second_cycle_summary.json'));c=s['cases'][fixture]
            path=fixture+'_second_cycle.csv';second_rows=list(csv.DictReader(StringIO(member(z,r2,path).decode())))
            check(s['continuing_fixture']==fixture and r2['outputs'][path]['sha256']==c['table_sha256'] and
                  c['first_terminal_x_sha256']==raw(xs[-1]) and c['first_terminal_travel_sha256']==raw(ds[-1]) and
                  c['first_source']['zip_sha256']==q['first']['zip_sha256'] and len(second_rows)==144,'Different measured second history')
            values=[float(v['full_native_material_position_RMS_mm']) for v in second_rows];irep=int(np.argmax(values))+1
            prev=None;px,pd=raw(xs[-1]),raw(ds[-1]);actual=None
            for i,b in enumerate(second_rows,1):
                fname=b['field'];name='transitions/'+fixture+'/'+fname;arr=raw_arrays(z,r2,name)
                x,d=arr['x'],arr['d'];rec=json.loads(arr['record'].item());ow=rec['owner'];obs=rec['current']
                check(fname==f'{i:03d}-'+r2['outputs'][name]['sha256']+'.npz' and len(x)==627 and d.shape==(2,) and
                      ow['fixture']==fixture and ow['index']==obs['index']==i==int(b['index']) and
                      ow['initial_x_sha256']==px and ow['initial_d_sha256']==pd and ow['previous_state']==prev and
                      ow['theta_deg']==obs['theta_deg']==float(b['theta_deg']) and ow['direction']==obs['direction']==rows[i]['direction'] and
                      ow['physical_first_zip']==q['first']['zip_sha256'] and raw(x)==rec['x_sha256'] and raw(d)==rec['d_sha256'] and
                      obs['proper_pose'] and obs['stationary'] and b['stationary']=='True' and
                      int(obs['index'])==i and np.array_equal(d,[v['center_travel_mm'] for v in obs['fingers']]) and
                      rec['comparison']['six_jet_material_weighted_rms'][0]==values[i-1],'Different real second-cycle transition')
                if i==irep:
                    actual=field(fixture,2,obs,x,d,['maximum_same_control_first_second_world_RMS'],q['second']['zip_sha256'])
                    actual.update(member=name,member_sha256=r2['outputs'][name]['sha256'],predecessor=ow['previous_state'],
                        corresponding_first_x_sha256=raw(xs[i]),corresponding_first_d_sha256=raw(ds[i]),
                        same_index_world_material_RMS_mm=values[i-1],
                        six_jet_component_RMS=rec['comparison']['six_jet_material_weighted_rms'])
                prev,px,pd=fname,raw(x),raw(d)
        roles={}
        for i,label in [(imax,'largest_finger_force'),(imom,'largest_absolute_total_moment'),(iface,'largest_independent_surface_absolute_strain'),
                        (irep,'maximum_same_control_first_second_world_RMS')]:
            roles.setdefault(i,[]).append(label)
        if irho!=0:roles.setdefault(irho,[]).append('minimum_true_lobe_amplitude')
        selected=[field(fixture,1,rows[i],xs[i],ds[i],labs,q['first']['zip_sha256']) for i,labs in sorted(roles.items())]
        cases[fixture]=dict(native_source=q['first'],second_source=q['second'],actual_npz_sha256=r1['outputs']['states.npz']['sha256'],
                  actual_cycle_sha256=r1['outputs']['cycle.json']['sha256'],actual_loaded_fields_read=145,
                  actual_second_transitions_verified=144,first_targeted_read_indices=sorted(roles),selected=selected,
                  second_representative=actual,primary_index=imax,maximum_force_N=strength(rows[imax]),
                  maximum_abs_common_moment_Nm=abs(rows[imom]['drive_torque_Nm']),maximum_absolute_surface_strain=strain(feedback[iface]),
                  minimum_amplitude=dict(index=irho,ratio=rows[irho]['projected_amplitude_ratio']),
                  largest_two_turn_material_position_RMS_mm=values[irep-1])
    return dict(cases=cases,source=source,scope='Actual native first-turn force, moment, both-face envelope and amplitude candidates, plus the two measured shapes at the largest inter-turn material position RMS of each grip. The unloaded natural A is retained as an amplitude reference. All later source gradients are separate.',new_equilibria=0,new_integrals=0)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--plan',type=Path,required=True);ap.add_argument('--plan-sha256',required=True)
    ap.add_argument('--archives',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
    check(digest(a.plan)==a.plan_sha256,'Different native cycle registration')
    save(a.out,run(json.loads(a.plan.read_bytes()),a.archives))

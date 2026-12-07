"""Read the measured material sources, signed face peaks and saved cursors of the soft/free 2447-direction field."""
import argparse
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import read_five_held_fields_and_their_saved_material_source_cursors_4f20805d as stored

check = stored.check
REPORT = 'actual_soft_free270_independent_rules_faces_and_same_space_correction.json'
OUTPUT = 'actual_H040_soft_free270_2447_independent_sources_faces_and_cursors.json'
TAGS = ('g5t4096','g3t4096','g5t8192')
LAYERS = ('middle','exterior','interior')
FIELD = re.compile(r'fields/('+stored.HEX+')_('+stored.HEX+r')/(g[35]t[0-9]+)/')


def field_sources(members, inherited, frame, accepted, common_sha):
    current = inherited['current']
    initial = (current['x'], current['d'])
    last = (accepted['x'], accepted['d'])
    past = {(r['x'],r['d']) for r in accepted['history']}
    fields = sorted({m.groups() for path in members.names if (m:=FIELD.match(path))})
    rows, verified, observations = [], {}, {}
    for x,d,tag in fields:
        check(tag in TAGS,'Unexpected material rule')
        pair = (x,d)
        folder = 'fields/'+x+'_'+d+'/'+tag
        role = 'current' if pair==last else 'initial' if pair==initial else 'earlier accepted' if pair in past else 'trial'
        row = dict(x=x,d=d,rule=tag,role=role)
        tile = folder+'/original_uniform_tiles/current_source_partial.npz'
        if tile in members.names:
            m,(s,g,ext),ref = members.arrays(tile,['sums','gradient','peaks'])
            owner = json.loads(m['identity'])
            rule = owner['source']
            done,total = m['next_tile'],owner['tiles']
            check((owner['endpoint'],owner['x'],owner['travel'],owner['operator'],owner['origin'],owner['size'])==
                  (x,x,d,current['operator'],current['origin'],2451) and
                  (owner['W'],owner['A'])==(frame['W'],frame['A']) and owner['execution']==common_sha and
                  owner['h_mm']==.4 and np.isclose(owner['angle_rad'],1.5*np.pi) and
                  tag=='g%dt%d'%(rule['order'],rule['nt']) and type(done) is int and 0<done<=total and
                  re.fullmatch(stored.HEX,owner['schedule']) and (s.shape,g.shape,ext.shape)==((3,),(2451,),(3,2)) and
                  s[2]>0 and np.all(ext[:,0]<=ext[:,1]),'Different material tile identity or payload')
            row['tiles']=dict(member=ref,done=done,total=total,remaining=total-done,
                              schedule=owner['schedule'],payload=m['payload'],sum_membrane_bending_Nmm=s[:2].tolist())
        obsname = folder+'/observed.json'
        if obsname in members.names:
            data,ref = members.doc(obsname)
            obs = data['actual']
            check(data['rule']==tag and (obs['source_rule'],obs['x_sha256'],obs['d_sha256'],obs['operator_identity'])==
                  (tag,x,d,current['operator']),'Different observed material or accepted operator')
            forces,_ = stored.two_forces(members,folder,data['arrays'],obs,(2451,2445),2)
            tiles = row['tiles']
            check(tiles['done']==tiles['total'] and tiles['payload'][1]==forces[0][-1] and
                  np.allclose(tiles['sum_membrane_bending_Nmm'],[1000*obs['membrane_J'],1000*obs['bending_J']],
                              rtol=1.e-10,atol=1.e-10),'Different completed scalar energy or shell gradient')
            row.update(observed=ref,forces=forces,projected_inf=obs['projected_inf'],stationary=stored.equilibrated(obs))
            if pair in (last,initial):
                verified[x+'_'+d,tag]=(obs,data['arrays'])
                observations[x+'_'+d,tag]=dict(actual=stored.compact_obs(obs),stationary=row['stationary'],
                                               shell_gradient=forces[0][-1],projected_gradient=forces[1][-1])
        rows.append(row)
    raw_initial = '_'.join(initial)
    verified[raw_initial,'g5t4096']=(current['observed'],inherited['gradient_arrays'])
    observations[raw_initial,'g5t4096']=dict(actual=stored.compact_obs(current['observed']),stationary=True,
        original_317_receipt=True,shell_gradient=current['gradient']['raw'],
        projected_gradient=inherited['gradient_arrays']['projected_total']['raw_sha256'])
    return rows,verified,observations


def faces_for(r,field,initial,old):
    face=r.get('faces',{}).get(field)
    if face is None:return None
    for grid in ('48x512','48x1024'):
        level=face[grid]
        for layer in LAYERS:
            peaks=level['coordinates']
            a,b=(peaks[layer+'_'+side]['strain'] for side in ('min','max'))
            check(a<=b and np.isclose(max(abs(a),abs(b)),level['envelope'][layer+'_max_abs_strain'],rtol=1e-10,atol=1e-13),
                  'Different signed extrema and surface envelope')
    if field==initial:
        check(face['48x512']==dict(envelope=old['current_envelope'],coordinates=old['current_peaks']),
              'Changed initial 48-by-512 face grid')
    for k,v in face['comparison'].items():
        check(v['parent']==face['48x512']['envelope'][k] and v['current']==face['48x1024']['envelope'][k],
              'Different angular face comparison')
    return face


def receive(b,original,plan,sig,out,folder):
    old = stored.signed(original['receipt'])
    frame=stored.signed(original['frame_receipt'])['current']['pointer']['model_contract']
    cur=old['current']
    q=dict(W_shape=[2451,2445],x=cur['x'],d=cur['d'],endpoint=cur['endpoint'])
    check(q['endpoint']==original['endpoint'] and old['primary_stationarity'] and old['current_coordinates']==[2451,2445,2]
          and cur['observed']['source_rule']=='g5t4096' and old['original_archive']==original['archive'],
          'Different incoming 2447 field')
    out.update(original_317=original['receipt'],model=dict(A=frame['A'],W=frame['W'],H0=frame['H0'],
               operator=cur['operator'],coordinates=old['current_coordinates']),incoming_endpoint=q['endpoint'],
               original_2435_to_2447_at_48x512=old['previous_and_current'],actual_stops=stored.stops(b))
    r={}
    if REPORT in b.names:
        r,ref=b.doc(REPORT)
        check((r['origin'],r['operator'],r['source_archive'],r['original_endpoint'],r['x0'],r['d0'])==
              (cur['origin'],cur['operator'],old['original_archive'],q['endpoint'],q['x'],q['d']) and
              r['retained_space']==old['current_coordinates'] and r['new_path_controls']==0 and
              r['original_G5_4096']==cur['observed'] and r['original_2435_to_2447']==old['previous_and_current'],
              'Different original field, fixture or adjacent space')
        out['original_document']=ref
    accepted=stored.accepted(b,q,sig,r,True)
    out['accepted_field']=accepted
    if accepted['state'] is None:
        out['accepted_field']['original_317_endpoint']=cur['endpoint']
    rows,verified,observations=field_sources(b,old,frame,accepted,dict(original['operators'])[plan['common']])
    initial=q['x']+'_'+q['d']
    last=accepted['x']+'_'+accepted['d']
    for key,field in [('initial_field',initial),('last_accepted_field',last)]:
        if key=='last_accepted_field' and last==initial:
            out[key]=dict(same_as='initial_field')
            continue
        item=dict(x=field.split('_')[0],d=field.split('_')[1],
                  verified_sources={tag:observations[field,tag] for tag in TAGS if (field,tag) in observations},
                  comparisons={},face_grids=faces_for(r,field,initial,old))
        for tag,value in r.get('source_results',{}).get(field,{}).items():
            obs,arrays=verified[field,tag]
            check(value['actual']==obs and value['stationary']==stored.equilibrated(obs) and
                  value['force_arrays']['rule']==tag and value['force_arrays']['arrays']==arrays,
                  'Different same-field source result')
            item['comparisons'][tag]=dict(versus_g5t4096=value['versus_g5t4096'],
                                          projected_difference_inf=value['projected_difference_inf'])
        item['all_source_and_face_records_complete']=set(item['comparisons'])==set(TAGS) and item['face_grids'] is not None
        item['all_three_stationary']=all(v['stationary'] for v in item['verified_sources'].values()) if len(item['verified_sources'])==3 else None
        out[key]=item
    out['producer_stage']=r.get('stage')
    out['step_stop']=r.get('step_stop')
    out['correction_source']=r.get('correction_source')
    out['corrected_rule_stationary']=r.get('corrected_rule_stationary')
    out['finished_same_field_comparison']=False
    if 'final_x' in r:
        item=out['initial_field'] if last==initial else out['last_accepted_field']
        check((r['final_x'],r['final_d'])==(accepted['x'],accepted['d']) and
              item['all_source_and_face_records_complete'] and r['all_sources_stationary']==item['all_three_stationary'],
              'Final faces and sources must belong to the same actual 2447 field')
        delta=r['final_surface_versus_2435_at_48x512']
        for layer in LAYERS:
            k=layer+'_max_abs_strain'
            check(delta[k]['current']==item['face_grids']['48x512']['envelope'][k] and
                  delta[k]['parent']==old['previous_and_current'][k]['parent'],'Different retained and prior surfaces')
        out.update(finished_same_field_comparison=True,final_all_sources_stationary=r['all_sources_stationary'],
                   final_surface_versus_2435_at_48x512=delta)
    if len(rows)<=8:
        out['measured_material_cursors']=rows
    else:
        parts=[]
        for offset in range(0,len(rows),12):
            chunk=rows[offset:offset+12]
            name='2447_material_cursors_%03d.json'%(offset//12)
            data=stored.encoded(chunk)
            (folder/name).write_bytes(data)
            parts.append(dict(member=name,first=offset,count=len(chunk),bytes=len(data),sha256=stored.digest(data)))
        out['measured_material_cursor_parts']=parts
    trials=stored.trial_log(b,'independent_source_trials.jsonl',accepted,q,True)
    out['trial_log']=None if trials is None else dict(member=trials['source'],count=len(trials['rows']),last=trials['rows'][-1:])


def run(a):
    p=stored.signed([str(a.plan),a.plan_sha256])
    original=stored.signed(p['parameters']);job=stored.signed(p['job'])
    rule=job['args']
    check(stored.digest((stored.BASE/p['worker'][0]).read_bytes())==p['worker'][1] and
          job['script']==Path(p['worker'][0]).name and rule[rule.index('--plan')+1]=='{task}/'+p['parameters'][0] and
          rule[rule.index('--plan-sha256')+1]==p['parameters'][1],'Different 319 plan or worker')
    check(stored.digest(Path(stored.__file__).read_bytes())==p['numerical_reader'][1] and
          Path(stored.__file__).name==Path(p['numerical_reader'][0]).name,'Different numerical field reader')
    arc=p['archive']
    check((arc['run_id'],arc['job_id'],arc['source_commit'])==(47743812913,146380964454,p['source_commit']) and
          arc['archive_name']=='q151-extension-47743812913-1-'+job['name'],'Different 319 archive registration')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    out=dict(original_archive=arc,worker=p['worker'],plan=p['parameters'],new_equilibria=0,new_integrations=0,new_path_controls=0)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'actual.zip'
        stored.archive_download(arc,path)
        with ZipFile(path) as z:
            try:
                receive(stored.Members(z),original,p,p['parameters'][1],out,a.out)
            except Exception as exc:
                out['read_error']=dict(type=type(exc).__name__,reason=str(exc))
                stored.save(a.out/OUTPUT,out)
                raise
    stored.save(a.out/OUTPUT,out)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())

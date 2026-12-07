"""Read the 270-degree spring-held field, actual trial groups and independent material sources."""
import argparse
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H080_soft_free_270_actual_material_progress_after_the_five_field_3744_tile_checkpoint_4f20805d as prior

check = prior.check
read = prior.measured
OUTPUT = 'actual_H080_soft_free270_3023_field_and_material_sources_after_2752_tiles.json'
MARKER = 'restored_270_changed_field_material_progress.json'
HEX = re.compile('[0-9a-f]{64}')


def signed_input(p):
    physical = prior.document(p['worker_plan'])
    job = prior.document(p['worker_job'])
    before = prior.document(physical['published_recovery'])
    inspection = prior.document(physical['inspection_plan'])
    carried = prior.document(inspection['submitted_plan'])
    frame = prior.document(carried['published_recovery'])
    original = prior.document(carried['reader_plan'])
    check(read.sig(Path(prior.__file__).read_bytes()) == physical['inspection_worker'][1] and
          read.sig(Path(read.__file__).read_bytes()) == carried['reader'][1] and
          read.sig((read.BASE/p['worker'][0]).read_bytes()) == p['worker'][1] and
          job['script'] == Path(p['worker'][0]).name and job['name'] == p['case'] and
          job['args'][:4] == ['--plan','{task}/'+p['worker_plan'][0],'--plan-sha256',p['worker_plan'][1]],
          'Different registered continuation or source reader')
    saved = before['current']
    banks = {row['owner']:row for row in before['joint_groups']}
    active,previous = banks[saved['x']],banks[before['incoming_x']]
    check(before['original_archive'] == physical['archive'] == inspection['archive'] and
          before['physical_plan'] == physical['physical_plan'] == carried['physical_plan'] == original['physical_plan'] and
          before['physical'] == physical['producer'] and before['incoming_archive'] == frame['original_archive'] and
          (saved['x'],saved['d'],saved['state_sha256'],saved['saved_shell_gradient']['raw']) ==
          tuple(physical[k] for k in ('expected_x','expected_travel','expected_endpoint','expected_material_gradient')) and
          saved['shape'] == [3027,3021,2] and before['terminal'] is None and before['actual_timeout'] and
          (active['done'],active['total'],active['count']) == (2752,4436,5) and
          (previous['done'],previous['total'],previous['states'][0]) == (4436,4436,saved['x']),
          'Different measured field or chronological material parent')
    arc = p['archive']
    check(arc is not None and all(arc[k] == p[k] for k in ('run_id','job_id','source_commit')) and
          arc['archive_name'] == 'q151-extension-'+str(p['run_id'])+'-1-'+job['name'],
          'Different physical archive')
    return before, physical, frame, original, active, previous


def payloads(out, name, rows, portion=12):
    if len(rows)<=portion:
        return rows
    parts=[]
    for i in range(0,len(rows),portion):
        member=name+'_%03d.json'%(i//portion)
        subset=rows[i:i+portion]
        read.write(out,member,subset)
        data=(out/member).read_bytes()
        parts.append(dict(member=member,first=i,count=len(subset),sha256=read.sig(data),bytes=len(data)))
    return dict(total=len(rows),parts=parts)


def collect(z,p,out,before,physical,frame,old,active,previous):
    names=set(z.namelist())
    check(len(names)==len(z.infolist()),'Duplicate original archive member')
    saved=before['current']
    result=dict(archive=p['archive'],entry=p['worker'],request=p['worker_plan'],
                incoming_receipt=physical['published_recovery'],incoming_archive=before['original_archive'],
                incoming_field=saved,incoming_active=active,incoming_previous=previous,
                original_stops={},restored_marker=None,last_current=None,terminal=None,
                stationarity=None,same_field_faces=None,independent_sources={},new_equilibria=0,new_integrations=0)
    for name in sorted(names):
        if '/' not in name and name.endswith('.json') and any(k in name.lower() for k in ('stop','failure','incomplete')):
            b=z.read(name)
            result['original_stops'][name]=dict(sha256=read.sig(b),bytes=len(b),actual=json.loads(b))
    read.write(out,OUTPUT,result)
    if MARKER in names:
        b=z.read(MARKER);m=json.loads(b)
        check(m==dict(archive=before['original_archive'],x=saved['x'],d=saved['d'],
                      endpoint=saved['state_sha256'],shell_gradient=saved['saved_shell_gradient'],
                      operator=saved['actual']['operator_identity'],projected_inf=saved['actual']['projected_inf'],
                      previous_group=previous,active_group=active,
                      original_timeout=before['original_stops']['retained_270_source_stop.json']['sha256']),
              'Different restored field or two material groups')
        result['restored_marker']=dict(member=MARKER,bytes=len(b),sha256=read.sig(b))
    groups=prior.members(z,frame)
    for row in groups:
        for earlier in (previous,active):
            if earlier['owner']!=row['owner']:
                continue
            check(all(row[k]==earlier[k] for k in ('candidates','owner','travel','candidate_arrays','count','parents')),
                  'Different inherited trial vectors')
            if row['done'] is not None:
                check(row['states']==earlier['states'] and row['total']==earlier['total'] and
                      row['done']>=earlier['done'], 'Different actual trial states or backwards material cursor')
                if row['done']==earlier['done']:
                    check(row['accumulators']==earlier['accumulators'],'Different material sums at unchanged cursor')
                row['additional_tiles_since_305']=row['done']-earlier['done']
    result['actual_joint_groups']=payloads(out,'actual_3023_trial_groups',groups)
    read.write(out,OUTPUT,result)
    s=prior.read_state(z,old,p,frame)
    current=s.get('current');end=s.get('terminal');r=s.get('space_report')
    records=s['source_members']
    result['source_members']=payloads(out,'actual_3023_source_members',[[k,v['bytes'],v['sha256']] for k,v in sorted(records.items())],120)
    result['report_stage']=s.get('stage')
    result['current_trial_group']=s.get('current_group')
    result['source_progress']=s.get('source_progress',{})
    if current:
        result['last_current']={k:current[k] for k in ('state','state_sha256','x','d','actual','origin',
            'spring_travel_mm','saved_shell_gradient') if k in current}
        result['last_current']['frame']={k:current['material_frame'][k] for k in ('A','W','H0')}
        result['last_current']['shape']=[3027,3021,2]
        result['same_field_as_incoming']=(current['x'],current['d'])==(saved['x'],saved['d'])
    if end:
        result['terminal']={k:end[k] for k in ('stage','endpoint','endpoint_sha256','gradient_arrays','final')
                            if k in end}
        result['stationarity']=end['stage']=='real source field'
    if s['can_seed_neighbour']:
        check(records['peak_field/'+end['endpoint']]['sha256']==end['endpoint_sha256'] and
              end['final']==r['current']==current['actual'] and
              r['endpoint']==current['state_sha256'] and r['current_face']['grid']==r['old_face']['grid']==[48,512],
              'Different terminal field or face grid')
        face=r['current_face']
        for layer in ('middle','exterior','interior'):
            lo,hi=(face['coordinates'][layer+'_'+key]['strain'] for key in ('min','max'))
            peak=layer+'_max_abs_strain'
            check(lo<=hi and prior.np.isclose(max(abs(lo),abs(hi)),face['envelope'][peak],rtol=1.e-9,atol=1.e-13)
                  and r['comparison'][peak]['current']==face['envelope'][peak]
                  and r['comparison'][peak]['parent']==r['old_face']['envelope'][peak], 'Different signed face extrema')
        result['same_field_faces']=dict(original_source=r['original_source'],old_face=r['old_face'],current_face=face,
            comparison=r['comparison'],material_field_moved=r['material_field_moved'],source_scope=r['source_and_face_scope'])
    for tag,entry in s.get('independent_rules',{}).items():
        prefix='peak_field/source_comparisons/'+tag+'/'
        if 'done' in entry:
            check(tag=='g%dt%d'%(entry['rule']['order'],entry['rule']['nt']),'Different independent quadrature')
            entry['cursor_member']=records[prefix+'current_source_partial.npz']
        if 'response' in entry:
            response=entry['response'];obs=response['actual']
            check(end is not None and result['stationarity'] and entry.get('done')==entry['tiles'] and
                  response['gradient_sha256']==entry['stored_arrays'][1] and HEX.fullmatch(response['projected_force_sha256']) and
                  response['stationary']==bool(obs['proper_pose'] and obs['constraint_residual']<1.e-7 and
                                               obs['projected_inf']<=2.e-5), 'Different terminal independent source')
            entry['response_member']=records[prefix+'response.json']
        result['independent_sources'][tag]=entry
    result['complete_terminal_sources_and_faces']=bool(result['stationarity'] and result['same_field_faces'] and
        all('response' in result['independent_sources'].get(k,{}) for k in ('g3t4096','g5t2048')))
    result['all_terminal_rules_stationary']=(all(s['independent_rules'][k]['response']['stationary']
        for k in ('g3t4096','g5t2048')) if result['complete_terminal_sources_and_faces'] else None)
    read.write(out,OUTPUT,result)


def run(a):
    p=read.signed(a.plan,a.plan_sha256)
    inputs=signed_input(p)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'actual.zip'
        read.transport.archive_download(p['archive'],path)
        check(path.stat().st_size==p['archive']['archive_bytes'],'Different source archive size')
        with ZipFile(path) as z:
            collect(z,p,a.out,*inputs)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())

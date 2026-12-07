"""Read the 3023-direction held state after the five material trials resumed at tile 3744."""
import argparse
from io import BytesIO
import inspect
import json
from pathlib import Path
import traceback
from zipfile import ZipFile

import numpy as np
import read_H080_soft_free270_actual_3023_curvature_field_and_material_cursors_4f20805d as measured

BASE,check,raw=measured.BASE,measured.check,measured.raw
MAIN='measured_free270_six_surface_curvature_directions.json'
OUTPUT='actual_H080_soft_free_270_after_the_five_fields_at_tile_3744.json'


def document(pair):
    return measured.signed(BASE/pair[0],pair[1])


def members(z,prior):
    """Verify every retained joint sum, including a prior group if the accepted field changed."""
    names=set(z.namelist())
    groups=[]
    for member in sorted(n for n in names if n.startswith('peak_field/joint_trials_') and n.endswith('/candidates.npz')):
        prefix=member.rsplit('/',1)[0]
        def load(filename):
            b=z.read(filename)
            with np.load(BytesIO(b),allow_pickle=False) as f:
                m=json.loads(f['metadata'].item())
                data={k:f[k].copy() for k in m['payload']}
            check(m['payload']=={k:raw(v) for k,v in data.items()},'Different joint-array payload')
            return m,data,dict(member=filename,bytes=len(b),sha256=measured.sig(b))
        m,a,ref=load(member)
        identity=m['identity'];n=len(a['parents'])
        check(prefix=='peak_field/joint_trials_'+identity['progress_parent'] and
              identity['operator']==prior['current']['actual']['operator_identity'] and
              identity['W']==prior['current']['material_frame']['W'] and
              identity['source']=='g5t4096' and identity['search']=='g5t512' and
              a['vectors'].shape==(n,3023) and np.isfinite(a['vectors']).all() and
              a['parents'].tolist() in ([-1,-1,-1],[-1,-1,-1,0,0]),'Different retained joint candidate family')
        row=dict(candidates=ref,owner=identity['progress_parent'],travel=identity['d'],candidate_arrays=m['payload'],
                 count=n,parents=a['parents'].tolist(),done=None,total=None)
        tile=prefix+'/actual_tiles.npz'
        if tile in names:
            counter,acc,ref2=load(tile)
            who=counter['identity'];done=counter['done'];total=who['schedule_length']
            check(who['group']==identity and 0<=done<=total and len(who['state_sha256'])==n and
                  acc['U'].shape==(n,2) and acc['G'].shape==(n,3027) and
                  acc['area'].shape==acc['valid'].shape==(n,) and acc['lo'].shape==acc['hi'].shape==(n,3),
                  'Different joint material sum or state identity')
            row.update(tiles=ref2,done=done,total=total,remaining=total-done,
                       states=who['state_sha256'],accumulators=counter['payload'])
        groups.append(row)
    return groups


def read_state(z,old,p,prior):
    # A stop during frame assembly can follow a copied physical pointer and precede a fresh comparison.
    # Only check active field ownership against the earlier signed frame in that case.
    body=inspect.getsource(measured.read)
    def replace(before,after):
        nonlocal body
        check(body.count(before)==1,'Different original snapshot reader')
        body=body.replace(before,after)
    replace("    if report is not None:\n        own=report['source']",
            "    if report is not None and 'source' not in report:\n"
            "        result['partial_report_keys']=sorted(report)\n        report=None\n"
            "    if report is not None:\n        own=report['source']")
    replace("report is not None and report['source']==own['parent'] and report['operator']==obs['operator_identity']",
            "own==expected_frame and obs['operator_identity']==expected_operator and "
            "(report is None or (report['source']==own['parent'] and report['operator']==obs['operator_identity']))")
    replace("(report['stage']=='adjacent displacement space measured' and",
            "(report is not None and report.get('stage')=='adjacent displacement space measured' and")
    scope=dict(measured.read.__globals__,expected_frame=prior['current']['material_frame'],
               expected_operator=prior['current']['actual']['operator_identity'])
    exec(compile(body,str(Path(measured.__file__))+'::after_five_fields','exec'),scope)
    return scope['read'](z,dict(old,archive=p['archive']))


def run(a):
    p=measured.signed(a.plan,a.plan_sha256)
    producer=document(p['submitted_plan']);job=document(p['submitted_job'])
    prior=document(producer['published_recovery'])
    old=document(producer['reader_plan'])
    check(producer['thickness_mm']==.8 and producer['physical_plan']==old['physical_plan'] and
          prior['original_archive']==producer['archive']==old['archive'] and
          producer['reader'][1]==measured.sig(Path(measured.__file__).read_bytes()) and
          job['script']==Path(p['submitted_worker'][0]).name and
          measured.sig((BASE/p['submitted_worker'][0]).read_bytes())==p['submitted_worker'][1] and
          job['args'][:4]==['--plan','{task}/'+p['submitted_plan'][0],'--plan-sha256',p['submitted_plan'][1]] and
          p['archive']['archive_name']=='q151-extension-'+str(p['archive']['run_id'])+'-1-'+job['name'],
          'Different 305 continuation, measured predecessor or archive')
    g=prior['current_group']
    check((g['count'],g['done'],g['total'])==(5,3744,4436) and
          (g['member'],g['actual_tiles'])==(producer['active_candidates'],producer['active_tiles']) and
          prior['current']['x']==producer['expected_x'] and
          prior['current']['saved_shell_gradient']['raw']==producer['expected_material_gradient'],
          'Different incoming actual five-field source or shell force')
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    src=a.grid_dir/'actual_305_soft270.zip'
    measured.transport.archive_download(p['archive'],src)
    check(src.stat().st_size==p['archive']['archive_bytes'] and measured.sig(src.read_bytes())==p['archive']['archive_sha256'],
          'Different 305 archive bytes')
    with ZipFile(src) as z:
        names=set(z.namelist())
        check(len(names)==len(z.infolist()),'Duplicate actual archive member')
        stop={}
        for name in sorted(n for n in names if n.endswith('.json') and
                           (n=='retained_270_source_stop.json' or n.startswith('failure'))):
            b=z.read(name)
            stop[name]=dict(bytes=len(b),sha256=measured.sig(b),actual=json.loads(b))
        result=dict(original_archive=p['archive'],submitted=p['submitted_worker'],request=p['submitted_plan'],
                    physical=producer['producer'],physical_plan=producer['physical_plan'],incoming_archive=prior['original_archive'],
                    incoming_x=prior['current']['x'],incoming_field=prior['current']['state_sha256'],
                    incoming_five=dict(candidates=g['member'],actual_tiles=g['actual_tiles'],done=3744,total=4436),
                    original_stops=stop,new_integrations=0,new_equilibria=0,stage='original termination received')
        measured.write(a.out,OUTPUT,result)
        present_frames={s:k for s,k in prior['source_members'].items() if
                        s.startswith(('new_material_work/','new_natural_frame/')) and s in names}
        for name,ref in present_frames.items():
            b=z.read(name)
            check(len(b)==ref['bytes'] and measured.sig(b)==ref['sha256'],'Different retained material frame member')
        result['retained_frame_members']=present_frames
        groups=members(z,prior)
        for row in groups:
            if row['candidates']['member']!=g['member']:continue
            check(row['candidate_arrays']==g['vectors'] and row['candidates']['sha256']==prior['source_members'][g['member']]['sha256'] and
                  (row['done'] is None or (row['done']>=3744 and row['total']==4436 and row['states']==g['state_sha256'])),
                  'Different incoming candidate bank or backwards material cursor')
        result['joint_groups']=groups
        measured.write(a.out,OUTPUT,result)
        state=read_state(z,old,p,prior)
        current=state.get('current');end=state.get('terminal');report=state.get('space_report')
        result.update(stage=state.get('stage'),current=None,terminal=None,
            original_source_records=state['source_members'],independent_sources=state.get('independent_rules',{}),
            source_progress=state.get('source_progress',{}),primary_stationarity=None,space_comparison_available=False)
        if 'partial_report_keys' in state:result['partial_report_keys']=state['partial_report_keys']
        if current:
            result['current']={k:current[k] for k in ('state','state_sha256','x','d','actual','origin','spring_travel_mm','saved_shell_gradient') if k in current}
            result['current'].update(frame={k:current['material_frame'][k] for k in ('A','W','H0')},shape=[3027,3021,2])
        if end:
            result['terminal']={k:end[k] for k in ('stage','endpoint','endpoint_sha256','gradient_arrays') if k in end}
            result['primary_stationarity']=end['stage']=='real source field'
        if report and state['can_seed_neighbour']:
            result['space_comparison_available']=True
            result['surface_and_displacement']={k:report[k] for k in ('stage','original_source','old_face','current','current_face','comparison','material_field_moved') if k in report}
        result['parent_field_verified']=state['can_seed_neighbour']
        result['actual_timeout']=any(item['actual'].get('type')=='TimeoutError' for item in stop.values())
        measured.write(a.out,OUTPUT,result)
        print('RECEIVED_3023',result['stage'],current and current['x'],[(r['count'],r['done'],r['total']) for r in groups],
              'observed_timeout',result['actual_timeout'],'terminal',result['primary_stationarity'],flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','plan'):cli.add_argument('--'+key,required=True,type=Path)
    cli.add_argument('--plan-sha256',required=True)
    args=cli.parse_args()
    try:run(args)
    except Exception as exc:
        args.out.mkdir(exist_ok=True,parents=True)
        measured.write(args.out,'failure_reading_actual_305_soft270.json',dict(
            type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-4000:]))
        raise

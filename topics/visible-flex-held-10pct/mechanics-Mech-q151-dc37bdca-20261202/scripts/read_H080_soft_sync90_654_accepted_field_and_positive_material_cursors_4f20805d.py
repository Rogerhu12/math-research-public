"""Read the measured 0.8 mm synchronous four-rule field, its search and source cursors."""
import argparse
import json
import os
from io import BytesIO
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import read_H040_soft_free270_2453_accepted_field_and_current_material_tiles_4f20805d as state
import read_five_held_fields_and_their_saved_material_source_cursors_4f20805d as files

check,raw=files.check,files.raw
REPORT='actual_H080_soft_sync90_curvature_at_both_signed_surface_extrema.json'
STOP='failed_H080_soft_sync90_measured_surface_curvature.json'
OUT='actual_H080_soft_sync90_654_field_and_positive_material_cursors.json'
RESTORE='restore_H080_soft_sync90_654_field_and_positive_material_cursors.json'
FIELD=re.compile(r'material_fields/('+files.HEX+')_('+files.HEX+r')/(g[35]t512)(?:/|_measured\.json$)')
ACCEPTED='accepted_material_field.npz'


def directions(b,q,plan,history):
    rows={}
    for name in sorted(b.names):
        match=re.fullmatch(r'surface_search/(\d+)/direction\.npz',name)
        if not match:continue
        i=int(match[1])
        check(0<=i<=len(history),'Missing parent for a saved material direction')
        parent=(q['x'],q['d']) if not i else (history[i-1]['x'],history[i-1]['d'])
        m,v,ref=state.arrays(b,name,{'x':(654,),'d':(2,),'g':(649,),'delta':(649,)})
        check(parent==(m['x'],m['d'])==(raw(v['x']),raw(v['d'])) and raw(v['g'])==m['g'] and
              m['plan']==plan and m['endpoint']==q['endpoint'] and m['operator']==q['operator'] and
              m['i']==i and m['radius']>0 and np.isfinite(m['potential_Nmm']),'Different direction owner')
        rows[i]=dict(i=i,parent=list(parent),g=m['g'],delta=raw(v['delta']),shift=m['shift'],radius=m['radius'],
                     potential_Nmm=m['potential_Nmm'],source=ref,trials=[])
    for name in sorted(b.names):
        match=re.fullmatch(r'surface_search/(\d+)/trial_(.+)\.npz',name)
        if not match:continue
        i=int(match[1]);row=rows[i]
        m,v,ref=state.arrays(b,name,{'x':(654,),'d':(2,)})
        alpha=float.fromhex(match[2]);point=(raw(v['x']),raw(v['d']))
        check(0<alpha<=1 and (m['i'],m['alpha'],m['delta'],m['plan'],m['operator'])==
              (i,alpha,row['delta'],plan,q['operator']) and [m['parent'],m['travel']]==row['parent'],
              'Different saved material trial')
        row['trials'].append(dict(point=list(point),alpha=alpha,source=ref))
    for i,row in rows.items():
        row['trials'].sort(key=lambda t:-t['alpha'])
        if i<len(history):
            step=history[i]
            check(any(t['point']==[step['x'],step['d']] and t['alpha']==step['alpha'] for t in row['trials']),
                  'Saved accepted point differs from trial')
    return rows


def material(b,q,origin,frame,sites,point,keep):
    found={m.groups() for name in b.names if (m:=FIELD.match(name))}
    rows=[];measured={};full={}
    for x,d,tag in sorted(found):
        pair=(x,d);order=int(tag[1]);folder='material_fields/'+x+'_'+d+'/'+tag
        row=dict(point=[x,d],rule=tag)
        name=folder+'/original_uniform_tiles/current_source_partial.npz'
        if name in b.names:
            m,(s,g,k),ref=b.arrays(name,['sums','gradient','peaks']);who=json.loads(m['identity'])
            n,total=m['next_tile'],who['tiles']
            check((who['x'],who['travel'],who['endpoint'],who['operator'],who['origin'])==(x,d,x,q['operator'],origin)
                  and (who['source']['order'],who['source']['nt'],who['size'])==(order,512,654)
                  and (who['A'],who['W'])==(frame['A'],frame['W']) and (s.shape,g.shape,k.shape)==((3,),(654,),(3,2))
                  and type(n) is int and 0<n<=total and s[2]>0 and np.all(k[:,0]<=k[:,1]),'Different uniform source')
            row['uniform']=dict(done=n,total=total,remaining=total-n,payload=m['payload'],schedule=who['schedule'],source=ref)
        name=folder+'/material_rectangles.npz'
        if name in b.names:
            m,(e,g,c),ref=b.arrays(name,['energy','gradient','counters']);who=json.loads(m['field'])
            n,total=m['done'],m['total'];width=3 if pair==(q['x'],q['d']) else 654
            check((who['x'],who['d'],who['model'],who['rule']['order'],who['rule']['nt'])==(x,d,q['operator'],order,512)
                  and who['orders']==[4,8] and who['sites']==sites and all(who[k]==v for k,v in frame.items())
                  and (e.shape,g.shape,c.shape)==((3,2),(3,width),(5,)) and total==95 and type(n) is int and 0<=n<=total,
                  'Different positive material source')
            if 'uniform' in row:
                u=row['uniform']
                check(u['remaining']==0 and u['payload'][1]==who['material_gradient'],'Different uniform parent')
            row['rectangles']=dict(done=n,total=total,remaining=total-n,gradient_columns=width,payload=m['payload'],source=ref)
        name=folder+'_measured.json'
        if name in b.names:
            data,ref=b.doc(name);uniform=data['uniform'];obsrows=data['orders']
            check((uniform['x_sha256'],uniform['d_sha256'],uniform['operator_identity'])==(x,d,q['operator'])
                  and set(obsrows)=={'4','8'} and data['meridional_spans']==95 and row['rectangles']['remaining']==0,
                  'Different complete positive rule')
            row['source']=ref;row['residuals']={};proj={}
            for o,record in obsrows.items():
                obs=record['actual'];label=tag+'_rect'+o
                check((obs['source_rule'],obs['x_sha256'],obs['d_sha256'],obs['operator_identity'])==(label,x,d,q['operator'])
                      and record['allowed']==files.equilibrated(obs),'Different measured positive field')
                refs,proj[o]=files.two_forces(b,folder+'/order_'+o,record['arrays'],obs,(654,647),2)
                row['residuals'][o]=obs['projected_inf']
                measured[pair,label]=dict(g=refs[1][-1],shell=refs[0][-1],energy_Nmm=1000*obs['total_potential_J'],
                                          residual=obs['projected_inf'])
                if pair==point:
                    full[label]=dict(actual=obs,force_members=refs,stationary=record['allowed'])
            diff=float(np.max(np.abs(proj['4']-proj['8'])))
            if 'projected_difference_inf' in data:
                check(np.isclose(diff,data['projected_difference_inf'],rtol=2e-7,atol=2e-10),'Different 4/8 projected difference')
            row['projected_4_to_8_inf']=diff
        if pair in keep:rows.append(row)
    return rows,measured,full


def terminal(b,q,frame,plan,origin,current,full):
    name='terminal/field.npz'
    if name not in b.names:return None
    rawfile,ref=b.read(name)
    with np.load(BytesIO(rawfile),allow_pickle=False) as z:
        m=json.loads(z['metadata'].item());x=z['x'].copy();d=z['d'].copy()
    check((raw(x),raw(d))==(m['x'],m['d'])==current and x.shape==(654,) and d.shape==(2,) and
          (m['operator'],m['origin'],m['plan'])==(q['operator'],origin,plan) and
          all(m['frame'][k]==v for k,v in frame.items()) and
          m['frame']['parent']['parent_endpoint']==q['endpoint'],'Different terminal field')
    base=full['g5t512_rect8'];check(m['field']==base['actual'] and base['stationary'],'Different terminal positive source')
    refs={}
    for key,n in [('shell_gradient',654),('projected_total',649),('contact_gradient',654),
                  ('contact_travel_gradient',2),('spring_gradient',2)]:
        v,refs[key]=b.vector('terminal',m['gradient_arrays'][key],n)
        if key=='spring_gradient':check(np.array_equal(v,d),'Different two 1 N/mm springs')
    check(refs['projected_total'][-1]==base['force_members'][1][-1] and
          refs['shell_gradient'][-1]==base['force_members'][0][-1],'Different terminal and measured forces')
    return dict(source=ref,forces=refs)


def restore_registration(a,b,p,old,job,report,ref,point,active,keep,frames_complete):
    if ref is None or not report.get('initial') or not frames_complete:return None
    x,d=(report['initial'][k] for k in ('x_sha256','d_sha256'))
    embedded='material_fields/'+x+'_'+d+'/'
    cursor=embedded+'g5t512/material_rectangles.npz'
    if cursor not in b.names:return None
    reg=dict(entry=p['original_entry'][1],plan=p['original_plan'][1],endpoint=old['endpoint'],archive=p['archive'],members={})
    archive_dir='results/runs/'+str(p['archive']['run_id'])+'/extension-1-'+job['name']+'/output/'
    original=archive_dir+REPORT;local=files.BASE/original
    available=local.is_file() and local.stat().st_size==ref[1] and files.digest(local.read_bytes())==ref[2]
    transport='published_original' if available else 'materialize_signed_member_from_physical_archive'
    if not available and ref[1]<100000 and os.environ.get('GITHUB_RUN_ID') and os.environ.get('GITHUB_RUN_ATTEMPT'):
        # The exact producer report is required by restore_embedded_source before the basis is frozen.
        original=('results/runs/'+os.environ['GITHUB_RUN_ID']+'/extension-'+os.environ['GITHUB_RUN_ATTEMPT']+
                  '-'+p['reader_case']+'/output/'+REPORT)
        (a.out/REPORT).write_bytes(b.read(REPORT)[0]);available=True;transport='reader_exact_copy'
    reg['initial_source_report']=[original,ref[2]]
    _,size,sig=b.read(cursor)[1];reg['embedded_rectangles']=dict(bytes=size,sha256=sig)
    check(reg['embedded_rectangles']==old['embedded_rectangles'],'Different embedded positive rectangle work')
    for name in sorted(b.names):
        path=Path(name);parts=path.parts
        if path.suffix not in ('.json','.npz') or not parts:continue
        if name==ACCEPTED or parts[0] in ('new_material_work','new_natural_frame'):pass
        elif parts[:2]==('surface_search',str(active)):pass
        elif parts[0]=='material_fields' and len(parts)>=3 and parts[1] in keep:
            if name.startswith(embedded):continue
        else:continue
        check(not path.is_absolute() and '..' not in parts,'Invalid registered member')
        _,size,sig=b.read(name)[1];reg['members'][name]=dict(bytes=size,sha256=sig)
    files.save(a.out/RESTORE,reg)
    return dict(file=RESTORE,bytes=len(files.encoded(reg)),sha256=files.digest(files.encoded(reg)),
                original_report=reg['initial_source_report'],original_report_available=available,original_report_transport=transport,
                archive_report_member=ref,field=point,active_iteration=active,registered_members=len(reg['members']))


def read(a,b,p,parent,old,job):
    report,ref=b.doc(REPORT) if REPORT in b.names else ({},None)
    stop,stop_ref=b.doc(STOP) if STOP in b.names else (None,None)
    original=files.signed(old['initial_source_report']);initial=original['initial'];frame=original['frame']
    q=dict(x=initial['x_sha256'],d=initial['d_sha256'],endpoint=parent['endpoint'],operator=original['operator'],
           W_shape=[654,647])
    origin=original['origin']
    if report:
        check(report['new_dimensions']==[654,647,2] and report['old_dimensions']==[651,644,2] and
              (report['parent_field'],report['old_x'],report['old_d'],report['old_operator'],report['origin'])==
              (q['endpoint'],parent['x'],parent['d'],parent['operator'],origin) and report['source']==parent['received'],
              'Different signed held parent')
        if 'operator' in report:
            check(report['operator']==q['operator'] and report['frame']==frame and
                  report['measured_curvature']==original['measured_curvature'],'Different frozen curvature frame')
        if 'initial' in report:check(report['initial']==initial,'Different embedded positive field')
    present={n:b.read(n)[1] for n in old['members'] if n in b.names}
    check(all(old['members'][n]==dict(bytes=v[1],sha256=v[2]) for n,v in present.items()),'Different retained natural or material member')
    accepted=files.accepted(b,q,p['original_plan'][1],report,True);h=accepted['history']
    point=(accepted['x'],accepted['d']) if accepted['state'] or 'initial' in report else None
    dirs=directions(b,q,p['original_plan'][1],h);active=len(h);latest=dirs.get(active)
    keep={point if point else (q['x'],q['d'])}
    if latest:keep.update(tuple(t['point']) for t in latest['trials'])
    rows,measured,full=material(b,q,origin,frame,parent['sites'],point,keep)
    for i,row in dirs.items():
        m=measured[tuple(row['parent']),'g5t512_rect8']
        check((m['g'],m['energy_Nmm'])==(row['g'],row['potential_Nmm']),'Different search gradient or energy')
        for t in row['trials']:
            z=measured.get((tuple(t['point']),'g5t512_rect8'));t['measured_residual']=z['residual'] if z else None
    log_name='surface_source_trials.jsonl'
    log_ref=None
    if log_name in b.names:
        lines,log_ref=b.read(log_name)
        for line in lines.splitlines():
            if not line.strip():continue
            item=json.loads(line)
            if item['i']!=active or not latest:continue
            matches=[t for t in latest['trials'] if t['point']==[item['x'],item['d']] and t['alpha']==item['alpha']]
            check(len(matches)==1 and type(item['accepted']) is bool and item['slope']<0 and
                  np.isfinite([item['energy_J'],item['residual']]).all(),'Different trial log entry')
            matches[0]['reported_decision']=item
    if h:check(measured[point,'g5t512_rect8']['residual']==h[-1]['residual'],'Different committed residual')
    end=terminal(b,q,frame,p['original_plan'][1],origin,point,full)
    final=report.get('source_results',{});faces=report.get('face_grids',{})
    check(set(faces)<={'24x512','48x256','48x512'} and (not (faces or final) or end),'Missing actual terminal for final observations')
    for label,source in final.items():
        check(source['actual']==full[label]['actual'] and source['stationary']==full[label]['stationary'],'Different final material row')
    if report.get('endpoint'):
        check(end and [report['endpoint'][k] for k in ('path','bytes','sha256')]==end['source'],'Different reported endpoint')
    reg=restore_registration(a,b,p,old,job,report,ref,point,active,{'_'.join(v) for v in keep},len(present)==len(old['members']))
    summary=dict(archive=p['archive'],original_report=ref,original_stop=stop,stop_member=stop_ref,
                 stage=report.get('stage'),reported_update_count=len(report.get('accepted_updates',[])),origin=origin,parent_endpoint=q['endpoint'],frame=frame,operator=q['operator'],
                 physical_coordinates=654,shell_directions=647,spring_coordinates=2,mean_constraints=7,
                 retained_frame_members=present,original_frozen_report=old['initial_source_report'],
                 current_point=point,accepted_state=accepted['state'],accepted_updates=h,reported_current=report.get('current'),
                 reported_current_matches=(point==(report['current']['x_sha256'],report['current']['d_sha256'])
                                           if point and report.get('current') else None),
                 step_stop=report.get('step_stop'),current_sources=full,current_material_cursors=rows,
                 active_direction=latest,recorded_directions=len(dirs),trial_log_source=log_ref,initial_source=report.get('initial'),
                 added_projected_work_Nmm=report.get('added_projected_work_Nmm'),terminal=end,
                 four_source_comparisons={k:v['versus_primary'] for k,v in final.items()},face_grids=faces,
                 read_grid_comparisons=report.get('read_grid_comparisons'),
                 space_comparison=report.get('surface_and_load_comparison_651_to_654'),restore_registration=reg)
    files.save(a.out/OUT,summary)


def run(a):
    p=files.signed([str(a.plan),a.plan_sha256]);arc=p['archive']
    for path,sha in [p['original_entry'],*p['reader_dependencies']]:
        check(files.digest((files.BASE/path).read_bytes())==sha,'Different registered implementation '+path)
    job=files.signed(p['original_job']);parent=files.signed(p['original_plan']);old=files.signed(p['original_resume'])
    check(job['script']==Path(p['original_entry'][0]).name and job['args'][:4]==
          ['--plan','{task}/'+p['original_plan'][0],'--plan-sha256',p['original_plan'][1]] and job['args'][-4:]==
          ['--resume','{task}/'+p['original_resume'][0],'--resume-sha256',p['original_resume'][1]] and
          (old['plan'],old['entry'],old['endpoint'])==(p['original_plan'][1],p['original_entry'][1],parent['endpoint']) and
          arc and [arc['run_id'],arc['job_id'],arc['source_commit']]==p['expected_execution'] and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'],'Different original physical execution')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'actual.zip';files.archive_download(arc,path)
        check(path.stat().st_size==arc['archive_bytes'] and files.digest(path.read_bytes())==arc['archive_sha256'],
              'Different archived source')
        with ZipFile(path) as z:read(a,files.Members(z),p,parent,old,job)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for arg in ('plan','grid-dir','out'):cli.add_argument('--'+arg,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())

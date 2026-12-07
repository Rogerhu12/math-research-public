"""Receive a subsequent fine-Gram producer archive using the unchanged H4 or H8 physical reader."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import contact_held_surface_curvature_trial_directions_with_the_registered_fine_natural_gram_4f20805d as producer
import read_H040_soft_free270_2453_accepted_field_and_current_material_tiles_4f20805d as h4
import read_H080_soft_sync90_654_accepted_field_and_positive_material_cursors_4f20805d as h8

files=h8.files
check=files.check
OUT='actual_held_curvature_field_and_fine_gram_search_registration.json'


def active(r,positive):
    if positive:
        return r['active_direction']
    return next((t for t in r['directions'] if t['i']==len(r['accepted_updates'])),None)


def counts(r,positive,points):
    out={}
    for item in r['current_material_cursors']:
        pt=tuple(item['point']) if positive else (item['x'],item['d'])
        if pt not in points:
            continue
        if positive:
            for k in ('uniform','rectangles'):
                if k in item:
                    out[pt,item['rule'],k]=(item[k]['done'],item[k]['total'])
        else:
            out[pt,item['rule'],'uniform']=(item['next_tile'],item['tiles'])
    return out


def compare(before,after,positive,b):
    old=before['accepted_updates'];current=after['accepted_updates']
    check(current[:len(old)]==old,'Different accepted physical field prefix')
    if len(current)>len(old):
        return 'same accepted prefix, subsequent committed updates'
    check(after['current_point']==before['current_point'],'Different field at the same accepted iteration')
    prev,now=active(before,positive),active(after,positive)
    if prev is None:
        return 'same accepted parent'
    if now is None or prev['delta']!=now['delta']:
        path='surface_search/exhausted_original_'+str(prev['i'])+'_'+prev['delta']+'/original_search_exhausted.json'
        outcome,_=b.doc(path)
        check(outcome['direction']==prev['delta'] and outcome['parent']==before['current_point'] and
              outcome['i']==len(old),'Missing original exhausted direction decision')
        return 'same accepted parent, original direction exhausted'
    points={tuple(t['point']) for t in prev['trials']}
    check({(tuple(t['point']),t['alpha']) for t in prev['trials']} <=
          {(tuple(t['point']),t['alpha']) for t in now['trials']},'Lost an existing direction trial')
    recent=counts(after,positive,points)
    for key,(done,total) in counts(before,positive,points).items():
        check(key in recent and recent[key][1]==total and recent[key][0]>=done,'Lost an existing material cursor')
    return 'same direction, original trials and material cursors retained'


def read(a):
    q=producer.signed([str(a.plan),a.plan_sha256])
    p=producer.signed(q['physical_request']);job=producer.signed(q['physical_job'])
    arc=q['archive']
    check(arc and [arc[k] for k in ('run_id','job_id','source_commit')]==q['expected_execution'] and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
          job['script']==Path(producer.__file__).name and job['args'][:4]==['--request',
          '{task}/'+q['physical_request'][0],'--request-sha256',q['physical_request'][1]],'Different producer execution')
    for path,sha in [q['producer'],*q['readers'],p['original_entry']]:
        check(producer.digest(files.BASE/path)==sha,'Different registered source '+path)
    check((files.BASE/q['producer'][0]).resolve()==Path(producer.__file__).resolve(),'Different proposal implementation')
    before=producer.signed(p['continued_receipt'] if p.get('continued_archive') else p['actual_field'])
    marker=producer.origin(p);positive=p['primary']=='g5t512_rect8'
    original=producer.signed(p['original_plan']);registered=producer.signed(p['registered_frame_and_work'])
    physical=dict(original_entry=p['original_entry'],original_plan=p['original_plan'],reader_case=q['reader_case'],archive=arc)
    inherited=p.get('continued_archive') or p['archive']
    check(before['archive']==inherited,'Different predecessor measurement')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        file=Path(tmp)/'physical.zip'
        files.archive_download(arc,file)
        check(file.stat().st_size==arc['archive_bytes'] and producer.digest(file)==arc['archive_sha256'],'Different original archive')
        with ZipFile(file) as z:
            b=files.Members(z)
            reason=b.doc('fine_gram_material_search_stop.json')[0] if 'fine_gram_material_search_stop.json' in b.names else None
            status=dict(archive=arc,original_stop=reason,fine_gram_origin=None,restorable=False)
            if producer.MARKER not in b.names:
                if 'fine_gram_direction_not_required.json' in b.names:
                    status['original_decision']=b.doc('fine_gram_direction_not_required.json')[0]
                files.save(a.out/OUT,status)
                return
            who,_=b.doc(producer.MARKER);check(who==marker,'Different proposal algorithm or original source')
            status['fine_gram_origin']=who
            group=Path('new_material_work')/p['uniform_rule']
            required={n:ref for n,ref in registered['members'].items() if group in Path(n).parents or
                      Path('new_natural_frame') in Path(n).parents}
            check(len(required)==9,'Different original frozen frame')
            if not all(n in b.names for n in required) or (h8.REPORT if positive else h4.REPORT) not in b.names:
                status['available_frame_members']={n:b.read(n)[1] for n in required if n in b.names}
                files.save(a.out/OUT,status)
                return
            for name,ref in required.items():
                check(b.read(name)[1][1:]==[ref['bytes'],ref['sha256']],'Different source matrix '+name)
            native_report,_=b.doc(h8.REPORT if positive else h4.REPORT)
            if not native_report.get('initial') and 'accepted_material_field.npz' not in b.names:
                status['reported_stage']=native_report.get('stage')
                status['original_report']=b.read(h8.REPORT if positive else h4.REPORT)[1]
                files.save(a.out/OUT,status)
                return
            if positive:
                # The field, projected forces, original embedded rectangles, trial and material schemas
                # are still those of the original 654-coordinate physical solver.
                h8.read(a,b,physical,original,registered,job)
                raw=a.out/h8.OUT
                r=json.loads(raw.read_bytes());raw.unlink()
            else:
                r=h4.read(b,physical,original)
                reg={k:r[k] for k in ('entry','plan','endpoint','archive','members')}
                name='restore_2453_measured_field_and_material_sources.json'
                files.save(a.out/name,reg)
                del r['members']
                r['restore_receipt']=dict(file=name,sha256=files.digest(files.encoded(reg)))
            rec=r.get('restore_registration' if positive else 'restore_receipt')
            check(r['archive']==arc,'Different measured space or producer archive')
            status['restorable']=bool(r.get('current_point') and rec and p['primary'] in r['current_sources'])
            if status['restorable']:
                status['compared_to_previous']=compare(before,r,positive,b)
            status['fine_gram_producer']=dict(physical_request=q['physical_request'],physical_job=q['physical_job'],
                                          execution=q['expected_execution'],original_source_members_verified=True)
            if 'fine_natural_gram_direction_model.json' in b.names:
                model,ref=b.doc('fine_natural_gram_direction_model.json')
                check(model['physical_frame']==p['frame'] and model['operator']==p['operator'] and
                      model['original_plan']==p['original_plan'][1] and model['source_archive']==inherited['archive_id'],
                      'Different direction-model geometry or immediate material source')
                status['actual_direction_model']=dict(document=ref,initial_shell=model['shell_direction_model'],
                                                 original_projected_H0=model['original_projected_H0'])
            files.save(a.out/OUT,dict(r,**{k:v for k,v in status.items() if k!='original_stop'},fine_gram_stop=reason))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    read(cli.parse_args())

"""Read the fixed-gap return-310 field and distinguish the original and fine-Gram proposal streams."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import contact_H080_fixed_sync_return310_registered_three_column_gram_after_the_measured_4096_search_4f20805d as producer
import read_five_held_material_fields_after_their_measured_search_directions_and_saved_trials_4f20805d as physical
import receive_four_held_field_measurements_and_active_material_searches_from_the_completed_reader_4f20805d as compact

prior=physical.prior
check=prior.check
OUT='current_H080_fixed_sync_return310_measured_field_and_three_column_proposals.json'


def checked_job(r,q,arc):
    job=prior.signed(r['physical_job'])
    check([arc[k] for k in ('run_id','job_id','source_commit')]==r['expected_execution'] and
          arc['archive_name']=='q151-extension-%d-1-%s'%(arc['run_id'],job['name']) and
          job['script']==Path(producer.__file__).name and job['args'][:4]==['--request',
          '{task}/'+r['physical_request'][0],'--request-sha256',r['physical_request'][1]],
          'Different physical producer, request or archive')
    for module,ref in ((producer,r['producer']),(physical,r['physical_reader']),(compact,r['compact_reader']),
                       (producer.previous,q['entry'])):
        check(producer.require_file(ref).resolve()==Path(module.__file__).resolve(),'Different registered reader or search')
    original=prior.signed(q['physical_job'])
    parent=q['archive']
    check(parent and [parent[k] for k in ('run_id','job_id','source_commit')]==q['expected_execution'] and
          parent['archive_name']=='q151-extension-%d-1-%s'%(parent['run_id'],original['name']) and
          original['script']==Path(producer.previous.__file__).name and original['args'][:4]==['--plan',
          '{task}/'+q['physical_plan'][0],'--plan-sha256',q['physical_plan'][1]] and
          original['args'][-4:]==['--later','{task}/'+q['earlier_field'][0],'--later-sha256',q['earlier_field'][1]],
          'Different original return-310 registration')


def read_model(b,marker,operation):
    name=producer.GROUP+'/reference.json'
    model=None
    if name in b.names:
        model,ref=b.doc(name)
        check(model['origin']==marker and model['A']==operation['frame_A_W'][0] and model['W']==operation['frame_A_W'][1],
              'Different fine-Gram model frame')
        model=dict(model,source=ref)
    iterations={}
    proposals={}
    for name in sorted(n for n in b.names if n.startswith(producer.GROUP+'/')):
        suffix=name[len(producer.GROUP)+1:]
        match=re.fullmatch(r'iteration_(\d+)\.json',suffix)
        if match:
            i=int(match[1]);row,ref=b.doc(name)
            check(row['i']==i and row['origin']==marker,'Different fine-Gram iteration')
            iterations[i]=dict(i=i,x=row['x'],d=row['d'],source=ref)
        match=re.fullmatch(r'proposals/(\d+)\.npz',suffix)
        if match:
            i=int(match[1]);body,ref=b.read(name)
            with producer.np.load(BytesIO(body),allow_pickle=False) as z:
                meta=json.loads(z['metadata'].item());delta=z['delta']
                h=producer.raw(delta)
                check(delta.shape==(3599,) and producer.np.isfinite(delta).all() and meta['sha256']==h,
                      'Different three-column proposal coefficients')
            owner=meta['owner']
            check(owner['iteration']==i and owner['operator']==operation['material_frame']['operator'],
                  'Different fine-Gram proposal owner')
            proposals[i]=dict(owner=owner,delta=h,shift=meta['shift'],source=ref)
    for i,proposal in proposals.items():
        it=iterations[i];owner=proposal['owner']
        check(model and [owner['x'],owner['d']]==[it['x'],it['d']],'Different fine-Gram model or point')
    return model,iterations,proposals


def receive(b,r,q,arc):
    baseline=prior.signed(q['current_receipt'])
    check(baseline['archive_read_complete'] and baseline['archive']==q['archive'] and baseline['case']==physical.RETURN,
          'Different 381 predecessor field')
    marker=dict(worker=r['producer'][1],baseline=q['current_receipt'],original_execution=q['expected_execution'],
                archive=q['archive'],physical_plan=q['physical_plan'],original_frame=q['frame_receipt'],gram_source=q['frame_report'])
    summary=dict(case=physical.RETURN,archive=arc,physical_request=r['physical_request'],physical_job=r['physical_job'],
                 preceding_archive=q.get('continued_archive') or q['archive'],starting_381_receipt=q['current_receipt'],
                 archive_read_complete=True,restored=False,new_integrations=0,new_equilibria=0)
    for file,label in (('three_column_direction_stop.json','physical_stop'),('existing_primary_equilibrium.json','original_decision')):
        if file in b.names:
            body,ref=b.doc(file);summary[label]=dict(source=ref,record=body)
    if producer.ORIGIN not in b.names:
        summary['available_origin_members']=[b.read(k)[1] for k in ('extension_material_restart.json','accepted_material_field.npz') if k in b.names]
        return summary
    origin,oref=b.doc(producer.ORIGIN)
    check(origin==marker,'Different physical three-column restart')
    request=prior.signed(q['physical_plan'])
    case=next(c for c in prior.signed(request['reader_plan'])['cases'] if c['key']==physical.RETURN)
    parent=prior.signed(request['measurement'])
    check(parent['archive_read_complete'] and parent['archive']==case['archive'] and parent['worker']==case['worker']
          and parent['input_parameters']==case['parameters'] and parent['case']==physical.RETURN,'Different older measured 4096 field')
    inherited=dict(key=physical.RETURN,worker=q['entry'])
    doc=dict(case=physical.RETURN,archive=arc,producer_stop=prior.stops(b),starting_measurement=request['measurement'],
             new_equilibria=0,new_integrations=0)
    physical.case_result(b,inherited,case,request,parent,request['measurement'],doc)
    state=doc['accepted_field'];history=state['history']
    check(doc['restart_receipt'] and state['state'] and history[:len(baseline['accepted_field']['history'])]==baseline['accepted_field']['history']
          and doc['material_frame']==baseline['material_frame'],'Different accepted return-310 prefix or frame')
    where=[state['x'],state['d']];it=len(history)
    if r.get('previous_receipt'):
        before=prior.signed(r['previous_receipt'])
        check(before['archive']==summary['preceding_archive'] and before['restored'] and before['origin']==marker and
              history[:len(before['accepted_field']['history'])]==before['accepted_field']['history'],
              'Different immediate fine-Gram predecessor')
    model,started,proposals=read_model(b,marker,doc)
    def at_current(row):
        return row['iteration']==it and [row['x'],row['d']]==where
    fine=it in started
    if fine:check([started[it]['x'],started[it]['d']]==where,'Different current fine-Gram parent')
    modes=('registered_fine_gram','diagonal_fine_gram') if fine else ('registered','diagonal')
    directions=doc['saved_directions']
    active=[row for row in directions if at_current(row) and row['mode'] in modes]
    chosen=max(active,key=lambda row:modes.index(row['mode']),default=None)
    orig=next((row for row in doc.get('proposals',[]) if row['owner']['iteration']==it),None)
    if orig:check([orig['owner']['x'],orig['owner']['d']]==where,'Different current original proposal')
    for row in directions:
        if row['mode']=='registered_fine_gram':
            saved=proposals[row['iteration']]
            check(row['delta']==saved['delta'] and row['projected']==saved['owner']['projected']
                  and [row['x'],row['d']]==[saved['owner']['x'],saved['owner']['d']],
                  'Different saved fine-Gram proposal or projected total')
    doc['archive_read_complete']=True
    view=dict(doc,saved_directions=[chosen] if chosen is not None else [])
    out=compact.compact(view,[])
    out['search']['direction_count']=len(directions)
    out['search']['current_parent_directions']=[row for row in directions if at_current(row)]
    out['search']['current_proposal_stream']='three-column' if fine else 'original'
    out['search']['original_proposal_at_parent']=orig
    out['search']['fine_proposal_at_parent']=proposals.get(it)
    out['search']['fine_iteration_at_parent']=started.get(it)
    out['search']['fine_proposal_members']=[p['source'] for _,p in sorted(proposals.items())]
    out['search']['original_proposal_members']=[p['source'] for p in doc.get('proposals',[])]
    out.update(summary,restored=True,origin=marker,origin_member=oref,fine_direction_model=model)
    return out


def run(a):
    r=prior.signed([str(a.plan),a.plan_sha256]);arc=r['archive'];q=prior.signed(r['physical_request'])
    checked_job(r,q,arc)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as td:
        path=Path(td)/'physical.zip';prior.archive_download(arc,path)
        check(path.stat().st_size==arc['archive_bytes'] and producer.digest(path)==arc['archive_sha256'],'Different physical ZIP')
        with ZipFile(path) as z:result=receive(prior.Members(z),r,q,arc)
    data=compact.encoded(result)
    check(len(data)<100000,'Oversize semantic current-field record')
    (a.out/OUT).write_bytes(data)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())

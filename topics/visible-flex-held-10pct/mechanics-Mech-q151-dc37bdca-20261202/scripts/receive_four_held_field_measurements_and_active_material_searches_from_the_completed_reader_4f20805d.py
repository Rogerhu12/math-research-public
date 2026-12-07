"""Publish the four current material states, accepted updates and active searches from their completed archive reader."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download

BASE = Path(__file__).resolve().parents[1]
BUDGET = 90000


def check(ok, message):
    if not ok:
        raise ValueError(message)


def encoded(obj):
    return (json.dumps(obj,separators=(',',':'),allow_nan=False)+'\n').encode()


def identity(name, data):
    return [name,len(data),sha256(data).hexdigest()]


def signed(ref, parse=True):
    b = (BASE/ref[0]).read_bytes()
    check(sha256(b).hexdigest()==ref[1], 'Different registered file '+ref[0])
    return json.loads(b) if parse else None


def records(table):
    if isinstance(table,list):
        return table
    keys=table['columns']
    return [dict(zip(keys,row,strict=True)) for row in table['rows']]


def table(rows):
    if not rows:
        return []
    keys=list(dict.fromkeys(k for r in rows for k in r))
    return dict(columns=keys,rows=[[r.get(k) for k in keys] for r in rows])


def select(o, names):
    return {k:o[k] for k in names if k in o}


def expand(z,key,source,refs):
    for category in ('saved_directions','saved_trial_coordinates','measured_trial_decisions','material_progress'):
        value=source.get(category,[])
        if not isinstance(value,dict) or 'tables' not in value:
            source[category]=records(value)
            continue
        all_rows=[]
        for ref in value['tables']:
            data=z.read(ref[0])
            check(identity(ref[0],data)==ref,'Different measured category '+ref[0])
            part=json.loads(data)
            check((part['case'],part['category'],part['first'])==(key,category,len(all_rows)),
                  'Different case, category or row offset')
            all_rows.extend(records(part) if 'columns' in part else part['rows'])
            refs.append(ref)
        check(len(all_rows)==value['entries'],'Different measured category count')
        source[category]=all_rows


def current_pair(doc):
    field=doc.get('current_field') or {}
    if field.get('actual'):
        obs=field['actual']
        return [obs['x_sha256'],obs['d_sha256']]
    field=doc.get('accepted_field')
    return [field['x'],field['d']] if field else None


def search(doc,where):
    dirs=doc['saved_directions']
    # At one iteration the two-mode producer tries the registered proposal before the diagonal.
    latest=max(dirs,key=lambda r:(r['iteration'],r['mode']=='diagonal'),default=None)
    def active(row):
        return latest is not None and (row['iteration'],row['delta'])==(latest['iteration'],latest['delta'])
    trials=[row for row in doc['saved_trial_coordinates'] if active(row)]
    evaluations=[row for row in doc['measured_trial_decisions'] if active(row)]
    compact_trials=[]
    row_for={}
    for point in trials:
        check(point['parent']==[latest['x'],latest['d']],'Different active trial origin')
        row_for[(point['alpha'],point['x'],point['d'])]=len(compact_trials)
        compact_trials.append(select(point,('alpha','x','d','source')))
    decisions=[]
    for obs in evaluations:
        index=row_for[(obs['alpha'],obs['x'],obs['d'])]
        datum={k:v for k,v in obs.items() if v is not None and k not in ('iteration','delta','alpha','x','d')}
        decisions.append(dict(trial=index,**datum))
    whole_progress=doc['material_progress']
    progress=[]
    pending=[]
    for original in whole_progress:
        row=dict(original)
        unfinished=(row.get('remaining',0)>0 or
                    any(row.get(k,{}).get('remaining',0)>0 for k in ('uniform','rectangles')))
        current=(row.get('role')=='current' or (where is not None and where[0] in row.get('fields',[])))
        own_direction=latest is not None and row.get('direction')==latest['delta'] and row.get('parent')==[latest['x'],latest['d']]
        if unfinished or current or own_direction:
            if unfinished:
                pending.append(len(progress))
            progress.append(row)
    result=dict(direction_count=len(dirs),trial_coordinate_count=len(doc['saved_trial_coordinates']),
                evaluation_count=len(doc['measured_trial_decisions']),latest_direction=latest,
                latest_parent_is_current=None if latest is None or where is None else [latest['x'],latest['d']]==where,
                trials=table(compact_trials),measurements=table(decisions),
                material_record_count=len(whole_progress),current_or_pending_material=progress,partial_rows=pending)
    log=doc.get('trial_log')
    if log:
        result['producer_trial_log']=select(log,('source','full_row_count'))
    short_logs=doc.get('trial_logs')
    if short_logs:
        result['producer_trial_logs']=[select(v,('source','total')) for v in short_logs]
    return result


def compact(doc,refs):
    keep=('case','archive','starting_measurement','restart_receipt','stage','reported_stage','archive_read_complete','read_error',
          'available_state_members','material_frame','frame_A_W','K36_replay','current_field','accepted_field','accepted_updates',
          'previously_accepted_updates','current_measured_sources','last_reported_response','last_report_matches_accepted_field',
          'terminal','independent_sources','final_comparisons','adjacent_material_outputs','face_grids','face_comparison',
          'signed_face_changes','space_comparison','space_comparison_source','step_stop')
    out=select(doc,keep)
    out['producer_stop']={}
    for name,event in doc.get('producer_stop',{}).items():
        out['producer_stop'][name]=dict(source=event['source'],stop={k:v for k,v in event['stop'].items() if k not in ('trace','traceback')})
    out['current_x_d']=current_pair(doc)
    out['search']=search(doc,out['current_x_d'])
    # The 295-degree search may deliberately preserve a large old trial while testing shorter measured steps.
    for key in ('original_groups_at_295.json','pending_295_trial_choice.json'):
        if key in doc:
            out[key]=doc[key]
    out['source_documents']=refs
    return out


def run(a):
    p=signed([str(a.plan),a.plan_sha256])
    signed(p['producer'],False)
    plan=signed(p['producer_request']);job=signed(p['producer_job']);archive=p['archive']
    check(job['args'][:4]==['--plan','{task}/'+p['producer_request'][0],'--plan-sha256',p['producer_request'][1]]
          and p['producer'][0]=='scripts/'+job['script']
          and archive['archive_name']=='q151-extension-%d-1-%s'%(archive['run_id'],job['name']),
          'Different original four-case reader')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    index=dict(archive=archive,producer=p['producer'],request=p['producer_request'],job=p['producer_job'],
               cases={},new_integrations=0)
    pending={}
    with TemporaryDirectory(dir=a.grid_dir) as temp:
        path=Path(temp)/'measured.zip'
        archive_download(archive,path)
        check(path.stat().st_size==archive['archive_bytes'] and sha256(path.read_bytes()).hexdigest()==archive['archive_sha256'],
              'Different official reader archive')
        with ZipFile(path) as z:
            check(len(z.namelist())==len(set(z.namelist())), 'Duplicate scientific archive member')
            for row in plan['cases']:
                if row['archive'] is None:
                    continue
                key=row['key'];name='actual_'+key+'_after_the_measured_searches.json'
                data=z.read(name);doc=json.loads(data);refs=[identity(name,data)]
                check(doc['case']==key and doc['archive']==row['archive'] and doc['worker']==row['worker']
                      and doc['input_parameters']==row['request'] and doc['new_integrations']==0 and doc['new_equilibria']==0,
                      'Different original continuation or measurement')
                expand(z,key,doc,refs)
                out=compact(doc,refs)
                compact_name='current_'+key+'_material_state_and_search.json'
                payload=encoded(out)
                pending[key]=(compact_name,payload)
                index['cases'][key]=dict(documents=refs,measured_bytes=len(payload),
                    current_x_d=out['current_x_d'],stage=out.get('reported_stage') or out.get('stage'),
                    archive_read_complete=doc['archive_read_complete'])
    check(len(pending)==4,'Different number of bound physical results')
    index_name='original_four_measured_held_material_documents.json'
    index['publication']='four current states and active searches'
    for key,(name,body) in pending.items():
        index['cases'][key]['published']=identity(name,body)
    if sum(len(b) for _,b in pending.values())+len(encoded(index)) <= BUDGET:
        for name,body in pending.values():
            (a.out/name).write_bytes(body)
    else:
        index['publication']='source catalog and measured compact sizes; full original scientific documents remain in the registered archive'
        for entry in index['cases'].values():
            entry.pop('published')
    raw=encoded(index)
    check(len(raw)<=BUDGET,'Oversize source catalog')
    (a.out/index_name).write_bytes(raw)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for n in ('plan','out','grid-dir'):
        cli.add_argument('--'+n,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())

"""Read the two original H010 and H080 archives separately, retaining each material coordinate system."""
import argparse
from copy import copy
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import read_H040_H080_actual_selected_positive_fields_and_source_cursors_4f20805d as thick
import read_H010_low30_4035_measured_field_after_the_120th_iterate_4f20805d as low

require=thick.require


def read_block(z,case,p,old,inventory,identity):
    raw,ref=thick.raw(z,'actual_selected_positive_saved_source_continuation.json')
    doc=json.loads(raw)
    require(doc['body']==p['body']==old['body']=='H080' and doc['original_index']==p['control_index']
            and doc['original_plan']==p['original_plan'] and doc['archive']==p['archive']==old['archive']
            and doc['original_contract']==old['contract']==identity['contract'] and doc['original_HVP_limit']==3
            and doc['current_HVP_limit']==24 and inventory['archive']==old['archive'],
            'Different measured H080 continuation or physical search')
    saved={k:v for k,v in inventory['outputs'].items() if k=='curve_identity.json' or k.startswith(('curve_sources/','fields/'))}
    require(doc['restored_members']==saved and set(doc['controls'])==set(old['controls']),
            'Different original material fields or incomplete source-row restoration')
    for key,prior in old['controls'].items():
        now=doc['controls'][key]
        require((now['degree'],now['index'],now['contract'],now['original_qualified'])==
                (prior['degree'],prior['index'],prior['contract'],prior['qualified']),
                'Different retained control or field')
        prefix='fields/a%d_i%02d/'%(prior['degree'],prior['index'])
        if prior['qualified']:
            require(now['source_stationarity'] and now['actual_x']==prior['current']['x'] and
                    now['response_sha256']==prior['original_response']['sha256'],
                    'The previously accepted fixed control has changed')
        if prior['current']:
            old_state,ref0=thick.arrays(z,prior['current']['member']['member'],prior['current']['member']['sha256'])
            with old_state:
                require(thick.digest(old_state['x'])==prior['current']['x'] and thick.digest(old_state['g'])==prior['current']['g']
                        and int(old_state['iteration'])==prior['current']['iteration'] and
                        str(old_state['contract'])==prior['contract'],'Different original retained iterate')
        if now['current']:
            rec,member=thick.raw(z,prefix+'correction/progress.json',now['current']['progress_sha256'])
            state=json.loads(rec)
            require(state['field']==now['current']['field'] and state['source']==now['current']['source'] and
                    state['contract']==prior['contract'] and len(state['history'])==now['current']['accepted_history_rows'],
                    'Different measured progress or gradient')
            old_current=prior['current']
            if old_current:
                n=old_current['accepted_history_rows']
                before=old_current['last_accepted_history']
                require(len(state['history'])>=n and state['history'][n-len(before):n]==before,
                        'Changed original accepted steps')
            for row in state['history'][(prior['current'] or {}).get('accepted_history_rows',0):]:
                require(len(row['real_actions'])<=24,'Different original continuation search limit')
        if 'response_sha256' in now:
            thick.raw(z,prefix+'material_midpoint_responses.json',now['response_sha256'])
    return dict(member=ref,completed_call=doc['completed_call'],original_actions=3,maximum_actions=24,
                original_index=p['control_index'],incoming_archive=p['archive'],physical_archive=case['archive'])


def read_thicker(a,p,tmp):
    cli=thick.peak.inputs.document(a,p['producer_request'])
    job=thick.peak.inputs.document(a,p['producer_job'])
    old=thick.peak.inputs.document(a,cli['control_index'])
    inventory=thick.peak.inputs.document(a,cli['archive_members'])
    cfgs=thick.peak.inputs.document(a,p['original_reader_request'])
    case,=[c for c in cfgs['cases'] if c['body']==cli['body']]
    require(cli['body']=='H080' and cli['remaining_controls']==[6000,9000] and cli['accepted_controls']==[3000,4500]
            and old['remaining_controls']==cli['remaining_controls'] and old['recovered_stationary_controls']==cli['accepted_controls']
            and cli['archive']==case['archive'] and cli['original_plan']==case['producer_plan']
            and job['script']==Path(p['producer_entry'][0]).name and p['producer_request']['sha256'] in job['args']
            and p['archive']['archive_name'].endswith('-1-'+job['name'])
            and thick.peak.radial.sha(a.base/p['producer_entry'][0])==p['producer_entry'][1],
            'Different H080 physical producer or incoming states')
    source=inspect.getsource(thick.inspect_case)
    swaps=[
        ("case['archive']['archive_name'].endswith('-1-'+job['name'])",
         "case['previous_archive']['archive_name'].endswith('-1-'+job['name'])"),
        ("        result=dict(schema=", "        restored=check(z,case,ident)\n        result=dict(schema="),
        ("        for name in ('incomplete.json','failure_small.json'):", "        result['actual_continuation']=restored\n        for name in ('incomplete.json','failure_small.json'):"),
    ]
    for before,after in swaps:
        require(source.count(before)==1,'Different original positive-field receiver')
        source=source.replace(before,after)
    def check(z,case,identity):
        return read_block(z,case,cli,old,inventory,identity)
    def split(path,value):
        if path.name=='actual_selected_positive_sources_and_saved_fields.json':
            controls={}
            for key,entry in value['controls'].items():
                short=path.parent/('actual_selected_%s.json'%key)
                thick.save(short,entry)
                controls[key]=dict(member=short.name,sha256=thick.peak.radial.sha(short),qualified=entry['qualified'],
                        degree=entry['degree'],index=entry['index'],current_x=(entry['current'] or {}).get('x'))
            value=dict(value,controls=controls)
        thick.save(path,value)
    scope=dict(thick.inspect_case.__globals__,check=check,save=split)
    exec(compile(source,__file__+'::retained_positive_fields','exec'),scope)
    return scope['inspect_case'](a,dict(case,previous_archive=case['archive'],archive=p['archive']),tmp)


def main(a,p):
    a.base=thick.thin.original.BASE
    require(all(thick.peak.radial.sha(a.base/path)==digest for path,digest in p['operators'].items()),'Different original read programs')
    a.grid_dir.mkdir(exist_ok=True,parents=True);a.out.mkdir(exist_ok=True,parents=True)
    result={}
    for label in ('H010','H080'):
        child=copy(a);child.out=a.out/label;child.out.mkdir(exist_ok=True)
        try:
            if label=='H010':
                spec=thick.peak.inputs.document(a,p['low_well'])
                low.read(child,spec)
                path=child.out/'H010_low30_4035_field_after_longer_source_search.json'
                result[label]=dict(member=str(path.relative_to(a.out)),sha256=thick.peak.radial.sha(path))
            else:
                with TemporaryDirectory(dir=a.grid_dir) as tmp:
                    result[label]=read_thicker(child,p['thicker'],Path(tmp))
                result[label]['file']=str((child.out/result[label]['file']).relative_to(a.out))
        except Exception as exc:
            import traceback
            result[label]=dict(error=type(exc).__name__,reason=str(exc),trace=traceback.format_exc()[-3500:])
        thick.save(a.out/'two_measured_material_receipts.json',result)
    require(all('error' not in v for v in result.values()),'See the respective original-archive status')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('grid-dir','out','request'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    a=cli.parse_args();main(a,thick.thin.original.registered([str(a.request),a.request_sha]))

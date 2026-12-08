"""Read the true H080 free50 epoch, the retired i17 search and the current measured material field."""
import argparse
from hashlib import sha256
from io import BytesIO
import importlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

import numpy as np

import read_fixed_free_total_gradient_material_fields_and_searches_from_their_signed_archives_4f20805d as old

BASE=old.BASE
check=old.check
RESULT='current_H080_free50_scaled_gradient_field_and_retained_441_search.json'


def read_case(p,a):
    s=p['producer'];req=p['producer_request'];jr=p['producer_job'];arc=p['archive']
    check(s[0]=='scripts/contact_H080_fixed_free50_restart_the_scaled_total_gradient_search_at_accepted_step_17_4f20805d.py' and isinstance(arc,dict),'Missing actual outer producer or archive')
    w=importlib.import_module(Path(s[0]).stem)
    old.signed_module(w,s);old.signed_module(old,p['baseline_reader'])
    q,last,epoch=w.origin(req)
    jobref,job=w.job_registration(req)
    check(jobref==jr and epoch['entry']==s,'Different frozen wrapper job or source')
    old.check_archive(arc,p['expected_execution'],job)
    register=w.outer_marker(req,arc['run_id'],arc['source_commit'])
    contract=w.signed(p['baseline_reader_plan'])
    check(contract['producer']==last['producer'] and len(contract['cases'])==1 and
          contract['cases'][0]['archive']==last['archive'],'Different 458 parsing contract')
    fields,compact=old.fields,old.compact
    old.signed_module(fields,contract['field_reader']);old.signed_module(compact,contract['compact_reader'])
    native=w.signed(q['original_request']);start=w.signed(native['received'])
    old.signed_module(fields.prior,native['receipt_reader'])
    inner_row=dict(key='H080_free50',worker=q['original_worker'])
    actual_job=importlib.import_module('receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d').recover.metadata(
        '/actions/jobs/'+str(arc['job_id']))
    check(actual_job['id']==arc['job_id'] and actual_job['name']==job['name'] and actual_job['run_id']==arc['run_id']
          and actual_job['head_sha']==arc['source_commit'],'Different physical Actions job')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        pack=Path(tmp)/'actual_epoch.zip';fields.prior.archive_download(arc,pack)
        check(pack.stat().st_size==arc['archive_bytes'] and sha256(pack.read_bytes()).hexdigest()==arc['archive_sha256'],
              'Different physical ZIP')
        with ZipFile(pack) as z:
            return inspect_archive(w,fields,compact,z,p,q,last,epoch,register,native,start,inner_row)


def inspect_archive(w,fields,compact,z,p,q,last,epoch,register,native,start,inner_row):
    b=fields.prior.Members(z)
    outer,outer_ref=b.doc(w.MARK);retired,retired_ref=b.doc(w.RETIRED)
    check(outer==register and retired['epoch']==epoch and retired['status']=='abandoned_unfinished',
          'Different actual epoch source or retirement record')
    core,core_ref=b.doc(old.ORIGIN)
    check(core==last['secant_origin'] and core_ref==last['secant_origin_member'],'Different original 407 marker')
    key='H080_free50'
    marker,inner_ref=fields.registered_restart(b,inner_row,native,start,native['received'])
    check(marker and inner_ref==last['restart_receipt'],'Different original physical continuation')
    refs,unfinished=w.deferred(last)
    for r in refs:w.checked_bytes(z,r)
    check(retired['registered_i17_members']==refs and retired['partial']==unfinished and
          (retired['done'],retired['total'])==(2168,2218),'Different retained unfinished trial')
    w.checked_bytes(z,[w.FROZEN+'/abandoned_i17_uniform.npz',*unfinished[1:]])
    earlier=w.earlier_partials(last)
    check(retired['earlier_unfinished_material']==earlier,'Different earlier unfinished material sources')
    for part in earlier:
        w.checked_bytes(z,part['frozen'])
    old_names=sorted(n for n in b.names if n.startswith(w.OLD+'/') and Path(n).suffix in ('.npz','.json'))
    old_refs=[b.read(n)[1] for n in old_names]
    check(len(old_refs)==retired['original_search_members_count'] and
          w.digest(w.encoded(old_refs))==retired['original_search_members_digest'],'Different frozen 441 journal')
    field=last['accepted_field'];accepted=field['state']['source']
    baseline=w.checked_bytes(z,[w.FROZEN+'/accepted_material_field.npz',*accepted[1:]])
    with np.load(BytesIO(baseline),allow_pickle=False) as signed, np.load(BytesIO(b.read('accepted_material_field.npz')[0]),allow_pickle=False) as cur:
        before=json.loads(signed['metadata'].item());now=json.loads(cur['metadata'].item())
        check(before['history']==field['history']==now['history'][:17] and before['payload']==field['state']['payload']
              and all(np.array_equal(signed[k],cur[k][:17]) for k in ('secant_s','secant_y')),
              'Changed numerical history at the epoch boundary')
    w.parent_sources(z,last)
    epoch_search=FunctionType(fields.search_records.__code__,dict(fields.search_records.__globals__,POSITIVE=w.EPOCH))
    def read_epoch(members,key0,physical,parent,out):
        check(physical==marker,'Different inner search owner')
        epoch_search(members,key0,dict(physical=marker,epoch=epoch),parent,out)
    parse=FunctionType(fields.case_result.__code__,dict(fields.case_result.__globals__,search_records=read_epoch))
    doc=dict(case=key,archive=p['archive'],worker=p['producer'],input_parameters=p['producer_request'],
             starting_measurement=native['received'],producer_stop=fields.prior.stops(b),new_integrations=0,new_equilibria=0)
    parse(b,inner_row,dict(parameters=start['input_parameters']),native,start,native['received'],doc)
    check(doc['restart_receipt']==inner_ref,'Different base marker during current-field parsing')
    for key0 in ('saved_directions','saved_trial_coordinates','measured_trial_decisions','material_progress'):
        doc[key0]=compact.records(doc[key0])
    directions=doc['saved_directions']
    for v in directions:
        check(v['iteration']>=17 and v['mode']=='new diagonal descent' and v['projected_work_Nmm']<0 and
              v['source'][0].startswith(w.EPOCH+'/'),'Different active policy or namespace')
        if v['iteration']==17:
            check([v['x'],v['d']]==epoch['point'] and v['projected']==epoch['gradient'],'Different new i17 field')
    doc['archive_read_complete']=True
    out=compact.compact(doc,[outer_ref,retired_ref,core_ref,inner_ref])
    accepted=old.field(out,key);hh=accepted['history']
    check(hh[:17]==field['history'] and (len(hh)>17 or out['current_x_d']==last['current_x_d']),
          'Different inherited accepted field')
    search=out['search']
    active={(r['x'],r['d']) for r in compact.records(search['trials'])} if search['latest_parent_is_current'] else set()
    out.update(producer=p['producer'],producer_request=p['producer_request'],producer_job=p['producer_job'],
        expected_execution=p['expected_execution'],original_407_marker=core_ref,original_physical_marker=inner_ref,
        epoch_origin=outer,epoch_origin_member=outer_ref,previous_measurement=q['optimizer_epoch']['parent_measurement'],
        abandoned_unfinished=retired,abandoned_source=retired_ref,
        continuation_of_received_field=dict(prior_updates=17,current_updates=len(hh),received_history_prefix_matches=True,
                                           additional_accepted_updates=len(hh)-17),
        active_trial_material_rows=[i for i,r in enumerate(search['current_or_pending_material'])
                                     if r.get('role')=='trial' and (r['x'],r['d']) in active])
    return out


def run(a):
    plan=old.compact.signed([str(a.plan),a.plan_sha256])
    out=read_case(plan,a)
    data=old.compact.encoded(out)
    if len(data)>=100000:
        audit=out.pop('abandoned_unfinished');part='original_H080_free50_epoch_retirement.json'
        a.out.mkdir(parents=True,exist_ok=True);contents=old.compact.encoded(audit)
        check(len(contents)<100000,'Retirement summary exceeds limit')
        (a.out/part).write_bytes(contents);out['abandoned_unfinished']=old.compact.identity(part,contents)
        data=old.compact.encoded(out)
    check(len(data)<100000,'Measured field receipt exceeds the repository file limit')
    a.out.mkdir(parents=True,exist_ok=True);(a.out/RESULT).write_bytes(data)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())

"""Read one resumed H060 full field using its original three-row source bank."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import read_H060_actual_full_amplitude_material_fields_at_45_60_and_90_degrees_4f20805d as prior
import amplitude_H060_one_full_endpoint_from_its_measured_original_material_state_4f20805d as physical

require = prior.require


def main(a):
    a.base = prior.thin.original.BASE
    request = prior.thin.original.registered([str(a.request),a.request_sha])
    plan = physical.producer.inputs.document(a,request['producer_request'])
    old = physical.producer.inputs.document(a,plan['control_index'])
    members = physical.producer.inputs.document(a,plan['member_index'])
    job = request['physical_job']
    d = plan['degree']
    original_request = plan['original_plan']
    require(d in (60,90) and request['archive']['archive_name'].endswith('-1-'+job['name'])
            and job['script'] == Path(physical.__file__).name
            and job['args'][job['args'].index('--plan-sha')+1] == request['producer_request']['sha256']
            and job['args'][job['args'].index('--plan')+1] == request['producer_request']['path']
            and all(prior.peak.radial.sha(a.base/path)==value for path,value in request['operators'].items())
            and old['archive'] == members['archive'] == plan['physical_archive']
            and old['contract'] == plan['source_contract'] and old['original_producer_plan']==original_request
            and old['h_mm']==.6 and old['body']=='H060' and plan['maximum_actions']==24,
            'Different original H060 field or continuation source')
    current = old['controls'][str(d)]
    if d==60:
        require(current['current']['iteration']==80 and current['current']['source']=='G3' and
                current['current']['x']==plan['current']['x'] and current['current']['g']==plan['current']['g']
                and current['current']['member']['sha256']==plan['current']['npz_sha256']
                and current['saved_source_cursors']['G3']['complete'], 'Different measured sixtieth-degree source')
    else:
        require(current['current'] is None and plan['current'] is None,'Different initial ninety-degree source')
    case=dict(body='H060',producer_plan=original_request,archive=request['archive'])
    def validate(z,ident):
        raw,ref = prior.raw(z,'original_full_endpoint_resume.json')
        marker=json.loads(raw)
        require(marker == dict(archive=old['archive'],original_index=plan['control_index'],
            original_members=plan['member_index'],degree=d,original_x=current['original_x'],current=current['current'],
            retained_source_bank_controls=[[45,0],[60,0],[90,0]],source_contract=old['contract'],
            control_contract=current['contract'],old_natural_reference=plan['old_natural_reference'],
            original_actions=3,maximum_actions=24,previously_accepted_45_response=old['controls']['45']['response'],
            scope='Only this full-amplitude control is continued; the accepted 45-degree field and all other accepted amplitudes are reused.')
            and ident['contract']==old['contract'] and ident['inputs']['reference']==plan['old_natural_reference'],
            'Different continued material or original endpoint')
        for tag in ('G3','G5'):
            prior.raw(z,old['sources'][tag]['member'],old['sources'][tag]['sha256'])
        progress='fields/a%d_i00/correction/progress.json'%d
        if progress in z.namelist():
            record=json.loads(z.read(progress)); history=record['history']
            n=current['current']['accepted_history_rows'] if current['current'] else 0
            previous=current['current']['last_accepted_history'] if current['current'] else []
            require(len(history)>=n and history[n-len(previous):n]==previous and
                    all(len(row['real_actions'])<=24 for row in history[n:]) and
                    record['contract']==current['contract'],'Changed accepted source history')
        return dict(original_marker=ref,previous_field=current['current'],action_limit=24)
    def confirmed(summary):
        require(summary['requested_full_control']==[d,0] and summary['original_three_control_contract']==old['contract']
                and summary['original_signed_state_index']==plan['control_index'] and summary['action_limit']==24
                and summary['accepted_45_reused_from_original']==old['controls']['45']['response'],
                'Different original full field or saved response')
    text = physical.translate(prior.inspect_case,[
        ("    job=case['original_job']", "    job=original_job"),
        ("case['archive']['archive_name'].endswith('-1-'+job['name']) and\n            job['script']==Path(producer.__file__).name",
         "job['script'] == Path(original_worker.__file__).name"),
        ("job['args'][job['args'].index('--plan-sha')+1]==entry['sha256']",
         "job['args'][job['args'].index('--plan-sha')+1]==req['producer_request']['sha256']"),
        ("==entry['path'] and", "==req['producer_request']['path'] and"),
        ("        inventory={}", "        result['actual_continuation']=validate(z,ident)\n        inventory={}"),
        ("            result['original_summary']=", "            confirmed(summary)\n            result['original_summary']="),
        ("        for i in ids:\n            rec=records[i]", "        for i in (angle,):\n            rec=records[i]"),
        ("[i for i in ids if result['controls']", "[i for i in (angle,) if result['controls']"),
        ("[i for i in ids if not result['controls']", "[i for i in (angle,) if not result['controls']"),
    ], original_job=job,original_worker=physical,req=request,validate=validate,confirmed=confirmed,angle=d)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as directory:
        record=text(a,case,Path(directory))
    prior.save(a.out/'actual_H060_resumed_full_endpoint.json',record)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir','out','request'):
        parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    main(parser.parse_args())

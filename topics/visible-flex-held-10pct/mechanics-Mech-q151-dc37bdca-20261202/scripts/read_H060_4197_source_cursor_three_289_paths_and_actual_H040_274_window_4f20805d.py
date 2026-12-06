"""Read the successful four-source receipt and the original H040 95–115 degree window."""
import argparse
from hashlib import sha256
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H060_soft_free_two_measured_controls_after_110_degrees_4f20805d as prior

reader=prior.reader
require=prior.require
CASES={'H040_soft_sync':(.4,'compliant','synchronous','compliant-sync',632,2,128,20)}


def received_289(a,p):
    cfg=reader.previous.signed(p['compact_registration'])
    job=reader.previous.signed(p['compact_job'])
    arc=p['compact_archive']
    require(p['compact_registration'][1] in job['args'] and
            arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'],
            'Different original four-source receipt')
    folder=a.out/'original_289'
    folder.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=a.grid_dir) as temp:
        path=Path(temp)/'receipt.zip'
        reader.source.archive.archive_download(arc,path)
        with ZipFile(path) as z:
            names=set(z.namelist())
            require(len(names)==len(z.infolist()),'Duplicate source receipt member')
            members={}
            def take(name):
                raw=z.read(name)
                target=folder/name
                target.parent.mkdir(exist_ok=True,parents=True)
                target.write_bytes(raw)
                members[name]=dict(bytes=len(raw),sha256=sha256(raw).hexdigest())
                return json.loads(raw)
            source=take('H060_fixed80/original_stop_and_source_cursor.json')
            files=take('H060_fixed80/original_member_signatures.json')
            require(source['archive']==files['archive']==cfg['source80']['archive'] and
                    source['new_source_integrations']==source['new_equilibria']==0,'Different actual 4197 field')
            cursor=source.get('current_cursor') or {}
            face=source.get('face') or {}
            result=dict(source_80=dict(endpoint=source.get('endpoint'),stage=source.get('stage'),
                next_tile=cursor.get('next_tile'),tiles=cursor.get('tiles'),remaining=cursor.get('remaining'),
                axes=sorted(source.get('received_axes',{})),face=face.get('envelope'),stops=source.get('observed_stops',{})))
            print('SIGNED_4197_SOURCE',json.dumps(result['source_80'],separators=(',',':')),flush=True)
            counts=take('measured_grip_counts_and_stops.json')
            result['paths']={}
            require(set(counts)=={c['key'] for c in cfg['cases']},'Different original continuation groups')
            for case in cfg['cases']:
                key=case['key'];count=counts[key]
                if count.get('status')=='chronological_pointer_absent':
                    result['paths'][key]=dict(accepted=None,stops=count.get('original_stops'))
                    continue
                doc=take(key+'_signed_path.json')
                require(doc['physical_archive']==case['archive'] and doc['accepted_count']==count['accepted'] and
                        doc['first_return_reached']==count['first_return'] and
                        doc['new_source_integrations']==doc['new_equilibria']==0,'Different completed grip readback')
                result['paths'][key]=dict(accepted=doc['accepted_count'],new=doc['new_accepted_count'],
                    index=doc['last_accepted']['index'],theta_deg=doc['last_accepted']['theta_deg'],
                    endpoint=doc['last_accepted']['endpoint'],stops=doc['observed_stops'],
                    pending=doc['next_actual_candidates'])
                print('SIGNED_HELD_PATH',key,json.dumps(result['paths'][key],separators=(',',':')),flush=True)
    reader.compact.compact(folder/'receipt_recovery.json',dict(archive=arc,registration=p['compact_registration'],
           original_members=members,measured=result,new_equilibria=0,new_source_integrations=0))


def prefix(z,cfg,physical,source,model,nodes):
    incoming,ref=reader.checked.recorded(z,'resolved_chronological_registration_from_two_measured_archives.json')
    counts,cs=reader.checked.recorded(z,'same_control_original_archive_stop_and_counts.json')
    window=source['requested_window']
    require(incoming['requested_window']==window and (window['first_accepted_index'],window['last_index'])==(19,23)
            and counts['archive_id']==source['archive_id'] and counts['archive_sha256']==source['archive_sha256']
            and counts['current_pointer_sha256']==window['source_pointer_sha256']==incoming['pointer_sha256']
            and counts['current_count']==incoming['accepted_count']==20 and 20<=len(nodes)<=24
            and incoming['physical_model']==source['physical_model']==model and model['fixture']=='compliant-sync'
            and model['h_mm']==physical['h_mm']==.4 and model['shell']==639 and model['allowed_shell']==632
            and model['spring_coordinates']==2 and model['contact']==[96,3072,128] and model['source_rule']=='g5t512'
            and physical['gap']=='compliant' and physical['initial_finger_travel_mm']==[0,0],
            'Different accepted 95-degree H040 parent or window')
    for key in ('archive_id','archive_sha256','run_id','source_commit','producer_entry','producer_request',
                'producer_job','source_registration_sha256','allowed_shell','spring_coordinates'):
        require(incoming[key]==source[key],'Different incoming registration field '+key)
    earlier=incoming['previous_nodes']
    require(0<counts['prior_count']==len(earlier)<=20 and all(nodes[k]==v for k,v in earlier.items()),
            'Different actual historical prefix')
    return 20,dict(registration=ref,counts=cs,checked_endpoint=window['first_endpoint'])


def main(a):
    p=reader.previous.signed([str(a.plan),a.plan_sha256])
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    received_289(a,p)
    body=inspect.getsource(prior.accept)
    for old,new in [('len(pointer[\'nodes\'])<=25',"len(pointer['nodes'])<=24"),
                    ('range(22,len(pointer','range(19,len(pointer'),
                    ("'actual_110_115_120_response.json'","'actual_95_to_115_response.json'"),
                    ("==(.6,'compliant','free_yaw')","==(.4,'compliant','synchronous')")]:
        require(body.count(old)==1,'Different controlled-window receiver')
        body=body.replace(old,new)
    scope=dict(prior.accept.__globals__,CASES=CASES,prefix=prefix)
    exec(compile(body,str(Path(__file__).resolve())+'::held_H040_window','exec'),scope)
    scope['accept'](a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())

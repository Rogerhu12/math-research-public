"""Read the measured 4131-coordinate fixed-gap, free-lower-pole controls following outgoing 105 degrees."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

import numpy as np
import read_two_fixed_free_windows_and_the_soft_synchronous_120_degree_control_4f20805d as history

compact, high, require = history.compact, history.high, history.require


def axis_work(z, model):
    cursors = []
    for name in sorted(z.namelist()):
        path = Path(name)
        if path.parent != Path('axis_work') or path.suffix != '.npz':
            continue
        raw = z.read(name)
        with np.load(BytesIO(raw),allow_pickle=False) as f:
            meta = json.loads(f['metadata'].item())
            h = meta['identity']
            require(h['schema']=='q151-held-many-source-tiles-v1' and h['source']['operator_family']==model and
                    0 <= meta['done'] <= h['tile_count'] and all(h['state_raw_sha256'][key]==key for key in h['names']),
                    'Changed partial material source or state identity')
            for key, digest in meta['payload'].items():
                require(sha256(np.ascontiguousarray(f[key]).tobytes()).hexdigest()==digest,'Changed tile sums')
        cursors.append(dict(member=name,bytes=len(raw),sha256=history.digest(raw),fields=h['names'],
                            rule=h['source']['rule'],done=meta['done'],total=h['tile_count'],payload=meta['payload']))
    return cursors


def measured_reads(z, pointer, row):
    key = '-'.join((row['operator'],row['x'],row['d']))
    final = pointer.get('physical_field_reads',{}).get(key)
    def object_record(member):
        raw = high.held.checked_object(z,member,'json')
        return json.loads(raw),dict(member='path_objects/'+member,bytes=len(raw),sha256=history.digest(raw))
    if final:
        obs, ref = object_record(final)
        require((obs['index'],obs['x_sha256'],obs['d_sha256'],obs['operator_identity'])==
                (row['index'],row['x'],row['d'],row['operator']), 'Different measured surface field')
        return dict(complete=ref,sources={k:{v:axis[v] for v in ('rule','projected_inf','stationary',
                    'shell_gradient_sha256','projected_gradient_sha256')} for k,axis in obs['separate_source_axes'].items()})
    return dict(partial={kind:object_record(member)[1] for kind,member in
                         pointer.get('partial_measured_field_reads',{}).get(key,{}).items()})


def direction_events(z, names):
    member='phase_direction_events.jsonl'
    if member not in names:
        return None
    h=sha256()
    seen=0
    last=None
    with z.open(member) as stream:
        for line in stream:
            h.update(line)
            if not line.strip():
                continue
            row=json.loads(line)
            seen+=1
            if isinstance(row,dict):
                last={k:v for k,v in row.items() if isinstance(v,(str,float,int,bool)) or v is None}
    return dict(member=member,bytes=z.getinfo(member).file_size,sha256=h.hexdigest(),records=seen,last=last)


def read_window(z, case, req, old, tmp, result):
    marker,ref = high.recorded(z,'measured_4131_window_restart.json')
    end = old['last_accepted']
    candidate = old['pending']['22/source_predecessor']
    require(old['archive']==req['source_archive']==marker['archive'] and marker['through_index']==24 and
            marker['accepted_count']==old['accepted_count']==22 and marker['previous_endpoint']==end['endpoint'] and
            marker['material_gradient']==end['material_gradient'] and marker['pending']['state']==candidate['state'] and
            all(marker['pending'][k]==candidate[k] for k in ('seed_x','seed_d','x_sha256','d_sha256','operator_identity')) and
            marker['pending_material']['raw_gradient']==candidate['actual_material']['gradient_sha256'],
            'Different 105-degree predecessor or retained 110-degree candidate')
    reader=FunctionType(high.h6.__code__,dict(high.h6.__globals__,validate_worker=lambda config:req),
                        high.h6.__name__,high.h6.__defaults__,high.h6.__closure__)
    reader(z,dict(case,registration=case['request']),tmp)
    doc=json.loads((tmp/'chronological_readback.json').read_bytes())
    rows=[]
    for part in doc['accepted_parts']:
        data=(tmp/part['member']).read_bytes()
        require((len(data),history.digest(data))==(part['bytes'],part['sha256']) and part['first']==len(rows),
                'Different checked source records')
        rows.extend(json.loads(data))
    n=len(rows)
    require(22<=n==doc['accepted_count']<=25 and doc['received_input_controls']==22 and rows[21]==end and
            doc['physical_model']==req['physical_model'] and doc['coordinates']==old['source']['coordinates'],
            'Different incoming 4131-coordinate history')
    pointer,refp=high.recorded(z,'source_path_progress.json')
    require(refp==doc['original_pointer'],'Changed current working pointer')
    for row in rows[21:]:
        obs=json.loads(z.read('source_step_%03d.json'%row['index']))['actual']
        row['source_rule']=obs['source_rule']
        row['constraint_residual']=obs['constraint_residual']
        row['proper_pose']=obs['proper_pose']
        row['additional_field_readbacks']=measured_reads(z,pointer,row)
    window=rows[21:]
    measures={key:[row['observed']['finger_N'][i] for row in window] for i,key in enumerate(('plus_open_N','minus_open_N'))}
    for key in ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'):
        measures[key]=[row['observed'][key] for row in window]
    changes={}
    for key,values in measures.items():
        changes[key]=dict(values=values,forward_absolute_differences=[abs(b)-abs(a) for a,b in zip(values,values[1:])],
                          measured_window_peak_indices=[21+i for i,v in enumerate(values) if abs(v)==max(map(abs,values))])
    result.update(accepted_count=n, added_count=n-22, previous_105=window[0],added_controls=window[1:],
                  last_accepted_index=n-1,last_accepted_endpoint=rows[-1]['endpoint'],completed_through_120=n==25,
                  same_outgoing_window=changes,pending=doc['next_candidates'],tile_cursors=axis_work(z,req['physical_model']),
                  raw_pointer=refp,restart=ref,material_search=doc['existing_search'],
                  incoming_prefix=doc['incoming_prefix'],physical_model=doc['physical_model'],coordinates=doc['coordinates'])


def main(a):
    p=compact.signed([str(a.plan),a.plan_sha256])
    req,args=history.verify_request(p)
    require(req['physical_plan_sha256']==args[args.index('--plan-sha256')+1]
            and req['through_index']==24 and args[args.index('--through-index')+1]=='24'
            and args[args.index('--release-action')+1]=='register'
            and req['successor_implementations'][Path(p['worker'][0]).name]==p['worker'][1]
            and all(history.digest((compact.BASE/name).read_bytes())==digest for name,digest in p['readers']),
            'Changed registered bounded source reader or solver')
    old=compact.signed(p['measured_105'])
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    result=dict(archive=p['archive'],producer=p['worker'],registration=p['request'],measured_105=p['measured_105'],
                accepted_count=None,added_controls=[],new_integrations=0,new_equilibria=0)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        tmp=Path(folder)
        path=tmp/'actual.zip'
        compact.held.archive.archive_download(p['archive'],path)
        with ZipFile(path) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()),'Duplicate archive member')
            stops={}
            for name in sorted(names):
                base=Path(name).name
                if name.endswith('.json') and (base.startswith('failure') or base in ('incomplete.json','unresolved.json','prefix_complete.json','selection.json')):
                    doc,ref=high.recorded(z,name)
                    stops[name]=dict(ref,observed={k:doc[k] for k in ('stage','type','message','error','reason','index','through') if isinstance(doc,dict) and k in doc})
            result['actual_stops_and_completion']=stops
            result['recorded_direction_events']=direction_events(z,names)
            if {'source_path_progress.json','measured_4131_window_restart.json','received_4131_archive_count.json',
                'original_4131_archive_prefix_and_search.json'}<=names:
                read_window(z,p,req,old,tmp,result)
            else:
                result['stage']='original bounded restart or verified source pointer absent'
    compact.save(a.out/'actual_H060_fixed_free_controls_after_105_toward_120.json',result)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','plan'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())

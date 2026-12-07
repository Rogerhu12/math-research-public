"""Receive three bounded held histories and their original end states, candidate fields and stopping records."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import traceback
from zipfile import ZipFile

import numpy as np
import read_H080_soft_sync_actual_246_outgoing_and_returning_held_states_4f20805d as compact
import read_H060_fixed_free_4131_measured_259_archive_after_80_degrees_4f20805d as previous

high = previous.original
require = compact.require


def digest(raw):
    return sha256(raw).hexdigest()


def copy_json(z, name, folder):
    path = Path(name)
    require(not path.is_absolute() and '..' not in path.parts, 'Invalid source member path')
    body = z.read(name)
    require(len(body) < 100000, 'Original numerical document exceeds the single-file limit: '+name)
    value = json.loads(body)
    dest = folder/path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(body)
    return value, dict(member=name, bytes=len(body), sha256=digest(body))


def verify_request(case):
    req = compact.signed(case['request'])
    job = compact.signed(case['job'])
    args = job['args']
    require(digest((compact.BASE/case['worker'][0]).read_bytes()) == case['worker'][1]
            and job['script'] == Path(case['worker'][0]).name
            and args[args.index('--resume')+1] == '{task}/'+case['request'][0]
            and args[args.index('--resume-sha256')+1] == case['request'][1]
            and case['archive']['archive_name'] == 'q151-extension-'+str(case['archive']['run_id'])+'-1-'+job['name'],
            'Changed producer, request or original numerical archive')
    return req, args


def high_history(z, case, req, args, out):
    old = compact.signed(case['anchor'])['cases'][0]
    require(old['original_archive'] == req['source_archive'] and old['accepted_count'] == case['start'] == 21
            and req['through_index'] == case['last'] == 24 and args[args.index('--through-index')+1] == '24'
            and req['physical_plan_sha256'] == args[args.index('--plan-sha256')+1]
            and req['successor_implementations'][Path(case['worker'][0]).name] == case['worker'][1]
            and args[args.index('--release-action')+1] == 'register', 'Changed 4131-coordinate history')
    marker, ref = high.recorded(z, 'measured_4131_window_restart.json')
    end = old['last_accepted']
    candidate = old['next_candidates']['21/source_predecessor']
    require(marker['accepted_count'] == 21 and marker['through_index'] == 24 and marker['archive'] == old['original_archive']
            and marker['previous_endpoint'] == end['endpoint'] and marker['material_gradient'] == end['material_gradient']
            and marker['pending']['state'] == candidate['state'] and marker['pending']['x_sha256'] == candidate['x_sha256']
            and marker['pending_material']['raw_gradient'] == candidate['actual_material']['gradient_sha256'],
            'Different measured 100-degree parent or 105-degree candidate')
    # All state, material, first-14, incoming-prefix and source-step checks are those of the original reader.
    # The earlier validation of an unrestricted schedule is replaced by the exact bounded request checked above.
    from types import FunctionType
    reader = FunctionType(high.h6.__code__, dict(high.h6.__globals__, validate_worker=lambda config: req),
                          high.h6.__name__, high.h6.__defaults__, high.h6.__closure__)
    config = dict(case, registration=case['request'])
    with TemporaryDirectory(dir=out) as tmp:
        checked = Path(tmp)
        reader(z, config, checked)
        doc = json.loads((checked/'chronological_readback.json').read_bytes())
        rows = []
        for piece in doc['accepted_parts']:
            raw = (checked/piece['member']).read_bytes()
            require(len(raw)==piece['bytes'] and digest(raw)==piece['sha256'], 'Different verified 4131 state segment')
            rows.extend(json.loads(raw))
    require(doc['received_input_controls']==21 and 21 <= len(rows)==doc['accepted_count'] <= 25 and
            rows[20] == end and all(rows[row['index']] == row for row in old['accepted']),
            'Different original high-order incoming states')
    return rows, doc['next_candidates'], dict(restart=ref, received_count=doc['incoming_count'], incoming_prefix=doc['incoming_prefix'],
                pointer=doc['original_pointer'], model=doc['physical_model'], coordinates=doc['coordinates'],
                existing_search=doc['existing_search'])


def unfinished(z, h, owner, n):
    result = {}
    for key, c in h['candidates'].items():
        if c['index'] != n:
            continue
        raw = compact.held.checked_object(z,c['state'],'npz')
        with np.load(BytesIO(raw), allow_pickle=False) as f:
            x, d = f['x'], f['d']
            require(x.shape==(639,) and d.shape==(2,) and np.isfinite(x).all() and np.isfinite(d).all() and
                    digest(x.tobytes(order='C'))==c['x_sha256'] and digest(d.tobytes(order='C'))==c['d_sha256'] and
                    (h['physical_model']['spring_coordinates'] or not d.any()), 'Different saved candidate field')
        source = 'materials/saved_g5_'+c['x_sha256']+'.npz'
        material = None
        if source in z.namelist():
            raw = z.read(source)
            with np.load(BytesIO(raw), allow_pickle=False) as f:
                g, meta = f['gradient'], json.loads(f['metadata'].item())
                require(g.shape==(639,) and np.isfinite(g).all() and meta['owner']==owner and
                        meta['x']==c['x_sha256'] and meta['g']==digest(g.tobytes(order='C')),
                        'Different saved candidate material gradient')
                material = dict(member=source,bytes=len(raw),sha256=digest(raw),raw_gradient=meta['g'])
        result[key] = dict(record=c, actual_material=material)
    return result


def ordinary_history(z, case, req, args, out):
    h, pointer = high.recorded(z,'source_path_progress.json')
    model = h['physical_model']
    start, last = case['start'], case['last']
    nodes = h['nodes']
    n = len(nodes)
    require(h['schema']=='q151-held-source-path-progress-v1' and model==req['physical_model'] and
            h['request_sha256']==req['source_registration_sha256']==args[args.index('--registration-sha256')+1] and
            sorted(map(int,nodes))==list(range(n)) and start<=n<=last+1 and args[args.index('--through-index')+1]=='144'
            and model['source_rule']=='g5t512' and model['A']==req['control_rows_sha256'] and model['W']==req['allowed_frame_sha256'],
            'Different 639-coordinate registered schedule, source or fixture')
    owner = digest(json.dumps(model,sort_keys=True).encode())
    read = compact.full_schedule_reader()
    rows = []
    for i in range(n):
        rows.append(read(z,h,i,rows[-1] if rows else None,owner))
    incoming = {}
    if case['name']=='H040_soft_sync':
        proof = compact.signed(req['measured_115'])
        end = proof['last_accepted']
        record, ref = high.recorded(z,'resolved_115_degree_original_chronological_registration.json')
        require(model['fixture']=='compliant-sync' and model['h_mm']==.4 and model['allowed_shell']==632 and
                model['spring_coordinates']==2 and req['single_control_index']==last==24 and
                start==record['accepted_count']==proof['accepted_count']==24 and
                record['archive_id']==req['archive_id']==proof['physical_archive']['archive_id'] and
                record['archive_sha256']==req['archive_sha256']==proof['physical_archive']['archive_sha256'] and
                record['pointer_sha256']==req['accepted_pointer']==proof['original_pointer']['sha256'] and
                all(nodes.get(k)==v for k,v in record['previous_nodes'].items()) and
                all(end[k]==v for k,v in rows[23].items()), 'Different 115-degree two-spring predecessor')
        incoming.update(registration=ref,prior_field=end)
    else:
        source = req['unfinished_candidates']['15/source_predecessor']
        require(model['fixture']=='H080-fixed-free' and model['allowed_shell']==633 and model['spring_coordinates']==0
                and start==req['accepted_count']==15 and last==16 and req['requested_window']['angles_deg']==[75,80]
                and all(nodes.get(k)==v for k,v in req['previous_nodes'].items())
                and rows[14]['endpoint']==req['last_accepted_endpoint'] and
                (source['seed_x'], source['seed_d'])==(rows[14]['x'],rows[14]['d']),
                'Different 70-degree fixed-gap parent or 75-degree seed')
        incoming.update(previous_endpoint=rows[14],archived_75_candidate=source)
    for row in rows[start-1:]:
        step=json.loads(z.read('source_step_%03d.json'%row['index']))
        obs=step['actual']
        row.update(amplitude_ratio=obs['amplitude_ratio'], projected_inf=obs['projected_inf'],membrane_J=obs['membrane_J'],
                   bending_J=obs['bending_J'],total_potential_J=obs['total_potential_J'],C_mm=obs['projected_C_mm'],
                   S_mm=obs['projected_S_mm'],source_quadrature_peaks=obs['quadrature_strain_extrema'],
                   spectrum_classification=step.get('selected_spectrum_classification'))
    return rows, unfinished(z,h,owner,n), dict(pointer=pointer,model=model,material_owner=owner,incoming=incoming)


def receive(a,case):
    req,args = verify_request(case)
    folder=a.out/case['name']
    folder.mkdir(parents=True,exist_ok=True)
    rec=case['archive']
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        archive=Path(tmp)/'original.zip'
        compact.held.archive.archive_download(rec,archive)
        with ZipFile(archive) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()),'Duplicate original member')
            originals={}
            stops={}
            for name in sorted(names):
                path=Path(name)
                if name.endswith('.json') and (path.name.startswith('failure') or path.name in ('unresolved.json','incomplete.json','selection.json')):
                    doc, meta=copy_json(z,name,folder)
                    originals[name]=meta
                    stops[name]={k:doc[k] for k in ('stage','type','error','index','reason') if isinstance(doc,dict) and k in doc}
            result=dict(archive=rec,producer=case['worker'],registration=case['request'],previous_count=case['start'],
                        requested_last_index=case['last'],originals=originals,original_stops=stops,new_source_integrations=0,new_equilibria=0)
            if 'source_path_progress.json' in names:
                method=high_history if case['name']=='H060_fixed_free' else ordinary_history
                rows,candidates,details=method(z,case,req,args,folder)
                n=len(rows)
                for i in range(case['start'],n):
                    row=rows[i]
                    for name in ('source_step_%03d.json'%i,'physical_%03d.json'%i,'node_time_%03d.json'%i):
                        if name not in names:continue
                        doc,meta=copy_json(z,name,folder)
                        if name.startswith('source_step_'):
                            require(meta['sha256']==row['source_step_sha256'] and doc['endpoint']==row['endpoint'],'Changed accepted source step')
                        elif name.startswith('physical_'):
                            require(doc['endpoint']==row['endpoint'] and doc['actual']['x_sha256']==row['x'] and doc['actual']['d_sha256']==row['d']
                                    and doc['index']==i,'Changed stored physical response')
                        originals[name]=meta
                if 'prefix_complete.json' in names:
                    done,meta=copy_json(z,'prefix_complete.json',folder)
                    originals['prefix_complete.json']=meta
                    result['recorded_complete_through']=done.get('through')
                result.update(accepted_count=n,added_count=n-case['start'],added_controls=rows[case['start']:],last_accepted=rows[-1],
                              pending=candidates,source=details,completed_requested_window=n==case['last']+1)
            else:
                result.update(accepted_count=None,added_controls=[],stage='source pointer absent from the actual archive')
            # List numerical index documents for an interrupted material search by their actual content identity.
            work={}
            for name in sorted(names):
                if '/' in name and name.endswith('.json') and any(k in name for k in ('progress','cursor','partial','last_shell_H','selected_endpoint')):
                    raw=z.read(name)
                    work[name]=dict(bytes=len(raw),sha256=digest(raw))
                    if len(raw)<100000:
                        doc=json.loads(raw)
                        if isinstance(doc,dict):
                            work[name]['cursor']={k:doc[k] for k in ('done','next_tile','completed','total','index','stage') if k in doc}
            result['original_search_indices']=work
            compact.save(folder/'actual_held_window.json',result)
            print(case['name'],result['accepted_count'],len(result['added_controls']),stops,flush=True)


def main(a):
    plan=compact.signed([str(a.plan),a.plan_sha256])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    errors={}
    for case in plan['cases']:
        try:receive(a,case)
        except Exception as exc:
            errors[case['name']]=dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-4200:])
            compact.save(a.out/('failed_read_'+case['name']+'.json'),errors[case['name']])
    require(not errors,'Unresolved original archives: '+', '.join(errors))
    try:
        from audit_completed_runtime_location_files_4f20805d import audit
        audit(a.out)
    except Exception as exc:
        compact.save(a.out/'runtime_location_audit_error.json',dict(complete=False,
                     type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-3000:]))



if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('plan','out','grid-dir'):parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);main(parser.parse_args())

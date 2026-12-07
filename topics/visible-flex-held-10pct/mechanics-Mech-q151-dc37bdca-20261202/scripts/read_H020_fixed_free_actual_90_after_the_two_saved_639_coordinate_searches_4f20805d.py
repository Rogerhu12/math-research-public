"""Read the actual 90-degree free-yaw choice, original comparisons, and material-source proofs."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import traceback
from zipfile import ZipFile

import numpy as np
import read_H080_soft_sync_actual_246_outgoing_and_returning_held_states_4f20805d as reader

require, signed, BASE = reader.require,reader.signed,reader.BASE


def digest(b):return sha256(b).hexdigest()


def run(a):
    p=signed([str(a.plan),a.plan_sha256]);job=signed(p['producer_job']);req=signed(p['producer_request'])
    reg=signed(p['registration']);arc=p['archive'];args=job['args'];initial=req['actual_candidates']
    require(digest((BASE/p['producer'][0]).read_bytes())==p['producer'][1] and job['script']==Path(p['producer'][0]).name and
            digest(Path(reader.held.__file__).read_bytes())==p['accepted_reader_sha256'] and
            args[args.index('--registration-sha256')+1]==p['registration'][1]==req['source_registration_sha256'] and
            args[args.index('--resume-sha256')+1]==p['producer_request'][1] and args[args.index('--through-index')+1]=='144' and
            arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
            req['physical_model']['fixture']==reg['fixture']==[.2,'fixed','free'] and
            req['physical_model']['pad']==[96,3072,256] and req['allowed_shell']==reg['full_allowed']==633 and
            req['physical_model']['spring_coordinates']==0 and req['accepted_count']==18 and
            req['physical_model']['A']==req['control_rows_sha256'] and req['physical_model']['W']==req['allowed_frame_sha256'],
            'Different 90-degree producer, original fixture, coordinate space or source archive')
    old=req['checked_90_source']
    src=(BASE/old['path']).read_bytes()
    require(len(src)==old['bytes'] and digest(src)==old['sha256'] and json.loads(src)['next_actual_candidates']==initial and
            set(initial)=={'18/source_predecessor','18/same_control_native'},'Different two archived 90-degree searches')
    previous=json.loads(src)['last_accepted']
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    path=a.grid_dir/'actual_90.zip'
    reader.held.archive.archive_download(arc,path)
    require(path.stat().st_size==arc['archive_bytes'] and digest(path.read_bytes())==arc['archive_sha256'],
            'Different complete selected-control archive')
    with ZipFile(path) as z:
        names=set(z.namelist());require(len(names)==len(z.namelist()),'Duplicate source archive member')
        originals={}
        def record(name,copy=False):
            b=z.read(name);value=json.loads(b)
            meta=dict(member=name,bytes=len(b),sha256=digest(b))
            if copy:
                require(len(b)<100000 and Path(name).name==name,'Invalid original numerical publication')
                (a.out/name).write_bytes(b)
            originals[name]=meta
            return value
        stop={}
        for name in sorted(names):
            if '/' not in name and name.endswith('.json') and (name.startswith('failure') or name in ('unresolved.json','incomplete.json','selection.json')):
                stop[name]=record(name,True)
        result=dict(archive=arc,producer=p['producer'],original_85=previous,initial_90_candidates=initial,
                    original_payloads=originals,observed_stops=stop,current_path_controls=18,
                    added_controls=[],new_equilibria=0,new_source_integrations=0)
        if 'source_path_progress.json' not in names:
            result['stage']='No current chronological pointer in the source archive'
            reader.save(a.out/'actual_H020_fixed_free_90_selection_and_field_sources.json',result);return
        h=record('source_path_progress.json')
        resolved=record('resolved_original_held_registration.json')
        model,nodes=h['physical_model'],h['nodes'];n=len(nodes)
        require(h['schema']=='q151-held-source-path-progress-v1' and h['request_sha256']==p['registration'][1] and
                resolved['physical_model']==model==req['physical_model'] and resolved['original_archive_request_sha256']==p['producer_request'][1] and
                resolved['archive_id']==req['archive_id'] and resolved['archive_sha256']==req['archive_sha256'] and
                resolved['pointer_sha256']==req['pointer_sha256'] and resolved['accepted_count']==18 and
                sorted(map(int,nodes))==list(range(n)) and 18<=n<=19 and
                all(nodes.get(k)==v for k,v in resolved['previous_nodes'].items()),
                'Different original prefix, held model, or bounded advance')
        owner=digest(json.dumps(model,sort_keys=True).encode());read=reader.full_schedule_reader()
        rows=[]
        for i in range(n):
            rows.append(read(z,h,i,rows[-1] if rows else None,owner))
        require(previous['index']==17 and all(previous[k]==v for k,v in rows[17].items()) and
                initial['18/source_predecessor']['seed_x']==rows[17]['x'] and initial['18/source_predecessor']['seed_d']==rows[17]['d'],
                'Different signed incoming 85-degree state')
        candidates={}
        for k,v in h['candidates'].items():
            if v['index']!=18:continue
            require(k in initial and v['index']==initial[k]['index'] and v['name']==initial[k]['name'] and
                    all(v[f]==initial[k][f] for f in ('seed_x','seed_d','rule','operator_identity')),
                    'Different original candidate seed, source or operator')
            if initial[k]['completed']:
                require(v['completed'] and all(v.get(f)==w for f,w in initial[k].items()),'Different finished chronological predecessor search')
            blob=reader.held.checked_object(z,v['state'],'npz')
            with np.load(BytesIO(blob),allow_pickle=False) as f:
                x,d=f['x'],f['d']
                require(x.shape==(639,) and d.shape==(2,) and not np.any(d) and digest(x.tobytes(order='C'))==v['x_sha256']
                        and digest(d.tobytes(order='C'))==v['d_sha256'],'Different saved candidate shell or fixed finger gap')
            gname='materials/saved_g5_'+v['x_sha256']+'.npz';gblob=z.read(gname)
            with np.load(BytesIO(gblob),allow_pickle=False) as f:
                g=f['gradient'];m=json.loads(f['metadata'].item())
                require(g.shape==(639,) and digest(g.tobytes(order='C'))==m['g'] and m['owner']==owner and m['x']==v['x_sha256'],
                        'Different actual 90-degree candidate force')
            candidates[k]=dict(record=v,state_sha256=digest(blob),gradient=dict(member=gname,bytes=len(gblob),sha256=digest(gblob),raw_sha256=m['g']))
        result.update(stage='real chronological source received',model=model,physical_model_sha256=owner,current_path_controls=n,
                      actual_90_candidates=candidates,last_accepted=rows[-1],added_controls=rows[18:])
        if n==19:
            row=rows[18];step=record('source_step_018.json',True)
            require(row['theta_deg']==90 and row['source_predecessor']==previous['endpoint'] and step['endpoint']==row['endpoint']
                    and row['source_step_sha256']==originals['source_step_018.json']['sha256'] and
                    h['candidates']['18/'+row['selected']]['completed'],'Different chosen 90-degree equilibrium or compared branches')
            # The original selection detail may also be the step's content-addressed record.
            detail=reader.held.checked_object(z,nodes['18']['detail'],'json')
            same=detail==z.read('source_step_018.json')
            published='source_step_018.json' if same else None
            if not same and len(detail)<100000:
                published='original_90_candidate_comparison.json'
                (a.out/published).write_bytes(detail)
            originals['candidate_comparison']=dict(member='path_objects/'+nodes['18']['detail'],bytes=len(detail),
                sha256=digest(detail),published=published,actual_same_control_comparison=step.get('actual_same_control_comparison'))
            result['actual_90']=step['actual']
            if 'physical_018.json' in names:
                physical=record('physical_018.json',True)
                require(physical['index']==18 and physical['theta']==90 and physical['endpoint']==row['endpoint'] and
                        physical['model']==owner and physical['actual']['x_sha256']==row['x'] and physical['actual']['d_sha256']==row['d']
                        and physical['actual']['operator_identity']==row['operator'] and
                        physical['shell_gradient']['raw_sha256']==row['material_gradient'],
                        'Different source, hand or physical peak comparison')
                result['physical_90']=dict(source_axes=physical['source_axes'],shape=physical['shape'],face=physical['face']['fine_envelope'])
            if 'node_time_018.json' in names:
                _=record('node_time_018.json',True)
        if 'prefix_complete.json' in names:
            end=record('prefix_complete.json',True)
            require(end['through']==18 and end['accepted_indices']==list(range(n)) and end['actual_end']['endpoint']==rows[-1]['endpoint'],
                    'Different completed extent or endpoint')
        result['angle_deg']=rows[-1]['theta_deg']
        reader.save(a.out/'actual_H020_fixed_free_90_selection_and_field_sources.json',result)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    a=cli.parse_args()
    try:run(a)
    except Exception as exc:
        reader.save(a.out/'stop_actual_90_archive_read.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise

    # Run the optional repository reference check only after the numerical documents are complete.
    if all((a.out/n).is_file() for n in ('source_step_018.json','physical_018.json','actual_H020_fixed_free_90_selection_and_field_sources.json')):
        try:
            from inspect_completed_free_phase_registration_references_4f20805d import audit
            audit(a.out)
        except Exception as exc:
            reader.save(a.out/'free_phase_registration_reference_check.json',dict(complete=False,error=str(exc)))

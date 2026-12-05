"""Read the actual H060 fixed/free first-return archive and its content-addressed numerical fields."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZipFile

import contact_H060_first_return_current_products_disk_4f20805d as owner
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive


def source_registration(a, req):
    spec = req['source_archive']
    bindings = req['producer']
    def read(role):
        name, wanted = bindings[role]
        path = owner.BASE / name
        owner.check(owner.digest(path) == wanted, 'Different original H060 '+role)
        return path
    job = json.loads(read('job').read_bytes())
    original = json.loads(read('registration').read_bytes())
    entry = read('entry')
    args = job['args']
    owner.check(spec['archive_name'] == 'q151-extension-'+str(spec['run_id'])+'-1-'+job['name'] and
                entry.name == job['script'] and
                args[args.index('--plan-sha256')+1] == original['physical_plan_sha256'] == a.plan_sha256 and
                args[args.index('--resume-sha256')+1] == bindings['registration'][1] and
                args[args.index('--release-action')+1] == 'register' and
                args[args.index('--through-index')+1] == '144' and
                original['successor_implementations'][entry.name] == bindings['entry'][1] and
                (entry.name == req['entry_name'] or bindings['entry'][1] == '90782036882c941a27c7aa8becdde0320b46da9710a2d0c2fa3b729e5ee3e01d') and
                req['physical_model'] == original['physical_model'],
                'Different archive owner, physical first-return problem, or original execution')
    # The artifact service checks run/head/name/byte count and the digest of this entire ZIP.
    folder = a.grid_dir/'source-path-restart'
    folder.mkdir(parents=True,exist_ok=True)
    path = folder/(str(spec['archive_id'])+'.zip')
    if not path.is_file() or path.stat().st_size != spec['archive_bytes'] or owner.digest(path) != spec['archive_sha256']:
        archive.archive_download(spec,path)
    return original,path


def from_archive(a, req):
    import numpy as np
    original,path = source_registration(a,req)
    spec = req['source_archive']
    raw,digest,check = owner.raw,lambda data: sha256(data).hexdigest(),owner.check
    with ZipFile(path) as z:
        names = z.namelist()
        check(len(names) == len(set(names)), 'Duplicate numerical archive member')
        outputs = {entry.filename:dict(bytes=entry.file_size) for entry in z.infolist()}
        def take(name):
            data=z.read(name)
            outputs[name]['sha256']=digest(data)
            return data
        def point_object(name):
            check(re.fullmatch(r'[a-f0-9]{64}\.(json|npz)',name),'Invalid numerical object name')
            data=take('path_objects/'+name)
            check(digest(data)==name.split('.')[0],'Changed numerical object')
            return data
        def material(meta):
            key=meta['x_sha256']
            name=pointer['same_field_material']['g5t512'][key]
            with np.load(BytesIO(point_object(name)),allow_pickle=False) as f:
                head=json.loads(f['metadata'].item())
                g=f['gradient']
                check(g.shape==(4131,) and np.isfinite(g).all() and head['rule']=='g5t512' and
                      head['model']==pointer['physical_model'] and head['x_sha256']==key and
                      head['gradient_sha256']==raw(g) and head['shape']==[4131],
                      'Different actual G5 material gradient')
                gh=raw(g)
            outputs['path_objects/'+name]['npy_raw_payload_sha256']={'gradient.npy':gh}
            return name,gh
        def state(meta):
            with np.load(BytesIO(point_object(meta['state'])),allow_pickle=False) as f:
                x,d=f['x'],f['d']
                check(x.shape==(4131,) and d.shape==(2,) and not d.any() and np.isfinite(x).all() and
                      (raw(x),raw(d))==(meta['x_sha256'],meta['d_sha256']) and meta['rule']=='g5t512',
                      'Different fixed-gap coefficient state or travel')
        pointer_raw=take('source_path_progress.json')
        pointer=json.loads(pointer_raw)
        check(pointer['schema']=='q151-held-source-path-progress-v1' and
              pointer['request_sha256']==a.plan_sha256 and pointer['physical_model']==req['physical_model'],
              'Different material chart or physical continuation')
        final=max(map(int,pointer['nodes']))
        if 'source_archive' in original:
            imported=json.loads(take('original_4131_archive_prefix_and_search.json'))
            check(imported['archive']==original['source_archive'] and len(imported['accepted'])==original['accepted_count']
                  and imported['physical_model']==req['physical_model'],'Different incoming whole-archive prefix')
            old_count=original['accepted_count']
            old_node_digest=imported['completed_node_objects_sha256']
            previous_missing=imported['outstanding_readback_indices']
        else:
            old_count=original['last_completed_index']+1
            old_node_digest=original['completed_node_objects_sha256']
            previous_missing=original.get('accepted_field_readback_indices',[])
        old_nodes={str(i):pointer['nodes'][str(i)] for i in range(old_count)}
        check(sorted(map(int,pointer['nodes']))==list(range(final+1)) and
              old_count<=final+1==req['accepted_count']<=145 and
              digest(owner.encoded(old_nodes))==old_node_digest and
              json.loads(take('failure_small.json')).get('type')=='TimeoutError',
              'Different original accepted prefix or numerical stopping condition')
        fields=[]
        missing=set()
        for i in range(final+1):
            nd=pointer['nodes'][str(i)]
            meta=pointer['candidates'][str(i)+'/'+nd['selected']]
            data=point_object(nd['summary'])
            check(data==take('source_step_%03d.json'%i),'Different chronological source document')
            row=json.loads(data)
            obs=row['actual']
            check(row['index']==i and row['endpoint']=='path_objects/'+meta['state'] and
                  row['selected_seed']==nd['selected'] and row['detailed_sha256']+'.json'==nd['detail'] and
                  meta['completed'] and row['stationary_on_fine_rule'] and
                  row['sampled_stationary_chain_from_declared_anchor'] and row['operator_identity']==meta['operator_identity']
                  and (meta['x_sha256'],meta['d_sha256'])==(obs['x_sha256'],obs['d_sha256']) and
                  obs['proper_pose'] and obs['constraint_residual']<1e-7 and obs['projected_inf']<=2e-5 and
                  (not i or row['source_predecessor']==fields[-1]['endpoint']),
                  'Different accepted equilibrium or predecessor')
            state(meta)
            mat,gh=material(meta)
            fields.append(dict(index=i,theta_deg=row['theta_deg'],endpoint=row['endpoint'],source_predecessor=row.get('source_predecessor'),
                               x_sha256=meta['x_sha256'],d_sha256=meta['d_sha256'],operator=row['operator_identity'],
                               material=mat,raw_material_g=gh,source_step_sha256=digest(data),stability=row.get('selected_spectrum_classification'),
                               observed={k:obs[k] for k in ('projected_inf','finger_N','membrane_J','bending_J','total_potential_J',
                                   'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio')}))
        # These are the independent checks already due for fields accepted since the incoming predecessor.
        # The original sampler skips completed readings and restores each partial face/rule independently.
        for i in set(previous_missing)|set(range(old_count,final+1)):
            for c in pointer['candidates'].values():
                if c['index']==i and c['completed']:
                    key='-'.join([c['operator_identity'],c['x_sha256'],c['d_sha256']])
                    if key not in pointer['physical_field_reads']:
                        missing.add(i)
        parent=fields[-1]
        next_meta=pointer['candidates'].get(str(final+1)+'/source_predecessor')
        if next_meta:
            state(next_meta)
            check((next_meta['seed_x'],next_meta['seed_d'])==(parent['x_sha256'],parent['d_sha256']),
                  'Different unfinished chronological edge')
            if next_meta['x_sha256'] in pointer['same_field_material']['g5t512']:
                mat,gh=material(next_meta)
                req['pending_material']=dict(member='path_objects/'+mat,raw_gradient=gh)
        req['pending_chronological_candidate']=next_meta
        opt='previous_material_H/'
        if opt+'last_shell_H.json' in outputs and opt+'selected_endpoint.json' in outputs:
            try:
                hdr=take(opt+'last_shell_H.json');edge=take(opt+'selected_endpoint.json')
                meta=json.loads(hdr);e=json.loads(edge)
                check(e['physical_model']==pointer['physical_model'] and e['pointer_sha256']==digest(hdr) and
                      e['source_control']==meta['meta']['source_control'] and e['linearization_x']==meta['meta']['linearization_x'] and
                      e['matrix_sha256']==meta['matrix_sha256'],'Different original search matrix pointer')
                for chunk in meta['chunks']:
                    n=chunk['file']
                    check(re.fullmatch(r'rows_[0-9]{4}_[0-9a-f]{64}\.npz',n) and opt+n in outputs,'Missing original matrix rows')
                    outputs[opt+n]['sha256']=chunk['file_sha256']
                req['optional_material_search']=dict(pointer_sha256=digest(hdr),endpoint_sha256=digest(edge))
                if next_meta and not next_meta['completed'] and e['accepted_x']==next_meta['x_sha256'] and e['source_control']==next_meta['operator_identity']:
                    req['matrix_source']=dict(operator=e['source_control'],linearization_x=e['linearization_x'],
                          held_candidate_x=e['accepted_x'],complete_matrix_sha256=e['matrix_sha256'])
            except (ValueError,KeyError,OSError) as error:
                req.pop('optional_material_search',None)
                req.pop('matrix_source',None)
                owner.save(a.out/'prior_4131_search_matrix_not_eligible.json',dict(reason=str(error)))
        audit=take('source_transport_actual_pending_gradient.json')
        take('phase_path_measured_changes.json')
        for key in outputs:
            if re.fullmatch(r'axis_work/[a-f0-9]{64}\.npz',key):
                take(key)
        req.update(actual_parent=parent,last_completed_index=final,accepted_field_readback_indices=sorted(missing),
                   zip_sha256=spec['archive_sha256'],zip_bytes=spec['archive_bytes'],artifact_id=spec['archive_id'],
                   pointer_sha256=digest(pointer_raw),completed_node_objects_sha256=digest(owner.encoded(pointer['nodes'])),
                   candidate_objects_sha256=digest(owner.encoded(pointer['candidates'])),transport_audit=digest(audit))
    report=dict(archive=spec,pointer_sha256=req['pointer_sha256'],physical_model=req['physical_model'],accepted=fields,
                outstanding_readback_indices=sorted(missing),pending=next_meta,old_prefix_count=old_count,
                completed_node_objects_sha256=req['completed_node_objects_sha256'],
                matrix=req.get('matrix_source'),extra_shell_integrations=0)
    owner.save(a.out/'original_4131_archive_prefix_and_search.json',report)
    print('ACTUAL_4131_ARCHIVE_PREFIX '+json.dumps(report,separators=(',',':'),allow_nan=False),flush=True)
    return {'outputs':outputs}

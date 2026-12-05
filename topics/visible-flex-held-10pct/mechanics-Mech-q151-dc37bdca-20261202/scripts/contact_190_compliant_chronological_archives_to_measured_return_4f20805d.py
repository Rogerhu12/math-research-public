"""Resume a real compliant first-return prefix directly from its complete original Actions archive."""
from hashlib import sha256
import io
import json
from pathlib import Path
import re
from zipfile import ZipFile

import contact_H020_sync_H080_free_actual_chronological_G5_material_4f20805d as retained

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
ARCHIVE_HELPER = '593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491'
CARRY = '7df52cc3e60bcd2feeb97c2cc57846c87fe0aded0d9b1d7615dba078eb9d6718'


def require(value, message):
    if not value:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def restore_archive(a, reg):
    import numpy as np
    import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as reader
    require(digest(Path(reader.__file__).read_bytes()) == ARCHIVE_HELPER, 'Changed original archive reader')
    for spec in (reg['producer_request'], reg['producer_job'], reg['producer_entry']):
        require(digest((BASE/spec[0]).read_bytes()) == spec[1], 'Changed original numerical request or entry')
    job = json.loads((BASE/reg['producer_job'][0]).read_bytes())
    source = json.loads((BASE/reg['producer_request'][0]).read_bytes())
    require(job['name']==reg['case'] and job['script']==Path(reg['producer_entry'][0]).name and
            job['args'][job['args'].index('--resume-sha256')+1]==reg['producer_request'][1] and
            job['args'][job['args'].index('--registration-sha256')+1]==a.registration_sha256==
            source['source_registration_sha256']==reg['source_registration_sha256'] and
            reg['archive_name']=='q151-extension-'+str(reg['run_id'])+'-1-'+reg['case'],
            'Different held fixture or original continuation')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    archive=a.grid_dir/('original_'+str(reg['archive_id'])+'.zip')
    if not archive.exists() or archive.stat().st_size!=reg['archive_bytes'] or digest(archive.read_bytes())!=reg['archive_sha256']:
        reader.archive_download(reg,archive)
    with ZipFile(archive) as z:
        reg['producer_output_bytes']=sum(entry.file_size for entry in z.infolist())
        names=set(z.namelist())
        require(len(names)==len(z.namelist()),'Duplicate original member')
        pointer_raw=z.read('source_path_progress.json')
        h=json.loads(pointer_raw)
        model=h['physical_model']
        owner=digest(json.dumps(model,sort_keys=True).encode())
        indices=sorted(map(int,h['nodes']))
        require(h['request_sha256']==a.registration_sha256 and model==reg['physical_model'] and
                h['schema']=='q151-held-source-path-progress-v1' and
                indices==list(range(reg['accepted_count'])) and 0<len(indices)<145 and
                all(h['nodes'][i]==v for i,v in reg['previous_nodes'].items()) and
                len(reg['previous_nodes'])==source['accepted_count'] and
                model['A']==reg['control_rows_sha256'] and model['W']==reg['allowed_frame_sha256'] and
                model['source_rule']=='g5t512' and model['spring_coordinates']==2,
                'Different material, accepted prefix or original operator')
        deaths=[(n,json.loads(z.read(n))) for n in names if re.fullmatch(r'failure(?:_[a-z]+)?\.json',n)]
        require(any(v.get('type')=='TimeoutError' for n,v in deaths),'Different numerical stop')
        paths={'source_path_progress.json'}
        def object_bytes(name):
            require(re.fullmatch(r'[0-9a-f]{64}\.(?:json|npz)',name),'Invalid state reference')
            path='path_objects/'+name
            data=z.read(path)
            require(digest(data)==name.split('.')[0],'Changed content-addressed state or observation')
            paths.add(path)
            return data
        def material(key):
            path='materials/saved_g5_'+key+'.npz'
            data=z.read(path)
            with np.load(io.BytesIO(data),allow_pickle=False) as v:
                g=v['gradient']
                m=json.loads(v['metadata'].item())
                require(g.shape==(639,) and np.isfinite(g).all() and m['g']==digest(np.ascontiguousarray(g).tobytes())
                        and m['owner']==owner and m['x']==key,'Different stored G5 coefficient derivative')
            paths.add(path)
            return m['g']
        for c in h['candidates'].values():
            with np.load(io.BytesIO(object_bytes(c['state'])),allow_pickle=False) as v:
                require(v['x'].shape==(639,) and v['d'].shape==(2,) and
                        all(digest(np.ascontiguousarray(v[k]).tobytes())==c[k+'_sha256'] for k in ('x','d')),
                        'Different coefficient field or two finger displacements')
            if c['completed']:
                object_bytes(c['entry'])
        rows=[]
        timed=[]
        for i in indices:
            item=h['nodes'][str(i)]
            blob=object_bytes(item['summary']); detail=object_bytes(item['detail'])
            row=json.loads(blob); obs=row['actual']; c=h['candidates'][str(i)+'/'+item['selected']]
            suffix=str(i).zfill(3)+'.json'
            tag='source_step_'+suffix
            require(blob==z.read(tag) and c['completed'] and row['selected_seed']==item['selected'] and
                    row['index']==i and row['stationary_on_fine_rule'] and row['sampled_stationary_chain_from_declared_anchor']
                    and obs['source_rule']==c['rule']=='g5t512' and obs['proper_pose'] and
                    obs['projected_inf']<=2.e-5 and obs['constraint_residual']<1.e-7 and
                    (obs['x_sha256'],obs['d_sha256'])==(c['x_sha256'],c['d_sha256']) and
                    row['operator_identity']==c['operator_identity'] and row['endpoint']=='path_objects/'+c['state'] and
                    (not i or row['source_predecessor']==rows[-1]['endpoint']), 'Broken original stationary chain')
            if i and row['selected_seed']=='source_predecessor':
                require((c['seed_x'],c['seed_d'])==(rows[-1]['x_sha256'],rows[-1]['d_sha256']),
                        'Different true preceding field or two finger displacements')
            paths.add(tag)
            out=dict(index=i,theta_deg=row['theta_deg'],endpoint=row['endpoint'],source_predecessor=row.get('source_predecessor'),
                     source_step_sha256=digest(blob),detail_sha256=digest(detail),x_sha256=c['x_sha256'],
                     d_sha256=c['d_sha256'],G5_gradient_sha256=material(c['x_sha256']),
                     stability=row.get('selected_spectrum_classification'),observed={k:obs[k] for k in
                        ('projected_inf','membrane_J','bending_J','shell_J','total_potential_J','finger_N','finger_travel_mm',
                         'drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio')})
            physical='physical_'+suffix
            if physical in names:
                data=z.read(physical); read=json.loads(data)
                require(read['endpoint']==row['endpoint'] and read['actual']['x_sha256']==c['x_sha256'],
                        'Independent source/face read belongs to a different field')
                out['independent_read']=dict(member=physical,sha256=digest(data),source_axes={
                    k:dict(stationary=v['stationary'],projected_inf=v.get('projected_inf',v.get('actual',{}).get('projected_inf')))
                    for k,v in read['source_axes'].items()})
                paths.add(physical)
            timing='node_time_'+suffix
            if timing in names:
                paths.add(timing); timed.append(json.loads(z.read(timing)))
            rows.append(out)
        pending={}
        for key,c in h['candidates'].items():
            if c['index']==len(indices):
                if c['name']=='source_predecessor':
                    require((c['seed_x'],c['seed_d'])==(rows[-1]['x_sha256'],rows[-1]['d_sha256']),
                            'Different unfinished predecessor')
                pending[key]=dict(x=c['x_sha256'],d=c['d_sha256'],gradient=material(c['x_sha256']),completed=c['completed'])
        # Some producers retain other previously read material fields as reusable source evaluations.
        paths.update(n for n in names if re.fullmatch(r'materials/saved_g5_[0-9a-f]{64}\.npz',n))
        for name in sorted(paths):
            path=a.out/name; path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(z.read(name))
        report=dict(archive_id=reg['archive_id'],archive_sha256=reg['archive_sha256'],source_commit=reg['source_commit'],
                    run_id=reg['run_id'],job_id=reg['job_id'],case=reg['case'],pointer_sha256=digest(pointer_raw),
                    physical_owner=owner,nodes=rows,pending_at_next_control=pending,node_times=timed,
                    copied_archived_members=len(paths),extra_shell_integrations=0)
        if 'fixed_geometry_cache.json' in names:
            stats=json.loads(z.read('fixed_geometry_cache.json'))
            report['prior_rule_timing']={k:{n:v for n,v in data.items() if isinstance(v,(int,float,bool))}
                                         for k,data in stats.items() if isinstance(data,dict)}
    reader.save(a.out/'actual_original_chronological_prefix_from_archive.json',report)
    print('ACTUAL_ORIGINAL_CHRONOLOGICAL_PREFIX '+json.dumps(report,separators=(',',':'),allow_nan=False),flush=True)


def main():
    code=retained.ORIGINAL.read_bytes()
    require(digest(Path(retained.__file__).read_bytes())==CARRY and digest(code)==retained.ORIGINAL_SHA and
            digest(retained.MATRIX.read_bytes())==retained.MATRIX_SHA,'Different accepted continuation implementation')
    source=code.decode('utf8')
    edits=[('shared.restore_path=restore_path','shared.restore_path=restore_archive'),
           ('return shared.execute(a,receiving,owner,physical,profile,target)',
            'return retained.execute_with_previous_material(shared,a,receiving,owner,physical,profile,target)')]
    for old,new in edits:
        require(source.count(old)==1,'Different registered source restore or solver call')
        source=source.replace(old,new)
    namespace=dict(__name__='__main__',__file__=str(HERE),retained=retained,restore_archive=restore_archive)
    exec(compile(source,str(HERE)+'::original_compliant_continuation','exec'),namespace)


if __name__=='__main__':
    main()

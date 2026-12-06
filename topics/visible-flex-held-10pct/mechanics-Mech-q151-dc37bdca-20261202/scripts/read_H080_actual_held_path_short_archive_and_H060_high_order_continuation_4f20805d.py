"""Read two original held paths and retain their actual accepted controls and numerical stopping records."""
import argparse
from hashlib import sha256
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import read_ten_actual_grip_prefixes_from_registered_fields_4f20805d as held
import contact_H060_4131_source_index_from_its_actual_archive_4f20805d as high

require, signed, save = held.require, held.signed, held.save


def digest(raw):
    return sha256(raw).hexdigest()


def recorded(z, member):
    body=z.read(member)
    return json.loads(body),dict(member=member,bytes=len(body),sha256=digest(body))


def checked(z, spec):
    body=z.read(spec['member'])
    require(len(body)==spec['bytes'] and digest(body)==spec['sha256'],'Different original short member '+spec['member'])
    return json.loads(body)


def validate_worker(config, physical=True):
    name,checksum=config['worker']
    job=signed(config['job'])
    args=job['args']
    require(digest((held.BASE/name).read_bytes())==checksum and job['script']==Path(name).name and
            config['archive']['archive_name']=='q151-extension-'+str(config['archive']['run_id'])+'-1-'+job['name'],
            'Different original numerical archive or reader')
    if physical:
        req=signed(config['registration'])
        require(args[args.index('--resume-sha256')+1]==config['registration'][1] and
            args[args.index('--plan-sha256')+1]==req['physical_plan_sha256'] and
            args[args.index('--through-index')+1]=='144' and args[args.index('--release-action')+1]=='register' and
            req['successor_implementations'][job['script']]==checksum,'Different physical first-return request')
    else:
        req=signed(config['plan'])
        require(args[args.index('--plan-sha256')+1]==config['plan'][1],'Different signed short reader plan')
    return req


def parts(rows,out):
    result=[]
    for first in range(0,len(rows),12):
        stop=min(first+12,len(rows))
        name='accepted_%03d_to_%03d.json'%(first,stop-1)
        dest=out/name
        save(dest,rows[first:stop])
        raw=dest.read_bytes()
        result.append(dict(member=name,first=first,stop=stop,bytes=len(raw),sha256=digest(raw)))
    return result


def extrema(rows):
    measures={
        'finger1_N':lambda r:r['observed']['finger_N'][0],
        'finger2_N':lambda r:r['observed']['finger_N'][1],
        'upper_Nm':lambda r:r['observed']['upper_drive_torque_Nm'],
        'lower_Nm':lambda r:r['observed']['lower_drive_torque_Nm'],
        'total_Nm':lambda r:r['observed']['drive_torque_Nm'],
        'middle_abs':lambda r:max(abs(r['source_quadrature_peaks']['middle_'+k]) for k in ('min','max')),
        'exterior_abs':lambda r:max(abs(r['source_quadrature_peaks']['exterior_'+k]) for k in ('min','max')),
        'interior_abs':lambda r:max(abs(r['source_quadrature_peaks']['interior_'+k]) for k in ('min','max')),
    }
    result={}
    for name,measure in measures.items():
        row=max(rows,key=lambda r:abs(measure(r)))
        result[name]=dict(index=row['index'],theta_deg=row['theta_deg'],signed=measure(row),endpoint=row['endpoint'])
    row=min(rows,key=lambda r:r['amplitude_ratio'])
    result['minimum_amplitude_ratio']=dict(index=row['index'],theta_deg=row['theta_deg'],value=row['amplitude_ratio'],endpoint=row['endpoint'])
    return result


def both_legs(index):
    return 5*min(index,144-index)


def preserve_stops(z,names,out):
    stops={}
    for name in sorted(names):
        base=Path(name).name
        if name.endswith('.json') and (base.startswith('failure') or base in ('incomplete.json','selection.json')):
            doc,ref=recorded(z,name)
            save(out/'original_stops'/name,doc)
            stops[name]=dict(ref,type=doc.get('type'),error=doc.get('error')) if isinstance(doc,dict) else ref
    return stops


def state_and_material(z,pointer,candidate):
    state=held.checked_object(z,candidate['state'],'npz')
    with np.load(io.BytesIO(state),allow_pickle=False) as f:
        x,d=f['x'],f['d']
        require(x.shape==(4131,) and np.isfinite(x).all() and d.shape==(2,) and not d.any() and
                (high.owner.raw(x),high.owner.raw(d))==(candidate['x_sha256'],candidate['d_sha256']),
                'Different high-order held coefficient state')
    name=pointer['same_field_material']['g5t512'].get(candidate['x_sha256'])
    if not name:
        return None
    with np.load(io.BytesIO(held.checked_object(z,name,'npz')),allow_pickle=False) as f:
        g=f['gradient']
        meta=json.loads(f['metadata'].item())
        checksum=high.owner.raw(g)
        require(g.shape==(4131,) and np.isfinite(g).all() and meta['shape']==[4131] and
            meta['rule']==candidate['rule']=='g5t512' and meta['model']==pointer['physical_model'] and
            meta['x_sha256']==candidate['x_sha256'] and meta['gradient_sha256']==checksum,
            'Different material gradient at the high-order state')
    return dict(member='path_objects/'+name,gradient_sha256=checksum)


def h6(z,config,out):
    request=validate_worker(config)
    baseline=signed(config['accepted14'])
    names=set(z.namelist())
    stops=preserve_stops(z,names,out)
    h,pointer=recorded(z,'source_path_progress.json')
    count,count_ref=recorded(z,'received_4131_archive_count.json')
    previous,previous_ref=recorded(z,'original_4131_archive_prefix_and_search.json')
    require(h['schema']=='q151-held-source-path-progress-v1' and h['physical_model']==request['physical_model']==baseline['physical_model']
        and h['request_sha256']==request['physical_plan_sha256'] and count['registration_sha256']==config['registration'][1]
        and count['archive']==previous['archive']==request['source_archive'] and count['pointer_sha256']==previous['pointer_sha256'] and
        count['node_objects']==previous['completed_node_objects_sha256'] and count['accepted_count']==len(previous['accepted'])
        and len(baseline['accepted'])==14 and baseline['coordinates']['shell']==4131 and baseline['coordinates']['allowed_shell']==4125,
        'Different original high-order producer and predecessor')
    n=len(h['nodes'])
    earlier={str(i):h['nodes'][str(i)] for i in range(count['accepted_count'])}
    require(14<=len(earlier)<=n<=145 and sorted(map(int,h['nodes']))==list(range(n)) and
            digest(high.owner.encoded(earlier))==count['node_objects'],'Different incoming high-order nodes')
    rows=[]
    for i in range(n):
        nd=h['nodes'][str(i)]
        c=h['candidates'][str(i)+'/'+nd['selected']]
        data=held.checked_object(z,nd['summary'],'json')
        held.checked_object(z,nd['detail'],'json')
        require(data==z.read('source_step_%03d.json'%i),'Different accepted source summary')
        row=json.loads(data)
        obs=row['actual']
        require(row['index']==i and abs(row['theta_deg']-both_legs(i))<1e-10 and row['selected_seed']==nd['selected']
            and c['completed'] and row['stationary_on_fine_rule'] and row['sampled_stationary_chain_from_declared_anchor']
            and row['endpoint']=='path_objects/'+c['state'] and row['detailed_sha256']+'.json'==nd['detail'] and
            (obs['x_sha256'],obs['d_sha256'])==(c['x_sha256'],c['d_sha256']) and row['operator_identity']==c['operator_identity']
            and obs['source_rule']==c['rule']=='g5t512' and obs['proper_pose'] and obs['constraint_residual']<1e-7 and obs['projected_inf']<=2e-5
            and (not i or row['source_predecessor']==rows[-1]['endpoint']),'Different accepted high-order equilibrium')
        mat=state_and_material(z,h,c)
        require(mat is not None,'Missing material gradient for an accepted state')
        item=dict(index=i,theta_deg=row['theta_deg'],endpoint=row['endpoint'],source_predecessor=row.get('source_predecessor'),
            x=c['x_sha256'],d=c['d_sha256'],operator=row['operator_identity'],selected=nd['selected'],
            source_step_sha256=digest(data),material_gradient=mat['gradient_sha256'],material_member=mat['member'],
            spectrum_classification=row.get('selected_spectrum_classification'),amplitude_ratio=obs['amplitude_ratio'],
            projected_inf=obs['projected_inf'],membrane_J=obs['membrane_J'],bending_J=obs['bending_J'],
            contact_J=obs['contact_J'],total_potential_J=obs['total_potential_J'],C_mm=obs['projected_C_mm'],
            S_mm=obs['projected_S_mm'],min_area_ratio=obs['min_area_ratio'],source_quadrature_peaks=obs['quadrature_strain_extrema'],
            observed={k:obs[k] for k in ('finger_N','finger_area_mm2','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')})
        if i<14:
            require(all(baseline['accepted'][i][k]==item[k] for k in ('endpoint','x','d','source_step_sha256','material_gradient')),
                    'Different published H060 control')
        if i<len(earlier):
            require(previous['accepted'][i]['endpoint']==item['endpoint'] and previous['accepted'][i]['raw_material_g']==item['material_gradient'],
                    'Different incoming measured state')
        rows.append(item)
    pending={}
    for key,c in h['candidates'].items():
        if c['index']==n:
            pending[key]=dict(c,actual_material=state_and_material(z,h,c))
    search={}
    for member in ('previous_material_H/last_shell_H.json','previous_material_H/selected_endpoint.json'):
        if member in names:
            doc,ref=recorded(z,member)
            save(out/'original_search'/Path(member).name,doc)
            search[member]=ref
    save(out/'chronological_readback.json',dict(archive=config['archive'],physical_model=h['physical_model'],coordinates=baseline['coordinates'],
        observed_stops=stops,original_pointer=pointer,incoming_count=count_ref,incoming_prefix=previous_ref,
        accepted_count=n,received_input_controls=len(earlier),previously_published_controls=14,
        first_return_reached=n==145,last_accepted=rows[-1],interval_extrema=extrema(rows),
        accepted_parts=parts(rows,out),next_candidates=pending,existing_search=search,new_equilibria=0,new_source_integrations=0))


def h8(z,config,out):
    request=validate_worker(config,False)
    names=set(z.namelist())
    h,original=recorded(z,'chronological_source_readback.json')
    n=h['accepted_count']
    require(h['archive']==request['archive'] and h['physical_model']['fixture']=='H080-compliant-sync' and
        h['physical_model']['allowed_shell']==632 and h['physical_model']['spring_coordinates']==2 and 19<=h['input_count']<=n<=145
        and h['new_equilibria']==h['new_source_integrations']==0,'Different previously measured H080 history')
    baseline=signed(request['accepted_19'])['accepted']
    rows=[]
    for ref in h['accepted_parts']:
        data=checked(z,ref)
        require(ref['first']==len(rows) and ref['stop']==len(rows)+len(data),'Different original accepted segment')
        for row in data:
            i=len(rows)
            require(row['index']==i and abs(row['theta_deg']-both_legs(i))<1e-10 and row['projected_inf']<=2e-5 and
                (not i or row['source_predecessor']==rows[-1]['endpoint']),'Different accepted H080 predecessor')
            if i<19:
                require(all(row[k]==baseline[i][k] for k in ('x','d','endpoint')),'Different prior H080 prefix')
            rows.append(row)
    require(len(rows)==n and h['first_return_reached']==(n==145 and abs(rows[-1]['theta_deg'])<1e-10)
            and all(rows[-1][k]==h['last_accepted'][k] for k in ('index','theta_deg','endpoint','x','d')),
            'Different original H080 terminal field')
    selected={i for i in (0,36,72,108,144,n-1) if i<n}
    events=extrema(rows)
    selected.update(x['index'] for x in events.values())
    actual_docs={}
    for i in sorted(selected):
        ref=h['physical_documents'].get(str(i))
        if ref is not None and ref['retained_whole']:
            actual_docs[str(i)]=ref
            save(out/'original_physical'/Path(ref['member']).name,checked(z,ref))
    for key,ref in h['original_path_documents'].items():
        if ref['retained_whole'] and any(t in key for t in ('closure','terminal','first_return','destination')):
            raw=z.read('original_path_documents/'+key)
            require(len(raw)==ref['bytes'] and digest(raw)==ref['sha256'],'Different original closure member')
            dest=out/'original_path_documents'/key
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(raw)
    save(out/'chronological_readback.json',dict(archive=config['archive'],physical_archive=h['archive'],original=original,physical_model=h['physical_model'],
        original_pointer_sha256=h['original_pointer_sha256'],accepted_count=n,received_input_controls=h['input_count'],
        previously_published_controls=19,first_return_reached=h['first_return_reached'],last_accepted=rows[-1],interval_extrema=events,
        accepted_parts=parts(rows,out),next_candidates=h['next_actual_candidates'],measured_physical_members=actual_docs,
        original_path_documents=h['original_path_documents'],observed_stops=preserve_stops(z,names,out),new_equilibria=0,new_source_integrations=0))


def main(a):
    p=signed([str(a.plan),a.plan_sha256])
    require(digest(Path(held.__file__).read_bytes())==p['held_reader'] and digest(Path(high.__file__).read_bytes())==p['high_source_reader'],
            'Different signed field-reader implementation')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    for key,reader in [('H080_soft_sync',h8),('H060_fixed_free',h6)]:
        out=a.out/key
        out.mkdir(parents=True,exist_ok=True)
        with TemporaryDirectory(dir=a.grid_dir) as tmp:
            path=Path(tmp)/'original.zip'
            held.archive.archive_download(p[key]['archive'],path)
            with ZipFile(path) as z:
                require(len(z.namelist())==len(set(z.namelist())),'Duplicate original archive member')
                reader(z,p[key],out)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())

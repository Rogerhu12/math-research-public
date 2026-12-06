"""Read both independent hands at the real 45/90 degree held fields and two original thin-shell stops."""
import argparse
from hashlib import sha256
import io
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import read_ten_actual_grip_prefixes_from_registered_fields_4f20805d as held

require, signed, save, archive = held.require, held.signed, held.save, held.archive


def sha(data):
    return sha256(data).hexdigest()


def failed(z):
    answer = {}
    for name in sorted(z.namelist()):
        if '/' not in name and (name == 'incomplete.json' or re.fullmatch(r'failure(?:_[a-z0-9]+)*\.json',name)):
            raw = z.read(name)
            answer[name] = dict(bytes=len(raw),sha256=sha(raw),original=json.loads(raw))
    return answer


def field(z, prefix, member, keys):
    require(re.fullmatch(r'[0-9a-f]{64}\.npz',member),'Different numerical object name')
    raw=z.read(prefix+'/'+member)
    require(sha(raw)==member[:-4],'Different actual field or eigenvector')
    with np.load(io.BytesIO(raw),allow_pickle=False) as data:
        out={}
        for k,(dimension,checksum) in keys.items():
            a=data[k]
            require(a.shape==(dimension,) and np.isfinite(a).all(),'Different coordinate count in '+k)
            actual=sha(np.ascontiguousarray(a).tobytes())
            require(checksum is None or actual==checksum,'Different numerical array '+k)
            out[k]=actual
    return out


def released(z, spec, destination):
    p=signed(spec['release_plan'])
    reg=signed(spec['original_request'])
    job=signed(spec['original_job'])
    require(p['index'] in (9,18) and p['theta_deg']==5*p['index'] and
            job['name']==spec['case'] and job['script']==Path(spec['entry'][0]).name and
            p['implementations'][job['script']]==spec['entry'][1] and
            job['args'][job['args'].index('--release-plan-sha256')+1]==spec['release_plan'][1] and
            p['chronological_archive']==spec['original_request'][1] and p['registration']==reg['source_registration_sha256'],
            'Different held source or original release job')
    ptrraw=z.read('source_path_progress.json')
    h=json.loads(ptrraw)
    i=p['index']
    model=h['physical_model']
    require(h['nodes'][str(i)]==p['node'] and model==reg['physical_model'] and
            h['request_sha256']==p['registration'] and model['source_rule']=='g5t512',
            'Different selected held field')
    owner=sha(json.dumps(model,sort_keys=True).encode())
    for name,checksum in p['source_members'].items():
        require(sha(z.read(name))==checksum,'Different original held member '+name)
    row=held.accepted(z,h,i,None,owner)
    require((row['endpoint'],row['x'],row['d'],row['operator'],row['material_gradient'])==
            (p['endpoint'],p['x'],p['d'],p['operator'],p['raw_material_g']),'Different bound held state')
    result=dict(case=spec['case'],archive_id=spec['archive_id'],archive_sha256=spec['archive_sha256'],
                held=row,actual_pointer_sha256=sha(ptrraw),index=i,degree=p['theta_deg'],
                original_stops=failed(z),releases={},new_held_controls=0,new_source_integrations=0)
    if 'measured_releases.json' not in z.namelist():
        result['status']='original_release_report_absent'
        save(destination/'result.json',result)
        return
    body=z.read('measured_releases.json')
    report=json.loads(body)
    require(report['index']==i and report['degree']==p['theta_deg'] and report['x']==p['x'] and report['d']==p['d']
            and report['held_operator']==p['operator'] and report['parent_plan']==spec['release_plan'][1]
            and report['physical_history']==owner and report['held_stability']==p['held_stability'],
            'Different reported release parent')
    result.update(release_report_sha256=sha(body),held_observations=report['held'],held_stability=report['held_stability'])
    for kind,dimension,n_extra in (('waist',632,0),('polar',641,8)):
        folder='release_source/%03d-%s'%(i,kind)
        name=folder+'/progress.json'
        slot=report['release'].get(kind)
        if slot is None or name not in z.namelist():
            result['releases'][kind]=dict(status='no_original_progress',initial=slot)
            continue
        raw=z.read(name)
        prog=json.loads(raw)
        origin=prog['origin']
        require(prog['schema']=='q151-true-held-source-release-v1' and origin['release']==kind and
                (origin['parent_index'],origin['parent_endpoint'],origin['loaded_x'],origin['loaded_fingers'])==
                (i,p['endpoint'],p['x'],p['d']) and origin['theta_deg']==p['theta_deg'] and
                origin['physical']==dict(history=owner,request=p['registration'],parent=p['endpoint'],x=p['x'],d=p['d'],
                                        held_operator=p['operator'],source='g5t512') and
                slot['initial']['operator_identity']==origin['operator'] and
                slot['dimension']==dimension,'Different release origin or coordinate count')
        answer=dict(stage=prog['stage'],complete=bool(prog.get('complete')),progress_sha256=sha(raw),
                    dimension=dimension,initial=slot['initial'],initial_gradient_inf=slot['initial_gradient_inf'],
                    initial_gradient_sha256=slot['initial_gradient'],chosen=prog.get('chosen'))
        if answer['complete']:
            require(slot['complete'] and slot['stage']==prog['stage']=='complete' and slot['progress_sha256']==sha(raw)
                    and slot['observed']==prog['observed'] and slot['stationary']==prog['stationary']
                    and slot['source_axes']==prog['source_axes'] and slot['fine_faces']==prog['fine_faces']
                    and slot['shape']==prog['shape'],'Different release summary or independent source')
            record=prog['attempts'][prog['chosen']]
            specH=record['spectrum']
            ob=prog['observed']
            require(record['state']==slot['state'] and record['lowest_mode']==slot['lowest_mode'] and
                    record['x_sha256']==ob['x_sha256'] and record['extra_sha256']==ob['extra_sha256'] and
                    ob['operator_identity']==origin['operator'] and ob['source_rule']=='g5t512'
                    and specH['dimension']==dimension and specH['smallest']==slot['lowest']
                    and specH['classification']==slot['spectrum_classification']==prog['spectrum_classification'],
                    'Different stationary field, source or released tangent')
            fields=field(z,folder,record['state'],{'x':(639,record['x_sha256']),'extra':(n_extra,record['extra_sha256'])})
            mode=field(z,folder,record['lowest_mode'],{'mode':(dimension,None)})
            vals=np.array(specH['complete_eigenvalues'],dtype=float)
            tolerance=specH['tolerance']
            require(vals.shape==(dimension,) and np.isfinite(vals).all() and np.all(np.diff(vals)>=0.) and
                    vals[0]==specH['smallest'] and tolerance>=0 and set(prog['source_axes'])=={'radial_probe','angular_probe'},
                    'Incomplete physical eigenvalues or independent evaluations')
            answer.update(state=record['state'],fields=fields,lowest_mode=record['lowest_mode'],mode=mode,
                stationary=prog['stationary'],observed=ob,shape=prog['shape'],contact=prog['contact'],
                source_axes=prog['source_axes'],face_grid=prog['face_grid'],fine_faces=prog['fine_faces'],
                radial_faces=prog['radial_faces'],angular_faces=prog['angular_faces'],peaks=prog['peaks'],
                spectrum={k:v for k,v in specH.items() if k!='complete_eigenvalues'},
                original_eigenvalues_sha256=sha(np.asarray(vals,dtype='<f8').tobytes()),
                counts=dict(negative=int(np.sum(vals< -tolerance)),zero_band=int(np.sum(abs(vals)<=tolerance)),
                            positive=int(np.sum(vals>tolerance))))
        save(destination/(kind+'.json'),answer)
        result['releases'][kind]=dict(progress_sha256=sha(raw),stage=answer['stage'],complete=answer['complete'],
                                      result_sha256=sha((destination/(kind+'.json')).read_bytes()))
    result['status']='original_release_records_read'
    save(destination/'result.json',result)


def thin_stop(z,spec,bounds,destination):
    reg=signed(spec['original_request'])
    job=signed(spec['original_job'])
    require(job['name']==spec['case'] and job['script']==Path(spec['entry'][0]).name and
            job['args'][job['args'].index('--resume-sha256')+1]==spec['original_request'][1],
            'Different thin-shell continuation')
    stop=failed(z)
    save(destination/'original_failures.json',stop)
    if 'source_path_progress.json' not in z.namelist():
        save(destination/'result.json',dict(status='original_pointer_absent',archive_sha256=spec['archive_sha256'],stops=stop))
        return
    raw=z.read('source_path_progress.json')
    h=json.loads(raw)
    model=h['physical_model']
    require(h['schema']=='q151-held-source-path-progress-v1' and model==reg['physical_model'] and
            model['source_rule']=='g5t512' and h['request_sha256']==reg['source_registration_sha256'],
            'Different actual material or incoming registration')
    n=len(h['nodes'])
    require(sorted(map(int,h['nodes']))==list(range(n)),'Disordered source history')
    owner=sha(json.dumps(model,sort_keys=True).encode())
    rows=[]
    for i in range(n):
        rows.append(held.accepted(z,h,i,rows[-1] if rows else None,owner))
    thickness,waist,lower=model['fixture']
    prior=next(row for row in bounds['cases'] if (row['thickness_mm'],row['waist'],row['lower_pole'])==
               (thickness,waist,'free_yaw'))
    first=prior['accepted_controls']
    require(first<=n and rows[first-1]['endpoint']==prior['current_endpoint'] and lower=='free',
            'Different last published field')
    pending={k:c for k,c in h['candidates'].items() if c['index']==n}
    save(destination/'result.json',dict(case=spec['case'],archive_id=spec['archive_id'],archive_sha256=spec['archive_sha256'],
        thickness_mm=thickness,waist=waist,lower_pole='free_yaw',physical_owner=owner,
        previous_count=first,previous_endpoint=rows[first-1]['endpoint'],accepted_count=n,
        pointer_sha256=sha(raw),accepted=rows[first:],next_control_candidates=pending,
        original_stop_members={k:v['sha256'] for k,v in stop.items()},new_equilibria=0,new_source_integrations=0))


def main(a):
    plan=signed([a.plan,a.plan_sha256])
    for name,checksum in plan['operators'].items():
        require(sha((held.BASE/name).read_bytes())==checksum,'Different source reader '+name)
    bounds=signed(plan['published_loads'])
    require(bounds['accepted_case_control_pairs']==227,'Different starting load coverage')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    for spec in plan['cases']:
        dest=a.out/spec['label']
        dest.mkdir(exist_ok=True)
        with TemporaryDirectory(dir=a.grid_dir) as folder:
            path=Path(folder)/'original.zip'
            archive.archive_download(spec,path)
            with ZipFile(path) as z:
                require(len(z.namelist())==len(set(z.namelist())),'Duplicate original member')
                if 'release_plan' in spec:
                    released(z,spec,dest)
                else:
                    thin_stop(z,spec,bounds,dest)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    main(parser.parse_args())

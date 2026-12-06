"""Read the measured 4035-coordinate low well iterate and its current source from the H010 archive."""
import argparse
import csv
from hashlib import sha1
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive
import amplitude_H010_actual_low30_combined_shoulder_and_phase_response_4f20805d as physical

require = archive.require
PROGRESS = 'correction/G3/correction/progress.json'
RESULT = 'H010_low30_4035_measured_current_source_and_search.json'


def registered(p):
    checked = {k:archive.original(archive.BASE / p[k][0], p[k][1])
               for k in ('producer_entry','producer_request','producer_job')}
    job = json.loads(checked['producer_job'])
    original = json.loads(checked['producer_request'])
    require(job['name'] == p['case'] and job['script'] == Path(p['producer_entry'][0]).name
            and set(p['producer_request']).issubset(job['args']) and original['degree'] == 30
            and original['h_mm'] == .1, 'Different original H010 positive-well calculation')
    return original


def take(z, name, digest):
    raw = z.read(name)
    require(archive.digest(raw) == digest, 'Changed original member ' + name)
    return raw


def measured(z, p, out):
    docs = {}
    for name,(size,signature) in p['members'].items():
        raw = take(z,name,signature)
        require(len(raw)==size,'Changed original member size')
        docs[name] = json.loads(raw)
    report = docs['H010_low30_combined_shoulder_and_material_response.json']
    identity = docs['combined_identity.json']
    stop = docs['boundary_budget.json']
    contract = report['contract']
    require(contract == physical.owner.geometry.signature(identity)
            and identity['request']==p['producer_request'][1] and identity['entry']==p['producer_entry'][1]
            and report['dimensions']==[3735,4035] and report['fixed_S_allowed']==[3728,4028]
            and stop['parameter_sha256']==identity['request'] and stop['retained_current_field_and_stage'],
            'Different original coordinates, request or saved branch')
    work = {}
    for tag,blocks in (('G3',328),('G5_even',556)):
        group=report['embedded_sources'][tag]
        with np.load(BytesIO(take(z,'joined_source/'+tag+'.npz',group['sha256'])),allow_pickle=False) as d:
            require(int(d['done'])==group['blocks']==blocks and str(d['contract'])==group['contract'],
                    'Incomplete original finite-displacement material work')
            for key,n in (('added_radial',264),('added_material',36)):
                require(d[key].shape==(n,) and np.array_equal(d[key],group[key+'_work_Nmm']),
                        'Different archived radial or material force')
        work[tag] = dict(blocks=blocks,matrix_and_work=group['sha256'],
            radial_max_Nmm=max(map(abs,group['added_radial_work_Nmm'])),
            material_max_Nmm=max(map(abs,group['added_material_work_Nmm'])),
            original_gradient=group['old_force_sha256'],embedded_gradient=group['full_force_sha256'],
            full_natural_HVP_relative=group['full_natural_HVP_relative'] if tag=='G3' else None)
    raw=z.read(PROGRESS)
    oid=sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    require(len(raw)==p['progress_size'] and oid==p['progress_git_sha1'],
            'Different published correction progress')
    rec=json.loads(raw)
    rows=rec['history']
    current=rec['field']
    require(rows and current['iteration']==len(rows) and rec['contract']==physical.owner.geometry.signature([contract,'G3']),
            'Different current source-stage contract or saved iteration')
    parent=rec['parent_x']
    clean=[]
    for i,row in enumerate(rows):
        require(row['iteration']==i and row['parent']==parent,'Disconnected low-well iterate')
        actions=row['pcg_actions']
        last=actions[-1] if actions else {}
        clean.append(dict(index=i+1,x=row['current'],energy_J=row['energy_J'],
            maximum_projected_force=row['maximum_projected_force'],accepted_scale=row['step'],
            slope_Nmm=row['slope_Nmm'],method=row['method'],stop=row['pcg_stop'],HVP=len(actions),
            final_linear_ratio=last.get('remaining_linear_residual_l2_ratio')))
        parent=row['current']
    final=rows[-1]
    require(parent==current['x_sha256'],'Different retained final iterate')
    current_member='correction/G3/'+current['member']
    source=final['source']
    source_member='actual_sources/G3/'+source['member']
    with np.load(BytesIO(take(z,current_member,current['sha256'])),allow_pickle=False) as d, \
         np.load(BytesIO(take(z,source_member,source['sha256'])),allow_pickle=False) as f:
        x,g=d['x'],d['g']
        require(str(d['contract'])==rec['contract'] and int(d['iteration'])==len(rows)
                and x.shape==g.shape==(4035,) and current['x_sha256']==physical.radial.digest(x)
                and current['g_sha256']==source['gradient_sha256']==physical.radial.digest(g)
                and np.array_equal(g,f['gradient']) and int(f['done'])==source['coverage']['blocks']==328
                and str(f['contract'])==source['coverage']['contract'] and source['coverage']['rule']==report['source_axes']['G3'],
                'Different current low-well field, source gradient or numerical axes')
        m,b=map(float,f['energy'])
        e=float(d['energy_N_mm'])
        require((m+b)==float(final['energy_J']) and e==1000.*(m+b),
                'Different saved elastic energy at the current field')
        inside_source=dict(total_J=m+b,membrane_J=m,bending_J=b,
            middle_exterior_interior_abs=f['peak'].tolist(),minimum_area=float(f['minarea'][0]),
            projected_inf=final['maximum_projected_force'],blocks=328,source_member=source_member,
            source_sha256=source['sha256'],source_contract=source['coverage']['contract'])
    name='actual_H010_low30_4035_G3_corrector_history.csv'
    with (out/name).open('w',encoding='utf-8',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=clean[0].keys());writer.writeheader();writer.writerows(clean)
    result=dict(archive={k:p[k] for k in ('run_id','job_id','archive_id','archive_bytes','archive_sha256','source_commit')},
                physical_contract=contract,stage_contract=rec['contract'],coordinates=report['dimensions'],
                fixed_S_allowed=report['fixed_S_allowed'],control=identity['control'],h_mm=identity['h_mm'],
                original_field=report['original_field'],initial_source_observations=report['initial'],
                actual_embedded_work=work,actual_field=current,actual_G3=inside_source,
                G3_stage_parent=rec['parent_x'],original_stop=stop,progress_sha256=archive.digest(raw),
                history=dict(steps=len(clean),HVP=sum(t['HVP'] for t in clean),first=clean[0],last=clean[-1],
                    csv=name,sha256=archive.digest((out/name).read_bytes())),current_G5_assessed=False)
    archive.save(out/RESULT,result)
    return result


def run(a,p):
    registered(p)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        filename=Path(tmp)/'real_4035.zip'
        archive.archive_download(p,filename)
        with ZipFile(filename) as z:
            return measured(z,p,a.out)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('grid-dir','out','request'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    a=parser.parse_args()
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    run(a,json.loads(archive.original(a.request,a.request_sha)))

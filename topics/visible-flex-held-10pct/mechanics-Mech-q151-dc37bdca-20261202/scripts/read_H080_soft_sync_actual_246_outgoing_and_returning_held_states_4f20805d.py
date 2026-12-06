"""Receive the actual outgoing and returning H.8 two-spring synchronous history from its signed archive."""
import argparse
from hashlib import sha256
import inspect
import io
import json
import subprocess
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import read_ten_actual_grip_prefixes_from_registered_fields_4f20805d as held

require,save,signed,BASE=held.require,held.save,held.signed,held.BASE


def full_schedule_reader():
    original=held.accepted
    code=inspect.getsource(original)
    before="abs(row['theta_deg'] - 5*i) < 1e-10"
    after="abs(row['theta_deg'] - 5*min(i,144-i)) < 1e-10"
    require(code.count(before)==1,'Changed chronological source reader')
    scope=dict(original.__globals__)
    exec(compile(code.replace(before,after),inspect.getsourcefile(original)+'::both_actual_legs','exec'),scope)
    return scope['accepted']


def main(a):
    p=signed([str(a.plan),a.plan_sha256]);reg=signed(p['incoming']);physical=signed(p['registration'])
    registered_path,signature=p['job_list']
    current=(BASE/registered_path).read_bytes()
    if sha256(current).hexdigest()!=signature:
        current=subprocess.check_output(['git','show',p['archive']['source_commit']+':./'+registered_path],cwd=BASE)
    require(sha256(current).hexdigest()==signature,'Different registered 246 batch')
    producer=next(j for j in json.loads(current)['jobs'] if j['name']==p['case'])
    argv=producer['args'];rec=p['archive']
    require(producer['script']==Path(p['worker'][0]).name and sha256((BASE/p['worker'][0]).read_bytes()).hexdigest()==p['worker'][1]
        and sha256(Path(held.__file__).read_bytes()).hexdigest()==p['held_reader_sha256']
        and argv[argv.index('--resume-sha256')+1]==p['incoming'][1]
        and argv[argv.index('--registration-sha256')+1]==p['registration'][1]
        and argv[argv.index('--through-index')+1]=='144' and physical['end']=='sync'
        and reg['physical_model']['fixture']=='H080-compliant-sync' and reg['allowed_shell']==632
        and reg['spring_coordinates']==2 and physical['physical_rules']['allowed_dimension']==634
        and physical['physical_rules']['fingertip']==[96,3072,128]
        and rec['archive_name']=='q151-extension-'+str(rec['run_id'])+'-1-'+p['case'],'Different held model or numerical request')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    archive=a.grid_dir/('original_'+str(rec['archive_id'])+'.zip')
    held.archive.archive_download(rec,archive)
    accepted=full_schedule_reader()
    with ZipFile(archive) as z:
        names=set(z.namelist())
        require(len(names)==len(z.namelist()),'Duplicate archive member')
        for name in sorted(names):
            if '/' not in name and name.endswith('.json') and (name.startswith('failure') or name in ('incomplete.json','selection.json')):
                save(a.out/'producer_stop'/name,json.loads(z.read(name)))
        raw=z.read('source_path_progress.json');h=json.loads(raw)
        resolved=json.loads(z.read('resolved_original_held_registration.json'))
        model=h['physical_model']
        n=len(h['nodes'])
        require(h['schema']=='q151-held-source-path-progress-v1' and h['request_sha256']==p['registration'][1]
            and resolved['original_archive_request_sha256']==p['incoming'][1] and
            resolved['archive_id']==reg['archive_id'] and resolved['archive_sha256']==reg['archive_sha256']
            and model==resolved['physical_model']==reg['physical_model'] and model['source_rule']=='g5t512'
            and model['shape_dimension']==639 and model['allowed_shell']==632 and model['spring_coordinates']==2 and
            sorted(map(int,h['nodes']))==list(range(n)) and 19<=resolved['accepted_count']<=n<=145 and
            all(h['nodes'].get(k)==v for k,v in reg['previous_nodes'].items()),'Different original source history')
        owner=held.checksum(json.dumps(model,sort_keys=True).encode())
        anchors=signed(p['accepted_19'])['accepted']
        require(len(anchors)==19 and len(reg['previous_nodes'])==19,'Different original first 19 signed states')
        rows=[];field0=None;captures={}
        for i in range(n):
            row=accepted(z,h,i,rows[-1] if rows else None,owner)
            if i<19:
                require(row['endpoint']==anchors[i]['endpoint'] and row['x']==anchors[i]['x'] and row['d']==anchors[i]['d'],
                        'Different previously accepted field')
            summary=json.loads(z.read('source_step_%03d.json'%i))
            actual=summary['actual'];row.update(amplitude_ratio=actual['amplitude_ratio'],C_over_C0=actual['C_over_C0'],
                projected_S_mm=actual['projected_S_mm'],projected_inf=actual['projected_inf'],
                constraint_residual=actual['constraint_residual'],shell_J=actual['shell_J'],
                total_potential_J=actual['total_potential_J'],finger_travel_mm=actual['finger_travel_mm'],
                leg='increasing' if i<=72 else 'decreasing')
            row.update(spectrum_classification=summary.get('selected_spectrum_classification'),
                sampled_positive_chain=summary.get('sampled_positive_chain_from_declared_anchor'),
                membrane_J=actual['membrane_J'],bending_J=actual['bending_J'],source_quadrature_peaks=actual['quadrature_strain_extrema'])
            rows.append(row)
            # Preserve the original physical/face/spectrum documents, split only by whole existing JSON member.
            detail='physical_%03d.json'%i
            if detail in names:
                content=z.read(detail)
                if len(content)<100000:
                    (a.out/detail).write_bytes(content)
                captures[str(i)]=dict(member=detail,bytes=len(content),sha256=held.checksum(content),
                                      retained_whole=len(content)<100000)
            if i in (0,36,72,108,144):
                with np.load(io.BytesIO(z.read(row['endpoint'])),allow_pickle=False) as f:
                    x=f['x'].copy();d=f['d'].copy()
                if i==0:field0=x
                row['comparison_to_first_coefficients']=dict(max_abs_coefficient_change=float(np.max(abs(x-field0))),
                    identical=np.array_equal(x,field0),finger_travel_mm=d.tolist())
        chunks=[]
        for first in range(0,n,16):
            name='accepted_%03d_to_%03d.json'%(first,min(n,first+16)-1)
            path=a.out/name;save(path,rows[first:first+16])
            chunks.append(dict(member=name,first=first,stop=min(n,first+16),bytes=path.stat().st_size,
                               sha256=held.checksum(path.read_bytes())))
        path_docs={}
        for name in sorted(names):
            if '/' in name or not name.endswith('.json') or name.startswith(('physical_','source_step_','source_faces_')):
                continue
            if not any(t in name for t in ('summary','complete','closure','return','terminal','destination','resolved_original_held')):
                continue
            rawdoc=z.read(name)
            if len(rawdoc)<100000:
                target=a.out/'original_path_documents'/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(rawdoc)
            path_docs[name]=dict(bytes=len(rawdoc),sha256=held.checksum(rawdoc),retained_whole=len(rawdoc)<100000)
        summary=dict(archive=rec,own_source_owner=owner,original_pointer_sha256=held.checksum(raw),physical_model=model,
            input_count=resolved['accepted_count'],first_19_last=anchors[-1]['endpoint'],accepted_count=n,
            first_return_reached=(n==145 and rows[-1]['theta_deg']==0.),last_accepted={k:rows[-1][k] for k in ('index','theta_deg','endpoint','x','d')},
            accepted_parts=chunks,physical_documents=captures,original_path_documents=path_docs,
            next_actual_candidates={k:{field:c[field] for field in ('index','rule','seed_x','seed_d','completed','state','x_sha256','d_sha256') if field in c}
                                    for k,c in h['candidates'].items() if c['index']==n},new_source_integrations=0,new_equilibria=0)
        save(a.out/'chronological_source_readback.json',summary)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())

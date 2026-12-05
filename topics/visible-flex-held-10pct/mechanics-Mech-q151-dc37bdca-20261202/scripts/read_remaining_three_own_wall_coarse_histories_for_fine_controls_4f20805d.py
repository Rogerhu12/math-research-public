"""Inventory the three completed own-wall coarse histories without new mechanics.

All archived fields remain in their original full ZIPs. This reads exact small
registrations and reports which actual fields, gradients and natural references
can be reused by a separate 2.5-degree continuation.
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H080_measured_return135_through_last_original_control_4f20805d as source

archive, require = source.archive, source.require
SCHEDULE = [5*min(i,72-i) for i in range(73)]


def local(spec):
    path=archive.BASE/spec['path']
    require(not Path(spec['path']).is_absolute() and '..' not in Path(spec['path']).parts,
            'Unexpected registered path')
    raw=path.read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    require(len(raw)==spec['bytes']<100000 and blob==spec['git_blob_sha1']
            and archive.digest(raw)==spec['sha256'],
            'Changed complete original '+spec['path'])
    return json.loads(raw),dict(spec,sha256=archive.digest(raw))


def save_small(path, raw):
    require(len(raw)<100000,'A large original must remain in its producer archive')
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_bytes(raw)


def original_document(z, out, name, expected=None):
    data, record=source.stored(z,name,expected)
    if len(data)<100000:
        save_small(out/'originals'/name,data)
        record['whole_small_original_saved']=True
    else:
        record['whole_small_original_saved']=False
    return json.loads(data),record


def get_plan(job, execution, signed_physical):
    if 'jobs' in job:
        require(set(job)=={'jobs'} and len(job['jobs'])==1,'Different single-job wrapper')
        job=job['jobs'][0]
    args=job['args']
    require(args.count('--plan')==args.count('--plan-sha')==1,'Different registered CLI')
    plan_path=args[args.index('--plan')+1]
    plan_hash=args[args.index('--plan-sha')+1]
    require(plan_path==execution['path'] and plan_hash==execution['sha256'],
            'The source job does not own the registered execution')
    record=execution['doc'].get('underlying_history')
    if record is not None:
        require(record['plan_sha256']==signed_physical['sha256'],
                'Different actual underlying coarse physical request')
    return dict(script=job['script'],args=args)


def inspect_archive(z, p, receipt, spec, physical, out):
    names=set(z.namelist())
    require(len(names)==len(z.namelist()),'Duplicate archive member')
    identity, ident=original_document(z,out,'history_identity.json')
    material, mat=original_document(z,out,'source.json')
    require(identity['expected_degrees']==SCHEDULE and identity['h_mm']==p['h_mm']
            and identity['contract']==material['contract'] and material['h_mm']==p['h_mm']
            and material['size']==p['size'] and material['n_coeff']==3009,
            'Different own-wall material, chart or complete history')
    require(physical['h_mm']==p['h_mm'] and physical['size']==p['size']
            and physical['degrees']==SCHEDULE and physical['phase_step_degrees']==5,
            'Different 5-degree control problem')
    csv_bytes,csv_info=source.stored(z,'phase_history.csv',receipt['history_csv']['sha256'])
    rows=list(csv.DictReader(io.StringIO(csv_bytes.decode('utf8'),newline='')))
    require(len(rows)==receipt['accepted_rows']==73 and
            [float(r['degree']) for r in rows]==SCHEDULE and
            all(int(r['index'])==i and r['leg']==('out' if i<=36 else 'return')
                and r['source_stationarity_both']=='True' for i,r in enumerate(rows)),
            'Different accepted chronological 73-point table')
    save_small(out/'originals'/'phase_history.csv',csv_bytes)
    summary, summary_info=original_document(z,out,'path_summary.json')
    require(summary['contract']==identity['contract'] and summary['expected_degrees']==SCHEDULE
            and summary['completed_points']==73 and summary['full_control_history_complete'],
            'The original control cycle is incomplete')
    availability=[]
    last=None
    for i,row in enumerate(rows):
        item=dict(index=i,degree=SCHEDULE[i],leg=row['leg'],document=row['document'],
                  document_sha256=row['document_sha256'],field_and_two_gradients_available=False)
        if i==0:
            require(float(row['total_J'])==0 and float(row['C_over_C0'])==1 and not row['document'],
                    'Different natural starting state')
            item['natural_initial_state']=True
            availability.append(item)
            continue
        if row['document'] not in names:
            item['reason']='Historical small point document is not repeated in this archive'
            availability.append(item)
            continue
        raw,record=source.stored(z,row['document'],row['document_sha256'])
        d=json.loads(raw)
        require(d['contract']==identity['contract'] and d['index']==i and d['degree']==SCHEDULE[i]
                and d['h_mm']==p['h_mm'] and d['size']==p['size'] and d['n_coeff']==3009
                and d['source_stationarity_both'] and d['same_fixed_material_dictionary_for_every_control'],
                'Different owned source-stationary point')
        if i==1:
            item['original_natural_predecessor']=d['actual_previous_parent']
        if i>=2:
            prior=d['actual_previous_parent']
            require(prior['index']==i-1 and prior['degree']==SCHEDULE[i-1]
                    and prior['document_sha256']==rows[i-1]['document_sha256'],
                    'Different actual coarse predecessor')
        require(all(float(row[metric])==d['G5'][key] for metric,key in source.VALUES.items()),
                'Actual source observables differ from the original coarse table')
        item.update(node_contract=d['node_contract'],x_sha256=d['field']['x_sha256'])
        refs=[d.get(tag+'_force') for tag in ('G3','G5')]
        members=[d['field']['member']]+[r['member'] for r in refs if r is not None]
        if all(r is not None for r in refs) and all(name in names for name in members):
            checked=source.numerical(z,d,d['node_contract'])
            require(set(checked['forces'])=={'G3','G5'} and all(
                d[tag]['stationarity_gate']==2e-5 and d[tag]['stationarity_pass']
                and d[tag]['constraint_pose_pass'] for tag in ('G3','G5')),
                'Different complete actual source gradients or gates')
            item.update(field_and_two_gradients_available=True,
                field_member=d['field']['member'],field_npz_sha256=d['field']['npz_sha256'],
                G3_payload_sha256=refs[0]['g_payload_sha256'],G5_payload_sha256=refs[1]['g_payload_sha256'])
        else:
            item['missing_members']=[name for name in members if name not in names]
            item['missing_gradient_registration']=[tag for tag,ref in zip(('G3','G5'),refs) if ref is None]
        availability.append(item)
        if i==72:
            last=d
    require(last is not None,'The terminal actual point is absent')
    end=receipt['closure']['terminal']
    require(end['document_sha256']==rows[-1]['document_sha256'] and
            float(end['C_mm'])==float(rows[-1]['C_mm']) and float(end['total_J'])==float(rows[-1]['total_J']),
            'Different already accepted natural-return endpoint')
    refs={}
    for name in sorted(names):
        if not name.endswith('/reference.json'):
            continue
        if not (name.startswith('thickness_reference_cache/') or
                'native_preconditioner/' in name or name.startswith('target_thickness_native/')):
            continue
        doc,descriptor=original_document(z,out,name)
        npz=doc.get('npz_sha256')
        refs[name]=dict(descriptor,document=doc)
        if npz is not None:
            candidates=[member for member in names if member.startswith(str(Path(name).parent)+'/')
                        and member.endswith('.npz')]
            verified=[]
            for member in sorted(candidates):
                with z.open(member) as stream:
                    digest=hashlib.sha256()
                    while part:=stream.read(4*1024*1024):
                        digest.update(part)
                checksum=digest.hexdigest()
                if checksum==npz:
                    verified.append(dict(member=member,bytes=z.getinfo(member).file_size,sha256=checksum))
            require(len(verified)==1,'A natural reference has no unique original array')
            refs[name]['verified_original_array']=verified[0]
    expected=material.get('target_thickness_references')
    if expected is not None:
        for key,ref in expected.items():
            label={'full':'full_F5','retained':'retained_canonical_F15'}[key]
            name='thickness_reference_cache/'+label+'/reference.json'
            require(name in refs and refs[name]['document']==ref,
                    'The source carries a different own-wall natural reference')
    archive.save(out/'available_actual_coarse_fields.json',availability)
    archive.save(out/'own_natural_reference_inventory.json',refs)
    return dict(size=p['size'],h_mm=p['h_mm'],producer=spec,accepted_rows=73,cycle_complete=True,
        history_contract=identity['contract'],source_identity=ident,source_material=mat,
        source_csv=csv_info,source_summary=summary_info,
        fields_with_two_gradients=sum(x['field_and_two_gradients_available'] for x in availability),
        reference_document_count=len(refs),new_source_integrals=0,new_equilibria=0,
        new_control_points=0,
        scope='This is an inventory of already accepted own-wall coarse fields and matrices. No fine-history equilibrium or convergence result is inferred.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--grid-dir',required=True,type=Path)
    parser.add_argument('--out',required=True,type=Path)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=json.loads(archive.original(archive.BASE/a.registration,a.sha256))
    require(p['new_source_integrals']==0 and p['new_control_points']==0,'Different read-only inventory request')
    for name,checksum in p['operators'].items():
        archive.original(archive.BASE/'scripts'/name,checksum)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    completed=[]
    for case in p['cases']:
        out=a.out/case['label']
        out.mkdir(parents=True,exist_ok=True)
        receipt,receipt_id=local(case['completed_receipt'])
        job,job_id=local(case['job'])
        execution,execution_id=local(case['execution'])
        physical,physical_id=local(case['physical'])
        cli=get_plan(job,dict(execution_id,doc=execution),physical_id)
        require(receipt['h_mm']==case['h_mm'] and receipt['accepted_rows']==73,
                'Different accepted own-wall complete receipt')
        tokens=receipt['producer'].split('/')
        require(len(tokens)==5 and len(tokens[-1])==64,'Different original archive address')
        run,attempt,label,identifier,checksum=tokens
        spec=dict(run_id=int(run),archive_id=int(identifier),
            archive_name='q151-extension-'+run+'-'+attempt+'-'+label,
            archive_sha256=checksum,archive_bytes=receipt['zip_bytes'],
            source_commit=receipt['source_commit'])
        with TemporaryDirectory(dir=a.grid_dir) as temporary:
            target=Path(temporary)/'original.zip'
            archive.archive_download(spec,target)
            with ZipFile(target) as z:
                result=inspect_archive(z,case,receipt,spec,physical,out)
        result['local_originals']=dict(receipt=receipt_id,job=job_id,execution=execution_id,physical=physical_id)
        result['original_cli']=cli
        archive.save(out/'coarse_history_inventory.json',result)
        completed.append(dict(label=case['label'],size=case['size'],h_mm=case['h_mm'],
            accepted_rows=73,fields_with_two_gradients=result['fields_with_two_gradients'],
            result_sha256=archive.digest((out/'coarse_history_inventory.json').read_bytes())))
        archive.save(a.out/'completed_inventory_cases.json',completed)
        print(json.dumps(completed[-1],separators=(',',':')),flush=True)


if __name__=='__main__':
    main()

"""Publish the measured material fields from the completed archive readers, with the original document identities."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_five_completed_amplitude_field_archives_and_their_measured_comparisons_4f20805d as data

SOURCE=data.ordinary.original.source.archive
PRIMARY=('total_J','energy_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')
AUX=('C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm','projected_inf','projected_l2','qualified')
FREE=('G3_to_G5_even','G5_even_to_G5_256','old_to_new_G5_even_same_rule','old_to_new_G5_256_with_equator_and_ring_traces')
FIELD=('iteration','x','g','x_sha256','g_sha256','sha256','gradient_sha256','source','projected_inf','energy_J','member')

def pick(obj,keys):
    return {k:obj[k] for k in keys if k in obj} if isinstance(obj,dict) else {}


def keep_quantities(obj):
    if not isinstance(obj,dict):
        return {}
    if any(k in obj for k in PRIMARY):
        return {k:data.comparison(obj[k]) for k in PRIMARY if k in obj}
    return {k:found for k,v in obj.items() if isinstance(v,dict) and (found:=keep_quantities(v))}


def field_state(doc):
    out=pick(doc,('stage','degree','h_mm','target_C_mm','original_x','stationary','qualified','source','current_source','contract'))
    for key in ('current','current_member','response_field','previously_accepted_3045_field'):
        if isinstance(doc.get(key),dict):
            out[key]=pick(doc[key],FIELD+('bytes',))
    for key in ('source_cursors','saved_source_cursors','source_states','signed_current_source_members'):
        if isinstance(doc.get(key),dict):
            out[key]={tag:pick(v,('available','done','completed','total','complete','qualified','projected_inf',
                                  'x','g','gradient_sha256','contract','sha256')) for tag,v in doc[key].items()}
    if 'measured_sources' in doc:
        out['measured_sources']={tag:pick(ob,PRIMARY+AUX) for tag,ob in doc['measured_sources'].items()}
    comparisons={}
    for label in data.COMPARISONS:
        if label in doc:comparisons[label]=keep_quantities(doc[label])
    if isinstance(doc.get('comparisons'),dict):
        comparisons.update({label:keep_quantities(cmp) for label,cmp in doc['comparisons'].items()})
    if comparisons:out['comparisons']=comparisons
    return out


def free_state(doc):
    out=pick(doc,('control','degree','h_mm','dimensions','fixed_S_allowed','contract','original_stage','latest_field_x',
                  'source_stationarity','measured_field','G3_field','G5_even_correction'))
    out['G3']=pick(doc.get('G3',{}),('projected_inf','projected_l2','energy_J','membrane_J','bending_J','total_J',
              'qualified','prior_3001_inf','source_sha256','gradient_sha256','maximum_projected_force'))
    out['same_field_sources']={tag:pick(row,('present','available','complete','completed','done','total','gradient_sha256',
                    'accumulated_energy_J','accumulated_peaks')) for tag,row in doc.get('same_field_sources',{}).items()}
    if 'source_observations' in doc:
        out['source_observations']={tag:pick(row,PRIMARY+AUX+('fixed_inf','section_inf','prior_inf','added_inf'))
                                  for tag,row in doc['source_observations'].items()}
    out['comparisons']={label:keep_quantities(doc[label]) for label in FREE if label in doc}
    return out


def source_file(z,name):
    path=Path(name)
    data.require(not path.is_absolute() and '..' not in path.parts and path.as_posix()==name and path.suffix=='.json'
                 and 0<z.getinfo(name).file_size<100000,'Unexpected scientific document '+name)
    raw=z.read(name)
    return raw,dict(member=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())


def read(a,group,case,allow,rows):
    registration=case['archive']
    data.require(registration['archive_bytes']<100000,'Different original compact archive')
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/'archive.zip'
        SOURCE.archive_download(registration,path)
        with ZipFile(path) as z:
            names=set(z.namelist())
            data.require(len(names)==len(z.infolist()),'Duplicate measured document')
            for field,spec in case['fields'].items():
                if field not in allow:continue
                raw,ref=source_file(z,spec['document'])
                doc=json.loads(raw)
                refs=[ref]
                if a.original:
                    parent=a.out/field
                    parent.mkdir(parents=True,exist_ok=True)
                    (parent/Path(spec['document']).name).write_bytes(raw)
                if spec['kind']=='prepared':
                    data.require(doc['field']==field and doc['new_source_integrations']==doc['new_equilibria']==0
                                 and doc['comparison_columns']==list(data.COLUMNS),'Different received field')
                    primary=doc['result']
                    record=free_state(primary) if field=='H010_free30_low' else field_state(primary)
                    if 'material_response' in primary:
                        detail=primary['material_response']
                        record['material_response']=dict(field_state(detail),**pick(detail,('source_stationarity','actual_field')))
                else:
                    record=field_state(doc)
                    if 'passive_candidate_comparison' in doc:
                        record['passive_80th_G3_candidate_controls']=doc['passive_candidate_comparison']
                other=spec.get('response')
                if other and other in names:
                    detail_raw,ref=source_file(z,other)
                    refs.append(ref)
                    detail=json.loads(detail_raw)
                    data.require(ref['sha256']==doc['response_member']['sha256'] and
                                 doc['stationary']==detail['source_stationarity'],'Different third-control response')
                    record['material_response']=dict(field_state(detail),**pick(detail,('source_stationarity','actual_field')))
                    if a.original:
                        (a.out/field/Path(other).name).write_bytes(detail_raw)
                if other and doc.get('stationary'):
                    data.require(other in names,'Missing qualified material response')
                rows[field]=dict(archive=group,whole_source_documents=refs,control=spec['control'],measurements=record)


def main(a):
    plan=data.ordinary.original.previous.signed([str(a.request),a.request_sha])
    cases=plan['cases']
    all_fields=[k for case in cases.values() for k in case['fields']]
    wanted=set(a.field or ([a.original] if a.original else all_fields))
    data.require(len(all_fields)==len(set(all_fields)) and wanted and wanted.issubset(all_fields) and
                 (not a.original or wanted=={a.original}), 'Different registered material field')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    archives={}
    rows={}
    errors={}
    for group,case in cases.items():
        if wanted.intersection(case['fields']):
            archives[group]=case['archive']
            try:
                read(a,group,case,wanted,rows)
            except Exception as exc:
                errors[group]=dict(type=type(exc).__name__,message=str(exc))
    registry=dict(archives=archives,fields=rows,comparison_columns=data.COLUMNS,reader_errors=errors,
                  new_source_integrations=0,new_equilibria=0)
    (a.out/'measured_material_response_at_the_296_controls.json').write_text(
        json.dumps(registry,separators=(',',':'),allow_nan=False)+'\n')
    if errors:
        raise RuntimeError('Numerical document not fully received: '+', '.join(errors))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','request'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    cli.add_argument('--field',action='append')
    cli.add_argument('--original')
    main(cli.parse_args())

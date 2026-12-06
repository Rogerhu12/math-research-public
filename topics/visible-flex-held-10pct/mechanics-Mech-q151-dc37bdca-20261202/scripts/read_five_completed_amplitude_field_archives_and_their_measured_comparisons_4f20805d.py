"""Read the completed small material-field archives and retain the measured fields and comparison tables."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_ordinary_contact_and_fold_results_from_three_completed_archives_4f20805d as ordinary


require=ordinary.original.require
VALUES=('total_J','energy_J','membrane_J','bending_J','quadrature_mid_abs',
        'quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs','min_area_ratio',
        'C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm',
        'projected_inf','projected_l2','prior_3001_inf','added_inf','qualified')
COMPARISONS=('between_two_integrations','original_2985_to_3045','G3_to_G5',
             'original_2985_to_3009','actual_3009_to_actual_3045')
COLUMNS=('first','second','relative_to_second','passes_2pct')


def selected(value,keys):
    return {key:value[key] for key in keys if key in value}


def comparison(row):
    if not isinstance(row,dict):
        return row
    if all(key in row for key in COLUMNS):
        return [row[key] for key in COLUMNS]
    return {key:comparison(value) for key,value in row.items()}


def observation(source):
    row=selected(source,VALUES)
    proof=source.get('current_force_provenance')
    if proof is not None:
        row['current_force_provenance']=selected(proof,('member','sha256','gradient_sha256',
            'original_field','gradient_3045_sha256','completed_blocks','shared_source_member','coverage'))
    return row


def response(doc):
    result=selected(doc,('h_mm','degree','target_C_mm','physical_coefficients','measured_fixed_directions',
            'contract','actual_field','source_stationarity','source_stationarity_on_resolved_section',
            'full_3037_source_stationarity','original_field_reused','correction_iterations'))
    result['measured_sources']={tag:observation(obs) for tag,obs in doc['measured_sources'].items()}
    result['comparisons']={key:comparison(doc[key]) for key in COMPARISONS if key in doc}
    return result


def current(doc):
    row=selected(doc,('stage','stationary','qualified','index','degree','h_mm','target_C_mm','contract',
            'curve_contract','original_field','original_x','source','current_source','current','current_member',
            'field_member','progress_member','response_member','original_response','source_cursors','source_states',
            'signed_current_source_members','saved_source_cursors','current_sources','latest_sources','original_stops'))
    if isinstance(row.get('current'),dict):
        row['current']={k:v for k,v in row['current'].items() if k!='last_accepted_history'}
    return row


def read_case(a,case,registration):
    archive=registration['archive']
    required=registration['required']
    require(0<archive['archive_bytes']<100000 and required,'Different completed small material archive')
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        target=Path(tmp)/'original.zip'
        ordinary.original.source.archive.archive_download(archive,target)
        require(target.stat().st_size==archive['archive_bytes'] and sha256(target.read_bytes()).hexdigest()==archive['archive_sha256'],
                'Different completed material reader archive')
        with ZipFile(target) as z:
            names=set(z.namelist())
            require(len(names)==len(z.infolist()),'Duplicate material archive member')
            members={}
            def read(name):
                parts=Path(name)
                require(name in names and not parts.is_absolute() and '..' not in parts.parts and
                        parts.as_posix()==name and parts.suffix=='.json' and 0<z.getinfo(name).file_size<100000,
                        'Different ordinary material member '+name)
                raw=z.read(name)
                members[name]=dict(bytes=len(raw),sha256=sha256(raw).hexdigest())
                doc=json.loads(raw)
                require(isinstance(doc,dict),'Different material document '+name)
                return doc
            rows={}
            for field,spec in required.items():
                doc=read(spec['document'])
                if spec['kind']=='free':
                    rows[field]=selected(doc,('original_stage','original_report_sha256','control','h_mm','degree','dimensions',
                        'fixed_S_allowed','contract','G3_field','G3','G5_even_correction','stops','latest_field_x',
                        'same_field_sources','source_stationarity','measured_field','source_observations'))
                    for key in ('G3_to_G5_even','G5_even_to_G5_256','old_to_new_G5_even_same_rule',
                                'old_to_new_G5_256_with_equator_and_ring_traces'):
                        if key in doc:rows[field][key]=comparison(doc[key])
                    continue
                if spec.get('control_key'):
                    doc=doc['controls'][spec['control_key']]
                row=current(doc)
                rows[field]=row
                if spec['kind']=='middle':
                    originals=doc.get('actual_summary') or doc.get('summary') or {}
                    for key in ('current','current_source','actual_field','stationary'):
                        if key not in row and key in originals:row[key]=originals[key]
                    if 'previously_accepted_3045_field' in doc:
                        row['previously_accepted_3045_field']=doc['previously_accepted_3045_field']
                    if 'response_field' in doc:row['response_field']=doc['response_field']
                    if 'measured_sources' in doc:
                        row['measured_sources']={tag:observation(obs) for tag,obs in doc['measured_sources'].items()}
                    row['comparisons']={key:comparison(doc[key]) for key in COMPARISONS if key in doc}
                    continue
                file=spec['response']
                if file in names:
                    detail=read(file)
                    owner=doc.get('original_response') or doc.get('response')
                    if isinstance(owner,dict) and 'sha256' in owner:
                        require(owner['sha256']==members[file]['sha256'],'Different signed response '+file)
                    row['material_response']=response(detail)
                    if 'current' in row and row['current'] is not None:
                        x=row['current'].get('x_sha256') or row['current'].get('x')
                        require(x==detail['actual_field']['x_sha256'],'Different final equilibrium field '+field)
                else:
                    require(not doc.get('qualified',False) and not doc.get('stationary',False),
                            'A qualified field is missing its material response '+field)
            return dict(official_archive=archive,rows=rows,signed_scientific_members=members,
                        comparison_columns=COLUMNS,new_source_integrations=0,new_equilibria=0)


def main(a):
    plan=ordinary.original.previous.signed([str(a.plan),a.plan_sha256])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    failed={}
    for key,case in plan['cases'].items():
        try:
            result=read_case(a,key,case)
            # Write each field independently with its original numerical-member references.
            for field,row in result.pop('rows').items():
                data=dict(result,field=field,result=row)
                b=(json.dumps(data,separators=(',',':'),allow_nan=False)+'\n').encode()
                require(len(b)<100000,'Single material field too large '+field)
                (a.out/(field+'.json')).write_bytes(b)
        except Exception as exc:
            failed[key]=dict(type=type(exc).__name__,message=str(exc))
    if failed:
        (a.out/'unread_material_members.json').write_text(json.dumps(failed)+'\n')
        raise RuntimeError('Unread material archives: '+', '.join(failed))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())

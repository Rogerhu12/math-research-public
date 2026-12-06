"""Publish the original summary and material response for one projected 3009-coordinate field."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import publish_original_small_numerical_documents_from_completed_298_readers_4f20805d as ordinary


def run(a):
    registered = ordinary.original.previous.signed
    p = registered([str(a.plan),a.plan_sha256])
    execution = registered(p['physical_plan'])
    if 'original_projection_plan' in p:
        ordinary.require(execution['original_request'] == p['original_projection_plan']
                         and execution['degree'] == p['control']['degree'],
                         'Different physical equator replay or projected control')
        physical = registered(execution['original_request'])
    else:
        physical = execution
    job = registered(p['physical_job'])
    arc = p['archive']
    require = ordinary.require
    require(physical['field'] == p['selected_field'] and job['script'] == Path(p['physical_worker'][0]).name
            and ordinary.digest((Path(__file__).resolve().parents[1]/p['physical_worker'][0]).read_bytes()) == p['physical_worker'][1]
            and p['physical_plan'][0] in job['args'] and p['physical_plan'][1] in job['args']
            and arc['archive_name'] == 'q151-extension-'+str(arc['run_id'])+'-1-'+job['name'],
            'Different original fixed-section producer or archive')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path = Path(tmp)/'original.zip'
        ordinary.original.source.archive.archive_download(arc,path)
        with ZipFile(path) as z:
            names = z.namelist()
            require(len(names)==len(set(names)), 'Duplicate material member')
            _,ident = ordinary.document(z,'intermediate_identity.json')
            main = 'actual_projected_middle_material_response.json'
            raw,summary = ordinary.document(z,main)
            control = ident['control']
            require(ident['plan'] == p['physical_plan'][1] and control == summary['control'] == p['control']
                    and control['displacement_coordinates'] == 3045 and summary['physical_coordinates'] == 3009
                    and summary['allowed_directions'] == 3001 and ident['natural_H0'] == summary['natural_H0']
                    and ident['measured_fine'] == physical['fine_field'] == summary['fine_field']
                    and ident['fine_contract'] == physical['fine_contract']
                    and ident['projected_x'] == summary['projection']['projected_x']
                    and summary['projection']['fine_x'] == physical['fine_field']['x_sha256']
                    and summary['original_fine']['archive'] == physical['physical_archive'],
                    'Different original high field, projection or physical section')
            i = control['control_index']
            member = 'fields/i%02d/material_midpoint_responses.json' % i
            if member in names:
                field_raw,field = ordinary.document(z,member)
                require(summary['material_response']==dict(member=member,sha256=ordinary.digest(field_raw))
                        and summary['stationary'] == field['source_stationarity']
                        and summary['actual_field'] == field['actual_field']
                        and field['target_C_mm'] == summary['target']['target_mm']
                        and field['degree'] == control['degree']
                        and (field['physical_coefficients'],field['measured_fixed_directions']) == (3009,3001),
                        'Different original intermediate field')
                if summary['stationary']:
                    require(summary['G3_to_G5'] == field['between_two_integrations']
                            and set(summary['actual_3009_to_actual_3045']) == {'G3','G5'}
                            and all(field['measured_sources'][tag]['qualified'] for tag in ('G3','G5')),
                            'Different original stationary source or space comparison')
                ordinary.save(a.out/member,field_raw)
            else:
                require(not summary['stationary'] and 'material_response' not in summary,
                        'Missing registered material response')
            ordinary.save(a.out/main,raw)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','out','grid-dir'):
        cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())

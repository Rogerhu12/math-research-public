"""Read the two actual H010/90 intermediate fields and their original accepted fine neighbors."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H010_fixed60_full_and_fourth_controls_in_the_measured_intermediate_material_space_4f20805d as previous
import amplitude_H010_fixed_peak_fields_from_measured_gradients_with_longer_krylov_search_4f20805d as search

archive,check=previous.archive,previous.check


def main(a):
    a.base=archive.original.BASE
    p=archive.original.registered([str(a.request),a.request_sha])
    physical=archive.original.registered(p['physical_plan'])
    job=archive.original.registered(p['physical_job'])
    source=archive.curve.inputs.document(a,physical['measured'])
    old=archive.curve.inputs.document(a,source['original_control_index'])
    rules={k:archive.curve.inputs.document(a,v) for k,v in physical['banks'].items()}
    check(archive.curve.radial.sha(Path(previous.__file__))==p['original_reader'][1]
          and archive.curve.radial.sha(a.base/p['worker'][0])==p['worker'][1]
          and job['script']==Path(p['worker'][0]).name and p['physical_plan'][1] in job['args']
          and p['archive']['archive_name'].endswith('-1-'+job['name'])
          and physical['controls']==[0,4] and source['selected_priority']==[3,4,0]
          and source['original_bank']==old['selected_controls']==[0,2,3,4,5,24]
          and set(source['stationary_controls'])=={0,4} and source['contract']==old['contract']
          and source['physical_archive']==physical['archive'], 'Different original actual selection or material frame')
    for tag,limit in [('G3',328),('G5',556)]:
        proof=rules[tag]
        expected=source['source_banks'][tag]
        check(proof['completed']==proof['total']==limit and
              all(proof[k]==expected[k] for k in ('member','bytes','sha256','contract')) and
              set(proof['fields'])=={'0','2','3','4','5','24'},'Different original material bank')
    collect=search.translate(previous.collect,[
        ("fine['degree'] == 60","fine['degree'] == 90"),
        ("fine['actual_field'] == physical['fields'][key]['fine']", "fine['actual_field'] == case['fine_field']"),
        ('{0:82,4:24}[i]', '{0:87,4:82}[i]'),
        ('degree=60, h_mm=.1','degree=90, h_mm=.1'),
        ('== (60,.1)','== (90,.1)'),
        ('dict(degree=60,target_mm=', 'dict(degree=90,target_mm='),
        ('H010_fixed60_two_intermediate_material_responses.json','H010_fixed90_two_intermediate_material_responses.json'),
        ("v['degree']==60", "v['degree']==90"),
    ])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'numerical.zip'
        archive.original.archived.archive_download(p['archive'],path)
        with ZipFile(path) as z:
            for i in physical['controls']:
                key=str(i)
                ref=physical['fine'][key]
                fine=archive.curve.inputs.document(a,ref)
                high=fine['actual_field']; known=source['controls'][key]['current']
                x=old['control_files'][key]['original_x']
                check(high['x_sha256']==known['x'] and high['g_sha256']==known['g'] and high['sha256']==known['member']['sha256']
                      and high['iteration']==known['iteration'] and fine['original_2985_parent']['x_sha256']==x
                      and all(rules[tag]['fields'][key]['original_x']==x for tag in rules)
                      and fine['source_stationarity'] and source['controls'][key]['qualified'],'Different 3045 endpoint')
                case=dict(p,physical_job=job,index=i,accepted_fine=ref,fine_field=high,original_x=x,
                          original_full_gradients={tag:rule['fields'][key]['full_g'] for tag,rule in rules.items()},
                          natural_H0=old['natural_reference'])
                result=collect(a,case,z)
                archive.curve.save_summary(a.out/('H010_fixed90_i%02d_actual_3009_and_3045.json'%i),result)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','request'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    main(parser.parse_args())

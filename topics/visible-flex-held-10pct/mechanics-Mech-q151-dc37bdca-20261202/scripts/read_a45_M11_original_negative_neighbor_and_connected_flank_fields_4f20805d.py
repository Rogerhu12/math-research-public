"""Read the actual local minimum and reached flank fields in the 45-degree M11 thinner wall archive."""
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

import read_a90_M11_actual_thinner_neighbor_wall_and_conditional_flanks_4f20805d as previous

wall,require=previous.wall,previous.wall.require


def read(z,p,original,center,observation,thick):
    names=set(z.namelist())
    require(len(names)==len(z.namelist()),'Repeated thinner wall source member')
    if 'measured_wall_side.json' not in names:
        result=dict(status='wall_report_not_written',measured_minimum=None,flanks={},
                    original_physical_cursors=previous.cursors(z))
        for n in ('identity.json','incomplete.json'):
            if n in names:result[n]=json.loads(z.read(n))
        return result
    c=observation['centers']['G5']
    reg=next(q for q in wall.registered(original['archive_registration'])['cases'] if q['degree']==45)
    require(c['npz_sha256']==center['center']['G5']['state']==thick['parent']==original['parent_state_sha256']
            and observation['centers']['G3']['npz_sha256']==c['parent'][0] and c['source_blocks']==556 and
            c['fixed_section_D_sha256']==thick['source']['fixed_section'] and c['radial_lift_sha256']==thick['source']['radial_lift']
            and observation['contract']==center['contract'] and reg==thick['parent_source']
            and observation['archive']['archive_sha256']==reg['archive_sha256'],'Different original fold or reference')
    original_state=previous.m11_state_reader()
    measure=FunctionType(wall.measure.__code__,dict(wall.measure.__globals__,state=original_state),wall.measure.__name__)
    text=inspect.getsource(wall.read)
    a,b="    identity=document('identity.json')","    parent=first"
    require(text.count(a)==text.count(b)==1,'Changed measured source traversal')
    head="""    identity=document('identity.json')
    raw=document('measured_wall_side.json')
    first=(c['npz_sha256'],c['x_sha256'],c['C_mm'],c['h_mm'])
    h,ratio=original['target_h_mm'],original['relative_wall']
    actual=raw['original_reference_and_seed']
    baseline=thick['original_reference_and_seed']
    src=raw['source']
    require(identity['request_sha256']==p['producer_request'][1] and src['study']==identity['contract']==raw['contract'] and
            raw['parent_source']==reg and raw['parent']==first[0] and raw['measured_fold_source']==original['measured_fold'] and
            raw['parent_source_linear_h_envelope_mm']==observation['local_source_linear_h_envelope_mm'] and
            raw['local_fold_h_mm']==first[3]==center['local_fold_h_mm'] and raw['target_h_mm']==h==ratio*first[3] and
            raw['relative_wall']==ratio==.99 and raw['side']==original['side']=='thinner' and src['physical_h_mm']==h and
            raw['finite_space_registration']==actual['reference_sha256']==baseline['reference_sha256'] and
            actual['original_center_full_section_sha256']==c['source']==baseline['original_center_full_section_sha256']
            and actual['source_tangent']['H_sha256']==baseline['source_tangent']['H_sha256'] and
            not actual['source_H_reassembled'] and not actual['source_tangent']['original_full_tangent_reassembled'] and
            src['K']==65 and src['M']==11 and src['angle_deg']==45 and src['source']==thick['source']['source'] and
            src['fixed_section']==c['fixed_section_D_sha256'] and src['radial_lift']==c['radial_lift_sha256'],
            'Different original 45-degree source, physical coordinates or local fold state')
    setup=dict(contract=identity['contract'],h_mm=h,degree=45,old_native_columns=4500,added_columns=24,
               fixed_section_dimension=4516,source=src['source'],D=src['fixed_section'],L=src['radial_lift'])
"""
    text=text[:text.index(a)]+head+text[text.index(b):]
    for before,after in [
        ('controls=dict(degree=90,physical_columns=3744,fixed_C_and_S_directions=3736',
         'controls=dict(degree=45,physical_columns=4524,fixed_C_and_S_directions=4516'),
        ("original_eight_row_projector_error=replay['old_to_current_projector_error']",
         "original_D_sha256=setup['D'],original_L_sha256=setup['L'],original_H_sha256=actual['source_tangent']['H_sha256']"),
        ("if flank['measured_reaction_sign']==1 and flank['measured_slope_sign']==sign:",
         "if flank['measured_reaction_sign']==1 and flank['measured_slope_sign']==sign and side in raw.get('positive_flanks',{}):")]:
        require(text.count(before)==1,'Changed original conditional wall observation')
        text=text.replace(before,after)
    env=dict(wall.read.__globals__,c=c,measure=measure,reg=reg,observation=observation,thick=thick)
    exec(compile(text,wall.__file__+'::actual_45_M11_wall','exec'),env)
    result=env['read'](z,p,original,center,wall.observation_reader(p))
    result['original_physical_cursors']=previous.cursors(z)
    return result


def run(a,p):
    for name,sha in p['operators'].items():wall.archived.original(wall.BASE/name,sha)
    original=wall.registered(p['producer_request'])
    job=wall.registered(p['producer_job'])
    require(job['script']==p['producer_script'] and job['name']==p['case'] and
            job['args'][job['args'].index('--request-sha')+1]==p['producer_request'][1] and
            original['relative_wall']==.99,'Different original thinner side execution')
    center=wall.registered(original['measured_fold'])['alpha45']
    observation=wall.registered(original['observed_original'])
    thick=previous.original_record(p['thicker_report'])
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        archive=Path(tmp)/'original.zip'
        wall.archived.archive_download(p,archive)
        with ZipFile(archive) as z:
            result=read(z,p,original,center,observation,thick)
    wall.archived.save(a.out/'a45_M11_thinner_minimum_and_measured_flanks.json',result)
    print(json.dumps(dict(status=result['status'],flanks=list(result['flanks'])),allow_nan=False),flush=True)
    return result


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True);parser.add_argument('--sha256',required=True)
    parser.add_argument('--out',type=Path,required=True);parser.add_argument('--grid-dir',type=Path,required=True)
    a=parser.parse_args()
    run(a,wall.registered([a.registration,a.sha256]))

"""Recover the 60 degree M9 thinner wall and both conditional flanks from their signed archive."""
import argparse
from io import BytesIO
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import receive_a90_actual_positive_neighbor_wall_archive_4f20805d as original


def documents(z):
    inventory={}
    progress={}
    for name in sorted(z.namelist()):
        if not name.startswith('points/') or not name.endswith(('/progress.json','/full_section/index.json',
                '/fixed_wall_k_C/index.json','/physical_stop.json')):
            continue
        raw=z.read(name)
        value=json.loads(raw)
        cols=('status','h_mm','C_mm','x_sha256','checkpoint_sha256','completed','total','phase','order',
              'contract_sha256','contract','reason','parent')
        progress[name]=dict(bytes=len(raw),sha256=original.digest(raw),**{k:value[k] for k in cols if k in value})
    for name in ('identity.json','actual_60_affine_center_coordinate_replay.json','registered_chord_field.json',
                 'measured_wall_side.json','incomplete.json'):
        if name in z.namelist():
            raw=z.read(name)
            inventory[name]=dict(bytes=len(raw),sha256=original.digest(raw))
    return inventory,progress


def collect(z,p,plan,center,formal):
    require=original.require
    files,progress=documents(z)
    identity=json.loads(z.read('identity.json'))
    require(identity['request_sha256']==p['producer_request'][1] and len(set(z.namelist()))==len(z.namelist()),
            'Different original thin wall request')
    c=center['centers']['G5']
    require(formal['a60']['by_rule']==center['centers'] and c['npz_sha256']==plan['parent_state_sha256'] and
            formal['a60']['original_affine_chord']==center['fixed_chord_coordinate']==plan['affine_chord'] and
            center['degree']==60 and center['physical_coordinates']==3745 and center['fixed_section_dimension']==3736 and
            c['source_blocks']==556 and c['parent'][0]==center['centers']['G3']['npz_sha256'] and
            plan['target_h_mm']==.99*c['h_mm'] and plan['relative_wall']==.99 and plan['side']=='thinner',
            'Different measured 60 degree center or thinner wall')
    if 'measured_wall_side.json' not in files:
        return dict(status='original wall report unavailable',actual_source_progress=progress,original_documents=files,
                    original_center=c,measured_minimum=None,flanks={},
                    original_stop=json.loads(z.read('incomplete.json')) if 'incomplete.json' in files else None)
    raw=json.loads(z.read('measured_wall_side.json'))
    replay=json.loads(z.read('actual_60_affine_center_coordinate_replay.json'))
    chord=json.loads(z.read('registered_chord_field.json'))
    witnessed=replay['original_field']['physical_witness']
    require(chord['old_section_reference_h_mm']==.028 and chord['state']['chord_coordinate']==raw['fixed_original_chord']
            ==replay['raw_chord_offset']==plan['affine_chord'] and raw['original_reference_and_seed']==replay and
            raw['parent_source']==center['producer'] and replay['original_D']==c['fixed_section_D_sha256'] and
            replay['original_L']==c['radial_lift_sha256'] and witnessed['x_sha256']==c['x_sha256'] and
            replay['source_tangent']['H_sha256']==replay['original_tangent']['H_sha256'] and
            replay['new_source_integrals_at_center']==0 and not replay['source_tangent']['original_full_tangent_reassembled'],
            'Changed original .028 natural, affine field or complete 556-block tangent')

    def state(archive,row,order,observation,setup,prior):
        result=original.state(archive,row,order,observation,setup,prior)
        with np.load(BytesIO(archive.read(row['state'])),allow_pickle=False) as actual:
            require(actual['x'].shape==(3745,) and actual['x'][-1]==plan['affine_chord'],
                    'Changed original last coordinate at a measured section')
        return result

    src=inspect.getsource(original.read)
    first="    replay=document('own_center_coordinate_replay.json')"
    last="    c=center['centers']['G5']"
    require(src.count(first)==1 and src.count(last)==1,'Different original wall observation/center linkage')
    src=src[:src.index(first)]+"    replay=document('actual_60_affine_center_coordinate_replay.json')\n"+src[src.index(last):]
    for old,new,hits in (
        ("raw['parent']==replay['actual_parent']==original['parent_state_sha256']",
         "raw['parent']==original['parent_state_sha256']",1),
        ("raw['source']['angle_deg']==90","raw['source']['angle_deg']==60",1),
        ('degree=90','degree=60',2),('old_native_columns=3720','old_native_columns=3721',1),
        ('physical_columns=3744','physical_columns=3745',1),
        ("original_eight_row_projector_error=replay['old_to_current_projector_error']",
         "original_affine_row_projector_error=replay['original_field']['row_projector_difference']",1),
        ("if flank['measured_reaction_sign']==1 and flank['measured_slope_sign']==sign:",
         "if flank['measured_reaction_sign']==1 and flank['measured_slope_sign']==sign and side in raw.get('positive_flanks',{}):",1)):
        require(src.count(old)==hits,'Changed signed section or conditional flank reader at '+old)
        src=src.replace(old,new)
    scope=dict(original.measure.__globals__,state=state)
    exec(compile(inspect.getsource(original.measure),original.__file__+'::affine_state','exec'),scope)
    scope=dict(original.read.__globals__,measure=scope['measure'])
    exec(compile(src,original.__file__+'::measured_thin_60','exec'),scope)
    result=scope['read'](z,p,plan,center,original.observation_reader(p))
    result.update(original_documents=files,actual_source_progress=progress,affine_center_replay=replay,
        original_chord=plan['affine_chord'],natural_reference_h_mm=.028,
        remaining_or_measured_flank_steps={k:[dict(status=s.get('status'),accepted=s.get('continuation_accepted'),
          C_mm=s.get('measurement',{}).get('C_mm'),parent=s.get('local_continuation',{}).get('parent_checkpoint'))
          for s in v] for k,v in raw['flank_steps'].items()})
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    p=original.registered([a.registration,a.sha256])
    for name,signature in p['operators'].items():original.archived.original(original.BASE/name,signature)
    plan,job=(original.registered(p[k]) for k in ('producer_request','producer_job'))
    original.require(job['name']==p['case'] and job['script']==p['producer_script'] and
                     p['producer_request'][1]==job['args'][job['args'].index('--request-sha')+1],
                     'Different actual 60 degree thinner wall execution')
    center=original.registered(plan['source_read'])
    formal=original.registered(plan['measured_fold'])
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'original.zip'
        original.archived.archive_download(p,path)
        with ZipFile(path) as archive:result=collect(archive,p,plan,center,formal)
    result['actual_archive']={k:p[k] for k in ('run_id','job_id','archive_id','archive_bytes','archive_sha256','source_commit')}
    original.archived.save(a.out/'actual_60_degree_M9_thinner_wall_and_conditional_flanks.json',result)


if __name__=='__main__':
    main()

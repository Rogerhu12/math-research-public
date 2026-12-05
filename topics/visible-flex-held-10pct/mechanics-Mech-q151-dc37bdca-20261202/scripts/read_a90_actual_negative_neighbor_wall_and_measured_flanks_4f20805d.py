"""Recover the original thinner-wall 90-degree continuation from its registered archive."""
import argparse
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a90_actual_positive_neighbor_wall_archive_4f20805d as physical

require=physical.require


def with_literal_frame(z,p,plan,center,compare):
    # This earlier producer required bit-identical D and L and did not write the later frame-replay document.
    body=inspect.getsource(physical.read)
    before="""    replay=document('own_center_coordinate_replay.json')
    require(identity['request_sha256']==p['producer_request'][1] and all(replay['identities'].values()) and
            replay['archived_row_rank']==replay['recovered_row_rank']==8 and replay['same_full_cartesian_H'],
            'Different source request or center tangent')"""
    after="""    require(identity['request_sha256']==p['producer_request'][1],'Different original wall request')"""
    substitutions=[(before,after),
        ("raw['parent']==replay['actual_parent']==original['parent_state_sha256']",
         "raw['parent']==original['parent_state_sha256']"),
        ("replay['current_D']","c['fixed_section_D_sha256']"),
        ("replay['current_L']","c['radial_lift_sha256']"),
        ("original_eight_row_projector_error=replay['old_to_current_projector_error']",
         "original_D_and_L_sha256=[c['fixed_section_D_sha256'],c['radial_lift_sha256']]")]
    for old,new in substitutions:
        expected=2 if old in ("replay['current_D']","replay['current_L']") else 1
        require(body.count(old)==expected,'Changed source-only wall reader at '+old)
        body=body.replace(old,new)
    scope=dict(physical.read.__globals__)
    exec(compile(body,physical.__file__+'::literal_original_controls','exec'),scope)
    record=scope['read'](z,p,plan,center,compare)
    wall=json.loads(z.read('measured_wall_side.json'))
    frame_bytes=z.read('material_registration.json')
    frame=json.loads(frame_bytes)
    source=wall['original_reference_and_seed']['source_tangent']
    c=center['centers']['G5']
    # Mirror the original sensitivity replay against the accepted parent's force and full-tangent observables.
    aliases={'k_N_per_mm':'k_N_per_mm','force_N':'r_N','relaxed_radial_force_N':'relaxed_r_N',
             'projected_inf':'section_g_inf','dr_dh_N_per_mm':'dr_dh_N_per_mm','energy_J':'energy_J'}
    for name,alias in aliases.items():
        reference=c[alias]
        tol=1.e-9 if name in ('k_N_per_mm','force_N','relaxed_radial_force_N','projected_inf') else max(1.e-18,1.e-7*abs(reference))
        require(abs(source['replay'][name]-reference)<=tol,'Different original center response: '+name)
    require(all(len(source[n])==64 for n in ('H_sha256','radial_tangent_sha256','wall_tangent_sha256'))
            and source['original_full_tangent_reassembled'] is False and
            wall['finite_space_registration']==frame['reference_sha256'] and frame['natural_h_mm']==.024 and
            wall['relative_wall']==.99 and wall['side']=='thinner','Different original center or physical wall')
    record['original_H_sha256']=source['H_sha256']
    record['center_G5_full_section_index_sha256']=c['source']
    record['original_documents']['material_registration.json']=dict(bytes=len(frame_bytes),sha256=physical.digest(frame_bytes))
    record['original_reference_sha256']=wall['finite_space_registration']
    record['latest_physical_states']={}
    for name in z.namelist():
        if not name.startswith('points/') or not name.endswith(('/progress.json','/states/blocks/full_section/index.json')):
            continue
        body=z.read(name)
        doc=json.loads(body)
        fields=('completed','total','contract_sha256','status','order','h_mm','C_mm','x_sha256','checkpoint_sha256','parent')
        record['latest_physical_states'][name]=dict(bytes=len(body),sha256=physical.digest(body),
                                                    **{k:doc[k] for k in fields if k in doc})
    return record


def main():
    q=argparse.ArgumentParser(description=__doc__)
    q.add_argument('--grid-dir',required=True,type=Path)
    q.add_argument('--out',required=True,type=Path)
    q.add_argument('--registration',required=True)
    q.add_argument('--sha256',required=True)
    a=q.parse_args()
    p=physical.registered([a.registration,a.sha256])
    require(all(physical.digest((physical.BASE/n).read_bytes())==v for n,v in p['operators'].items()),
            'Changed registered original wall or source reader')
    plan=physical.registered(p['producer_request'])
    job=physical.registered(p['producer_job'])
    require(job['name']==p['case'] and job['script']==p['producer_script'] and
            job['args'][job['args'].index('--request-sha')+1]==p['producer_request'][1]
            and plan['side']=='thinner' and plan['relative_wall']==.99,'Different original thinner-side job')
    center=physical.registered(plan['measured_fold'])
    comparison=physical.observation_reader(p)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/'original.zip'
        physical.archived.archive_download(p,path)
        with ZipFile(path) as z:
            result=with_literal_frame(z,p,plan,center,comparison)
    physical.archived.save(a.out/'actual_90_degree_thinner_wall_and_conditional_flanks.json',result)
    print(json.dumps(dict(status=result['status'],minimum=result['measured_minimum'],flanks=list(result['flanks'])),
                     separators=(',',':'),allow_nan=False),flush=True)


if __name__=='__main__':
    main()

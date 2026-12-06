"""Continue the two neighboring walls from the measured 60-degree affine fold."""
from copy import copy
import inspect
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
import fold_a60_actual_six_G3_centers_and_seventh_192_source_continuation_4f20805d as tracked
import fold_a90_measured_neighbor_wall_sides_4f20805d as side

physical, center, branch, radial, require = tracked.physical, tracked.center, tracked.branch, tracked.radial, tracked.require
read = tracked.registered


def frame(a,p,tmp):
    original=read(a,p['center_request'])
    require(all(radial.sha(a.base/n)==v for n,v in original['operators'].items()),'Different 60 degree section operators')
    setup,info=tracked.frame(a,original,tmp)
    require(info['old_reference_h_mm']==.028 and info['preserved_chord_coordinate']==p['affine_chord'] and
            setup[4].shape==(3745,3736) and not np.any(setup[4][-1]) and not np.any(setup[3][-1]),
            'Different 60 degree wall field or fixed chord')
    return setup,dict(info,reference_sha256=radial.digest(setup[0]._reference))


def recover(a,p,tmp,setup):
    formal=read(a,p['measured_fold'])['a60']
    actual=read(a,p['source_read'])
    original=read(a,p['producer_registration'])
    cur=actual['centers']['G5']
    require(formal['by_rule']==actual['centers'] and formal['original_signed_source']==actual['actual_archive'] and
            actual['actual_archive']=={k:original[k] for k in actual['actual_archive']} and
            formal['original_affine_chord']==a.chord_coordinate and formal['fixed_CS']==setup[4].shape[1] and
            formal['h_mm']==cur['h_mm'] and cur['npz_sha256']==p['parent_state_sha256'] and
            cur['parent'][0]==actual['centers']['G3']['npz_sha256'] and cur['minimum_fixed_section_resolved'] and
            cur['physical_rank']['fold_rank_resolved'] and cur['dk_dC_N_per_mm2']>0,'Different affine fold or parent')
    archive=tmp/'actual_affine_fold.zip'
    tracked.archive.archive_download(original,archive)
    folder=tmp/'actual_60_G5_center'
    state_member=Path(cur['state'])
    index_member=state_member.parent/'blocks/full_section/index.json'
    with ZipFile(archive) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Duplicate original section members')
        def extract(member,sha):
            name=Path(member)
            require(not name.is_absolute() and '..' not in name.parts,'Invalid archive member')
            raw=z.read(name.as_posix())
            require(tracked.archive.digest(raw)==sha,'Different archived '+name.as_posix())
            path=folder/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(raw)
            return path
        report=json.loads(extract('connected_fold.json',actual['actual_report']['sha256']).read_bytes())
        ident=json.loads(z.read('identity.json'))
        source=report['measured_centers']['G5']
        require(ident['contract']==report['contract']==actual['archive_contract'] and
                ident['request_sha256']==p['center_request'][1] and source['state']==cur['state'] and
                all(source[k]==cur[k] for k in ('npz_sha256','x_sha256','h_mm','C_mm','k_N_per_mm','dr_dh_N_per_mm')),
                'Different source fold document or state')
        extract(state_member,cur['npz_sha256'])
        index=extract(index_member,cur['source'])
        head=json.loads(index.read_bytes())
        require(head['phase']=='full_section' and head['completed']==head['total']==cur['source_blocks']==556,
                'Incomplete original Cartesian tangent')
        for group in head['members'].values():
            for part in group:
                name=part['file']
                require(name==part['sha256']+'.npz' and Path(name).name==name,'Invalid Cartesian shard')
                if not (index.parent/name).exists():
                    extract(index_member.parent/name,part['sha256'])
    archive.unlink()
    current=copy(a)
    current.out=folder
    h=cur['h_mm']
    with physical.at_wall(a,setup[0],h,actual['archive_contract']):
        state,witness=tracked.field(current,cur['state'],cur['npz_sha256'],setup)
        m=state['m']
        center.fold.trusted_parent(m)
        require(m['profile_contract']==actual['archive_contract'] and m['status']=='solved' and
                m['x_sha256']==cur['x_sha256'] and m['h_mm']==h and m['C_mm']==cur['C_mm'] and m['order']==5 and
                m['parent']['state_sha256']==cur['parent'][0] and m['fixed_section_D_sha256']==cur['fixed_section_D_sha256'] and
                m['one_mm_radial_lift_sha256']==cur['radial_lift_sha256'],'Different archived state, affine frame or predecessor')
        w,vh,proof=center.responses(index,state,setup)
    original_tangent=source['full_tangent']
    require(proof['H_sha256']==original_tangent['H_sha256'] and w[-1]==vh[-1]==0. and
            all(abs(proof['replay'][key]-original_tangent['replay'][key])<=1.e-9 for key in
                ('force_N','relaxed_radial_force_N','k_N_per_mm','dr_dh_N_per_mm')),
            'Different amplitude or wall responses under the original eight rows and fixed chord')
    state['member']=str(original['run_id'])+'/'+original['archive_name']+'/'+cur['state']
    audit=dict(original_field=witness,source_tangent=proof,original_tangent=original_tangent,
               original_D=m['fixed_section_D_sha256'],current_D=radial.digest(setup[4]),
               original_L=m['one_mm_radial_lift_sha256'],current_L=radial.digest(setup[3][:,0]),
               raw_chord_offset=a.chord_coordinate,new_source_integrals_at_center=0)
    radial.save(a.out/'actual_60_affine_center_coordinate_replay.json',audit)
    return actual,state,(w,vh),audit


def run(a,p,tmp):
    traced=physical.traced
    travel=branch.bound(traced.connected.travel,section=traced.inputs.sections)
    follow=branch.bound(side.travel_to_flank,roots=SimpleNamespace(travel=travel))
    observation=branch.bound(side.observation_at,section=traced.inputs.sections)
    minimum=branch.bound(side.continue_minimum,observation_at=observation)
    actual_center=SimpleNamespace(**dict(vars(center),frame=frame,at_wall=physical.at_wall))
    code=inspect.getsource(side.run)
    changes=[
        ('a.solve_section = branch.bound(roots.make_section_solver,adequate_section_read=center.section_read)()',
         'a.solve_section = actual_solver()'),
        ('K=65, M=9, angle_deg=90, physical_h_mm=target_h','K=65, M=9, angle_deg=60, physical_h_mm=target_h'),
        ('local_fold_h_mm=hf, measured_fold_source=p["measured_fold"], side=side,',
         'local_fold_h_mm=hf, measured_fold_source=p["measured_fold"], side=side, fixed_original_chord=a.chord_coordinate,')]
    for old,new in changes:
        require(code.count(old)==1,'Changed original neighboring-wall solver')
        code=code.replace(old,new)
    env=dict(side.run.__globals__,__file__=__file__,center=actual_center,actual_solver=physical.make_solver,
             recover_center=recover,continue_minimum=minimum,travel_to_flank=follow)
    exec(compile(code,__file__+'::affine_wall','exec'),env)
    return env['run'](a,p,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()

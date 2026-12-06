"""Follow the measured K81 30-degree fold onto its two positive neighboring walls."""
from copy import copy
import inspect
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import fold_a30_K81_three_actual_centers_and_fourth_50_source_4f20805d as tracked
import fold_a45_measured_local_fold_positive_neighbor_walls_4f20805d as method
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

center, branch, radial, require = tracked.center, tracked.branch, tracked.radial, tracked.require
side, measured = method.side, tracked.measured


def frame(a, p, tmp):
    original = measured.inputs.checked(a,p['center_request'])
    require(all(radial.sha(a.base/n)==d for n,d in original['operators'].items()),'Different K81 section source')
    setup = tracked.frame(a,original,tmp)
    registration = json.loads((a.out/'material_registration.json').read_bytes())
    require(registration['reference_sha256']==radial.digest(setup[0]._reference) and
            registration['natural_h_mm']==.05,'Different K81 natural reference')
    return setup,registration


def recover(a, p, tmp, setup):
    signed = measured.inputs.checked(a,p['measured_fold'])
    plan = measured.inputs.checked(a,p['fold_registration'])
    received = next(c for c in signed['cases'] if c['degree']==30)
    archive = next(c for c in plan['cases'] if c['job']==received['job'] and c['run']==received['run'])
    require(received['physical']==4656 and received['fixed']==4648 and received['K']==81 and received['M']==9 and
            received['archive_sha256']==archive['archive_sha256'] and received['archive_id']==archive['archive_id'] and
            received['status']=='two_source_local_fold_candidates' and
            received['by_rule']['G5']['state']==p['parent_state_sha256'],'Different measured K81 fold')
    registration=dict(archive,run_id=archive['run'],job_id=archive['job'])
    registration.pop('sources')
    path=tmp/'actual_center.zip'
    transport.archive_download(registration,path)
    folder=tmp/'original_K81_center'
    folder.mkdir(parents=True,exist_ok=True)
    with ZipFile(path) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Duplicate source member')
        def actual(k):
            record=archive['sources'][k]
            require(record['path'].startswith(archive['root']),'Different original source path')
            name=record['path'][len(archive['root']):]
            data=z.read(name)
            require(len(data)==record['bytes'] and transport.digest(data)==record['sha256'],'Different original '+name)
            return name,data
        def put(name,data):
            member=Path(name)
            require(not member.is_absolute() and '..' not in member.parts,'Different source member')
            dest=folder/member
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(data)
            return dest
        raw=json.loads(actual('report')[1])
        ident=json.loads(actual('identity')[1])
        old_reference=json.loads(actual('material')[1])
        now=json.loads((a.out/'material_registration.json').read_bytes())
        keys=('reference_sha256','natural_h_mm','retained','active_indices','added_physical_labels','natural_source','direct_K81_reference')
        require(all(now[k]==old_reference[k] for k in keys) and raw['contract']==ident['contract'] and
                raw['source_G3_G5_at_same_h_C'] and raw['local_fold_h_mm']==received['local_fold_h_mm'] and
                all(raw['measured_centers'][tag]['npz_sha256']==received['by_rule'][tag]['state'] for tag in ('G3','G5')),
                'Changed natural frame or source center')
        cur=raw['measured_centers']['G5']
        progress=json.loads(actual('G5_progress')[1])
        state_path=cur['state']
        state_sha=cur['npz_sha256']
        state_raw=z.read(state_path)
        require(transport.digest(state_raw)==state_sha==progress['checkpoint_sha256'] and
                cur['physical_rank']['fold_rank_resolved'] and progress['latest_observation']['fixed_section_minimum_resolved'] and
                cur['dk_dC_N_per_mm2']>0 and cur['dr_dh_N_per_mm']!=0,'Different G5 field or local fold rank')
        put(state_path,state_raw)
        index_name,raw_index=actual('G5_H')
        idx=put(index_name,raw_index)
        doc=json.loads(raw_index)
        expected=progress['source_block_coverage']['full_section']
        require(Path(state_path).parent/'blocks/full_section/index.json'==Path(index_name) and
                doc['completed']==doc['total']==expected['completed_blocks']==556 and
                doc['contract_sha256']==expected['contract_sha256'] and radial.sha(idx)==expected['index_sha256']==received['by_rule']['G5']['H_index'],
                'Different original 556-block tangent')
        for group in doc['members'].values():
            for part in group:
                name=part['file']
                require(name==part['sha256']+'.npz' and Path(name).name==name,'Invalid source shard')
                target=idx.parent/name
                if target.exists(): continue
                data=z.read((Path(index_name).parent/name).as_posix())
                require(transport.digest(data)==part['sha256'],'Different original Cartesian source shard')
                target.write_bytes(data)
    path.unlink()
    current=copy(a)
    current.out=folder
    with center.at_wall(a,setup[0],cur['h_mm'],raw['contract']):
        seed,witness=tracked.field(current,state_path,state_sha,setup)
        center.fold.trusted_parent(seed['m'])
        require(seed['m']['profile_contract']==ident['contract'] and seed['m']['status']=='solved' and
                seed['m']['parent']==progress['parent'] and seed['m']['x_sha256']==cur['x_sha256'] and
                seed['m']['C_mm']==cur['C_mm'] and seed['m']['h_mm']==cur['h_mm'],'Different measured parent')
        w,vh,probe=center.responses(idx,seed,setup)
    before=cur['full_tangent']
    require(probe['H_sha256']==before['H_sha256'] and
            all(abs(probe['replay'][k]-before['replay'][k])<=1e-9 for k in
                ('relaxed_radial_force_N','force_N','k_N_per_mm','dr_dh_N_per_mm')),'Original K81 sensitivities changed')
    seed['member']=str(archive['run'])+'/'+archive['archive_name']+'/'+state_path
    proof=dict(original_parent=state_sha,source_full_section=expected,physical_witness=witness,
               original_D=seed['m']['fixed_section_D_sha256'],current_D=radial.digest(setup[4]),
               original_L=seed['m']['one_mm_radial_lift_sha256'],current_L=radial.digest(setup[3][:,0]),
               original_radial_tangent=before['radial_tangent_sha256'],current_radial_tangent=radial.digest(w),
               original_wall_tangent=before['wall_tangent_sha256'],current_wall_tangent=radial.digest(vh),
               source_tangent=probe,center_H_reassembled=False)
    radial.save(a.out/'actual_K81_center_replay.json',proof)
    parent=dict(producer=registration,centers=raw['measured_centers'],
                local_source_linear_h_envelope_mm=raw['local_source_linear_h_envelope_mm'])
    return parent,seed,(w,vh),proof


def run(a,p,tmp):
    factory=branch.bound(side.roots.make_section_solver,section=measured.section,branch=branch)
    travel=branch.bound(side.roots.travel,inputs=measured.inputs,section=measured.section)
    roots=SimpleNamespace(make_section_solver=factory,travel=travel)
    at=branch.bound(side.observation_at,section=measured.section)
    env=dict(side.run.__globals__,__file__=__file__,center=SimpleNamespace(**dict(vars(center),frame=frame)),
             roots=roots,recover_center=recover,continue_minimum=branch.bound(side.continue_minimum,observation_at=at),
             travel_to_flank=branch.bound(side.travel_to_flank,roots=roots))
    code=inspect.getsource(side.run)
    anchor='K=65, M=9, angle_deg=90, physical_h_mm=target_h'
    require(code.count(anchor)==1,'Changed original wall continuation')
    exec(compile(code.replace(anchor,'K=a.K, M=9, angle_deg=a.angle, physical_h_mm=target_h'),
                 __file__+'::K81_neighbor_wall','exec'),env)
    return env['run'](a,p,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()

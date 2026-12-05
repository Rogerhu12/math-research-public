"""Measure stationary fixed-amplitude sections on either side of the 45-degree M9 fold."""
import inspect
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import fold_a45_connected_pair_actual_center_4f20805d as measured
import fold_a90_positive_neighbor_from_full_physical_rows_4f20805d as coordinates

side = coordinates.prior
center, branch, radial, require = measured.center, measured.branch, measured.radial, measured.require


def frame(a, plan, tmp):
    physical = center.physical.verified(a, plan['center_request'])
    require(all(radial.sha(a.base/name) == sha for name, sha in physical['operators'].items()),
            'Different 45-degree coupled center operator')
    setup, registration = measured.source_frame(a, physical, tmp)
    del a.measured_fold_seed
    a.reference_whitening_error = float(registration['complete_natural_whitening_inf'])
    require(a.angle == 45 and registration['natural_h_mm'] == .034 and
            setup[4].shape == (3744, 3736) and 0 <= a.reference_whitening_error < 1e-5,
            'Different 45-degree natural normalization or physical constraints')
    return setup, registration


def recover(a, plan, tmp, setup):
    actual = center.physical.verified(a, plan['measured_fold'])
    registration = actual['producer']
    require(actual['angle_deg'] == 45 and actual['status'] == 'two_source_local_fold_candidates'
            and set(actual['centers']) == {'G3', 'G5'}, 'Different measured 45-degree coupled center')
    cur = actual['centers']['G5']
    require(cur['npz_sha256'] == plan['parent_state_sha256'] and
            cur['h_mm'] == actual['local_fold_h_mm'] and cur['source_blocks'] == 556 and
            cur['physical_rank']['fold_rank_resolved'] and cur['minimum_fixed_section_resolved'] and
            cur['dk_dC_N_per_mm2'] > 0 and cur['dr_dh_N_per_mm'] != 0,
            'A measured stable section and a resolved radial turning point are required')
    model, off, rows, lift, fixed, raw, rules = setup
    state_member = Path(cur['state'])
    require(not state_member.is_absolute() and '..' not in state_member.parts and
            state_member.name == cur['npz_sha256']+'.npz', 'Unexpected measured state member')
    index_member = state_member.parent/'blocks'/'full_section'/'index.json'
    local = tmp/'measured_G5_center'
    archive = tmp/'actual_45_center.zip'
    measured.archive_reader.archive_download(registration, archive)
    with ZipFile(archive) as z:
        require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate source member')
        def original(name):
            data = z.read(name)
            reg = actual['source_files'][name]
            require(len(data) == reg['bytes'] and measured.archive_reader.digest(data) == reg['sha256'],
                    'Different 45-degree source member '+name)
            return data
        # Bind the final physical point, independent rows and original full material accumulator.
        raw_result = json.loads(original('connected_fold.json'))
        old_frame = json.loads(original('material_registration.json'))
        progress = json.loads(original((state_member.parent.parent/'progress.json').as_posix()))
        tangent = raw_result['measured_centers']['G5']['full_tangent']
        require(raw_result['contract'] == actual['contract'] and tangent == cur['full_tangent'] and
                progress['checkpoint_sha256'] == cur['npz_sha256'] and progress['angle_deg'] == 45 and
                raw_result['measured_centers']['G5']['state'] == cur['state'], 'Different physical G5 state')
        src = local/state_member
        src.parent.mkdir(parents=True,exist_ok=True)
        src.write_bytes(z.read(state_member.as_posix()))
        idx = local/index_member
        idx.parent.mkdir(parents=True,exist_ok=True)
        idx.write_bytes(original(index_member.as_posix()))
        doc = json.loads(idx.read_bytes())
        require(doc['completed'] == doc['total'] == 556 and doc['phase'] == 'full_section' and
                radial.sha(idx) == cur['source'], 'Different full physical source tangent')
        for parts in doc['members'].values():
            for part in parts:
                name = part['file']
                require(name == part['sha256']+'.npz' and Path(name).name == name,'Invalid source member')
                target = idx.parent/name
                if not target.exists():
                    target.write_bytes(z.read((index_member.parent/name).as_posix()))
                    require(radial.sha(target) == part['sha256'],'Different source matrix or gradient shard')
    archive.unlink()
    x, meta, evidence = side.cp.load_state(src,cur['npz_sha256'],side.fold.SCHEMA,a.plan_sha)
    side.fold.trusted_parent(meta)
    require(meta['h_mm'] == cur['h_mm'] and meta['C_mm'] == cur['C_mm'] and meta['angle_deg'] == 45 and
            meta['order'] == 5 and meta['reference_seed_h_mm'] == .034, 'Different physical state')
    frame_proof = coordinates.record_frame(a,setup,meta,cur,x,evidence,registration,actual,old_frame,tangent)
    side.fold.wall(model,cur['h_mm'])
    witness = branch.inputs.physical_witness(model,x,dict(m=meta,e=evidence),
                                             model._reference @ side.cp.reference_probes(model.size))
    state = dict(x=x,m=meta,sha=cur['npz_sha256'],member=str(registration['run_id'])+'/'+
                 registration['archive_name']+'/'+cur['state'])
    w,vh,audit = center.responses(idx,state,setup)
    require(audit['H_sha256'] == tangent['H_sha256'],'Different Cartesian Hessian at the measured center')
    frame_proof.update(physical_witness=witness,current_response=audit,
                       original_relaxed_C_direction_sha256=tangent['radial_tangent_sha256'],
                       current_relaxed_C_direction_sha256=radial.digest(w),
                       current_wall_direction_sha256=radial.digest(vh))
    radial.save(a.out/'own_center_coordinate_replay.json',frame_proof)
    return actual,state,(w,vh),dict(original_field=witness,source_tangent=audit,coordinate_replay=frame_proof)


def run(a,plan,tmp):
    # Use the original 45-degree section and literal connected continuation at every new C and h.
    solver = branch.bound(side.roots.make_section_solver,section=measured.section,branch=branch)
    travel = branch.bound(side.roots.travel,inputs=measured.inputs,section=measured.section)
    roots = SimpleNamespace(make_section_solver=solver,travel=travel)
    angular_center = SimpleNamespace(**dict(vars(center),frame=frame))
    observation = branch.bound(side.observation_at,section=measured.section)
    follow = branch.bound(side.travel_to_flank,roots=roots)
    minimum = branch.bound(side.continue_minimum,observation_at=observation)
    source = inspect.getsource(side.run)
    before = 'K=65, M=9, angle_deg=90, physical_h_mm=target_h'
    require(source.count(before) == 1,'Different neighbor-wall source registration')
    namespace = dict(side.run.__globals__,__file__=__file__,center=angular_center,roots=roots,
                     recover_center=recover,continue_minimum=minimum,travel_to_flank=follow)
    exec(compile(source.replace(before,'K=65, M=9, angle_deg=a.angle, physical_h_mm=target_h'),
                 __file__+'::neighbor_wall','exec'),namespace)
    return namespace['run'](a,plan,tmp)


if __name__ == '__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()

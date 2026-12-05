"""Follow the measured M11 radial branch to its coupled force/curvature zero."""
from pathlib import Path
from types import SimpleNamespace
import inspect
import json
import tempfile

import numpy as np

import fold_a90_M11_follow_original_measured_branch_4f20805d as original

center, branch, radial, require = original.center, original.branch, original.radial, original.require


def verified(a, spec):
    return center.physical.verified(a, spec)


def responses(index, state, setup):
    def source_arrays(path, dim):
        members = json.loads(path.read_bytes())['members']
        extra = {}
        if 'physical_HVP' in members:
            extra = {'physical_HVP': (dim,), 'retained_first_variation': (2, 3744), 'original_energies': (2,)}
        return original.inputs.unpack(path,dim,extra)
    return branch.bound(center.responses,unpack=source_arrays)(index,state,setup)


def frame(a, p, tmp):
    reg = verified(a,p['archive_registration'])
    old = verified(a,reg['producer_request'])
    proof = verified(a,p['observed_original'])
    require(radial.sha(Path(original.previous.__file__)) == reg['producer_entry'][1] and
            all(radial.sha(a.base/name) == digest for name,digest in old['operators'].items()),
            'Different M11 physical producer or source operators')
    ident = branch.nested.signature([reg['producer_request'][1],reg['producer_entry'][1],
                                     old['pair'],old['middle_G5_checkpoint']])
    middle = proof['shared_middle']
    higher = proof['branches']['minimum']['steps'][0]
    g3,g5 = (middle['by_rule'][key] for key in ('G3','G5'))
    require(proof['physical_contract'] == ident and proof['archive_sha256'] == reg['archive_sha256'] and
            proof['degree'] == 90 and proof['h_mm'] == .00218 and proof['fixed_C_S_columns'] == 4516 and
            middle['reaction_sign'] == -1 and middle['force_interval_N'][1] < 0 and
            middle['G5_state'] == g5['state_sha256'] == p['seed_state'] and
            g3['x_sha256'] == g5['x_sha256'] and g3['fixed_section_positive'] and g5['fixed_section_positive'] and
            higher['continuation_accepted'] and higher['parent'] == p['seed_state'] and
            higher['C_mm'] > middle['C_mm'] and higher['force_interval_N'][0] > 0,
            'Different measured negative middle or its connected higher-amplitude section')

    prefix = Path(g5['state']).parents[1]
    index_member = str(prefix/'states/blocks/full_section/index.json')
    (cursor,) = [v for v in proof['section_cursors'] if v['member']==index_member]
    (pointer,) = [v for v in proof['latest_states'] if v['state']==g5['state']]
    require(cursor['sha256'] == p['seed_index_sha256'] and cursor['completed'] == cursor['total'] == 556 and
            pointer['checkpoint_sha256'] == p['seed_state'] and pointer['parent']['state_sha256'] == g3['state_sha256'],
            'Different G5 middle field, parent or material tangent')
    if not a.resume:
        # Only the natural reference, original coordinates and this complete source tangent are consumed.
        selected = dict(proof,section_cursors=[cursor],latest_states=[pointer])
        original.restore_original(a,reg,selected,'saddle',tmp)
    for item in [cursor,pointer,proof['coordinate_arrays']['index'],proof['coordinate_arrays']['data']]:
        require(radial.sha(a.out/item['member']) == item['sha256'],'Different restored member '+item['member'])
    with tempfile.TemporaryDirectory(dir=tmp) as folder:
        oldsetup,_ = center.frame(a,old,Path(folder))
    reference_id = branch.nested.signature(dict(run=ident,role='native_M11_plus24',h_mm=oldsetup[0].h,
        original=radial.digest(oldsetup[0]._reference),keep=proof['native_source']['retained_indices_sha256'],
        add=radial.digest(np.arange(19*65*3,23*65*3))))
    ref_member = 'reference_matrices/'+reference_id+'/index.json'
    (reference,) = [v for v in proof['reference_matrices'] if v['member']==ref_member]
    require(radial.sha(a.out/ref_member) == reference['sha256'],'Missing original M11 reference')
    setup,kept,added,frame_record = original.space.build(a,ident,oldsetup)
    del oldsetup
    model,off,A,L,D,_,rules = setup
    require(model.size == 4524 and D.shape == (4524,4516) and L.shape == (4524,2) and len(added)==780 and
            radial.digest(D) == proof['native_source']['fixed_basis_sha256'] and
            radial.digest(L) == proof['native_source']['lift_sha256'] and
            radial.digest(model._reference) == proof['coordinate_arrays']['natural_sha256'] and
            frame_record['whitening_infinity'] == a.reference_whitening_error < 1e-5,
            'Different M11 physical coordinate frame or material reference')

    x,m,e = center.cp.load_state(a.out/g5['state'],p['seed_state'],center.fold.SCHEMA,a.plan_sha)
    center.fold.trusted_parent(m)
    require(m['profile_contract'] == ident and m['order']==5 and m['mode']=='section' and
            m['axes'] == rules[5].meta and m['source_sha256'] == a.source_kernels and m['K']==65 and m['M']==11 and
            m['angle_deg']==90 and m['h_mm']==proof['h_mm'] and m['C_mm']==middle['C_mm'] and
            m['x_sha256']==g5['x_sha256']==radial.digest(x) and m['parent']==pointer['parent'] and
            m['fixed_section_D_sha256']==radial.digest(D) and m['one_mm_radial_lift_sha256']==radial.digest(L[:,0]),
            'Different source, parent, wall, fixed section or radial lift')
    a.target_h_mm = proof['h_mm']
    center.fold.wall(model,a.target_h_mm)
    witness = branch.inputs.physical_witness(model,x,dict(m=m,e=e),model._reference@center.cp.reference_probes(model.size))
    source_path = '/'.join(map(str,(reg['run_id'],reg['attempt'],reg['case'],reg['archive_id'],reg['archive_sha256'])))
    state = dict(x=x,m=m,sha=p['seed_state'],member=source_path+'/'+g5['state'])
    vectors = responses(a.out/index_member,state,setup)
    initial = dict(physical_source=source_path, common_middle=middle, linked_higher_section=higher,
        original_G5_index=cursor, actual_M11_physical_frame=frame_record, source_field_witness=witness,
        reconstructed_responses=vectors[2],fixed_section_H_recomputed=False, original_material_work_recomputed=False)
    # The ancestor's solver also uses this stored natural whitening error for force uncertainty.
    a.actual_M11_fold_seed = state,vectors,initial
    radial.save(a.out/'recovered_M11_middle.json',initial)
    return setup,frame_record


def seed(a,p,tmp,setup):
    result = a.actual_M11_fold_seed
    del a.actual_M11_fold_seed
    return result


def make_solver():
    current = branch.bound(original.inputs.roots.make_section_solver,adequate_section_read=center.section_read)
    # All new walls/fields use the full M11 tangent. The initial measured G5 Hessian is already restored.
    build = branch.bound(original.inputs.make_solver,roots=SimpleNamespace(make_section_solver=current))
    return build({})


def main():
    source = inspect.getsource(center.run)
    substitutions = {
        'K=65,M=9,angle_deg=90,native_grid=raw':'K=65,M=11,angle_deg=90,native_grid=raw',
        "source_pair=p['pair']":"source_branch=p['observed_original'],physical_dimensions=4524,fixed_C_S_dimensions=4516",
        'solve=branch.bound(roots.make_section_solver,adequate_section_read=section_read)()':'solve=make_solver()',
        'original_pair_directional_rank_unresolved':'original_M11_section_directional_rank_unresolved'
    }
    for before,after in substitutions.items():
        require(source.count(before)==1,'Changed registered coupled fold interface')
        source=source.replace(before,after)
    env = dict(center.run.__globals__,__file__=__file__,frame=frame,seed=seed,responses=responses,make_solver=make_solver)
    exec(compile(source,__file__+'::measured_M11_coupled_fold','exec'),env)
    branch.bound(branch.main,__file__=__file__,run=env['run'])()


if __name__=='__main__':
    main()

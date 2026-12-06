"""Measure the original non-rigid chord on one M11 fold, minimum or saddle field."""
from copy import copy
import json
import shutil
from pathlib import Path
import time
from zipfile import ZipFile

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import fold_a60_one_chord_at_measured_minimum_4f20805d as single
import fold_a60_M11_saddle_with_original_natural_matrix_and_saved_108_source_blocks_4f20805d as native
from fold_source_blocks_4f20805d import tiles

radial, require, branch = native.radial, native.require, native.branch
rank = single.rank
archive = native.archive
EPS = np.finfo(float).eps


def source_states(a, p, proof):
    role = p['role']
    if role == 'fold':
        measured = proof['a60']
        require((measured['physical'], measured['fixed_C_S'], measured['K'], measured['M']) == (4525,4516,65,11)
                and proof['original_archives']['a60']['sha256'] == p['archive']['archive_sha256'],
                'Different measured M11 fold')
        states = {}
        for tag, row in measured['centers'].items():
            require(row['physical_rank']['fold_rank_resolved'], 'Unresolved original affine fold')
            states[tag] = dict(member=row['state'], sha=row['npz_sha256'], x=row['x_sha256'],
                               h=row['h_mm'], C=row['C_mm'], observed=row['physical_observables'],
                               k=row['k_N_per_mm'], reaction=row['relaxed_r_N'])
        return states
    require(role in ('minimum','saddle') and proof['degree'] == 60 and proof['current_space']['physical'] == 4525
            and proof['current_space']['allowed'] == 4516, 'Different accepted M11 endpoints')
    if role == 'minimum':
        earlier = archive.checked(a, p['original_minimum_registration'])
        require(all(earlier.get(k) == v for k,v in p['archive'].items()), 'Different original minimum archive')
    else:
        require(all(proof['physical_archive'].get(k) == v for k,v in p['archive'].items()),
                'Different original saddle archive')
    root = proof['roots'][role]
    require(proof['branch']['common_M11_middle'] == p['common_negative_parent']
            and root['G5_state'] == root['by_rule']['G5']['state_sha256'], 'Different connected root or common middle')
    states = {}
    for tag,row in root['by_rule'].items():
        require(row['fixed_section_positive'] and ((row['k_N_per_mm'] > 0) == (role == 'minimum')),
                'Different original section or radial slope')
        states[tag] = dict(member=row['state'],sha=row['state_sha256'],x=row['x_sha256'],index=row['index'],
                           h=proof['h_mm'],C=row['C_mm'],observed=row['source_observables'],
                           k=row['k_N_per_mm'],reaction=row['relaxed_force_N'])
    return states


def read_state(a, z, spec, order, setup, folder):
    model, off, A, L, D, _, rules = setup
    state = Path(spec['member'])
    path = archive.extract(z,folder,state,spec['sha'])
    x,m,e = single.inputs.cp.load_state(path,spec['sha'],single.fold.SCHEMA,a.plan_sha)
    single.fold.trusted_parent(m)
    expected = m['source_block_coverage']['full_section']
    require((m['K'],m['M'],m['angle_deg'],m['h_mm'],m['C_mm'],m['order']) ==
            (65,11,60,spec['h'],spec['C'],order) and m['axes'] == rules[order].meta
            and m['source_sha256'] == a.source_kernels and x.shape == (4525,)
            and radial.digest(x) == m['x_sha256'] == spec['x'] and x[-1] == a.chord_coordinate
            and np.max(abs(off + A@x - [spec['C'],0.])) < 1e-8
            and m['fixed_section_D_sha256'] == radial.digest(D)
            and m['one_mm_radial_lift_sha256'] == radial.digest(L[:,0])
            and all(spec['observed'][k] == m['latest_observation'][k] for k in
                    ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')),
            'Changed original field, physical controls, observables or source identity')
    name = state.parent/'blocks'/'full_section'/'index.json'
    index = archive.extract(z,folder,name,expected['index_sha256'])
    head = json.loads(index.read_bytes())
    count = 328 if order == 3 else 556
    require(spec.get('index',expected['index_sha256']) == expected['index_sha256']
            and head['contract_sha256'] == expected['contract_sha256']
            and head['phase'] == 'full_section' and head['completed'] == head['total'] == count
            and expected['completed_blocks'] == count, 'Different true deformed tangent')
    for parts in head['members'].values():
        for part in parts:
            require(part['file'] == part['sha256']+'.npz', 'Different deformed tangent member')
            dest = index.parent/part['file']
            if not dest.is_file():
                archive.extract(z,folder,name.parent/part['file'],part['sha256'])
    data = native.previous.physical.material.arrays(index,4525)
    return x,m,data,expected


def contraction(field, jet):
    terms = np.multiply(field,jet[1:],dtype=np.longdouble)
    return float(terms.sum()),float(abs(terms).sum())


def local_actions(view, x, coefficient, delta, probes, force=False):
    """Evaluate the constitutive action first and contract its five derivative jets locally."""
    block = copy(view)
    block.basis = copy(view.basis)
    original = view.jets(x)
    block.jets = lambda unused:original
    block.basis.apply = lambda unused:delta
    block.basis.adj = lambda field:np.asarray([contraction(field,w) for w in probes]).ravel()
    if force:
        return block.energy_gradient(x)[1].reshape(len(probes),2)
    return block.hessian_action(x)(coefficient).reshape(len(probes),2)


def actions(a, role, setup, spec, x, meta, data, coverage, d, order, identity):
    model, off, A, L, D, _, rules = setup
    H,g = data['H'],data['force']
    H = (H+H.T)*.5
    lift = L[:,0]
    K = D.T@(H@D)
    factor = cho_factor((K+K.T)*.5,lower=True,check_finite=False)
    radial_coeff = lift - D@cho_solve(factor,D.T@(H@lift),check_finite=False)
    require(max(abs(A@radial_coeff - [1.,0.])) < 1e-8 and max(abs(model.gauge@radial_coeff)) < 1e-8,
            'Incorrect original physical radial tangent')
    q = radial.SplitQuadrature(model,rules[order],False)
    q.fold_output = a.out/'points'/'original_chord'/('G'+str(order))
    q.fold_source_contract = dict(study=identity,role=role,state=spec['sha'],
        original_full_section=coverage['index_sha256'],reference=meta['fixed_section_D_sha256'],
        radial_tangent=radial.digest(radial_coeff),original_chord=radial.digest(d))
    q.fold_external,q.fold_coverage,q.fold_skipped_indices,q.fold_cost_log = {},{},[],[]
    def guard():
        if time.monotonic() >= a.deadline:
            raise TimeoutError('Stopped at the measured chord source cursor')
    def raw_update(s,view,j,side,i):
        w,hp,k,squares,peaks = rank.physical_actions(view,x,d)
        s['work'] += w
        s['action'] += hp
        s['stiffness'] += k
        s['squares'] += squares
        s['max'][:] = np.maximum(s['max'],peaks)
        s['area'][0] += np.sum(view.s.weights)
    first,n = tiles(q,'direct_original_chord',x,(d,),
        dict(work=np.zeros(2),action=np.zeros(len(x)),stiffness=np.zeros(2),
             squares=np.zeros(6),max=np.zeros(6),area=np.zeros(1)),guard,raw_update)
    cross = D.T@first['action']
    tangent = D@cho_solve(factor,cross,check_finite=False)
    # Keeping the two jet contributions separate preserves a sub-ulp change to a large original coefficient.
    joined = d-tangent
    area = first['area'][0]
    require(n == coverage['completed_blocks'] and area > 0 and tangent[-1] == 0 and joined[-1] == 1.
            and max(abs(A@tangent)) < 1e-8 and max(abs(model.gauge@tangent)) < 1e-8,
            'Incorrect fixed-section relaxation of the physical chord')

    def relaxed_update(s,view,j,side,i):
        raw,_ = rank.jets(view,d)
        fixed,_ = rank.jets(view,tangent)
        delta = np.asarray(np.subtract(raw,fixed,dtype=np.longdouble),float)
        amplitude,_ = rank.jets(view,radial_coeff)
        check_jet,_ = rank.jets(view,joined)
        probes = (delta,amplitude)
        s['work'] += local_actions(view,x,joined,delta,(delta,check_jet),force=True)
        s['stiffness'] += local_actions(view,x,joined,delta,probes)
        s['second_assembly'] += local_actions(view,x,joined,check_jet,(check_jet,amplitude))
        s['reciprocal'] += local_actions(view,x,radial_coeff,amplitude,(delta,))
        weights = view.s.weights
        s['squares'] += np.einsum('jru,ru->j',np.sum(delta*delta,axis=-1),weights)
        s['assembly_difference'] += np.einsum('jru,ru->j',np.sum((check_jet-delta)**2,axis=-1),weights)
        s['max'][:] = np.maximum(s['max'],np.max(abs(delta),axis=(1,2,3)))
    second,n = tiles(q,'direct_section_relaxed_chord',x,(d,tangent,radial_coeff),
        dict(work=np.zeros((2,2)),stiffness=np.zeros((2,2)),second_assembly=np.zeros((2,2)),
             reciprocal=np.zeros((1,2)),squares=np.zeros(6),assembly_difference=np.zeros(6),max=np.zeros(6)),
        guard,relaxed_update)
    require(n == coverage['completed_blocks'], 'Incomplete relaxed physical chord source')
    rms = np.sqrt(second['squares']/area)
    work,abswork = second['work'][0]
    stiff,absstiff = second['stiffness'][0]
    mixed,absmixed = second['stiffness'][1]
    arithmetic = (n+32)*EPS
    spread = max(abs(stiff-second['second_assembly'][0,0]),arithmetic*absstiff)
    # Both contractions of the C/chord bilinear form use the measured, section-relaxed displacement jets.
    return dict(role=role,order=order,state=spec,original_source=coverage,source_coverage=q.fold_coverage,
        original_section=dict(radial_slope=spec['k'],reaction_N=spec['reaction'],
            H_sha256=radial.digest(H),g_sha256=radial.digest(g),fixed_section_force_inf=float(max(abs(D.T@g))),
            tangent_sha256=radial.digest(radial_coeff),measured_delta=radial.digest(d),fixed_response=radial.digest(tangent)),
        unit_original_coefficient=dict(work_Nmm=float(first['work'][0]),abs_work_sum_Nmm=float(first['work'][1]),
            quadratic_Nmm=float(first['stiffness'][0]),abs_quadratic_sum_Nmm=float(first['stiffness'][1]),
            six_jet_rms=np.sqrt(first['squares']/area).tolist(),six_jet_max=first['max'].tolist()),
        relaxed_unit_coefficient=dict(work_Nmm=float(work),quadratic_Nmm=float(stiff),amplitude_coupling_N=float(mixed),
            reciprocal_coupling_N=float(second['reciprocal'][0,0]),absolute_sums=[float(abswork),float(absstiff),float(absmixed)],
            other_assembly=[float(second['work'][1,0]),*second['second_assembly'][:,0].tolist()],
            work_arithmetic_or_assembly_spread_Nmm=float(max(arithmetic*abswork,abs(work-second['work'][1,0]))),
            local_quadratic_spread_Nmm=float(spread),coupling_spread_N=float(max(arithmetic*absmixed,
                abs(mixed-second['second_assembly'][1,0]),abs(mixed-second['reciprocal'][0,0]))),
            fixed_section_correction_l2=float(np.linalg.norm(tangent)),six_jet_rms=rms.tolist(),
            other_assembly_six_jet_rms_difference=np.sqrt(second['assembly_difference']/area).tolist(),
            six_jet_max=second['max'].tolist(),positive_weight_area=float(area),
            work_N_per_rms_displacement_mm=float(work/rms[0]) if rms[0]>0 else None,
            quadratic_N_per_mm_of_rms_displacement=float(stiff/rms[0]**2) if rms[0]>0 else None))


def run(a,p,tmp):
    require(p['role'] in ('fold','minimum','saddle') and
            all(radial.sha(a.base/path)==sig for path,sig in p['operators'].items()), 'Different source operator')
    role = p['role']
    receipt = archive.checked(a,p['measured'])
    states = source_states(a,p,receipt)
    identity = branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['measured'],role])
    branch.bound(branch.restore,__file__=__file__)(a,identity,tmp)
    radial.save(a.out/'identity.json',dict(request_sha256=a.request_sha,contract=identity))
    frame_request = archive.checked(a,p['frame_registration'])
    output = a.out
    a.out = tmp/'physical_frame'
    a.out.mkdir(exist_ok=True)
    try:
        _,_,old,setup,keep,added,proof,_ = native.recover_frame(a,frame_request,tmp)
    finally:
        a.out = output
    mdl,off,A,L,D,_,rules = setup
    d0,recipe = rank.residual_direction(old[0],old[2])
    direction = np.zeros(mdl.size)
    direction[keep] = d0
    rows = np.vstack((mdl.gauge,A))
    require((len(direction),len(keep),len(added)) == (4525,3745,780) and D.shape==(4525,4516)
            and np.array_equal(keep,mdl.angular_parent_indices) and not np.any(D[-1]) and not np.any(L[-1])
            and direction[-1] == 1. and max(abs(rows@direction)) < 1e-8
            and a.chord_coordinate == p['original_coefficient'], 'Different M11 chord or fixed controls')
    doc = dict(contract=identity,role=role,affine_coefficient=a.chord_coordinate,source_archive=p['archive'],
               direction=dict(M9_recipe=recipe,M11=radial.digest(direction),retained_map=radial.digest(keep),
                              eight_constraint_actions=(rows@direction).tolist()),sources={},
               unrestricted_hc_mm=None,unrestricted_barrier_J=None)
    out = a.out/'measured_original_chord_at_M11_affine_field.json'
    radial.save(out,doc)
    packet = tmp/'original_affine_field.zip'
    archive.download(p['archive'],packet)
    try:
        with ZipFile(packet) as z:
            require(len(z.namelist())==len(set(z.namelist())), 'Duplicate archived field member')
            for order in (3,5):
                tag = 'G'+str(order)
                folder = tmp/('actual_'+tag)
                folder.mkdir(exist_ok=True)
                spec = states[tag]
                x,meta,data,coverage = read_state(a,z,spec,order,setup,folder)
                shutil.rmtree(folder)
                a.target_h_mm = spec['h']
                with native.frame.own.traced.wall.sampled_wall(a,mdl,spec['h'],identity,'affine_M11_chord_'+tag):
                    doc['sources'][tag] = actions(a,role,setup,spec,x,meta,data,coverage,direction,order,identity)
                del data
                radial.save(out,doc)
    finally:
        packet.unlink(missing_ok=True)
    a3,a5 = [doc['sources'][tag]['relaxed_unit_coefficient'] for tag in ('G3','G5')]
    k3,k5 = a3['quadratic_Nmm'],a5['quadratic_Nmm']
    spread = abs(k3-k5)+max(a3['local_quadratic_spread_Nmm'],a5['local_quadratic_spread_Nmm'])
    doc['local_release_evidence'] = dict(cross_source_quadratic_difference_Nmm=abs(k3-k5),
        empirical_curvature_spread_Nmm=spread,positive_above_measured_spread=min(k3,k5)>spread,
        negative_below_measured_spread=max(k3,k5)<-spread,
        interpretation='Local direct actions at the original physical state. A finite released field is required for an unrestricted fold or barrier.')
    radial.save(out,doc)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()

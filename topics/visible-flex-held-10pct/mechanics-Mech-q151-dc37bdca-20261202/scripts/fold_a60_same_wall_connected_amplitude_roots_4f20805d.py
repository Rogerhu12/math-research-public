"""Continue from the actual linked 60-degree fields on their own positive wall."""
import hashlib
import json
from pathlib import Path

import numpy as np

import fold_a60_physical_wall_sections_from_3745_actual_field_4f20805d as wall
import fold_a90_h00218_connected_fixed_wall_root_4f20805d as connected

inputs, branch, fold, radial, require = wall.inputs, wall.branch, wall.fold, wall.radial, wall.require


def parents(a, p, tmp, setup, report, spec, oldplan):
    model, off, A, L, D, raw_grid, rules = setup
    run, attempt, case, _, _ = spec['producer'].split('/')
    root = a.base/'results/runs'/run/('extension-'+attempt+'-'+case)
    body = (root/'run.json').read_bytes()
    git = hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()
    manifest = json.loads(body)
    require(len(body) == spec['manifest']['bytes'] and git == spec['manifest']['git_blob_sha1'] and
            [str(manifest['run_id']), str(manifest['attempt']), manifest['case'], manifest['source_sha']] ==
            [run, attempt, case, spec['source_commit']] and manifest['solver_step'] == 'success' and
            manifest['script_sha256'] == oldplan['operators']['scripts/'+Path(wall.__file__).name] and
            p['parent_plan'][1] in manifest['job']['args'], 'Different wall producer')
    prior = inputs.checked(a, [str((root/'output/wall_and_sections.json').relative_to(a.base)),
                               spec['outputs']['wall_and_sections.json']])
    require(prior['registration'] == report['coordinates'] and report['source'] == spec['producer'] and
            prior['wall_selection']['next_relaxed_h_mm'] == a.target_h_mm and
            all(manifest['outputs'][n]['sha256'] == v for n, v in spec['outputs'].items()),
            'Different original wall or physical field')
    roles = ['same_amplitude', 'force_flank'] if p['role'] == 'minimum' else ['adaptive_flank']
    names, index_by_role = [], {}
    for name in roles:
        section = prior['measured'][name]
        point = section['by_rule']['G5']
        prefix = Path('points')/name/'G5'
        index = str(prefix/'states/blocks/full_section/index.json')
        path = root/'output'/index
        header = json.loads(path.read_bytes())
        require(header['completed'] == header['total'] == 556 and
                radial.sha(path) == section['G5_response']['source_index']['index_sha256'] ==
                manifest['outputs'][index]['sha256'], 'Different actual full tangent')
        index_by_role[name] = index
        names.extend([point['state'], str(prefix/'progress.json'), index])
        names.extend(str(Path(index).parent/part['file']) for parts in header['members'].values() for part in parts)
    files, proof = connected.inputs.physical.signed.fetch(a, spec['producer'], list(dict.fromkeys(names)), tmp)
    require(proof['receipt_sha256'] == radial.sha(root/'run.json') and
            all(proof['members'][n] == manifest['outputs'][n]['sha256'] for n in names),
            'Different saved root inputs')
    states, audits = {}, {}
    reference_probes = model._reference @ inputs.cp.reference_probes(model.size)
    for name in roles:
        m = prior['measured'][name]
        v = m['by_rule']['G5']
        x, state, extra = inputs.cp.load_state(files/v['state'], v['state_sha256'], fold.SCHEMA, a.plan_sha)
        fold.trusted_parent(state)
        require(state['status'] == 'solved' and state['mode'] == 'section' and state['angle_deg'] == 60 and
                state['K'] == 65 and state['M'] == 9 and state['h_mm'] == a.target_h_mm and
                state['C_mm'] == m['C_mm'] and state['x_sha256'] == radial.digest(x) == v['x_sha256'] and
                state['source_sha256'] == a.source_kernels and state['axes'] == rules[5].meta and
                state['profile_contract'] == prior['contract'] and x[-1] == a.chord_coordinate and
                v['state_sha256'] == proof['members'][v['state']], 'Changed section or physical chord')
        witness = branch.inputs.physical_witness(model, x, dict(m=state,e=extra), reference_probes)
        item = dict(x=x, m=state, member=spec['producer']+'/'+v['state'], sha=v['state_sha256'], summary=m)
        item['w'], audit = connected.inputs.direction(files/index_by_role[name], item, setup)
        require(audit['H_sha256'] == m['G5_response']['full_H_sha256'] and
                abs(audit['replay']['k_N_per_mm'] - v['k_N_per_mm']) <= 1e-9 and item['w'][-1] == 0.,
                'Physical tangent or affine chord differs')
        states[name] = item
        audits[name] = dict(witness=witness, physical_tangent=audit, state_sha256=item['sha'])
    middle = prior['measured']['same_amplitude']
    for name in ('force_flank','adaptive_flank'):
        other = prior['measured'][name]
        link = prior['predictions'][name]
        require(other['actual_parent'] == middle['G5_response']['checkpoint'] == link['actual_parent'] and
                link['actual_parent_x'] == middle['G5_response']['field'] and
                other['predictor_correction_norm'] < other['predictor_increment_norm'],
                'Existing flanks lack the common measured branch parent')
    return states, audits, prior


def lower_trial(current, previous, c0):
    """Use two measured stiffnesses to predict a lower flank, then correct on the actual branch."""
    c = current['C_mm']
    g = current['by_rule']['G5']
    r, k = g['relaxed_force_N'], g['k_N_per_mm']
    dp = (k-previous['by_rule']['G5']['k_N_per_mm'])/(c-previous['C_mm'])
    disc = k*k-2*dp*r
    step = -0.055*c0
    if dp > 0 and disc >= 0:
        step = 1.10*(-k-np.sqrt(disc))/dp
    elif k < 0 and r < 0:
        step = -1.20*r/k
    return float(max(.38*c0,c-np.clip(abs(step),.03*c0,.065*c0)))


def run(a,p,tmp):
    require(p['role'] in ('minimum','saddle') and
            all(radial.sha(a.base/n)==v for n,v in p['operators'].items()), 'Different root operator')
    oldplan=inputs.checked(a,p['parent_plan'])
    spec=inputs.checked(a,p['registration'])
    report=inputs.checked(a,p['receipt'])
    require(all(radial.sha(a.base/n)==v for n,v in oldplan['operators'].items()), 'Changed physical parent')
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['receipt'],p['role']])
    branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    a.fold_plan=inputs.checked(a,oldplan['fold_plan'])
    setup,_,chord,info=inputs.initial(a,oldplan,tmp)
    model,_,_,L,D,raw,_=setup
    a.coordinates=info['coordinates']
    a.chord_coordinate=info['preserved_chord_coordinate']
    a.target_h_mm=report['h_mm']
    a.preferred_inner_read_target=oldplan['preferred_inner_read_target']
    a.force_target_N=p['root_force_read_target_N']
    require(0<a.force_target_N<=1e-7,'Invalid original force resolution')
    a.solve_section=inputs.solver()
    require(info['original_3745_field']==report['coordinates']['original_3745_field'] and
            info['preserved_chord_coordinate']==report['coordinates']['preserved_chord_coordinate'] and
            D.shape==(3745,3736) and not np.any(D[-1]) and not np.any(L[-1]),'Changed finite affine section')
    source=dict(study=contract,coordinates=a.coordinates,material='M9/F15 plus measured 24 and an affine original chord',
        K=65,M=9,native_grid=raw,original_rules=a.source_kernels,fixed_section_D=radial.digest(D),
        radial_lift=radial.digest(L[:,0]),physical_h_mm=a.target_h_mm)
    travel=branch.bound(connected.travel,section=inputs.sections)
    with wall.sampled_wall(a,model,a.target_h_mm,contract,'connected_wall'):
        saved,audits,prior=parents(a,p,tmp,setup,report,spec,oldplan)
        positive=saved.get('force_flank')
        negative=saved['same_amplitude' if positive else 'adaptive_flank']
        previous=prior['measured']['same_amplitude']
        sign_k=1 if p['role']=='minimum' else -1
        require(negative['summary']['measured_reaction_sign']==-1 and
                (positive is None or positive['summary']['measured_reaction_sign']==1),'Wrong actual endpoint signs')
        original_middle=prior['measured']['same_amplitude']
        result=dict(contract=contract,role=p['role'],actual_wall_mm=a.target_h_mm,original_middle=original_middle['G5_response']['checkpoint'],
                    original_parent_tangents=audits,physical_coefficients=3745,allowed_fixed_section=3736,
                    preserved_chord_coordinate=a.chord_coordinate,unresolved_additional_chord=info['raw_chord_status'],
                    all35_target_phases_reproduced=info['all_35_target_phases_replayed'],
                    steps=[],qualified_root=None,measured_barrier_J=None,critical_h_mm=None,status='tracing')
        output=a.out/'connected_root.json'
        def save():
            result['positive_negative_C_mm']=None if positive is None else sorted(
                [negative['m']['C_mm'],positive['m']['C_mm']])
            radial.save(output,result)
        save()
        retry=None
        for i in range(1,33):
            if retry is not None:
                parent,target=retry
                retry=None
            elif positive is None:
                parent=negative
                target=lower_trial(parent['summary'],previous,model.natural_C)
                if target>=parent['m']['C_mm']-1e-9:
                    result['status']='sampled_lower_range_exhausted_without_positive_force'
                    break
            else:
                left,right=sorted((negative,positive),key=lambda u:u['m']['C_mm'])
                lo,hi=left['m']['C_mm'],right['m']['C_mm']
                parent=min((left,right),key=lambda u:abs(u['summary']['by_rule']['G5']['relaxed_force_N']))
                row=parent['summary']['by_rule']['G5']
                target=parent['m']['C_mm']-row['relaxed_force_N']/row['k_N_per_mm'] if row['k_N_per_mm'] else (lo+hi)/2
                if not lo+.04*(hi-lo)<target<hi-.04*(hi-lo):
                    target=(lo+hi)/2
            point,detail=travel(a,setup,parent,source,contract,float(target),i)
            result['steps'].append(detail)
            save()
            if point is None:
                result['status']='unfinished_or_unresolved_fixed_section'
                break
            require(point['x'][-1]==a.chord_coordinate,'New field changed the original affine chord coefficient')
            link=detail['local_continuation']
            if link['oriented_actual_increment']<=0 or link['correction_to_predictor_ratio']>1.:
                detail['continuation_accepted']=False
                if abs(target-parent['m']['C_mm'])<=1e-7*model.natural_C:
                    result['status']='local_continuation_unresolved'
                    break
                retry=(parent,(target+parent['m']['C_mm'])/2)
                continue
            detail['continuation_accepted']=True
            measured=point['summary']
            sgn=measured['measured_reaction_sign']
            if sgn<0:
                previous=negative['summary']
                negative=point
            elif sgn>0:
                positive=point
            if positive is not None:
                accuracy=connected.root_accuracy(point,sign_k)
                if accuracy and accuracy['linearized_distance_mm']<=.001*model.natural_C and (
                    max(abs(row[k]) for row in measured['by_rule'].values() for k in ('force_N','relaxed_force_N'))<=a.force_target_N
                    and accuracy['maximum_linearized_force_N']<=1e-7):
                    result['qualified_root']=dict(measurement=measured,candidate_class=p['role'],resolution=accuracy,
                        actual_G5_checkpoint=point['sha'],actual_G5_member=point['member'],fixed_section_positive=True,
                        radial_inertia_sign=sign_k)
                    result['status']='solved_on_measured_finite_material_branch'
                    break
            if not sgn:
                result['status']='force_sign_or_root_position_unresolved_at_measured_accuracy'
                break
            save()
        else:
            result['status']='sample_iteration_budget'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()

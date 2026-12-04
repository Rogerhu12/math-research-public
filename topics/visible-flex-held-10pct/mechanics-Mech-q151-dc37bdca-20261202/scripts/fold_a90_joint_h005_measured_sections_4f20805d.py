"""Read the signed G3 sections, their unfinished left neighbor, and the physical Hessian at 0.005 mm."""
import hashlib
import json
from pathlib import Path

import numpy as np

import fold_actual_h005_common_material_roots_4f20805d as physical
from fold_theta256_saved_arrays_4f20805d import unpack

branch, cp, fold, radial, require = physical.branch, physical.cp, physical.fold, physical.radial, physical.require
prefix = 'points/saddle/G3/'


def source_contract(raw, Dsha, liftsha, parent):
    return dict(wall_contract=parent['wall_contract'], K=65, M=9,
                phase_dictionary='retained_3720_plus_24', source=parent['source_sha256'],
                physical_grid=raw, fixed_section_D=Dsha, lift=liftsha)


def load_inputs(a, p, tmp):
    receipt = physical.verified(a, p['measured_sections'])
    source = receipt['source']
    path = a.base / source['run_directory'] / 'run.json'
    mf = json.loads(path.read_bytes())
    require(radial.sha(path) == source['manifest']['sha256'] and path.stat().st_size == source['manifest']['bytes']
            and mf['source_sha'] == source['producer_commit'] and mf['solver_step'] == 'success'
            and mf['script_sha256'] == source['script_sha256'] and source['execution_plan_sha256'] in mf['job']['args'],
            'Different signed fixed-wall producer')
    spec = physical.verified(a, p['wall_space'])
    require(p['wall_space'][1] == source['request_sha256'] and
            all(radial.sha(a.base / n) == s for n,s in spec['operators'].items()), 'Changed joint material problem')
    a.K, a.angle = 65, 90
    state = physical.source(a, spec, tmp)
    model, off, A, L, D, raw, rules = state[:7]
    fold.wall(model, .005)
    registered = receipt['branch_seeds']['saddle']
    partial = registered['latest_checkpoint']
    right, center = registered['completed_G3_sections']
    require(partial['C_mm'] < receipt['local_minimum_predictor']['predicted_C_mm'] < center['C_mm'] < right['C_mm']
            and (model.size, D.shape) == (3744,(3744,3736)), 'Different controls or allowed material space')
    bank = registered['fixed_section_operator_blocks']
    index_name = prefix + bank['path']
    outputs = mf['outputs']
    candidates = {}
    for key in (right['x_sha256'], center['x_sha256']):
        candidates[key] = sorted(n for n,v in outputs.items() if n.startswith(prefix+'states/')
                                 and len(Path(n).parts)==5 and n.endswith('.npz') and
                                 v.get('npy_raw_payload_sha256',{}).get('x.npy') == key)
        require(candidates[key], 'A measured fixed section is missing its archived physical field')
    names = ['identity.json', prefix+'progress.json', index_name, partial['member']]
    fast_name = p['old_fast_index'][0]
    require(outputs[fast_name]['sha256']==p['old_fast_index'][1] and fast_name.startswith(prefix+'states/blocks/fast_inner_eg_'),
            'Different incoming gradient index')
    names.append(fast_name)
    names += [n for group in candidates.values() for n in group]
    fetch = physical.signed.fetch
    folder, proof = fetch(a, source['producer'], names, tmp)
    require(proof['receipt_sha256'] == source['manifest']['sha256'] and
            proof['members'][prefix+'progress.json']==partial['progress_sha256'] and
            proof['members'][index_name]==bank['sha256'], 'Wrong fixed wall progress or source operator')
    pointer = json.loads((folder / (prefix+'progress.json')).read_bytes())
    identity = json.loads((folder / 'identity.json').read_bytes())
    require(pointer['wall_contract']==identity['contract'] and identity['request_sha256']==source['request_sha256'] and
            pointer['axes']==rules[3].meta and pointer['source_sha256']==a.source_kernels and
            (pointer['h_mm'],pointer['K'],pointer['M'],pointer['angle_deg'],pointer['order'])==(.005,65,9,90,3),
            'Different source, physical wall, controls or quadrature')
    ref_actions = model._reference @ cp.reference_probes(model.size)

    def field(names, key, C, measured):
        for n in names:
            sha = outputs[n]['sha256']
            x,m,e = cp.load_state(folder/n,sha,fold.SCHEMA,a.plan_sha)
            if measured and (m['status'] != 'assessed_source_section' or
                             (m.get('latest_observation') or {}).get('x_sha256')!=key):
                continue
            require(m['wall_contract']==identity['contract'] and m['run_identity']==pointer['run_identity']
                    and m['x_sha256']==key and m['C_mm']==C and m['h_mm']==.005 and m['axes']==rules[3].meta,
                    'Archived state has a different control or source')
            witness = branch.inputs.physical_witness(model,x,dict(m=m,e=e),ref_actions)
            if measured:
                ob = m['latest_observation']
                original = next(t for t in pointer['trace'] if t['x_sha256']==key)
                for k in ('force_N','relaxed_radial_force_N','k_N_per_mm','energy_J','projected_inf'):
                    require(original[k]==ob[k], 'Physical section differs from signed trace: '+k)
                require(ob['projected_inf']<=a.inner_target and ob['fixed_section_minimum_resolved'] and
                        ob['all_fixed_coefficients']==3736 and ob['source_blocks']==328, 'Incomplete fixed section')
            else:
                require(m['status']==partial['status'] and partial['member']==n and sha==partial['sha256'],
                        'Unfinished left flank no longer matches its actual iterate')
            return dict(x=x,m=m,member=source['producer']+'/'+n,sha=sha,witness=witness)
        raise ValueError('Missing assessed state for '+key)

    previous = field(candidates[right['x_sha256']],right['x_sha256'],right['C_mm'],True)
    current = field(candidates[center['x_sha256']],center['x_sha256'],center['C_mm'],True)
    left = field([partial['member']],partial['x_sha256'],partial['C_mm'],False)
    idx = folder / index_name
    header = json.loads(idx.read_bytes())
    old_contract = source_contract(pointer['native_grid'],pointer['fixed_section_D_sha256'],
                                   pointer['one_mm_radial_lift_sha256'],pointer)
    Hidentity = dict(source=old_contract,material=pointer['axes'],h_mm=.005,x_sha256=center['x_sha256'],
        directions=[pointer['fixed_section_D_sha256'],pointer['one_mm_radial_lift_sha256']],phase='full_section',blocks=328)
    require(hashlib.sha256(json.dumps(Hidentity,sort_keys=True).encode()).hexdigest()==
            header['contract_sha256']==bank['contract_sha256'] and header['completed']==header['total']==328,
            'Saved complete Hessian belongs to another field or source layout')
    current_contract = source_contract(raw,radial.digest(D),radial.digest(L[:,0]),pointer)
    exact = current_contract==old_contract
    if exact:
        shards = [str(Path(index_name).parent/k['file']) for rows in header['members'].values() for k in rows]
        fetch(a,source['producer'],shards,tmp)
        arrays = unpack(idx,model.size)
        w,_,predictor = branch.inputs.sensitivities(dict(current,arrays=arrays),D,L[:,0])
        del arrays
    else:
        w = (current['x']-previous['x']) / (center['C_mm']-right['C_mm'])
        predictor = dict(type='secant_of_two_verified_fields',same_numerical_frame=False,
                         signed_full_section_reintegrated=False)
    require(max(abs(A@w-[1.,0.]))<1e-8 and max(abs(model.gauge@w))<1e-8,'Infeasible amplitude predictor')
    fast_path = folder/fast_name
    fast = json.loads(fast_path.read_bytes())
    fast_id = dict(source=old_contract,material=pointer['axes'],h_mm=.005,x_sha256=partial['x_sha256'],
                   directions=[],phase=fast['phase'],blocks=328)
    left['external'] = {}
    if exact and hashlib.sha256(json.dumps(fast_id,sort_keys=True).encode()).hexdigest()==fast['contract_sha256']:
        fragments = [str(Path(fast_name).parent/k['file']) for rows in fast['members'].values() for k in rows]
        fetch(a,source['producer'],fragments,tmp)
        left['external'][fast['phase']] = (fast_path,proof['members'][fast_name])
    current['w'] = w
    radial.save(a.out/'actual_sections.json',dict(source=source,reference_wall_mm=.024,
        actual_wall_mm=.005,original_source_block_contract=bank['contract_sha256'],reference_frame_identical=exact,
        predictor=predictor,accepted_right=previous['witness'],accepted_nearest=current['witness'],
        unfinished_left=left['witness'],left_gradient_blocks_offered=fast['completed'] if left['external'] else 0,
        prediction=receipt['local_minimum_predictor']))
    return state[:7], current_contract, current, previous, left, receipt

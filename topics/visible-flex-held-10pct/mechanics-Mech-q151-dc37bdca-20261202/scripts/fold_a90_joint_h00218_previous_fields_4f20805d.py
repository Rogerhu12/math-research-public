"""Build the h=0.00218 mm section chart and recover three measured fields from the h=0.005 mm wall."""
import json
from pathlib import Path

import fold_a90_joint_h005_measured_sections_4f20805d as previous

physical, branch, cp, fold, radial, require = (previous.physical, previous.branch, previous.cp,
                                               previous.fold, previous.radial, previous.require)


def recover(a, plan, temp):
    old = physical.verified(a, plan['wall_space'])
    receipt = physical.verified(a, plan['measured_sections'])
    minimum = physical.verified(a, plan['minimum_receipt'])
    require(minimum['measured_local_minimum_positive'] and minimum['h_mm'] == .005 and
            minimum['previous'] == receipt['source'] and plan['target_h_mm'] == .00218, 'Different local profile')
    origin = receipt['source']
    require(origin['request_sha256'] == plan['wall_space'][1] and
            all(radial.sha(a.base/k) == v for k, v in old['operators'].items()), 'Changed original material problem')
    a.K, a.angle = 65, 90
    state = physical.source(a, old, temp)
    setup, registration = state[:7], state[-1]
    del state
    model, off, A, L, D, raw, rules = setup
    require((model.size, D.shape) == (3744, (3744, 3736)) and
            registration['complete_natural_whitening_inf'] < 1e-5, 'Different admissible coordinates')
    fold.wall(model, .005)
    manifest_path = a.base/origin['run_directory']/'run.json'
    require(radial.sha(manifest_path) == origin['manifest']['sha256'] and
            manifest_path.stat().st_size == origin['manifest']['bytes'], 'Changed parent manifest')
    manifest = json.loads(manifest_path.read_bytes())
    run, attempt, case, _, _ = origin['producer'].split('/')
    require((manifest['run_id'], manifest['attempt'], manifest['case'], manifest['solver_step'],
             manifest['source_sha'], manifest['script_sha256']) ==
            (run, attempt, case, 'success', origin['producer_commit'], origin['script_sha256']) and
            origin['execution_plan_sha256'] in manifest['job']['args'], 'Different parent run')
    outputs = manifest['outputs']
    names = {'identity.json'}
    candidates = {}
    for label, registered in plan['initial_fields'].items():
        role = registered['old_seed_role']
        prefix = 'points/'+role+'/G3/'
        historical = receipt['branch_seeds'][role]
        rows = [r for r in historical['completed_G3_sections'] if r['x_sha256'] == registered['x_sha256']]
        require(len(rows) == 1 and rows[0]['C_mm'] == registered['C_mm'], 'Different signed control')
        members = sorted(n for n,v in outputs.items() if n.startswith(prefix+'states/') and len(Path(n).parts) == 5 and
                         n.endswith('.npz') and v.get('npy_raw_payload_sha256', {}).get('x.npy') == registered['x_sha256'])
        pointer = prefix+'progress.json'
        require(members and outputs[pointer]['sha256'] == historical['latest_checkpoint']['progress_sha256'],
                'Missing physical field or parent pointer')
        names.update([pointer, *members])
        candidates[label] = (pointer, rows[0], members)
    folder, proof = physical.signed.fetch(a, origin['producer'], sorted(names), temp)
    require(proof['receipt_sha256'] == origin['manifest']['sha256'] and
            all(proof['members'][n] == outputs[n]['sha256'] for n in names), 'Changed parent archive')
    identity = json.loads((folder/'identity.json').read_bytes())
    require(identity['request_sha256'] == origin['request_sha256'], 'Changed parent request')
    references = model._reference @ cp.reference_probes(model.size)
    fields = {}
    for label, (pointer_name, row, members) in candidates.items():
        pointer = json.loads((folder/pointer_name).read_bytes())
        require(pointer['wall_contract'] == identity['contract'] and pointer['axes'] == rules[3].meta and
                pointer['source_sha256'] == a.source_kernels, 'Changed material quadrature')
        trace = next(t for t in pointer['trace'] if t['x_sha256'] == row['x_sha256'])
        for name in members:
            digest = proof['members'][name]
            x, m, e = cp.load_state(folder/name, digest, fold.SCHEMA, a.plan_sha)
            ob = m.get('latest_observation') or {}
            if m['status'] != 'assessed_source_section' or ob.get('x_sha256') != row['x_sha256']:
                continue
            require((m['h_mm'], m['C_mm'], m['order'], m['angle_deg'], m['K'], m['M']) ==
                    (.005, row['C_mm'], 3, 90, 65, 9) and m['run_identity'] == pointer['run_identity'] and
                    m['wall_contract'] == identity['contract'] and m['axes'] == rules[3].meta and
                    radial.digest(x) == row['x_sha256'], 'Different actual seed')
            for key, summary_key in [('force_N','force_N'), ('k_N_per_mm','schur_N_per_mm'),
                                     ('projected_inf','fixed_gradient_inf'), ('energy_J','energy_J'),
                                     ('relaxed_radial_force_N','relaxed_force_N')]:
                require(ob[key] == trace[key] == row[summary_key], 'Changed incoming '+key)
            witness = branch.inputs.physical_witness(model, x, dict(m=m,e=e), references)
            require(max(abs(off+A@x-[row['C_mm'],0.])) < 1e-8 and max(abs(model.gauge@x)) < 1e-8,
                    'Changed physical control or pose')
            fields[label] = dict(x=x, m=m, sha=digest, member=origin['producer']+'/'+name, witness=witness)
            break
        require(label in fields, 'No assessed parent for '+label)
    fold.wall(model, plan['target_h_mm'])
    m5 = next(r for r in minimum['rows'] if r['rule']=='G5' and r['role']=='force_minimum')
    predicted = m5['C_mm'] + (plan['target_h_mm']-.005)*minimum['extrema']['G5']['local_predicted_dCmin_dh']
    radial.save(a.out/'actual_parents.json', dict(original_h_mm=.005, target_h_mm=plan['target_h_mm'],
        native_reference_h_mm=.024, producer=origin, measured_minimum_C_mm=m5['C_mm'],
        linear_predictor_C_mm=predicted, fields={k:dict(x_sha256=v['m']['x_sha256'], C_mm=v['m']['C_mm'],
            member=v['member'], sha256=v['sha'], witness=v['witness']) for k,v in fields.items()}))
    return setup, fields, registration, predicted

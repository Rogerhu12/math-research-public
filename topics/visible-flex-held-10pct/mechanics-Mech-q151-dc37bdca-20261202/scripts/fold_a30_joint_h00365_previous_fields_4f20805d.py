"""Recover three actual 30-degree states from the fixed-wall source sweep."""
import json
from pathlib import Path

import fold_a30_fixed_wall_material_checkpoint_4f20805d as measured

physical, branch, cp, fold, radial, require = (measured.physical, measured.branch, measured.cp,
                                               measured.fold, measured.radial, measured.require)


def checked(a, pair):
    path = a.base/pair[0]
    require(radial.sha(path)==pair[1], 'Changed registered input '+str(pair[0]))
    return json.loads(path.read_bytes())


def recover(a,p,temp):
    record=checked(a,p['measured_sections'])
    origin=checked(a,p['receipt_registration'])
    prior=checked(a,p['old_wall_problem'])
    config=checked(a,prior['physical_request'])
    require(record['producer']==origin['producer'] and record['angle_deg']==30 and
            record['h_mm']==origin['wall_mm']==.011558767283154324 and p['target_h_mm']==.00365 and
            origin['physical_request_sha256']==p['old_wall_problem'][1] and
            all(radial.sha(a.base/n)==s for n,s in prior['operators'].items()) and
            all(radial.sha(a.base/n)==s for n,s in config['operators'].items()), 'Different physical sweep')
    a.angle,a.K,a.plan_sha=30,81,config['fold_plan_sha256']
    a.fold_plan=checked(a,[config['fold_plan'],a.plan_sha])
    require(config['angle_deg']==30 and a.fold_plan['original_grid']==[48,128,21,5]
            and a.fold_plan['seed_h_mm']==.05,'Different physical controls or reference')
    setup,old_levels=physical.inputs.prepare(a,config,temp)
    del old_levels
    model,off,A,L,D,_,raw,rules=setup
    chart=json.loads((a.out/'material_registration.json').read_bytes())
    require(model.size==4656 and D.shape==(4656,4648) and chart['complete_natural_whitening_inf']<1e-5,
            'Different fixed section')
    directory=a.base/origin['source_directory']
    path=directory/'run.json'
    require(path.stat().st_size==origin['run']['bytes'] and radial.sha(path)==record['source_manifest_sha256'],
            'Changed measured fixed-wall manifest')
    manifest=json.loads(path.read_bytes())
    rid,attempt,case,_,_=origin['producer'].split('/')
    require((str(manifest['run_id']), str(manifest['attempt']), manifest['case'], manifest['source_sha'],
            manifest['script_sha256'],manifest['solver_step'])==(rid,attempt,case,origin['source_commit'],
            origin['entry_sha256'],'success') and p['old_wall_problem'][1] in manifest['job']['args'],
            'Different source run or angle')
    by_hash={x['x_sha256']:x for x in record['measured_sections']}
    chosen={k:by_hash[v['x_sha256']] for k,v in p['initial_fields'].items()}
    require(all(chosen[k]['C_mm']==v['C_mm'] and chosen[k]['qualified_fixed_section'] and
                chosen[k]['source_blocks']==328 for k,v in p['initial_fields'].items()),'Different measured seeds')
    prefix='points/minimum_force/G3/'
    ptr=prefix+'progress.json'
    outputs=manifest['outputs']
    names_by_role={k:sorted(n for n,t in outputs.items() if n.startswith(prefix+'states/') and
        '/' not in n[len(prefix+'states/'):] and n.endswith('.npz') and
        t.get('npy_raw_payload_sha256',{}).get('x.npy')==x['x_sha256']) for k,x in chosen.items()}
    # At some sites time-segment metadata is SHA registered but x.npy has no raw-submember digest.
    # These same-stage NPZs contain the original field and its six-jet witness, never the source Hessian shards.
    if not all(names_by_role.values()):
        flat=sorted(n for n in outputs if n.startswith(prefix+'states/') and
            '/' not in n[len(prefix+'states/'):] and n.endswith('.npz'))
        for k in names_by_role:
            if not names_by_role[k]:
                names_by_role[k]=flat
    names=sorted({'identity.json',ptr,*[n for v in names_by_role.values() for n in v]})
    folder,proof=physical.inputs.archive.spectrum.fetch_members(a,origin['producer'],names,temp)
    require(proof['receipt_sha256']==record['source_manifest_sha256'] and
            all(proof['members'][n]==outputs[n]['sha256'] for n in names) and
            proof['members'][ptr]==record['original_files_sha256'][ptr], 'Changed fixed-wall source chain')
    ident=json.loads((folder/'identity.json').read_bytes())
    m0=json.loads((folder/ptr).read_bytes())
    require(ident['request_sha256']==p['old_wall_problem'][1] and ident['actual']==prior['actual'] and
            ident['contract']==m0['fixed_wall_profile_contract'] and m0['axes']==rules[3].meta and
            (m0['angle_deg'],m0['K'],m0['M'])==(30,81,9),'Different original section')
    a.source_kernels=branch.enhanced.source_id(a,a.fold_plan)
    fields,diagnostics={},{}
    fold.wall(model,record['h_mm'])
    for role,row in chosen.items():
        trace=next(t for t in m0['trace'] if t['x_sha256']==row['x_sha256'] and t.get('force_N')==row['r_N'])
        require(trace['dr_dh_N_per_mm']==row['r_h_N_per_mm'] and trace['k_N_per_mm']==row['k_N_per_mm']
                and trace['projected_inf']<=a.inner_target,'Different measured force or tangent')
        found=None
        for n in names_by_role[role]:
            sig=outputs[n]['sha256']
            x,m,e=cp.load_state(folder/n,sig,fold.SCHEMA,a.plan_sha)
            if m['x_sha256']==row['x_sha256']:
                found=(n,sig,x,m,e)
                break
        require(found is not None,'Missing original field for '+role)
        n,sig,x,m,e=found
        require(radial.digest(x)==row['x_sha256'] and m['C_mm']==row['C_mm'] and m['h_mm']==record['h_mm']
                and m['run_identity']==m0['run_identity'] and m['fixed_wall_profile_contract']==ident['contract']
                and m['axes']==rules[3].meta and m['order']==3,'Different physical state or source')
        witness=physical.recorded.evidence(model,x,off,A,e,m,raw,a.fold_plan)
        fields[role]=dict(x=x,m=m,member=origin['producer']+'/'+n,sha=sig)
        f=row['relaxed_r_N']
        bend=(m['h_mm']*row['r_h_N_per_mm']-f)/2
        ratio=p['target_h_mm']/m['h_mm']
        diagnostics[role]=dict(C_mm=row['C_mm'],x_sha256=row['x_sha256'],member=n,sha256=sig,witness=witness,
                original_membrane_tangent_work_N=f-bend,original_bending_tangent_work_N=bend,
                frozen_field_and_old_radial_tangent_work_N=ratio*(f-bend)+ratio**3*bend)
    radial.save(a.out/'actual_parents.json',dict(source=origin['producer'],old_h_mm=record['h_mm'],
        new_h_mm=p['target_h_mm'],fields=diagnostics,scope='Old tangent work only selects new fixed-C seeds.'))
    fold.wall(model,p['target_h_mm'])
    return (model,off,A,L,D,raw,rules),fields,chart

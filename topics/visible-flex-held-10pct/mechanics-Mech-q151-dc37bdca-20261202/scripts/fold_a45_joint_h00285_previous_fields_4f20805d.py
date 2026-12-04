"""Recover the original 48-ring chart and the three measured 45-degree fixed-amplitude seeds."""
import json
from pathlib import Path

import fold_a45_fixed_wall_material_inputs_4f20805d as old

physical, branch, cp, fold, radial, require = old.physical, old.branch, old.cp, old.fold, old.radial, old.require


def checked(a, spec):
    path=a.base/spec[0]
    require(radial.sha(path)==spec[1],'Changed registered input '+str(spec[0]))
    return json.loads(path.read_bytes())


def recover(a,p,temp):
    receipt=checked(a,p['measured_sections'])
    registration=checked(a,p['receipt_registration'])
    prior=checked(a,p['old_wall_problem'])
    require(receipt['producer']==registration['producer'] and
            receipt['manifest_sha256']==registration['manifest_sha256'] and
            receipt['physical_request_sha256']==p['old_wall_problem'][1]==registration['physical_request_sha256'] and
            prior['actual']==receipt['original_source'] and receipt['angle_deg']==45 and
            receipt['h_mm']==.008486144113888278 and p['target_h_mm']==.00285 and
            all(radial.sha(a.base/k)==v for k,v in prior['operators'].items()), 'Different measured 45-degree wall')
    config=checked(a,prior['physical_request'])
    a.angle,a.plan_sha,a.K=45,config['fold_plan_sha256'],65
    a.fold_plan=checked(a,[config['fold_plan'],a.plan_sha])
    require(config['angle_deg']==45 and a.fold_plan['original_grid']==[48,128,21,5] and
            a.fold_plan['seed_h_mm']==.034 and all(radial.sha(a.base/k)==v for k,v in config['operators'].items()),
            'Different original ring or reference')
    # Keep the original 45-degree parent source identities. Only the chart and
    # its saved natural blocks/borders are used for the new thickness.
    originals=physical.inputs
    parent_fold=old.proxy(originals.fold,source_id=originals.branch.enhanced.source_id)
    prepare=old.bound(originals.prepare,parent=old.bound(originals.parent,fold=parent_fold))
    original_setup,old_levels=prepare(a,config,temp)
    del old_levels
    model,off,A,L,D,_,raw,rules=original_setup
    require(D.shape==(3744,3736) and model.size==3744,'Wrong fixed section')
    chart=json.loads((a.out/'material_registration.json').read_bytes())
    require(chart['natural_h_mm']==.034 and chart['complete_natural_whitening_inf']<1e-5 and
            chart['combined_reference_from_actual_unit_borders'],'Wrong natural metric')
    a.source_kernels=branch.enhanced.source_id(a,a.fold_plan)
    directory=a.base/registration['directory']
    path=directory/'run.json'
    require(radial.sha(path)==registration['manifest_sha256'] and path.stat().st_size==registration['manifest_bytes'],
            'Changed original local profile manifest')
    mf=json.loads(path.read_bytes())
    run,attempt,case,_,_=registration['producer'].split('/')
    require((mf['run_id'],mf['attempt'],mf['case'],mf['source_sha'],mf['script_sha256'],mf['solver_step'])==
            (run,attempt,case,registration['source_sha'],registration['script_sha256'],'success') and
            p['old_wall_problem'][1] in mf['job']['args'],'Different physical producer')
    ptr='points/minimum_force/G3/progress.json'
    rows={r['x_sha256']:r for r in receipt['measured_fixed_sections']}
    chosen={name:rows[spec['x_sha256']] for name,spec in p['initial_fields'].items()}
    require(all(chosen[k]['C_mm']==v['C_mm'] and chosen[k]['archived_state']==v['archived_state']
                for k,v in p['initial_fields'].items()),'Different original control or state')
    names=['identity.json',ptr]+[r['archived_state']['path'] for r in chosen.values()]
    folder,proof=originals.archive.spectrum.fetch_members(a,registration['producer'],names,temp)
    require(proof['receipt_sha256']==registration['manifest_sha256'] and
            all(proof['members'][n]==mf['outputs'][n]['sha256'] for n in names) and
            proof['members'][ptr]==registration['members'][ptr],'Changed parent archive')
    m0=json.loads((folder/ptr).read_bytes())
    ident=json.loads((folder/'identity.json').read_bytes())
    require(m0['fixed_wall_profile_contract']==ident['contract']==receipt['source_contract'] and
            ident['request_sha256']==p['old_wall_problem'][1] and m0['source_sha256']==a.source_kernels and
            m0['axes']==rules[3].meta,'Different original G3 rule or measured profile')
    fold.wall(model,receipt['h_mm'])
    fields={}
    diagnostics={}
    for key,row in chosen.items():
        n=row['archived_state']['path']
        digest=row['archived_state']['sha256']
        require(mf['outputs'][n]['sha256']==digest and
                mf['outputs'][n]['npy_raw_payload_sha256']['x.npy']==row['x_sha256'],'Changed physical payload')
        x,m,e=cp.load_state(folder/n,digest,fold.SCHEMA,a.plan_sha)
        require((m['angle_deg'],m['K'],m['M'],m['order'],m['C_mm'],m['h_mm'])==
                (45,65,9,3,row['C_mm'],receipt['h_mm']) and m['run_identity']==m0['run_identity'] and
                m['fixed_wall_profile_contract']==receipt['source_contract'] and m['axes']==rules[3].meta and
                m['x_sha256']==radial.digest(x)==row['x_sha256'],'Changed 45-degree field or chart')
        trace=next(t for t in m0['trace'] if t['x_sha256']==row['x_sha256'])
        require(trace['force_N']==row['force_N'] and trace['relaxed_radial_force_N']==row['relaxed_radial_force_N'] and
                trace['k_N_per_mm']==row['schur_N_per_mm'] and trace['projected_inf']==row['fixed_gradient_inf'] and
                trace['fixed_section_minimum_resolved'] and trace['projected_inf']<=a.inner_target,
                'Physical section differs from its measured source trace')
        witness=physical.recorded.evidence(model,x,off,A,e,m,raw,a.fold_plan)
        fields[key]=dict(x=x,m=m,member=registration['producer']+'/'+n,sha=digest)
        f=trace['relaxed_radial_force_N']
        bend=(m['h_mm']*trace['dr_dh_N_per_mm']-f)/2
        s=p['target_h_mm']/m['h_mm']
        diagnostics[key]=dict(C_mm=row['C_mm'],x_sha256=row['x_sha256'],member=n,sha256=digest,witness=witness,
            frozen_field_and_lift_work_N=s*(f-bend)+s**3*bend)
    radial.save(a.out/'actual_parents.json',dict(source=registration['producer'],manifest_sha256=registration['manifest_sha256'],
        prior_h_mm=receipt['h_mm'],target_h_mm=p['target_h_mm'],native_reference_h_mm=.034,fields=diagnostics,
        scope='Frozen-field work selects numerical seeds. The new physical source is measured after fixed-control relaxation.'))
    fold.wall(model,p['target_h_mm'])
    return (model,off,A,L,D,raw,rules),fields,chart

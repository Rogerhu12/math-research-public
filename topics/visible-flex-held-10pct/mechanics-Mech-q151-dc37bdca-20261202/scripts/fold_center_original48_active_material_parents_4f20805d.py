"""Recover the two signed source tangents of the original 48-ring 45-degree M9 center and its material coordinates."""
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np

import fold_center_original48_material_inputs_4f20805d as surveyed
import fold_actual_wall_angular_first_variation_4f20805d as source
import fold_original48_registered_material_space_4f20805d as material
import fold_original64_actual_M7_center_inputs_4f20805d as archive

branch,fold,radial,cp=source.branch,source.fold,source.radial,source.cp
require=fold.require


def parent(a,p,tmp):
    spec=p['center']
    mf,digest=source.header(a,spec)
    docs=mf['outputs']
    names=['rule_pair.json']
    for tag,item in p['levels'].items():
        names.extend([item['progress'],item['field']])
        names.extend(n for n in docs if n.startswith(str(Path(item['index']).parent)+'/'))
        require(docs[item['field']]['npy_raw_payload_sha256']['x.npy']==spec['x_sha256']
                and docs[item['index']]['sha256']==item['index_sha256']
                and docs[item['progress']]['sha256']==item['progress_sha256'],'Different original center members')
    root,receipt=archive.spectrum.fetch_members(a,spec['producer'],sorted(set(names)),tmp)
    require(receipt['receipt_sha256']==digest and receipt['members']['rule_pair.json']==spec['rule_pair_sha256'],
            'Different original center pair')
    pair=json.loads((root/'rule_pair.json').read_bytes())
    require(pair['contract']==spec['contract'] and pair['both_center_equations_solved']
            and pair['critical_h_radial_source_2pct'] and pair['native_grid']==a.fold_plan['original_grid']
            and pair['angle_deg']==a.angle and pair['reference_seed_h_mm']==a.fold_plan['seed_h_mm'],'Unverified parent center')
    levels={}
    for label,item in p['levels'].items():
        order=int(label[1:])
        point=pair['centers'][label]
        pointer=json.loads((root/item['progress']).read_bytes())
        x,m,e=cp.load_state(root/item['field'],item['field_sha256'],fold.SCHEMA,a.plan_sha)
        index=root/item['index']
        reg=json.loads(index.read_bytes())
        cov=m['source_block_coverage']['full_section']
        require(point['checkpoint_file']==item['field']==str(Path(item['progress']).parent/pointer['checkpoint_file'])
                and point['checkpoint_sha256']==pointer['checkpoint_sha256']==item['field_sha256']
                and m['x_sha256']==point['x_sha256']==spec['x_sha256']==pointer['x_sha256']
                and m['h_mm']==spec['h_mm'] and m['C_mm']==spec['C_mm']
                and (m['status'],m['mode'],m['angle_deg'],m['K'],m['M'],m['order'])==('solved','fold',a.angle,65,9,order)
                and m['angular_extension_contract']==spec['contract'] and m['source_sha256']==fold.source_id(a,a.fold_plan)
                and m['latest_observation']==point['observation'] and point['observation']['all_fixed_coefficients']==3712
                and x.shape==(3720,) and reg['phase']=='full_section'
                and reg['contract_sha256']==cov['contract_sha256']==item['source_contract']
                and item['index_sha256']==cov['index_sha256'] and reg['completed']==reg['total']==cov['completed_blocks']==(328 if order==3 else 556),
                'Different restriction, source rule, saved tangent or field')
        fold.trusted_parent(m)
        levels[order]=dict(x=x,m=m,e=e,index=index,receipt=dict(producer=spec['producer'],manifest_sha256=digest,
                           full_H_index=item['index_sha256'],npz_sha256=item['field_sha256'],progress_sha256=item['progress_sha256']))
    require(np.array_equal(levels[3]['x'],levels[5]['x']),'Two registered source centers do not share the original field')
    return levels,digest


def measured_reference(a,p,plan,levels,tmp):
    spec = p['native_components']
    parts, audit, _ = surveyed.reference.load_metric(a,spec['source'],spec,3720,tmp)
    require(audit['source_K'] == 65 and audit['source_M'] == 9 and audit['done'] == 464
            and set(parts) == set(spec['component_sha256']) == {'membrane_per_h','bending_per_h3'}
            and all(radial.digest(v) == spec['component_sha256'][k] for k,v in parts.items()),
            'Different original 48-ring M9 natural components')
    base = fold.FreeShell(a.cache,*plan['original_grid'],plan['seed_h_mm'],grid_dir=a.grid_dir/'native')
    m5 = fold.nested_shell(base,65)
    m5._geom = fold.Q151Geometry.from_cache(a.cache)
    m7,_ = material.phase.angular.build(m5,7)
    old,_ = material.phase.angular.build(m7,9)
    H = old.h*parts['membrane_per_h'] + old.h**3*parts['bending_per_h3']
    old._reference = H
    solver = fold.PathSolver(old,SimpleNamespace(maxiter=0,stationarity=radial.GATE))
    off,rows,_,_,_,lift,D,_ = solver.control(p['degree'],True)
    require(D.shape == (3720,3712),'Different fixed section')
    rules, records = {}, {}
    raw = cp.grid_identity(old)
    for order,(x,m,e,g) in levels.items():
        evidence = surveyed.center.evidence(old,x,off,rows,e,m,raw,plan)
        residual = D.T@g
        require(np.max(abs(residual)) <= m['solver_tolerances']['inner'] and
                abs(lift[:,0]@g-m['latest_observation']['force_N']) < 1e-9,
                'Old reaction or fixed-section projected residual failed')
        rule = radial.RadialRule(old._geom,order,128,16 if order == 3 else 32)
        rules[order], evidence['source_axes'] = surveyed.center.original.polynomial(rule,old._geom,m['axes'])
        records[order] = dict(evidence=evidence,stored_gradient_sha256=radial.digest(g),
                              projected_inf=float(np.max(abs(residual))),projected_l2=float(np.linalg.norm(residual)))
    return old,lift,D,parts,rules,records


def prepare(a,p,tmp):
    levels,manifest_sha=parent(a,p,tmp)
    request=surveyed.radial.sha(a.base/p['screen_plan'])
    require(request==p['screen_plan_sha256'],'Different first-variation survey plan')
    original=json.loads((a.base/p['screen_plan']).read_bytes())
    require(original['actual']['producer']==p['center']['producer'] and original['degree']==p['angle_deg'] and
            original['x_sha256']==p['center']['x_sha256'] and original['fold_plan_sha256']==a.plan_sha,
            'Changed actual M9 source center')
    source_levels={}
    for order, row in levels.items():
        reg=json.loads(row['index'].read_bytes())
        part,=reg['members']['force']
        path=row['index'].parent/part['file']
        require(radial.sha(path)==part['sha256'] and part['start']==0 and part['stop']==3720,'Wrong original gradient')
        with np.load(path,allow_pickle=False) as buf:
            gradient=buf['values'].copy()
        source_levels[order]=(row['x'],row['m'],row['e'],gradient)
    old,lift,D,parts,rules,witnesses=measured_reference(a,original,a.fold_plan,source_levels,tmp)
    components={k:radial.digest(v) for k,v in parts.items()}
    del parts
    require(components==original['native_components']['component_sha256'], 'Different original 48-ring natural reference')
    mc=p['material_coordinates']
    folder,proof=archive.spectrum.fetch_members(a,mc['producer'],list(mc['members']),tmp)
    require(proof['receipt_sha256']==mc['manifest_sha256'] and proof['members']==mc['members'],
            'Different actual 35-direction survey')
    pair=json.loads((folder/'measured_material_work_pair.json').read_bytes())
    chart=json.loads((folder/'material_coordinate_replay.json').read_bytes())
    actual=json.loads((folder/'G5_measured_material_work.json').read_bytes())
    require(pair['h_mm']==p['center']['h_mm'] and pair['C_mm']==p['center']['C_mm'] and
            pair['original_x_sha256']==actual['center_x_sha256']==p['center']['x_sha256'] and
            pair['actual']['producer']==original['actual']['producer'] and chart['native_reference_h_mm']==old.h and
            chart['source_snapshot_sha256']==original['material_source'],'Different actual material dictionary')
    resolution=np.asarray([v['natural_normalized'] for v in actual['actual_work']],bool)
    require([v['angle'] for v in actual['actual_work']]==list(material.phase.DEGREES) and
            np.count_nonzero(resolution)==24 and pair['independently_rejected_both_sources']==[v['angle'] for v in actual['actual_work'] if v['engineering_stationarity_excluded']],
            'Different measured phase directions')
    total=None
    for name,power in (('membrane_per_h',1),('bending_per_h3',3)):
        reg=chart['measured_native_borders'][name]
        file=folder/reg['index_file']
        require(reg['completed']==35 and reg['index_sha256']==mc['members'][reg['index_file']] and reg['HVP_relative']<2e-8,
                'The measured native border is incomplete')
        with np.load(file,allow_pickle=False) as z:
            B=z['columns'].copy()
            require(B.shape==(3755,35) and np.isfinite(B).all() and int(z['done'])==35 and
                    str(z['contract'])==reg['contract'] and radial.digest(B)==reg['columns_sha256'],
                    'Different signed physical coordinate border')
        if total is None: total=old.h**power*B
        else: total+=old.h**power*B
    saved=dict(units=np.asarray(chart['geometry']['coordinate_units']),resolved=resolution,native_border=total)
    rank=dict(columns=[dict(native_reference_resolved=bool(v)) for v in resolution])
    native,geometry=material.phase.extend(old)
    model,off,rows,lift,allowed,_,rep=material.full_space(old,native,D,lift,saved,rank,a.angle)
    x=levels[3]['x']
    y=np.r_[x,np.zeros(24)]
    jets=[cp.max_relative(v,w) for v,w in zip(cp.sampled_jets(old,x),cp.sampled_jets(model,y),strict=True)]
    require(max(jets)<=1e-9 and max(abs(off+rows@y-[p['center']['C_mm'],0.]))<1e-8 and
            max(abs(model.gauge@y))<1e-8 and np.array_equal(y[:3720],x) and not np.any(y[3720:]),
            'New material coordinates changed the signed field or constraints')
    rep.update(original_center=p['center'],original_component_sha256=components,old_field_witnesses=witnesses,
               material_survey_manifest=proof['receipt_sha256'],center_manifest=manifest_sha,
               combined_reference_from_actual_unit_borders=True,embedded_physical_six_jet_relative=jets,
               true_35_snapshot_source_replay=geometry['true_snapshot_replay_max_by_jet'])
    radial.save(a.out/'material_registration.json',rep)
    return (model,off,rows,lift,allowed,y,cp.grid_identity(old),rules),levels

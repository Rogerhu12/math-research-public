"""Recover the two signed source tangents of the original-ring 90-degree M9 center and its material coordinates."""
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np

import fold_actual_64ring_M7_wall_phase_inputs_4f20805d as reference
import fold_actual_wall_angular_first_variation_4f20805d as source
import fold_measured_24_material_space_4f20805d as material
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
            and pair['angle_deg']==90 and pair['reference_seed_h_mm']==.024,'Unverified parent center')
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
                and (m['status'],m['mode'],m['angle_deg'],m['K'],m['M'],m['order'])==('solved','fold',90,65,9,order)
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


def prepare(a,p,tmp):
    levels,digest=parent(a,p,tmp)
    base=fold.FreeShell(a.cache,*a.fold_plan['original_grid'],a.fold_plan['seed_h_mm'],grid_dir=a.grid_dir/'native')
    m5=fold.nested_shell(base,65)
    m5._geom=fold.Q151Geometry.from_cache(a.cache)
    m7,_=material.phase.angular.build(m5,7)
    old,_=material.phase.angular.build(m7,9)
    spec=dict(p['center'],**p['natural'],manifest_sha256=digest)
    old._reference,h0=reference.measured_metric(a,spec,old,tmp)
    actions=old._reference@cp.reference_probes(old.size)
    old_solver=fold.PathSolver(old,SimpleNamespace(maxiter=0,stationarity=radial.GATE))
    _,_,_,_,_,lift,D,_=old_solver.control(90.,True)
    x=levels[3]['x']
    witnesses={}
    rules={}
    for order,row in levels.items():
        witnesses['G'+str(order)]=branch.inputs.physical_witness(old,x,row,actions)
        rule=radial.RadialRule(old._geom,order,128,16 if order==3 else 32)
        rules[order],_=branch.polynomial(rule,old._geom,row['m']['axes'])
        require(rules[order].meta==row['m']['axes'],'Original center quadrature did not replay')
    mc=p['material_coordinates']
    folder,proof=archive.spectrum.fetch_members(a,mc['producer'],list(mc['members']),tmp)
    require(proof['receipt_sha256']==mc['manifest_sha256'] and proof['members']==mc['members'],
            'Different material dictionary source')
    chart=json.loads((folder/'phase_chart.json').read_bytes())
    require(chart['coordinates_file_sha256']==mc['members']['phase_natural_coordinates.npz'],'Different chart and natural border')
    with np.load(folder/'phase_natural_coordinates.npz',allow_pickle=False) as z:
        require(str(z['contract'])==chart['contract'],'Different reference border contract')
        saved={k:z[k].copy() for k in ('units','resolved','native_border')}
    native,geometry=material.phase.extend(old)
    model,off,rows,lift,allowed,_,report=material.full_space(old,native,D,lift,saved,chart)
    y=np.r_[x,np.zeros(24)]
    jets=[cp.max_relative(v,w) for v,w in zip(cp.sampled_jets(old,x),cp.sampled_jets(model,y),strict=True)]
    C=levels[3]['m']['C_mm']
    require(max(jets)<=1e-9 and max(abs(off+rows@y-[C,0.]))<1e-8 and max(abs(model.gauge@y))<1e-8
            and np.array_equal(y[:3720],x) and not np.any(y[3720:]) and allowed.shape==(3744,3736),
            'The material embedding changed the signed field or its controls')
    report.update(original_center=p['center'],original_H0=h0,old_field_witnesses=witnesses,embedded_field_sha256=radial.digest(y),
                  embedded_physical_six_jet_relative=jets,all_35_previous_sixjet_replay=geometry['true_snapshot_replay_max_by_jet'],
                  material_coordinates=mc,retained_fixed_directions=3712,augmented_fixed_directions=3736,
                  fixed_wall_equilibrium_used_as_center_input=False)
    radial.save(a.out/'material_registration.json',report)
    return (model,off,rows,lift,allowed,y,cp.grid_identity(old),rules),levels

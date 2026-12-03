"""Recover the two signed full90 fields and their common native control and source G5 quadrature."""
import json
from pathlib import Path
import numpy as np

import amplitude_broad_L3_basis_4f20805d as broad
import amplitude_broad_L3_registered_rules_4f20805d as reading
import amplitude_real_L1_L2_distribution_4f20805d as received
import amplitude_real_L1_to_L2_three_anchors_4f20805d as previous
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial

require=previous.require


def signed(a,path,checksum):
    p=a.base/path
    require(radial.sha(p)==checksum,'Different frozen input '+path)
    return json.loads(p.read_bytes())


def states(a,request,tmp):
    config=signed(a,request['broad_plan'],request['broad_plan_sha256'])
    evidence=signed(a,request['broad_receipt'],request['broad_receipt_sha256'])
    prior=signed(a,config['L1_L2_diagnostic_plan'],config['L1_L2_diagnostic_plan_sha256'])
    geometry=signed(a,prior['L2_plan'],prior['L2_plan_sha256'])
    require(all(radial.sha(a.cache/k)==v for k,v in geometry['material'].items()),'Natural geometry changed')
    l2source=signed(a,prior['L2_received'],prior['L2_received_sha256'])
    olddoc=signed(a,config['full_L2_result_path'],config['full_L2_result_sha256'])
    newdoc=signed(a,request['broad_small'],evidence['result_sha256'])
    prog=signed(a,request['broad_progress'],evidence['progress_sha256'])
    records=[olddoc['field'],newdoc['field']]
    require(records[0]==newdoc['source_parent']==evidence['actual_L2_parent'] and
            records[1]==evidence['actual_L3_corrected'] and
            all(doc['G3_G5']['all_required_adjacent_2pct'] for doc in (olddoc,newdoc)) and
            newdoc['whole_source_and_retained_gradient_pass'],'Source point has a different physical identity')
    inputs=[(prior['L2_source'],l2source['receipt_sha256']),
            (request['broad_producer'],evidence['run_receipt_sha256'])]
    xs=[]
    for (producer,sha),record in zip(inputs,records,strict=True):
        member=record['member']
        path,proof=spectrum.fetch_members(a,producer,[member],tmp)
        require(proof['receipt_sha256']==sha and proof['members'][member]==record['npz_sha256'],
                'Different original physical state or archive')
        contract=record.get('contract',newdoc['source_contract'])
        xs.append(nested.checked_x(path/member,record['x_sha256'],contract))
    root=radial.FreeShell(a.cache,48,128,57,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    root._geom=radial.Q151Geometry.from_cache(a.cache)
    first=previous.mer.build(root,geometry['parent_knots'])
    old,basis2=previous.deeper.build(first,np.asarray(geometry['target_extra_positive_q']))
    model,basis3=broad.build(old,np.asarray(config['target_source_q']))
    signed_basis=prog['broad_basis']
    structural=('added_physical_coordinates','new_dimension','retained_meridional_columns','source_knot_indices',
                'positive_actual_knots','physical_parent_index_sha256','old_and_new_material_ring_q')
    require(all(signed_basis[k]==basis3[k] for k in structural),'The archived trial space changed')
    y2,transfer=previous.mer.embed(model,xs[0],90.)
    require(transfer['embedded_x_sha256']==newdoc['embedding']['embedded_x_sha256'] and
            radial.digest(xs[1])==records[1]['x_sha256'],'Field embedding differs from original full90 check')
    offset,rows=model.projected_equator(np.pi/2)
    for x in (y2,xs[1]):
        require(max(abs(offset+rows@x-[model.natural_C,0]))<1e-8 and max(abs(model.gauge@x))<1e-8,
                'Original body or equatorial controls differ')
    rules=[radial.RadialRule(root._geom,*spec) for spec in radial.RULES]
    operators={Path(v.__file__).name:radial.sha(Path(v.__file__)) for v in
               (broad,reading,reading.registration,received,previous,previous.mer,previous.deeper)}
    B=newdoc['material_B_registration']
    original={k:B[k]['original_x_sha256'] for k in ('full_L2','zero_L1','zero_L2')}
    embedded={k:B[k]['embedded_x_sha256'] for k in original}
    reproduce=nested.signature(dict(request=request['broad_plan_sha256'],script=request['broad_driver_sha256'],
        operators=operators,actual_parent=newdoc['source_parent'],axes=[r.meta for r in rules],basis=signed_basis,
        original_physical_fields=original,embedded=embedded))
    require(reproduce==newdoc['source_contract']==prog['contract'],'Original source G3/G5 axis bytes did not reproduce')
    pos=[r['G5']['G5_sampled_peak_locations'] for r in (olddoc,newdoc)]
    for d in pos:
        for hit in d.values():
            require(np.count_nonzero(rules[1].axes[hit['chart']][0]==hit['source_q'])==1,
                    'A signed 128-angle G5 peak is not on the recovered physical radial axis')
    return model,[y2,xs[1]],rules[1],[olddoc,newdoc],dict(common_source_contract=reproduce,
        original_q_sha256={ch:radial.digest(v[0]) for ch,v in rules[1].axes.items()},
        state_records=records,transfer_sha256=transfer['embedded_x_sha256'])

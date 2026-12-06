"""Compare the two measured 60 degree H.1 peak controls in the adjacent 3009-coordinate space."""
from pathlib import Path

import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as previous

shared, curve, radial, require = previous.shared, previous.curve, previous.radial, previous.require
CONTROLS = (0, 4)


def inputs(a, p, tmp):
    index = curve.inputs.document(a, p['original_source_index'])
    request = shared.document(a, p['resumed_3060_plan'])
    require(index['selected_controls'] == [0,2,3,4,5,24] and request['degree']==60 and
            request['priority']==[3,4,0] and request['control_index']==p['original_source_index'] and
            [index['curve_plan']['path'],index['curve_plan']['sha256']]==p['curve_plan'],
            'Different original control selection or saved 3060 response')
    # The six source rows stay in their recorded order. The third control is still being continued separately.
    source = previous.translation.translated(previous.inputs,[
        ("manifest['script_sha256']==radial.sha(Path(curve.__file__))",
         "manifest['script_sha256']==p['producer_script_sha256']"),
        ("p['curve_plan'][1] in manifest['job']['args']","p['resumed_3060_plan'][1] in manifest['job']['args']"),
        ("('H010',.1,30)","('H010',.1,60)"),
        ("base['plan']==p['curve_plan'][1]",
         "base['plan']==source_index['producer_plan'][1] and contract==source_index['contract']"),
        ("(base['h_mm'],base['degree'])==(.1,30)","(base['h_mm'],base['degree'])==(.1,60)"),
        ("sweep_ids=tuple(i for i in range(25) if i!=12)","sweep_ids=tuple(source_index['selected_controls'])"),
        ("fine['degree']==30 and fine['h_mm']==.1","fine['degree']==60 and fine['h_mm']==.1"),
        ("controls=dict(degree=30,target_mm=","controls=dict(degree=60,target_mm="),
        ("(24,60) and bank['missing_old_g'].shape==(24,2985)","(6,60) and bank['missing_old_g'].shape==(6,2985)"),
    ],IDS=CONTROLS,source_index=index)
    fields, base, physical = source(a,p,tmp)
    require(base['old_reference']==index['natural_reference'] and base['midpoint_transform']==index['midpoint_transform'],
            'Different H.1 natural matrix or midpoint coordinates')
    for i in CONTROLS:
        field=fields[i]
        expected=p['fields'][str(i)]
        fine=field['fine']
        require(fine['actual_field']==expected['fine'] and
                field['row']['x_sha256']==index['control_files'][str(i)]['original_x']==expected['original_x'] and
                all(v['qualified'] for v in fine['measured_sources'].values()),'Different accepted 3060 field')
        for tag in previous.TAGS:
            proof=field['origin'][tag]['measured_original_source']
            stored=index['sources'][tag]
            require(proof['shared_source_member']==stored['member'] and
                    proof['shared_source_sha256']==stored['sha256'] and
                    proof['completed_blocks']==stored['completed']==stored['total'] and
                    proof['gradient_3060_sha256']==expected['embedded_gradients'][tag],
                    'Different full gradient at the original zero-extended coefficients')
    return fields,base,physical


def run(a,p,tmp):
    require(radial.sha(Path(previous.__file__))==p['intermediate_solver'],'Different intermediate solver')
    solve=previous.translation.translated(previous.run,[
        ('off,A=model.projected_equator(np.deg2rad(30.));D=solver.control(30,True)[6]',
         'off,A=model.projected_equator(np.deg2rad(60.));D=solver.control(60,True)[6]'),
        ('degree=30,h_mm=.1','degree=60,h_mm=.1'),
        ("'H010_fixed30_two_intermediate_material_responses.json'","'H010_fixed60_two_intermediate_material_responses.json'"),
    ], IDS=CONTROLS,inputs=inputs,restore=shared.held.native.bind(previous.restore,__file__=__file__))
    return solve(a,p,tmp)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()

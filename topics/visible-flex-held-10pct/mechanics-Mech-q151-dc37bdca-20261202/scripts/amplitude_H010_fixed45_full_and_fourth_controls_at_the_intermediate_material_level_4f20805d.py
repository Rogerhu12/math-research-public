"""Compare the two measured 45 degree H.1 peak controls in the adjacent 3009-coordinate space."""
from pathlib import Path

import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as previous

shared, curve, radial, require = previous.shared, previous.curve, previous.radial, previous.require
CONTROLS = (4, 0)


def inputs(a, p, tmp):
    index = curve.inputs.document(a, p['original_source_index'])
    request = shared.document(a, p['resumed_3045_plan'])
    require(index['selected_controls'] == [0,3,4,5,24] and request['degree']==45 and
            request['priority']==list(CONTROLS) and request['control_index']==p['original_source_index'] and
            [index['curve_plan']['path'],index['curve_plan']['sha256']]==p['curve_plan'],
            'Different original control selection or saved 3045 response')
    # The archived producer has since gained another azimuth. Check its actual execution signature
    # from the immutable manifest, while using the present 3009-coordinate solver for these two fields.
    source = previous.translation.translated(previous.inputs,[
        ("manifest['script_sha256']==radial.sha(Path(curve.__file__))",
         "manifest['script_sha256']==p['producer_script_sha256']"),
        ("p['curve_plan'][1] in manifest['job']['args']","p['resumed_3045_plan'][1] in manifest['job']['args']"),
        ("('H010',.1,30)","('H010',.1,45)"),
        ("base['plan']==p['curve_plan'][1]",
         "base['plan']==source_index['producer_plan'][1] and contract==source_index['contract']"),
        ("(base['h_mm'],base['degree'])==(.1,30)","(base['h_mm'],base['degree'])==(.1,45)"),
        ("sweep_ids=tuple(i for i in range(25) if i!=12)","sweep_ids=tuple(source_index['selected_controls'])"),
        ("fine['degree']==30 and fine['h_mm']==.1","fine['degree']==45 and fine['h_mm']==.1"),
        ("controls=dict(degree=30,target_mm=","controls=dict(degree=45,target_mm="),
        ("(24,60) and bank['missing_old_g'].shape==(24,2985)","(5,60) and bank['missing_old_g'].shape==(5,2985)"),
    ],IDS=CONTROLS,source_index=index)
    fields, base, physical = source(a,p,tmp)
    require(base['old_reference']==index['natural_reference'] and base['midpoint_transform']==index['midpoint_transform'],
            'Different H.1 natural matrix or midpoint coordinates')
    for i in CONTROLS:
        field=fields[i]
        expected=p['fields'][str(i)]
        fine=field['fine']
        require(fine['actual_field']==expected['fine'] and fine['actual_field']['iteration']==81 and
                field['row']['x_sha256']==index['control_files'][str(i)]['original_x']==expected['original_x'] and
                all(v['qualified'] for v in fine['measured_sources'].values()),'Different accepted 3045 field')
        for tag in previous.TAGS:
            proof=field['origin'][tag]['measured_original_source']
            stored=index['sources'][tag]
            require(proof['shared_source_member']==stored['member'] and
                    proof['shared_source_sha256']==stored['sha256'] and
                    proof['completed_blocks']==stored['completed']==stored['total'] and
                    proof['gradient_3045_sha256']==expected['embedded_gradients'][tag],
                    'Different full gradient at the original zero-extended coefficients')
    return fields,base,physical


def run(a,p,tmp):
    require(radial.sha(Path(previous.__file__))==p['intermediate_solver'],'Different intermediate solver')
    solve=previous.translation.translated(previous.run,[
        ('off,A=model.projected_equator(np.deg2rad(30.));D=solver.control(30,True)[6]',
         'off,A=model.projected_equator(np.deg2rad(45.));D=solver.control(45,True)[6]'),
        ('degree=30,h_mm=.1','degree=45,h_mm=.1'),
        ("'H010_fixed30_two_intermediate_material_responses.json'","'H010_fixed45_two_intermediate_material_responses.json'"),
    ], IDS=CONTROLS,inputs=inputs,restore=shared.held.native.bind(previous.restore,__file__=__file__))
    return solve(a,p,tmp)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()

"""Measure the 3009-coordinate response between the two known full-amplitude 60 degree fields."""
from pathlib import Path

import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as previous
import amplitude_H020_fixed60_full_endpoint_from_its_measured_80th_field_4f20805d as owner

shared,curve,radial,require=previous.shared,previous.curve,previous.radial,previous.require
IDS=(0,)


def inputs(a,p,tmp):
    evidence=curve.inputs.document(a,p['original_source_index'])
    physical=curve.inputs.document(a,evidence['curve_plan'])
    resume_plan=shared.document(a,p['original_resume_plan'])
    require(evidence['selected_controls']==[0,24] and evidence['controls']['0']['current']['iteration']==80
            and resume_plan['control_index']==p['original_source_index']
            and resume_plan['physical_archive']==evidence['archive'] and resume_plan['priority']==[0]
            and resume_plan['curve_contract']==evidence['contract'] and
            resume_plan['own_material_plan']==physical['own_material_plan'] and
            evidence['curve_plan']['sha256']==p['curve_plan'][1],
            'Different two-row original field, resumed endpoint or material model')
    # The signed endpoint archive contains the original source rows and the subsequently relaxed 3045 field.
    # Use the first row only after checking the old displacement and the full force identities on both rules.
    fixed=previous.translation.translated(previous.inputs,[
        ('radial.sha(Path(curve.__file__))','radial.sha(Path(producer.__file__))'),
        ("p['curve_plan'][1] in manifest['job']['args']","p['original_resume_plan'][1] in manifest['job']['args']"),
        ("('H010',.1,30)","('H020',.2,60)"),
        ("base['plan']==p['curve_plan'][1]","base['plan']==evidence['producer_plan'][1] and contract==evidence['contract']"),
        ("(base['h_mm'],base['degree'])==(.1,30)","(base['h_mm'],base['degree'])==(.2,60)"),
        ('sweep_ids=tuple(i for i in range(25) if i!=12)',"sweep_ids=tuple(evidence['selected_controls'])"),
        ("fine['degree']==30 and fine['h_mm']==.1","fine['degree']==60 and fine['h_mm']==.2"),
        ('controls=dict(degree=30,target_mm=', 'controls=dict(degree=60,target_mm='),
        ('(24,60) and bank[\'missing_old_g\'].shape==(24,2985)',
         '(2,60) and bank[\'missing_old_g\'].shape==(2,2985)'),
    ],producer=owner,IDS=IDS,evidence=evidence)
    fields,base,plan=fixed(a,p,tmp)
    v=fields[0];f=v['fine']['actual_field']
    require(f['iteration']==81 and f['x_sha256']==p['fine_x'] and f['g_sha256']==p['fine_gradient']
            and all(o['qualified'] for o in v['fine']['measured_sources'].values()) and
            v['row']['x_sha256']==evidence['controls']['0']['original_x'] and
            v['fine']['target_C_mm']==plan['C0_mm'],'Different measured full-amplitude response')
    for tag in previous.TAGS:
        owner_doc=v['origin'][tag]['measured_original_source']
        source=evidence['sources'][tag]
        row=source['fields']['0']
        require(source['completed']==source['total']==owner_doc['completed_blocks'] and
                owner_doc['shared_source_member']==source['member'] and owner_doc['shared_source_sha256']==source['sha256']
                and owner_doc['gradient_3045_sha256']==row['full_g']==resume_plan['initial_gradient'][tag]
                and owner_doc['original_field']==row['original_x']==resume_plan['original_x'],
                'Different zero-extended original field or full 3045 gradient')
    return fields,base,plan


def run(a,p,tmp):
    require(radial.sha(Path(previous.__file__))==p['intermediate_solver'],'Different fixed-control material solver')
    solve=previous.translation.translated(previous.run,[
        ('curve.own_H010.owner.own_model(a,own,tmp)','shared.old_model(a,own,tmp)'),
        ('off,A=model.projected_equator(np.deg2rad(30.));D=solver.control(30,True)[6]',
         'off,A=model.projected_equator(np.deg2rad(60.));D=solver.control(60,True)[6]'),
        ('degree=30,h_mm=.1','degree=60,h_mm=.2'),
        ("'H010_fixed30_two_intermediate_material_responses.json'","'H020_fixed60_full_intermediate_material_response.json'")],
        IDS=IDS,inputs=inputs,restore=shared.held.native.bind(previous.restore,__file__=__file__))
    return solve(a,p,tmp)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()

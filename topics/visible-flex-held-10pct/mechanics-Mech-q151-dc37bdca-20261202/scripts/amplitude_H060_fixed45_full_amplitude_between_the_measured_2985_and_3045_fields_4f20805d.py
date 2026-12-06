"""Measure the H.6 full 45-degree endpoint in its original intermediate physical displacement space."""
from copy import copy
import inspect
from pathlib import Path
from types import SimpleNamespace

import amplitude_H040_H080_thirtieth_degree_two_measured_middle_surface_controls_at_3009_4f20805d as middle
import amplitude_H060_three_measured_full_amplitude_fields_on_own_material_space_4f20805d as measured


old,require,radial = middle.intermediate,middle.require,middle.radial
translate = old.translation.translated


def source_field(a, case, tmp):
    evidence=measured.inputs.document(a,case['source_receipt'])
    plan=measured.inputs.document(a,evidence['original_producer_plan'])
    require((plan['body'],plan['h_mm'],plan['size'])==('H060',.6,'H150') and
            evidence['body']==plan['body'] and evidence['h_mm']==plan['h_mm'] and
            evidence['selected_controls']==[[45,0],[60,0],[90,0]] and
            evidence['recovered_stationary_controls']==[45] and
            all(radial.sha(a.base/k)==v for k,v in plan['operators'].items()),
            'Different original H.6 maximum amplitudes')
    fields, records=measured.recover(a, plan, tmp)
    row=records[45]
    item=evidence['controls']['45']
    require(item['qualified'] and item['current']['iteration']==61 and
            item['original_parent']==row['actual_parent'] and row['i']==0 and row['degree']==45 and
            item['original_source_document']==row['original_document'] and item['original_x']==row['x_sha256'] and
            row['actual_parent']==plan['controls'][0]['parent'] and fields[45]['controls']['target_mm']==plan['C0_mm'],
            'Different original branch, full amplitude or 3045 field')
    # The common middle-space reader uses each field's own source rows and the complete fine response.
    src=inspect.getsource(middle.source_field)
    begin=src.index('    receipt=peak.inputs.document')
    end=src.index("    path=tmp/'selected.zip'")
    original_header=src[begin:end]
    return translate(middle.source_field,[
        (original_header,"    receipt,selection,parent,row=physical_inputs\n"
         "    seq,key,index=45,'45',0\n    item=receipt['controls'][key]\n"),
        ('sorted(100*d+i for d,i in receipt[\'selected_controls\'])',
         'sorted(d for d,i in receipt[\'selected_controls\'])'),
        ("[receipt['contract'],30,index,row['x_sha256']]", "[receipt['contract'],45,index,row['x_sha256']]"),
        ("(receipt['h_mm'],30,3045,3037)", "(receipt['h_mm'],45,3045,3037)"),
        ("abs(fine['target_C_mm']-row['C_mm'])<1e-8", "fine['target_C_mm']==selection['C0_mm']")],
        physical_inputs=(evidence,plan,fields[45],row))(a,case,tmp)


def model(a, phys, tmp):
    root,point,original,x,_,witness=measured.owner.checked_source(a,phys,tmp)
    shell,solver,rules,_,_=measured.owner.original_model(a,phys,tmp,root,point,original,x,witness)
    return shell,solver,rules,dict(old_matrix_sha256=radial.digest(shell._reference))


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()) and
            (p['control']['body'],p['control']['index'])==('H060',0),'Different middle-space source program')
    physical=dict(request=a.plan_sha,cases=[p['control']],degrees=[45],dimensions=[2985,3009,3045],fixed_C_S=3001)
    measured.owner.native.bind(old.restore,__file__=__file__)(a,physical,tmp)
    radial.save(a.out/'intermediate_identity.json',physical)
    child=copy(a)
    child.out=a.out/'material_models'/'H060'
    child.out.mkdir(parents=True,exist_ok=True)
    solve=translate(middle.solve,[
        ("native=dict(physical,accepted_joint_matrix_sha256=selection['joint_matrix'])\n    model,solver,rules,reference=shared.old_model(a,native,tmp)",
         "model,solver,rules,reference=own_model(a,physical,tmp)"),
        ("D=solver.control(30,True)[6]","D=solver.control(45,True)[6]"),
        ("model.projected_equator(np.deg2rad(30.))","model.projected_equator(np.deg2rad(45.))"),
        ("'%s_a30_i%02d'","'%s_a45_i%02d'"),
        ("degree=30,index=case['index']","degree=45,index=case['index']")],
        source_field=source_field,own_model=model)
    correct=old.corrector()
    correction=correct.__globals__['correct']
    longer=translate(correction.krylov.krylov,[('for j in range(3):','for j in range(24):'),
        ('if j==2 or relative<=.25:','if j==23 or relative<=.25:')])
    correction.krylov=SimpleNamespace(krylov=longer)
    result=solve(child,p['control'],tmp,a.out,correct)
    radial.save(a.out/'H060_45_full_endpoint_intermediate_material_response.json',result)


if __name__=='__main__':
    measured.owner.native.bind(measured.shared.held.joint.main,run=run)()

"""Keep the old Cartesian tangent at its own field and fill the added material rows and columns."""
import json

import numpy as np

import fold_a60_M11_actual_connected_pair_source_archives_4f20805d as archive
import fold_a90_M13_retained_source_at_an_embedded_M11_field_4f20805d as template

changed=archive.previous.changed
require=archive.require


def arrays(index,dimension):
    header=json.loads(index.read_bytes())
    if 'mixed_action' not in header['members']:
        return template.full_arrays(index,dimension)
    length=header['members']['witness_gradient'][-1]['stop']
    require(length==16,'Missing original chord or material witness')
    return template.prior.prior.inputs.unpack(index,dimension,
        dict(mixed_action=(dimension,),witness_gradient=(2,8),witness_energy=(2,)))


def source_factory(fields,keep,add):
    first='expected_ids=np.array([23*65*3+i for i in (0,14,15,38)]+\n                          [(m*65+k)*3+j for m,k,j in ((0,0,0),(11,32,1),(22,64,2))])'
    expand=changed(template.bordered,[
        ('len(x)==5304 and D.shape==(5304,5296) and len(keep)==4524',
         'len(x)==4525 and D.shape==(4525,4516) and len(keep)==3745'),
        ("full_arrays(parent['index'],4524)","full_arrays(parent['index'],3745)"),
        (first,'expected_ids=np.array([3705,3719,3720,3743,3744,0,1852,3704])'),
        ('witness_gradient=np.zeros((2,7))','witness_gradient=np.zeros((2,8))'),
        ('prior.new.incremental_basis(view.basis)','incremental(view.basis)'),
        ('cross.rectangle(view,t,23)','cross.rectangle(view,t,19)'),
        ('cross.rectangle(view,t.swapaxes(-1,-2),23)','cross.rectangle(view,t.swapaxes(-1,-2),19)'),
        ("proof.update(M11_source=parent['sha'],M11_index=radial.sha(parent['index'])",
         "proof.update(M9_source=parent['sha'],M9_index=radial.sha(parent['index'])"),
        ("'original M11 plus measured M13 columns'","'original M9 plus measured M11 columns'"),
        ('selected_M13_action_relative=action_error','selected_M11_action_relative=action_error'),
        ("answer[0]['retained_M11_block']=proof","answer[0]['retained_M9_block']=proof")],
        incremental=archive.frame.incremental_basis,full_arrays=arrays)
    constructor=changed(template.make_solver,[
        ("'K=65,M=13,angle_deg=90'","'K=65,M=11,angle_deg=60'"),
        ("('M9/F15 plus 24 true F5 displacements'",
         "('reference_seed_h_mm=.024','reference_seed_h_mm=.028'),\n             ('M9/F15 plus 24 true F5 displacements'"),
        ('M13/F15 retaining the 24 measured F5 displacements',
         'M11/F15 retaining 24 measured F5 displacements and the original affine chord')],bordered=expand)
    return constructor(fields,keep,add)

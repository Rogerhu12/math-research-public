"""Complete only the K81 M10/M11 rectangular tangent at identical measured M9 fields."""
import fold_a30_K81_M11_connected_pair_archived_fields_4f20805d as archive
import fold_a90_M13_retained_source_at_an_embedded_M11_field_4f20805d as template

own=archive.own
adapt=own.adapter.translated
branch,fold,require=own.branch,own.fold,own.require


def source_factory(fields,kept,added):
    # Both Cartesian rectangles depend on the actual Fourier and spline orders of the sampled basis.
    # The read side restores the full M9 physical arrays and changes no retained derivative entries.
    extended=adapt(template.bordered,[
        ('len(x)==5304 and D.shape==(5304,5296) and len(keep)==4524 and len(add)==780',
         'len(x)==5628 and D.shape==(5628,5620) and len(keep)==4656 and len(add)==972'),
        ("full_arrays(parent['index'],4524)","full_arrays(parent['index'],4656)"),
        ('23*65*3+i','19*81*3+i'),('(m*65+k)*3+j','(m*81+k)*3+j'),
        ('(11,32,1),(22,64,2)','(9,40,1),(18,80,2)'),
        ('prior.new.incremental_basis(view.basis)','incremental(view.basis)'),
        ("row['force'][add]+=fg[:780]","row['force'][add]+=fg[:972]"),
        ("row['witness_gradient'][0]+=fg[780:]","row['witness_gradient'][0]+=fg[972:]"),
        ("row['force_bend'][add]+=gb[:780]","row['force_bend'][add]+=gb[:972]"),
        ("row['witness_gradient'][1]+=gb[780:]","row['witness_gradient'][1]+=gb[972:]"),
        ('cross.rectangle(view,t,23)','cross.rectangle(view,t,19)'),
        ('cross.rectangle(view,t.swapaxes(-1,-2),23)','cross.rectangle(view,t.swapaxes(-1,-2),19)'),
        ("proof.update(M11_source=parent['sha'],M11_index=radial.sha(parent['index'])",
         "proof.update(M9_source=parent['sha'],M9_index=radial.sha(parent['index'])"),
        ("'original M11 plus measured M13 columns'","'original M9 plus measured M11 columns'"),
        ('selected_M13_action_relative=action_error','selected_M11_action_relative=action_error'),
        ("answer[0]['retained_M11_block']=proof","answer[0]['retained_M9_block']=proof")],
        incremental=own.incremental)
    constructor=adapt(template.make_solver,[
        ("'K=65,M=13,angle_deg=90'","'K=81,M=11,angle_deg=30'"),
        ("('M9/F15 plus 24 true F5 displacements'", "('reference_seed_h_mm=.024','reference_seed_h_mm=.05'),\n"
         "             ('M9/F15 plus 24 true F5 displacements'"),
        ('M13/F15 retaining the 24 measured F5 displacements','M11/F15 retaining the 24 measured F5 displacements')
    ],bordered=extended)
    return constructor(fields,kept,added)

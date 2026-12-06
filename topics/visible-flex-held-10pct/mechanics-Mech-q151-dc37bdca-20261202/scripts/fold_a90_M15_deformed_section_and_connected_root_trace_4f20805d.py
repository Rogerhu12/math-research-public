"""Complete the M15 section at an archived M13 field and trace a root from a common M15 section."""
import numpy as np

import fold_a90_M13_connected_pair_from_measured_added_work_4f20805d as previous
import fold_a90_M15_retained_M13_and_new_modes_4f20805d as larger

require, radial = previous.require, previous.radial
translate = larger.adapters.translated


def source_solver(fields, keep, added):
    border = previous.border
    expect_ids = ('expected_ids=np.array([23*65*3+i for i in (0,14,15,38)]+\n'
                  '                          [(m*65+k)*3+j for m,k,j in ((0,0,0),(11,32,1),(22,64,2))])')
    new_ids = ('expected_ids=np.array([27*65*3+i for i in (0,14,15,38)]+\n'
               '                          [(m*65+k)*3+j for m,k,j in ((0,0,0),(13,32,1),(26,64,2))])')
    expand = translate(border.bordered, [
        ('len(x)==5304 and D.shape==(5304,5296) and len(keep)==4524',
         'len(x)==6084 and D.shape==(6084,6076) and len(keep)==5304'),
        ("full_arrays(parent['index'],4524)", "full_arrays(parent['index'],5304)"),
        (expect_ids,new_ids),
        ('prior.new.incremental_basis(view.basis)','larger.incremental_basis(view.basis)'),
        ('cross.rectangle(view,t,23)','cross.rectangle(view,t,27)'),
        ('cross.rectangle(view,t.swapaxes(-1,-2),23)','cross.rectangle(view,t.swapaxes(-1,-2),27)'),
        ('        action_error=None\n        if known is not None:',
         "        action_error=None\n        if known is not None:\n"
         "            require(np.array_equal(result['force'],known['g']),'Different archived M15 force')\n"
         "        if known is not None and 'trial' in known:"),
        ("proof.update(M11_source=parent['sha'],M11_index=radial.sha(parent['index'])",
         "proof.update(M13_source=parent['sha'],M13_index=radial.sha(parent['index'])"),
        ('original M11 plus measured M13 columns','original M13 plus measured M15 columns'),
        ('selected_M13_action_relative=action_error','selected_M15_action_relative=action_error'),
        ("answer[0]['retained_M11_block']=proof","answer[0]['retained_M13_block']=proof")],larger=larger)
    constructor=translate(border.make_solver,[
        ("'K=65,M=13,angle_deg=90'","'K=65,M=15,angle_deg=90'"),
        ('M13/F15 retaining the 24 measured F5 displacements','M15/F15 retaining the 24 measured F5 displacements')
    ],bordered=expand)
    return constructor(fields,keep,added)


def choose_seed(archive_x,current,old_middle,predicted,known,C,off,A,L,norm):
    # Compare only starting points. Each accepted step still uses its own true material forces and connection checks.
    guess=archive_x.copy()
    if norm(guess-current-predicted)<=norm(predicted):
        return guess
    candidates=[archive_x+(current-old_middle)]
    if known is not None and 'relaxed' in known:
        step=known['response'].get('quadratic_step')
        if step is not None and np.isfinite(step):
            probe=archive_x+step*known['relaxed']
            probe+=L@([C,0.]-off-A@probe)
            candidates.append(probe)
    return min(candidates,key=lambda x:norm(x-current-predicted))


def methods():
    section=translate(previous.section,[
        ("record['transported_initial_M13_x']","record['transported_initial_M15_x']"),
        ('The actual M13 fixed section is incomplete','The actual M15 fixed section is incomplete')])
    first="""            if np.array_equal(current['x'],original_middle):
                guess=archive_seed.copy()
            else:
                guess=archive_seed+(current['x']-original_middle)"""
    trial="""            predicted=(C-current['m']['C_mm'])*current['w']
            guess=choose_seed(archive_seed,current['x'],original_middle,predicted,parents[role,5][0]['known'],
                              C,off,A,L,norm)"""
    trace=translate(previous.prior.prior.previous.trace,[
        (first,trial),("role+'-M11-'","role+'-M15-'"),
        ('Repeated M11 amplitude control','Repeated M15 amplitude control'),
        ("from_same_M11_middle=middle['sha'],fixed_section=4516",
         "from_same_M15_middle=middle['sha'],fixed_section=6076")],section=section,choose_seed=choose_seed)
    return section,trace


def barrier_and_residuals(roots,histories,old):
    by_rule={}
    for tag in ('G3','G5'):
        energies={role:point['summary']['by_rule'][tag]['source_observables'] for role,point in roots.items()}
        amounts={key:energies['saddle'][key]-energies['minimum'][key] for key in ('energy_J','membrane_J','bending_J')}
        reference=old['by_rule'][tag]['saddle_minus_well']['energy_J']
        delta=amounts['energy_J']
        distance=abs(delta-reference)
        scales={role:history['accepted_root']['accuracy']['local_energy_correction_scales'][tag]
                for role,history in histories.items()}
        scale=sum(value for info in scales.values() for value in (info['fixed_face_residual_J'],info['radial_residual_J']))
        target=.02*abs(delta)
        engineering={}
        for name,old_name in (('minimum','well'),('saddle','saddle')):
            now=roots[name]['summary']['by_rule'][tag]
            prior=old['roots'][old_name]['by_rule'][tag]
            quantities={key:(prior['source_observables'][key],now['source_observables'][key])
                        for key in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')}
            quantities.update({key:(prior[key],now[key]) for key in ('C_mm','k_N_per_mm')})
            engineering[old_name]={}
            for key,(coarse,fine) in quantities.items():
                absolute=abs(fine-coarse)
                engineering[old_name][key]=dict(M13=coarse,M15=fine,absolute_difference=absolute,
                    relative_to_M15=absolute/abs(fine) if fine else None,within_2pct=bool(absolute<=.02*abs(fine)))
        by_rule[tag]=dict(M13_barrier_J=reference,M15_saddle_minus_well_J=amounts,endpoint_comparisons=engineering,
            absolute_barrier_difference_J=distance,relative_to_M15=distance/abs(delta) if delta else None,
            adjacent_barrier_within_2pct=bool(delta>0 and distance<=target),
            two_percent_of_actual_M15_barrier_J=target,endpoint_local_correction_scales_J=scales,
            combined_local_quadratic_scale_J=scale,local_scale_over_2pct=scale/target if target else None,
            scope='The two-rule measurements use the connected M15 equilibria. The local residual-energy scales use the measured tangent at each final field.')
    return by_rule

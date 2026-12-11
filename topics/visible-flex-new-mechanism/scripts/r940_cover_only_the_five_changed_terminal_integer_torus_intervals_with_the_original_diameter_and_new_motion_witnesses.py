"""Cover the actual full terminal step and the previously priced smaller step compatible with the third frozen-translation tensor."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import cover_released_conformal as tube
import conformal_weighted_area as conformal
import change_the_terminal_marked_class_of_the_actual_integer_torus as terminal
from selected_actual_changed_terminal_integer_torus import ID,ZIP

OUT='continuous_geometry_and_directed_markers_for_two_actual_changed_torus_endings.json'
PAR='terminal_integer_nets_and_marked_matrices_for_the_two_actual_torus_endings.npz'
FROZEN=.3221719308253812


def main():
    ctx.prec=188;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    receipt=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if receipt['run']!=ID or receipt['sha256']!=ZIP:raise ArithmeticError('different terminal search')
    rec=json.loads((p/terminal.OUT).read_text())
    if not rec['finished'] or rec['selected']<0 or not rec['endpoint']['valid']:raise ArithmeticError('no accepted terminal world')
    older=terminal.ID,terminal.ZIP
    try:
        terminal.ID,terminal.ZIP=ID,ZIP;base,interior=terminal.restore()
    finally:terminal.ID,terminal.ZIP=older
    K,tt,g,_,_,ep,*_=base;mp=g['maps']
    if terminal.fit.digest(K)!=rec['parent_world']:raise ArithmeticError('different unchanged interior')
    with np.load(p/terminal.PAR) as f:
        ids=f['indices'].copy();bank=f['coefficient_ticks'].copy();full=f['terminal_integer_world'].copy()
        if ids[0]!=327 or f['selected']!=rec['selected'] or not np.array_equal(full[0],K[327]):raise ArithmeticError('different terminal seam')
    kfull=rec['selected'];scores=np.array(rec['finite']);H=np.array(rec['terminal_marked'])
    admissible=[i for i in range(1,len(H)) if max(scores[i,2:4])<=FROZEN and max(scores[i,4:7])<1. and H[i]<H[0]]
    order=sorted(admissible,key=lambda i:H[i])
    mat=json.loads((p/'directed_marked_energies_of_the_second_accepted_one_thirty_second_world.json').read_text())
    initial=list(map(arb,mat['matrices'][list(map(int,mat['knots'])).index(0)]))
    report=dict(parent=rec['parent_world'],original_initial_net=rec['initial_net_sha'],trials={},smaller_selected=None,finished=False)
    data={};modes=terminal.local.wave_coefficients()
    def save():
        terminal.fit.report(o,OUT,report)
        np.savez_compressed(o/PAR,original=rec['parent_world'],indices=ids,**data)
    proposed=K.copy();proposed[327:]=full
    if terminal.fit.digest(proposed)!=rec['world_sha']:raise ArithmeticError('different selected raw terminal')
    choices=[(kfull,proposed,rec['endpoint'],rec['directed_terminal_after'])]
    for i in order:
        if i==kfull:continue
        family,gain=rec['variants'][i];Y=terminal.new_knots(K,tt,ids,bank[family],modes,gain)
        marks=terminal.end_bounds(K[0],K[-1],Y[-1],mp['centers'][-1],g,ep)
        if not marks['valid']:continue
        M,n=terminal.local.directed.integrate([Y[-1]],o)
        l,u=terminal.local.directed.distance(initial,M[0])
        report.update(smaller_selected=i,smaller_integral_work=n,smaller_directed_matrix=list(map(str,M[0])),
            smaller_strict_improvement=bool(u<arb(rec['directed_terminal_before'][0])))
        choices.append((i,Y,marks,list(map(str,[l,u]))));break
    raw_cpp=conformal.area.CPP;original=tube.report
    for i,Y,marks,bounds in choices:
        name=str(i);digest=terminal.fit.digest(Y)
        report['trials'][name]=dict(raw_world=digest,ending=marks,marked_0_terminal=bounds,
            local_frozen_sides=scores[i,2:4].tolist(),local_induced_sides=scores[i,:2].tolist(),
            finite_geometry=scores[i,4:7].tolist(),gain=rec['variants'][i])
        data['ending_'+name]=Y[327:].copy();save()
        tube.actual=lambda:(Y[327:],tt[327:],mp,ep);conformal.area.CPP=raw_cpp
        def write(directory,unused,value):
            report['trials'][name].update(focal_remaining=value['focal_remaining'],pair_remaining=value['pair_remaining'],
                focal_local_slabs=value['focal_phases'],pair_local_slabs=value['pair_phases'],
                five_slabs_proved=value['focal_remaining']==0 and value['pair_remaining']==0)
            original(directory,'five_slab_ending_'+name+'.json',value)
        tube.report=write;tube.main()
        for fn in ('remaining-full-step-focal.txt','remaining-full-step-doubly-normal.txt',
                'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz','continuous-new-full-step-slab-counts.txt'):
            source=o/fn
            if source.exists():source.rename(o/('ending_'+name+'_'+fn))
        save()
    report['finished']=True;save()
    print('two exact terminal shapes before combining disjoint physical time supports',report,flush=True)


if __name__=='__main__':main()

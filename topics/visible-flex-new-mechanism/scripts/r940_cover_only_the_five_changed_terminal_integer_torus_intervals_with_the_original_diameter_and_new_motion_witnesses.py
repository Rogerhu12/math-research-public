"""Cover the five terminal intervals of a genuinely changed integer torus without repeating earlier intervals."""
import json
from pathlib import Path

import numpy as np
from flint import ctx

import cover_released_conformal as tube
import change_the_terminal_marked_class_of_the_actual_integer_torus as terminal
from selected_actual_changed_terminal_integer_torus import ID,ZIP

OUT='continuous_geometric_bounds_of_the_five_changed_terminal_integer_torus_slabs.json'


def main():
    ctx.prec=188;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    receipt=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if receipt['run']!=ID or receipt['sha256']!=ZIP:raise ArithmeticError('different terminal search')
    rec=json.loads((p/terminal.OUT).read_text())
    if not rec['finished'] or rec['selected']<0 or not rec['endpoint']['valid']:
        raise ArithmeticError('terminal search has no accepted physical update')
    older=terminal.ID,terminal.ZIP
    try:
        terminal.ID,terminal.ZIP=ID,ZIP
        base,interior=terminal.restore()
    finally:terminal.ID,terminal.ZIP=older
    K,tt,g,_,_,ep,*_=base
    if terminal.fit.digest(K)!=rec['parent_world']:raise ArithmeticError('different unchanged interior')
    with np.load(p/terminal.PAR) as f:
        idx=int(f['indices'][0]);P=f['terminal_integer_world']
        if idx!=rec['unchanged_through_knot'] or f['selected']!=rec['selected'] or not np.array_equal(P[0],K[idx]):
            raise ArithmeticError('different terminal seam')
        K[idx:]=P
    if terminal.fit.digest(K)!=rec['world_sha']:raise ArithmeticError('false complete integer world')
    m=g['maps']
    np.savez_compressed(o/'complete_integer_world_and_pole_map_after_both_real_marked_class_changes.npz',
        integer_world=K,clock=tt,pole_knots=m['knots'],pole_centers=m['centers'],pole_denominator=m['denominator'],
        world_sha=rec['world_sha'],parent_sha=rec['parent_world'])
    tube.actual=lambda:(K[idx:],tt[idx:],m,ep)
    report=tube.report
    def write(o,name,result):
        result.update(physical_world=rec['world_sha'],initial_diameter_upper=ep['initial_physical_diameter'],
            terminal_signed=rec['endpoint']['signed'],terminal_image=rec['endpoint']['image'],
            new_terminal_marked_range=rec['directed_terminal_after'],terminal_slabs=list(range(idx,len(tt)-1)),
            terminal_slabs_pass=bool(result['focal_remaining']==0 and result['pair_remaining']==0),
            inherited_interior=rec['parent_world'],interior_search_selected=interior['selected'])
        report(o,OUT,result)
    tube.report=write;tube.main()


if __name__=='__main__':main()

"""Prove only the changed continuous time slabs of the physically localized integer torus."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import cover_released_conformal as tube
import localized_confirmed_marked_class_on_original_integer_spline as current
from selected_actual_local_marked_torus import ID,ZIP

OUT='continuous_geometry_of_only_the_changed_integer_torus_slabs_with_certified_original_complement.json'


def main():
    ctx.prec=188
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    m=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if m['run']!=ID or m['sha256']!=ZIP:raise ArithmeticError('different returned marked-class search')
    tr=json.loads((p/current.OUT).read_text())
    if not tr['finished'] or tr['selected']<0 or tr['source']!=current.saved.WORLD:
        raise ArithmeticError('no selected new physical slabs')
    with np.load(p/'second_accepted_one_thirty_second_world_and_rational_pole_map.npz') as f:
        K=f['integer_world'].copy();tt=f['clock'].copy()
        maps=dict(centers=f['pole_centers'].copy(),knots=f['pole_knots'].copy(),denominator=int(f['pole_denominator']))
    if current.fit.digest(K)!=current.saved.WORLD:raise ArithmeticError('different originally certified closed world')
    first,last=tr['affected_raw_slabs'];past=last+1;ep=tr['unchanged_endpoint_proof']
    with np.load(p/current.PAR) as f:
        P=f['affected_integer_world'].copy()
        if (int(f['selected'])!=tr['selected'] or P.shape!=K[first:past+1].shape or
                not np.array_equal(K[[first,past]],P[[0,-1]])):
            raise ArithmeticError('different transition knots at the old certified interface')
    K[first:past+1]=P
    if current.fit.digest(K)!=tr['world_sha']:raise ArithmeticError('complete reconstructed physical hash')
    data=(K[first:past+1],tt[first:past+1],maps,ep)
    tube.actual=lambda:data
    original=tube.report
    def report(path,name,values):
        complete=values['focal_remaining']==0 and values['pair_remaining']==0
        values.update(original_integer_world=tr['source'],selected_world=tr['world_sha'],
            full_indices=list(range(first,past)),already_certified_unchanged_slabs=len(tt)-1-(past-first),
            original_initial_diameter=ep['initial_physical_diameter'],true_terminal_motion=[v['lower'] for v in ep['signed']],
            image_lower=ep['image_motion'],selected_marked_bounds=tr['new_marked_range'],
            all_time_thickness_proved=complete)
        original(path,OUT,values)
        print('continuous local world with certified unchanged complementary time intervals',values,flush=True)
    tube.report=report
    np.savez_compressed(out/'full_integer_world_and_pole_map_after_the_local_marked_phase_response.npz',
        integer_world=K,clock=tt,pole_knots=maps['knots'],pole_centers=maps['centers'],pole_denominator=maps['denominator'],
        original=current.saved.WORLD,world_sha=tr['world_sha'],global_index_offset=first)
    tube.main()


if __name__=='__main__':main()

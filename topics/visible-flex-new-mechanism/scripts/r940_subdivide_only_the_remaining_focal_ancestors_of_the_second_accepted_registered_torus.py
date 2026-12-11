"""Recover the second accepted integer world from its actual saved updates and check its open focal bins."""
from pathlib import Path
import hashlib
import inspect
import json
import numpy as np

import actual_remaining_successive_cells as cells
import three_pending_true_one_thirty_second_slabs as prior
import finite_physical_knot_graph as knots
from actual_integrable_successor_validator import load_actual
from large_periodic_world_loads import Projector

ID=48706795634
ZIP='873a645b26621a1e4e28b7de29e95fdd2e5b75acafe4b776eb6203da2aaac3b1'
WORLD='6066425ec406d16f26eb038b8a27889c66fe72b4a1eb0ea14915014b55f04ec4'
OUT='continuous_geometry_of_the_actual_second_accepted_one_thirty_second_torus.json'


def digest(K):return hashlib.sha256(K.astype('<i8').tobytes()).hexdigest()


def actual():
    p=Path('previous')
    bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if bound['run']!=ID or bound['sha256']!=ZIP:raise ArithmeticError('unexpected covered physical world')
    (half,ts,maps,_),_,_=load_actual()
    proj=Projector()
    with np.load(p/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz') as z:
        K=proj.world(half,z['selected_ticks'])
    first=json.loads((p/'the_physical_full_three_gram_gauss_newton_correction_relative_to_one_fixed_positive_spatial_section_metric.json').read_text())
    if first['chosen'] is not None or first['previous_world_sha']!=digest(K):raise ArithmeticError('different quarter')
    br=json.loads((p/'prices_of_the_genuinely_changed_cartesian_bridges_with_two_released_physical_endpoints.json').read_text())
    if br['physical_parent']!=digest(K):raise ArithmeticError('different bridge predecessor')
    if br['selected'] is not None:
        with np.load(p/'the_changed_torus_bridges_and_both_released_endpoints_with_the_complete_accepted_integer_world_if_any.npz') as z:
            K=z['selected_full_integer_world'].copy()
        if br['selected_sha']!=digest(K):raise ArithmeticError('different accepted bridge')
    n=8+int(json.loads((p/'returned_full_box_receipt.json').read_text())['chosen'] is not None)
    for j in range(1,n+1):
        tag=knots.incoming.old.seven.TAG+str(j).zfill(4)
        rec=json.loads((p/(tag+'_receipt.json')).read_text())
        with np.load(p/(tag+'_directions.npz')) as z:
            if rec['previous_world_sha']!=digest(K) or str(z['previous_sha'])!=digest(K) or rec['chosen'] is None:
                raise ArithmeticError(('changed saved physical predecessor',tag))
            K=proj.world(K,z['selected_ticks'])
            if str(z['world_sha'])!=digest(K):raise ArithmeticError(('changed retained world',tag))
    stages=[(knots.incoming.previous.OUT,knots.incoming.previous.PAR,14),
        ('the_next_complete_world_and_material_step_on_the_accepted_ninth_torus_mixture.json',
         'true_controls_and_directions_after_the_accepted_ninth_torus_mixture.npz',3),
        (knots.incoming.OUT,knots.incoming.PAR,None)]
    for report,coeff,chosen in stages:
        rec=json.loads((p/report).read_text())
        if rec['source']!=digest(K) or rec['selected'] is None or (chosen is not None and rec['selected']!=chosen):
            raise ArithmeticError(('unexpected accepted incremental field',report))
        with np.load(p/coeff) as z:
            if str(z['source'])!=digest(K):raise ArithmeticError('different coefficient hash')
            K=proj.world(K,z['selected_ticks'])
        if rec['world_sha']!=digest(K):raise ArithmeticError(('physical increment digest mismatch',report))
    if digest(K)!=WORLD or len(K)!=len(ts):raise ArithmeticError('different second world')
    # Preserve the recovered physical definition for future work. Later geometry
    # calculations need no optimizer, scalar products or material reconstruction.
    out=Path('world');out.mkdir(exist_ok=True)
    np.savez_compressed(out/'second_accepted_one_thirty_second_world_and_rational_pole_map.npz',
        integer_world=K,clock=ts,pole_knots=maps['knots'],pole_centers=maps['centers'],
        pole_denominator=int(maps['denominator']),world_sha=WORLD)
    return K,ts,maps,rec['endpoint']


def main():
    prior.ID,prior.ZIP,prior.EXPECTED=ID,ZIP,WORLD
    code=inspect.getsource(prior.main)
    if code.count('18718')!=2 or code.count('continuous_geometry_of_the_saved_one_thirty_second_joint_physical_torus.json')!=1:
        raise ArithmeticError('changed original ancestor labels')
    code=code.replace('18718','14910').replace('continuous_geometry_of_the_saved_one_thirty_second_joint_physical_torus.json',OUT)
    env={**prior.__dict__,'actual':actual}
    exec(compile(code,'only-the-14910-true-focal-ancestors','exec'),env)
    env['main']()


if __name__=='__main__':main()

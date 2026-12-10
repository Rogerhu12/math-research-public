"""Use the actual received three-coordinate world as the unchanged source for the inscribed-ball comparison."""
from pathlib import Path
from flint import ctx
from returned_coordinate_hull_torus import Source,ID
from tetrahedral_hull_ball_fields import MovingBalls
from multiple_surface_chord_controls import run

OUTPUT='actual_all_phase_torus_hull_tetrahedra_with_bidirectional_full_metric_and_second_form_changes.json'
COEFF='controlled_world_jets_in_real_inscribed_tetrahedral_balls_and_the_induced_initial_torus.npz'


def main():
    ctx.prec=192
    A=Source(Path('previous'))
    A.audit_feet=A.A.A.g['BG'].x[::4]
    run(A,MovingBalls,ID,OUTPUT,COEFF,True)


if __name__=='__main__':main()

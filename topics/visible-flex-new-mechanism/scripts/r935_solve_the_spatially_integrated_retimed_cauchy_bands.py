"""March full registered Frenet and Gauss--Codazzi curves from the physical lower port and repair their true closure."""
import argparse
import json
from pathlib import Path

from r935_solve_the_differentiated_meridional_endpoint_moments import recover
from r935_solve_the_retimed_annulus_and_three_moment_spatial_shell import run
from r935_cauchy_shooting_relative_to_the_actual_retimed_circles import candidate


def known(book,archive,F,basis,donor):
    spatial,budget,prior=recover(archive,F,dict(actual_parent=donor,interior_knots=list(basis.breaks)))
    return spatial,prior,budget


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--config',type=Path,required=True);p.add_argument('--source',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True);args=p.parse_args()
    run(json.loads(args.config.read_bytes()),args.source,args.output,restore_source=known,make_seed=candidate)

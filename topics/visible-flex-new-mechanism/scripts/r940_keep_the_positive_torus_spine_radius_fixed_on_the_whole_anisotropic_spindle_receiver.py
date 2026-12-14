"""Hold the circular support radius fixed on both active pieces of the motion."""
import json
import os
from pathlib import Path
import numpy as np

import r940_join_the_rebuilt_spindle_returns_to_a_nonconvex_initial_unit_diameter_guard as upper
import r940_verify_the_complete_moving_fillet_and_full_spindle_disk_for_two_deforming_rectangular_cores as lower
import r940_verify_an_entire_spindle_return_with_a_nonround_rolling_ellipsoid_and_an_unchanged_hard_disk as elliptic


def main():
    bx=float(os.environ['X_FRACTION'])
    bz=float(os.environ['Z_FRACTION'])
    assert bx>=0 and bz>=0 and bx*bx+bz*bz<=1+1.e-16
    def fixed(p):
        q=p.copy()
        delta=p[1]-.29
        assert delta>=0
        q[1]=.29
        q[2]+=bx*delta
        q[4]+=bz*delta
        return q
    lower.LOW=fixed(lower.LOW)
    upper.FIRST=fixed(upper.FIRST)
    upper.CHANGE=upper.INITIAL-upper.FIRST
    # The caps at the terminal polar sides have their own intrinsic
    # restrictions. A contact-angle certificate makes no curvature-density claim.
    elliptic.main()
    path=Path('ellipsoidal-spindle-closure.json')
    out=json.loads(path.read_text())
    out.update(bx=bx,bz=bz,second_core_initial=upper.INITIAL.tolist(),
               second_core_middle=upper.FIRST.tolist(),second_core_final=lower.LOW.tolist())
    print('FIXED_TORUS_SPINE_FULL_GEOMETRY',json.dumps(out),flush=True)
    Path('fixed-torus-spine-full.json').write_text(json.dumps(out,indent=2))


if __name__=='__main__':main()

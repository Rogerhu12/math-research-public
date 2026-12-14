"""Enclose a genuine nonspherical closing element on the entire physical motion."""
import json
import os
from pathlib import Path
import numpy as np

import r940_join_the_rebuilt_spindle_returns_to_a_nonconvex_initial_unit_diameter_guard as upper
import r940_verify_the_complete_moving_fillet_and_full_spindle_disk_for_two_deforming_rectangular_cores as lower


def main():
    radius=float(os.environ['RADIUS'])
    e=float(os.environ['STRETCH'])
    assert .202<=radius<=.207 and 0<e<=.015
    first=.60/(1+e)**2+radius
    second=.225/(1+e)**2+radius
    target=2*radius
    assert first>target and second>target
    cosine=(target**2-np.sqrt((first**2-target**2)*(second**2-target**2)))/(first*second)
    core_bound=max(p[1]+np.linalg.norm([abs(p[0]+.04)+p[2],p[3],p[4]])
                   for p in (upper.FIRST,upper.INITIAL))
    shift=2*radius*(3*e+e*e)
    upper_slack=(.60+radius-core_bound-shift)/(.225+radius)-4*e-cosine
    assert upper_slack>2.e-6
    data={'radius':radius,'stretch':e,'world_reach':radius/(1+e),'upper_cosine_slack':float(upper_slack),
          'upper':upper.main(radius,True,e),'side':lower.certify(False,upper.FIRST,radius,e),
          'tip':lower.certify(True,upper.FIRST,radius,e)}
    print('ELLIPSOIDAL_SPINDLE_CLOSURE',json.dumps(data),flush=True)
    Path('ellipsoidal-spindle-closure.json').write_text(json.dumps(data,indent=2))


if __name__=='__main__':main()

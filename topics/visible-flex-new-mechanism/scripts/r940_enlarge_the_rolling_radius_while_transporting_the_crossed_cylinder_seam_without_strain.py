"""Test the entire corrected convex-core motion at a larger geometric radius."""
import json
import os
from pathlib import Path
import numpy as np

import r940_join_the_rebuilt_spindle_returns_to_a_nonconvex_initial_unit_diameter_guard as upper
import r940_verify_the_complete_moving_fillet_and_full_spindle_disk_for_two_deforming_rectangular_cores as lower


def main():
    radius=float(os.environ['RADIUS'])
    assert .202<=radius<=.215
    length=.60+radius
    second=.225+radius
    target=2*radius
    floor=(target**2-np.sqrt((length**2-target**2)*(second**2-target**2)))/length
    core_bound=max(p[1]+np.linalg.norm([abs(p[0]+.04)+p[2],p[3],p[4]])
                   for p in (upper.FIRST,upper.INITIAL))
    assert length-core_bound>floor+1.e-6
    # The entire marked disk and every branch of contact are priced.
    data={'radius':radius,'upper_contact_slack':float(length-core_bound-floor),
          'upper':upper.main(radius,True),'side':lower.certify(False,upper.FIRST,radius),
          'tip':lower.certify(True,upper.FIRST,radius)}
    print('WIDER_COMPLETE_SPINDLE_ROLLING',json.dumps(data),flush=True)
    Path('wider-complete-spindle-rolling.json').write_text(json.dumps(data,indent=2))


if __name__=='__main__':main()

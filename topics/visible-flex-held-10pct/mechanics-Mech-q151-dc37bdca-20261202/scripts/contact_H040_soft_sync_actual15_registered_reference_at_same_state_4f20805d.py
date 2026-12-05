"""Continue the 0.4 mm compliant/synchronous path using its registered two fingertip rules."""
import argparse
import inspect
from pathlib import Path
import sys
import traceback

import contact_H040_fixed_sync_first_return_after_measured_model_difference_4f20805d as shared

SOURCE = '5aae79e0f7b402b1886d3807a0b6878254c2e71421a717d337eb223b81b8f481'


def run(a):
    shared.require(shared.digest(shared.__file__) == SOURCE, 'Changed registered quadrature continuation')
    source = inspect.getsource(shared.run)
    replacements = (
        ("reg['owner_module']=='contact_two_synchronous_histories_from_natural_A_4f20805d'",
         "reg['owner_module']=='contact_synchronous_budget_frames_to_actual_natural_A_cycles_4f20805d'"),
        ("reg['accepted_count']==4", "reg['accepted_count']==3"),
        ("Different H040 fixed synchronous history", "Different H040 compliant synchronous history"),
        ("import contact_two_synchronous_histories_from_natural_A_4f20805d as owner",
         "import contact_synchronous_budget_frames_to_actual_natural_A_cycles_4f20805d as owner"),
        ("import contact_639_first_return_primary_source_disk_4f20805d as continuation",
         "import contact_639_remaining_first_return_readback_cache_4f20805d as continuation"),
        ("reg['allowed_shell']==632 and reg['springs']==0","reg['allowed_shell']==632 and reg['springs']==2"),
        ("keys=('material','anchor_index','reference_x','reference_d','operator','frame','fine_band_coordinates','natural_A_initial')",
         "keys=('material','anchor_index','reference_x','reference_d','operator','frame','fine_band_coordinates','natural_A_initial','old_full_shell_gradient','old_projected_gradient')"),
    )
    for old, new in replacements:
        shared.require(source.count(old)==1, 'Changed source binding for '+old)
        source=source.replace(old,new)
    env = dict(shared.run.__globals__)
    exec(compile(source, str(Path(__file__).resolve())+'::measured_H040_soft', 'exec'), env)
    return env['run'](a)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('registration','cache','grid-dir','out','resume','weight-plan'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('registration-sha256','resume-sha256','weight-plan-sha256'):
        parser.add_argument('--'+key,required=True)
    parser.add_argument('--through-index',type=int,choices=range(145),default=144)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    args.stage='select'
    try:
        sys.exit(run(args))
    except Exception as exc:
        shared.store(args.out/'failure_registered_source.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise

"""Continue the 0.2 mm fixed/synchronous path using its registered two fingertip rules."""
import argparse
import inspect
from pathlib import Path
import sys
import traceback

import contact_H040_fixed_sync_first_return_after_measured_model_difference_4f20805d as shared

SOURCE = '5aae79e0f7b402b1886d3807a0b6878254c2e71421a717d337eb223b81b8f481'


def read_launch(a, plan, reg):
    manifest = plan['before']['manifest']
    path = shared.BASE / manifest['path']
    # The issue is also fully reproducible from the hash-registered ZIP after a manifest is archived.
    if path.is_file():
        shared.require(path.stat().st_size == manifest['bytes'] and shared.digest(path) == manifest['sha256'],
                       'Different measured H020 failure receipt')
    failed, pointer = shared.read_stopped_launch(a, plan, reg)
    members = plan['before']['members']
    shared.require(shared.digest(a.out/'prior_launch'/'reference_replay.json') == members['reference_replay.json']['sha256'] and
                   shared.digest(a.out/'prior_launch'/'failure_select.json') == members['failure_select.json']['sha256'] and
                   reg['pointer_sha256'] == members['source_path_progress.json']['sha256'],
                   'Different original H020 replay or prefix')
    return failed, pointer


def run(a):
    shared.require(shared.digest(shared.__file__) == SOURCE, 'Changed registered quadrature continuation')
    source = inspect.getsource(shared.run)
    replacements = (
        ("reg['owner_module']=='contact_two_synchronous_histories_from_natural_A_4f20805d'",
         "reg['owner_module']=='contact_synchronous_budget_frames_to_actual_natural_A_cycles_4f20805d'"),
        ("reg['accepted_count']==4", "reg['accepted_count']==3"),
        ("Different H040 fixed synchronous history", "Different H020 fixed synchronous history"),
        ("import contact_two_synchronous_histories_from_natural_A_4f20805d as owner",
         "import contact_synchronous_budget_frames_to_actual_natural_A_cycles_4f20805d as owner"),
        ("import contact_639_first_return_primary_source_disk_4f20805d as continuation",
         "import contact_639_remaining_first_return_actual_resume_4f20805d as continuation"),
        ("    bank_run, bank = branch_archive(",
         "    require(differences==plan['measured_difference_indices'], 'Different physical weight discrepancy')\n"
         "    bank_run, bank = branch_archive("),
    )
    for old, new in replacements:
        shared.require(source.count(old)==1, 'Changed source binding for '+old)
        source=source.replace(old,new)
    env = dict(shared.run.__globals__, read_stopped_launch=read_launch)
    exec(compile(source, str(Path(__file__).resolve())+'::measured_H020', 'exec'), env)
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

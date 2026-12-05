"""Take the last certified original direction to its first real physical trials.

The pending solve in 475080 did not return before the terminal deadline.
This performs its already registered physical fallback without entering
that native numerical call again. No affine-separation certificate is claimed.
"""
import json
from pathlib import Path
import sys

import r939_resume_only_the_pending_frozen_metric_quadratic_with_a_bounded_original_certificate_solve as retained


def bypass_pending(out,tag,H,C,upper,hard_count,cfg):
    record=dict(tag=tag,accepted_original_KKT=False,
        error="The retained pending native solve did not return in 47508043822; take the registered last-checked-direction physical fallback",
        new_quadratic_solves=0,no_completed_old_model_resolved=True,
        prior_unreturned_run=47508043822,prior_unreturned_artifact=15928517020,
        pending_model_still_unsolved=True)
    (out/(tag+"-bypassed-native-call.json")).write_text(json.dumps(record,indent=2)+"\n")
    retained.previous.emit("RETAINED_PHYSICAL_FALLBACK",record)
    return None,record


retained.bounded_solve=bypass_pending


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    if cfg["physical_iterations"]!=1 or cfg["maximum_uniform_exchanges"]!=0:
        raise ValueError("Only the saved checked physical direction is authorized by this configuration")
    retained.BoundedRetainedSeparation(cfg,Path(sys.argv[2])).run()

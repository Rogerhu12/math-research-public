"""Apply the original material and measured block audits to the actual accelerated producer."""
import argparse
from pathlib import Path
from unittest.mock import patch

import contact_H040_return105_new_TOTAL_blocks_on_checked_shoulder_jets_4f20805d as worker
import read_H040_return105_after_new_positive_TOTAL_block_directions_4f20805d as previous

HERE=Path(__file__).resolve()
WORKER=["scripts/contact_H040_return105_new_TOTAL_blocks_on_checked_shoulder_jets_4f20805d.py","74e5af66766f2d29e11de2d98ec962b414fd0e2c44dff74ef185ba73833a0f7e"]
PRIOR=["scripts/read_H040_return105_after_new_positive_TOTAL_block_directions_4f20805d.py","13daa3a218955f11ca8d5d641e6675acb18b4283bd778eff8cd2cc93f5eb3956"]

def entry():
    return [HERE.relative_to(worker.BASE).as_posix(),worker.parent.digest(HERE)]


def run(a):
    worker.check(worker.parent.fixed(PRIOR)==Path(previous.__file__).resolve() and
                 worker.parent.fixed(WORKER)==Path(worker.__file__).resolve(),'Changed worker or block audit')
    frame=previous.frame_reader
    core=frame.prior.original.core
    original=core.write_audit
    def write(path,report,large_fields=('strict_compatibility_checks',)):
        if path.name==frame.prior.OUTER_AUDIT:
            large_fields=tuple(large_fields)+('radius_policy_directions','block_directions')
        return original(path,report,large_fields)
    ctx=dict(HERE=HERE,WORKER=WORKER,worker=worker,entry=entry)
    producer=worker.scoped(previous.producer_class,**ctx)
    with patch.object(core,'write_audit',write):
        return worker.scoped(previous.run,producer_class=producer,**ctx)(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())

"""Keep the original positive material sweep and block algorithm; check live chart batches."""
from contextlib import ExitStack
from pathlib import Path
import argparse
import os
import traceback
from unittest.mock import patch
import contact_H040_return105_use_positive_measured_blocks_after_the_619_archive_4f20805d as proposal

HERE=Path(__file__).resolve()
BASE=proposal.BASE
ORIGINAL=["scripts/contact_H040_return105_use_positive_measured_blocks_after_the_619_archive_4f20805d.py","cd07161edfae0a40fd461f54034a969c1180b15e5d0fc8293e95575ec51e7b09"]
GEOMETRY=["scripts/verify_live_64_angle_shoulder_batches_with_original_chart_guards_4f20805d.py","3cb759251e49d37379ae3ba3a594eba91da4331c935a529ed162950d33a2e93c"]
SPLINE=["scripts/reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d.py","07d0593563780e9ccbc213a4eb0d1e5e71724adf78c124a2c12c891fa20a7e64"]
PHYSICAL=["scripts/contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d.py","6cc2e81bc3e4a28fa5b027f74afabf45edda4943aa60c63ef7e60ef69f73dfed"]
parent=proposal.parent
check,scoped,imported=proposal.check,proposal.scoped,proposal.imported


def __getattr__(name):
    return getattr(proposal,name)


def own():
    return [HERE.relative_to(BASE).as_posix(),parent.digest(HERE)]


def settings(ref):
    check(parent.fixed(ORIGINAL)==Path(proposal.__file__).resolve(),'Different proposal provider')
    c=scoped(proposal.settings,HERE=HERE,own=own)(ref)
    q=c['q']
    check(q['uniform_geometry']==[PHYSICAL,SPLINE,GEOMETRY] and q['block_algorithm']==ORIGINAL,
          'Different uniform geometry or proposal')
    for node in q['uniform_geometry']:parent.fixed(node)
    return c


def actual_job(ref):
    return scoped(proposal.actual_job,HERE=HERE)(ref)


def expected_marker(ref,c,jobref,job,execution):
    value=proposal.expected_marker(ref,c,jobref,job,execution)
    value.update(uniform_geometry=c['q']['uniform_geometry'],block_algorithm=ORIGINAL)
    return value


def run(a):
    task=scoped(proposal.run,HERE=HERE,settings=settings,actual_job=actual_job,
                expected_marker=expected_marker)
    legacy=imported(proposal.LEGACY)
    shell=legacy.physical
    check(Path(shell.__file__).resolve()==parent.fixed(PHYSICAL),'Different original material sweep')
    original=shell.radial
    splines=imported(SPLINE)
    with patch.dict(os.environ):
        angle=imported(GEOMETRY)
        angle.ready()

    def measure(folder,ctrl,x,d,rule,origin):
        with ExitStack() as stack:
            found,reason=splines.coefficient_cache(rule.stream)
            if found is not None:
                geometry,cache=found
                stack.enter_context(patch.object(geometry,'rep',cache))
                stack.enter_context(angle.verified_geometry(rule.stream))
            return original(folder,ctrl,x,d,rule,origin)
    with patch.object(shell,'radial',measure):
        return task(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=cli.parse_args()
    try:run(a)
    except Exception as exc:
        parent.save(a.out/proposal.STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise

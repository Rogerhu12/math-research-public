"""Continue the retained return-105 field using the original frame from identical source members."""
import argparse
from pathlib import Path
import traceback
from types import FunctionType

import contact_H040_return105_expand_only_new_total_direction_radii_after50_4f20805d as parent
import access_H040_original_fixed_return105_frame_from_the_verified_synchronous_capture_4f20805d as access

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
PARENT=["scripts/contact_H040_return105_expand_only_new_total_direction_radii_after50_4f20805d.py","cbd2ed6225da7288c5c901f0e2af47e73ccbcfbf4c3de4e95da53005503cec33"]
ACCESS=["scripts/access_H040_original_fixed_return105_frame_from_the_verified_synchronous_capture_4f20805d.py","be514a055984c4a0f7691b0a97b3a71e93275a030e7f6a23c56404eb3f1c94f7"]
FRAME_REQUEST=["parameters/access_H040_original_fixed_return105_frame_from_the_verified_synchronous_capture_4f20805d.json","a43dba06eabb27447a6e976be687a4a30ad29e82a304506796890ff943b3eaa5"]
ANCHOR=["results/runs/48376989883/extension-1-read-H040-return105-after-561-future-radius-continuation/output/actual_H040_fixed_sync_return105_current_field_and_measured_search.json","b2ad19625da920834be1292b7051d3adcb03c69b084871ec9820da88d037ce4f"]
SCHEMA=parent.SCHEMA
QUALITY,HELPER,LEGACY,NATIVE=parent.QUALITY,parent.HELPER,parent.LEGACY,parent.NATIVE
ORIGIN,RESTORED,STOP=parent.ORIGIN,parent.RESTORED,parent.STOP
RADIUS_DIRECTION,RADIUS_POLICY=parent.RADIUS_DIRECTION,parent.RADIUS_POLICY
policy_record,inner_request,imported,signed=parent.policy_record,parent.inner_request,parent.imported,parent.signed
original=parent.original
check=parent.check


def own():
    return [HERE.relative_to(BASE).as_posix(),parent.digest(HERE)]


def scoped(fn,**values):
    f=FunctionType(fn.__code__,dict(fn.__globals__,**values),fn.__name__,fn.__defaults__,fn.__closure__)
    f.__kwdefaults__=fn.__kwdefaults__
    return f


def radius_contract(c):
    # All previously committed direction records continue to use the original radius epoch.
    expected=PARENT if c['q']['received']==ANCHOR else own()
    fn=parent.adapted(parent.radius_contract,[
        ("previous['physical_worker']==own()","previous['physical_worker']==expected_physical")],
        expected_physical=expected)
    return fn(c)


def settings(ref):
    check(parent.fixed(PARENT)==Path(parent.__file__).resolve() and
          parent.fixed(ACCESS)==Path(access.__file__).resolve() and access.REQUEST==FRAME_REQUEST,
          'Different fixed frame access or original radius algorithm')
    c=scoped(parent.settings,HERE=HERE,radius_contract=radius_contract)(ref)
    q=c['q']
    check(q['frame_source']==FRAME_REQUEST and q['frame_reader']==ACCESS,'Different original frame source')
    if q['received']==ANCHOR:
        original_plan=signed(["parameters/contact_H040_return105_continue_57_steps_and_1114_uniform_tiles_4f20805d.json","24990c9dc6e1272273dc0cac96013800bfe581894afd36d78157e792b86cf82c"])
        check({k:v for k,v in q.items() if k not in ('entry','frame_source','frame_reader','preserved_input')}==
              {k:v for k,v in original_plan.items() if k!='entry'},'Different actual 57-step field or retained work')
    else:
        check(c['previous']['physical_worker']==own() and
              c['previous']['fixed_frame_input_verified'] is True,'Different original-frame continuation')
    return c


def actual_job(ref):
    return scoped(parent.actual_job,HERE=HERE)(ref)


def expected_marker(ref,c,jobref,job,execution):
    value=parent.expected_marker(ref,c,jobref,job,execution)
    value.update(original_radius_worker=PARENT,fixed_frame_reader=ACCESS,
                 fixed_frame_source=FRAME_REQUEST,preserved_input=c['q']['preserved_input'])
    return value


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    q=signed(ref)
    fn=scoped(parent.run,HERE=HERE,settings=settings,actual_job=actual_job,expected_marker=expected_marker)
    with access.installed(a.out,q['preserved_input']):
        return fn(a)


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
        parent.save(a.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise

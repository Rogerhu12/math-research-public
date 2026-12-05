"""Finish the independent 4096-angle read and terminal spectrum of the H.2 2048-angle equilibrium."""
import argparse
import ast
from hashlib import sha256
import inspect
import json
from pathlib import Path
from textwrap import dedent
from types import MethodType
import traceback

import contact_H020_K36_membrane_window_measured_source2048_4f20805d as producer
import numpy as np

HERE=Path(__file__).resolve()
ORIGINAL='5b10fd5047e2b0bc521b14a8a5b5b186b22506c05bcd9f03fe38a0701a7bfad5'
ENDPOINT='b9ae2507cf9e6aa3e2ba524f0e7dc238425d2294735f41eff312c3c7f333318d'
H4_SOURCE='800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f'
METHOD='b181b4d4e92967f94ed1f8e2eb04f997c3d1196877aa9659964dc4d100def05d'
PART='field/independent/g5t4096/current_source_partial.npz'
check,digest,raw=producer.check,producer.digest,producer.raw


def restore(a, owner):
    from contact_source_path_inputs_4f20805d import member
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    check(digest(a.resume)==a.resume_sha256,'Different actual restart registration')
    reg=json.loads(a.resume.read_bytes())
    run,archive=branch_archive(reg,a.grid_dir/'actual2048')
    with archive as z:
        check(run['script_sha256']==reg['registered_script'] in (ORIGINAL,digest(HERE)) and
              run['job']['args']==reg['producer_args'] and reg['endpoint']==ENDPOINT,'Different 2048-angle source producer')
        for name,expected in reg['members'].items():
            check(run['outputs'][name]['sha256']==expected,'Different original source member '+name)
        report,t,ptr=(json.loads(member(z,run,name)) for name in ('angular_summary.json','field/terminal.json','field/progress.json'))
        obs=t['final']
        check(report['owner']==owner and t['endpoint_sha256']==ptr['state_sha256']==ENDPOINT and
              ptr['observed']==obs and ptr['rule']==obs['source_rule']=='g5t2048' and
              ptr['x_sha256']==reg['x']==obs['x_sha256'] and ptr['d_sha256']==reg['d']==obs['d_sha256']
              and t['origin']['h_mm']==.2 and t['origin']['index']==59 and t['origin']['theta_deg']==295. and
              t['full_allowed']==1931 and t['operator']==obs['operator_identity'] and
              t['source_axes']['g3t2048']['stationary'] and t['source_axes']['g3t2048']['actual']['x_sha256']==reg['x'] and
              t['source_axes']['g3t2048']['actual']['d_sha256']==reg['d'],'Different accepted source or active frame')
        if run['script_sha256']==ORIGINAL:
            fail=json.loads(member(z,run,'failure_small.json'))
            check(fail['type']=='TimeoutError' and 'in evaluate' in fail['traceback'] and
                  'for order,nt,cap in source_axes:' in fail['traceback'] and
                  t['stage']=='real source field' and set(t['source_axes'])=={'g3t2048'} and
                  'face' not in t and 'field/spectrum.json' not in run['outputs'] and PART not in run['outputs'],
                  'Different first unfinished independent source')
        for name in run['outputs']:
            path=Path(name)
            check(not path.is_absolute() and '..' not in path.parts,'Invalid source member')
            if name=='angular_summary.json' or (path.parts[0]=='field' and path.suffix in ('.npz','.json','.jsonl')):
                dest=a.out/path;dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(member(z,run,name))


def bind_partial():
    # Import only the signed scalar accumulator definition. The .4 mm producer has its own numerical profile.
    file=HERE.with_name('contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d.py')
    check(digest(file)==H4_SOURCE,'Different scalar accumulation and atomic restart source')
    source=file.read_text()
    definitions=[node for node in ast.parse(source).body if isinstance(node,ast.FunctionDef) and node.name=='accumulator']
    check(len(definitions)==1,'Original partial accumulator unavailable')
    body=ast.get_source_segment(source,definitions[0])
    for old,new in [('stream.size == 2439','stream.size == 1935'),('(2439,2433)','(1935,1929)'),
                    ('len(stream.u) == 8192','len(stream.u) == 4096'),("'independent/g5t8192'","'independent/g5t4096'")]:
        check(body.count(old)==1,'Different original independent material accumulator')
        body=body.replace(old,new)
    scope=dict(globals(),checked=check,STREAM='20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e')
    exec(compile(body,str(HERE)+'::independent_G5_4096','exec'),scope)
    return scope['accumulator']


def continue_field(original):
    accumulator=bind_partial()
    def finish(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,axes):
        check(axes==[(3,2048,16),(5,4096,32)] and high.name=='g5t2048' and
              (ctrl.shell.h,ctrl.shell.K,ctrl.shell.M,ctrl.p.end)==(.2,36,8,'free') and
              ctrl.W.shape==(1935,1929) and ctrl.A.shape==(6,1935) and ctrl.soft and ctrl.stiffness==1 and
              ctrl.p.penalty==128,'Different 1931-direction terminal source')
        def make(order,nt,cap,cache):
            other=build(order,nt,cap,cache)
            if (order,nt,cap)==(5,4096,32):
                terminal=json.loads((folder/'terminal.json').read_bytes())
                check(other.name=='g5t4096' and terminal['endpoint_sha256']==ENDPOINT and
                      terminal['operator']==ctrl.operator_identity,'Different 4096-angle readback owner')
                accumulator(folder,ctrl,terminal,other.stream)
            return other
        return original(folder,ctrl,high,start,seed,origin,contract,guard,make,old_face,axes)
    return finish


def run(a):
    check(digest(Path(producer.__file__))==ORIGINAL,'Changed original 2048 solver')
    from contact_H020_K36_membrane_stationary_4f20805d import stationary_field
    check(digest(Path(inspect.getsourcefile(stationary_field)))==METHOD,'Different original equilibrium/spectrum solver')
    text=inspect.getsource(producer.run)
    for old,new in [("    context['restore'](a,owner)","    restore_actual(a,owner)"),
                    ("    solve=namespace['stationary_field']","    solve=finish_actual(namespace['stationary_field'])")]:
        check(text.count(old)==1,'Changed original continuation interface')
        text=text.replace(old,new)
    env=dict(producer.run.__globals__,restore_actual=restore,finish_actual=continue_field)
    exec(compile(text,producer.__file__+'::own_4096_source_read','exec'),env)
    return env['run'](a)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','cache','grid-dir','resume'):p.add_argument('--'+key,type=Path,required=True)
    for key in ('plan-sha256','resume-sha256'):p.add_argument('--'+key,required=True)
    p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--kernel-cache-mib',type=float,default=14000.)
    p.add_argument('--tile-rings',type=int,default=4)
    a=p.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        producer.save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-4500:]))
        raise

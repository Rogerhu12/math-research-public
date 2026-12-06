"""Use the original four K36 material windows to correct the measured 4096-angle field."""
import argparse
import inspect
import json
from pathlib import Path
from types import FunctionType
from unittest.mock import patch

import numpy as np

import contact_H020_K36_membrane_extrema_72_4f20805d as assembly
import contact_H020_soft_free295_actual_4096_gradient_and_stationary_field_4f20805d as previous

HERE=Path(__file__).resolve()
check,digest,raw,save=previous.check,previous.digest,previous.raw,previous.save


def signed_windows(cls,bulk,centers,a,anchor,x,d,registration,output):
    members={}
    for root,key in (('screen','screen_identity'),('reference','reference_identity')):
        path=a.out/root/'identity.json'
        check(digest(path)==registration[key],'Different original K36 '+root+' index')
        members[root]=json.loads(path.read_bytes())['owner']
    owner=members['screen']
    check(owner==members['reference'] and owner['origin']==anchor['endpoint_sha256'] and
          owner['x']==anchor['x_sha256']==raw(x) and owner['d']==anchor['d_sha256']==raw(d) and
          owner['plan']==a.plan_sha256==registration['assembly_plan_sha256'] and owner['source']=='g5t512',
          'Different original K36 field, rule or control')
    current=cls.from_pressure(bulk,centers,[5.])
    stored=owner['patches']
    check(len(centers)==len(stored)==len(current.patches)==4,'Different signed material-window count')
    observations=[]
    for source,old,now in zip(centers,stored,current.patches):
        check(old['source_peak']==now['source_peak']==source['pressure_peak_material'] and
              old['label']==now['label']==source['label'] and
              old['radius_to_equivalent_active_disk']==now['radius_to_equivalent_active_disk']==5. and
              old['sigma0']==now['sigma0'] and old['u0']==now['u0'],
              'Different peak, material chart, radius factor or material center')
        def metric(v):
            return np.array([[v['g_sigma_sigma'],v['g_sigma_u']],[v['g_sigma_u'],v['g_u_u']]])
        G=metric(old)
        scale=max(1.,float(np.linalg.norm(G,ord=np.inf)))
        changes={k:float(now[k]-old[k]) for k in old if k not in ('label','source_peak')}
        observations.append(dict(label=old['label'],change=changes,relative_metric=float(np.linalg.norm(metric(now)-G,ord=np.inf)/scale)))
        save(output/'signed_window_replay.json',dict(original_screen=registration['screen_identity'],
             original_reference=registration['reference_identity'],observed=observations))
        eps=128*np.finfo(float).eps
        check(np.linalg.norm(metric(now)-G,ord=np.inf)<=eps*scale and
              all(abs(now[k]-old[k])<=eps*max(1.,abs(old[k])) for k in ('radius_mm','sigma_bound')),
              'Different natural metric, material support or equivalent active radius')
    # Use the measured patch coefficients for every use of the basis, including contact, reference and shell work.
    return cls(stored)


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different signed 4096 correction request')
    p=json.loads(a.plan.read_bytes())
    replay=p['signed_windows']
    check(digest(Path(previous.__file__))==replay['corrector'] and digest(Path(assembly.__file__))==replay['assembly'],
          'Different original material construction or 4096 solver')
    original=assembly.run
    code=inspect.getsource(original)
    before='        foot=Footprints.from_pressure(bulk,centers,[5.])'
    check(code.count(before)==1,'Different 72-column peak basis')
    after='        foot=restore_windows(Footprints,bulk,centers,a,q,x,d,registration,output)'
    scope=dict(original.__globals__,restore_windows=signed_windows,registration=replay,output=a.out)
    exec(compile(code.replace(before,after),assembly.__file__+'::signed_material_windows','exec'),scope)
    solve=FunctionType(previous.run.__code__,dict(previous.run.__globals__,HERE=HERE),previous.run.__name__,
                       previous.run.__defaults__,previous.run.__closure__)
    with patch.object(assembly,'run',scope['run']):
        return solve(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','cache','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--resume',type=Path)
    parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    a=parser.parse_args()
    try:
        raise SystemExit(run(a))
    except Exception as exc:
        import traceback
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-3000:]))
        raise

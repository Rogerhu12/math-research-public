from pathlib import Path
from types import SimpleNamespace
import argparse,importlib.util,sys,json,hashlib
import numpy as np
parser=argparse.ArgumentParser()
for name in ('source','exterior','reference','out'):parser.add_argument('--'+name,type=Path,required=True)
a=parser.parse_args();root=a.out;source=a.source;root.mkdir(parents=True,exist_ok=True)
def local(name):
 sp=importlib.util.spec_from_file_location(name,source/(name+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
F=local('3f95_r262_frozen_discovery_family');reg=F.local('3f95_root_registered_family_spacetime');C=reg.module('3f95_root_complete_spacetime_curvature_contacts')
ex=a.exterior;ref=a.reference;factory=source/'3f95_root_r447_complete_family.py'
physical=F.module(factory).load_family(ex,ref);reg.install(C.R,ref,ex,factory,[ex,ref],physical)
sliced=SimpleNamespace(Grid=object);F.local('3f95_r262_corotating_spacetime').install(C,SimpleNamespace(CompleteNormal=object),sliced);F.local('3f95_r262_corotating_rate').install(C,sliced,1.);F.local('3f95_r262_discover_common_metric').install(C,sliced)
s=C.R.Space(ref,ex,12,4,2)
idx=np.arange(np.prod(s.shape)).reshape(s.shape);c=(((idx*29+7)%101)-50)*2.**-23
candidate=root/'literal-nonzero-discovery.npz';C.R.save(candidate,s,c)
O=local('3f95_root_r447_candidate_global_observer')
report=O.observe(factory,ex,ref,candidate,root/'observer',rad=256,angles=192,arc=4096,norm_angles=128,time_panels=2,directions=16)
assert report['field']==C.R.sha(c)
assert report['complete_C1_embedding']['unsupported_native_static_bounds']
assert not report['positive_delta_E_proved_here'] and not report['complete_embedded_family_proved_here']
assert not report['complete_normal_tube_proved_here']
(root/'full-small-report.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps({'stage':'actual-non-R452-observer-completed','field':report['field'],'native':report['native_physical'],'metric':report['frozen_metric'],'gram':report['complete_fixed_metric_comparison']['fixed_target_error_upper'],'embedding':report['complete_C1_embedding'],'sha256':hashlib.sha256((root/'full-small-report.json').read_bytes()).hexdigest()}),flush=True)
try:
 local('3f95_r262_r447_candidate_embedded').certify(factory,ex,ref,candidate,128,2)
except ValueError as e:
 assert str(e)=='R452 native field identity required for whole static bounds'
 print(json.dumps({'stage':'unchanged-low-level-R452-identity-rejection','message':str(e)}),flush=True)
else:raise ArithmeticError('foreign field was allowed to inherit R452 constants')

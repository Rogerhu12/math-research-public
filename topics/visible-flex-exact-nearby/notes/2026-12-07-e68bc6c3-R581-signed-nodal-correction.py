"""Use the first residual of the smooth trial to select a new pair of nodal responses."""
import hashlib
import sys
from pathlib import Path
import numpy as np

here=Path(__file__).resolve().parent
area=Path(sys.argv[1]).resolve()
role=sys.argv[2]
prefix='2026-12-07-e68bc6c3-R580-material47-'
names=('negative-newton','unit-shell')
oldsha=('95634f4d66090509b6331afda2e9d9a615f22ddc1eced5ca901fa0b103a96bcc','f8528f8f667847a5ebc3d0909e3ae0159f6a6c9dd086d076667a8d72adbef375')
def run(source,path):
    exec(compile(source,str(path),'exec'),dict(globals(),__file__=str(path)))
def image(k):
    p=area/(k+'.bin')
    if hashlib.sha256(p.read_bytes()).hexdigest()!=oldsha[names.index(k)]:
        raise ValueError('original trial hash')
    return np.fromfile(p,dtype='<f8')
if role in names:
    image(role)
    path=here/(prefix+'response-certification.py')
    code=path.read_text()
    end=code.index('node,zero=measure.finish(')
    code=code[:end]+"""
# Centred nodal residual. The same simple boundary nominal as in the continuous
# verification selects a signed correction; the latter still charges the complete raw derivative.
measure.node[0]+=bound[0]; measure.node[-1]+=bound[1]
np.save(area/(kind+'-nodal.npy'),measure.node)
print('NEW_DIRECTED_NODAL_CENTRE',kind,float(np.max(np.abs(measure.node))),flush=True)
"""
    run(code,path)
elif role=='correct':
    original=[image(k) for k in names]
    path=here/(prefix+'block-design.py')
    code=path.read_text()
    start=code.index('for first,last in (')
    stop=code.index("ports=inputs.read(",start)
    code=code[:start]+"""for k,name in enumerate(('negative-newton','unit-shell')):
    force[:,:,k]=-np.load(area/(name+'-nodal.npy'))
"""+code[stop:]
    start=code.index('target=np.zeros(');stop=code.index('params=np.linalg.solve(',start)
    code=code[:start]+"""target=np.empty((2,2))
expected=np.zeros((2,2));expected[:,0]=[150339791332564632726461/2**128,29756493648893159442542/2**128]
for k,name in enumerate(('negative-newton','unit-shell')):
    initial=-np.fromfile(area/(name+'.bin'),dtype='<f8')[:-2].reshape(ng,e)
    target[:,k]=[initial[0,0]-initial[-1,0],g@initial[header['anchor']]]
target-=expected
"""+code[stop:]
    end=code.index('    result.tofile(')
    code=code[:end]+"""    orig=np.fromfile(area/(kind+'.bin'),dtype='<f8')
    orig.tofile(area/(kind+'-initial.bin'))
    result+=orig
"""+code[end:]
    run(code,path)
else:
    raise ValueError('role')

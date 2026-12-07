"""New numerical negative-Newton scalar; no continuum certificate is asserted."""
import importlib.util, json, hashlib, sys
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import splu
here=Path(__file__).parent
task=Path(sys.argv[1])
def module(name,file):
    sp=importlib.util.spec_from_file_location(name,here/file)
    out=importlib.util.module_from_spec(sp);sp.loader.exec_module(out);return out
old=module("material_system","2026-12-06-e68bc6c3-R487-low-schur-select-directions.py")
poly=module("material_poly","2026-12-06-e68bc6c3-R487-low-schur-ritz-polynomial.py")
head=json.loads((task/"directional-head.json").read_text())
m=3;e=m+1
raw=np.memmap(task/"directional-head.bin",dtype="<f8",mode="r").reshape(len(head["grid"])-1,3,9,2*head["m"]+1)
assert hashlib.sha256((task/"directional-head.bin").read_bytes()).hexdigest()==head["coefficientHash"]
body=np.fromfile(task/"sampled-body-load.bin",dtype="<f8").reshape(len(head["grid"]),head["m"]+1)
assert hashlib.sha256((task/"sampled-body-load.bin").read_bytes()).hexdigest()==head["bodyLoadHash"]
base=json.loads((here/"2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json").read_text())
north=json.loads((here/"2026-12-07-e68bc6c3-R487-final-radius-cap-source-receipt.json").read_text())
rows=base["parts"]["signedForcing"]["completeLowWithSignedCaps"]["rows"]
def mid(x):return (int(x["loQ128"])+int(x["hiQ128"]))/2**129
J,L,gauges,columns,sources,grid=old.system(head,raw,m)
f=body[:,:e].copy()
f[0]+=np.array([mid(r["south"]) for r in rows[:e]])
f[-1]+=np.array([mid(r["north"]) for r in north["rows"][:e]])
positive=np.r_[f.ravel(),-4.418e-16,-8.746e-17]
# J is +DN, and positive is the physical residual. This is deliberately
# the opposite sign of the historical R539 positive-q design.
delta=splu(J,permc_spec="COLAMD").solve(-positive)
v=delta[:-2].reshape(len(grid),e)
sl,ss=poly.slopes(v,grid,head["anchor"])
a=head["anchor"]
for jets in (sl,ss):
    shared=(jets[a-1,1]+jets[a,0])/2
    jets[a-1,1]=shared;jets[a,0]=shared
h=np.diff(grid)[:,None]
c0=v[:-1];c1=h*sl[:,0];c2=.5*h*h*ss[:,0]
d0=v[1:]-c0-c1-c2;d1=h*sl[:,1]-c1-2*c2;d2=h*h*ss[:,1]-2*c2
coef=np.stack([c0,c1,c2,10*d0-4*d1+.5*d2,-15*d0+7*d1-d2,6*d0-3*d1+.5*d2],axis=-1).astype("<f8")
coef.tofile(task/"negative-newton-quintic.bin")
np.asarray(delta,dtype="<f8").tofile(task/"negative-newton-nodes.bin")
sha=lambda v:hashlib.sha256(v).hexdigest()
info={"status":"new numerical negative-Newton design, not the old q and not a continuous residual proof",
      "m":m,"grid":grid.tolist(),"eta":float(delta[-2]/16),"kappa":float(delta[-1]),
      "normH1Product":float(np.linalg.norm(L.T@delta)),
      "fieldSup":np.max(np.abs(v),axis=0).tolist(),
      "signedLinearResidualInfinity":float(np.max(np.abs(J@delta+positive))),
      "sourceHash":sha(positive.astype("<f8").tobytes()),"nodalHash":sha(delta.astype("<f8").tobytes()),
      "quinticHash":sha(coef.tobytes()),"coefficientHash":head["coefficientHash"],"bodyLoadHash":head["bodyLoadHash"],
      "anchor":a}
(task/"negative-newton-design.json").write_text(json.dumps(info,separators=(",",":"))+"\n")
print("NEGATIVE_NEWTON_DESIGN "+json.dumps({k:v for k,v in info.items() if k!="grid"},separators=(",",":")),flush=True)

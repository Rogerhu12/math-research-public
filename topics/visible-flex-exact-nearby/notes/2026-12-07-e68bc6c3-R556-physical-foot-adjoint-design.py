"""Numerical adjoint responses to the newly assembled physical foot rows."""
import importlib.util,hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import splu,spsolve_triangular
here=Path(__file__).parent;dest=Path(sys.argv[1])
spec=importlib.util.spec_from_file_location("base_system",here/"2026-12-06-e68bc6c3-R487-low-schur-select-directions.py")
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
head=json.loads((dest/"directional-head.json").read_text());meta=json.loads((dest/"physical-foot-rows.json").read_text())
m=head["m"];e=m+1
raw=np.memmap(dest/"directional-head.bin",dtype="<f8",mode="r").reshape(len(head["grid"])-1,3,9,2*m+1)
rows=np.fromfile(dest/"physical-foot-rows.bin",dtype="<f8").reshape(meta["angles"],meta["dimension"])
assert hashlib.sha256(rows.astype("<f8").tobytes()).hexdigest()==meta["rowHash"]
J,L,_,_,_,_=old.system(head,raw,m)
a=splu(J,permc_spec="COLAMD").solve(rows.T,trans="T")
norm=np.linalg.norm(L.T@a,axis=0)
rhsnorm=np.linalg.norm(spsolve_triangular(L,rows.T,lower=True),axis=0)
res=np.linalg.norm(spsolve_triangular(L,J.T@a-rows.T,lower=True),axis=0)
meta.update({"adjointHash":hashlib.sha256(a.astype("<f8").tobytes()).hexdigest(),
 "footRowH1Dual":rhsnorm.tolist(),"adjointH1Product":norm.tolist(),
 "adjointResidualH1Dual":res.tolist(),"southTraces":a[:e].T.tolist(),
 "northTraces":a[-e-2:-2].T.tolist(),"parameterTests":a[-2:].T.tolist()})
a.astype("<f8").tofile(dest/"physical-foot-adjoints.bin")
(dest/"physical-foot-adjoint-design.json").write_text(json.dumps(meta,separators=(",",":"))+"\n")
print("NEW_PHYSICAL_FOOT_ADJOINT_DESIGN "+json.dumps({k:v for k,v in meta.items() if k not in ("feet","jacobian","southTraces","northTraces","parameterTests")},separators=(",",":")),flush=True)
print("NEW_PHYSICAL_FOOT_ENDPOINT_SENSITIVITY "+json.dumps({"south":np.max(np.abs(a[:e]),axis=1).tolist(),"north":np.max(np.abs(a[-e-2:-2]),axis=1).tolist(),"parameters":np.max(np.abs(a[-2:]),axis=1).tolist()},separators=(",",":")),flush=True)

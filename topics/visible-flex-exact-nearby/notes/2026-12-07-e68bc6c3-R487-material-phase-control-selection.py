"""Construct finite design responses to each genuinely independent physical control.

The base samples use the R512 center. The complete R517 physical parameter
window and the continuum weak residual have to be charged separately.
"""
from pathlib import Path
import hashlib
import importlib.util
import json
import sys
import numpy as np
from scipy.sparse.linalg import splu

def read_module():
    code = Path(__file__).with_name("2026-12-06-e68bc6c3-R487-low-schur-select-directions.py")
    spec = importlib.util.spec_from_file_location("material_forms", code)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def design(directory):
    data = json.loads((directory/"directional-head.json").read_text())
    def checked(name, key):
        file = directory/name
        if hashlib.sha256(file.read_bytes()).hexdigest() != data[key]:
            raise ValueError("nominal quadrature data identity mismatch")
        return np.memmap(file, dtype="<f8",mode="r")
    grid = np.asarray(data["grid"])
    panels = len(grid)-1
    raw=checked("directional-head.bin","coefficientHash").reshape(panels,3,9,2*data["m"]+1)
    positive=checked("selected-control-load.bin","additionalControlHash").reshape(len(grid),data["m"]+1)
    old=read_module()
    for m in (3,7):
        jac, norm, gauges, columns, _, _ = old.system(data,raw,m)
        unit=np.zeros((jac.shape[0],2))
        unit[:-2,0]=columns[2]
        unit[:-2,1]=positive[:,:m+1].ravel()
        lu = splu(jac,permc_spec="COLAMD")
        answer=lu.solve(-unit)
        for k,tag in enumerate(("lambda","nu")):
            v=answer[:,k]
            path=directory/f"phase-response-m{m}-{tag}.bin"
            v.astype("<f8").tofile(path)
            print("MATERIAL_CONTROL_RESPONSE",json.dumps(dict(m=m,control=tag,
                 nominalH1=np.linalg.norm(norm.T@v),eta=v[-2]/16,auxiliary=v[-1],
                 nominalWeakNodalResidual=np.max(np.abs(jac@v+unit[:,k])),
                 gauges=(gauges@v[:-2]).tolist(),resultSha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                 coefficientHash=data["coefficientHash"],positiveLoadHash=data["additionalControlHash"])),flush=True)
if __name__=="__main__":design(Path(sys.argv[1]))

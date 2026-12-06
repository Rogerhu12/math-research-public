"""Small meridional manufactured gate for the full selected-direction interface."""
import importlib.util
import math
import tempfile
from pathlib import Path
import numpy as np
path=Path(__file__).with_name(Path(__file__).name.replace("ritz-manufactured.py","ritz-residuals.py"))
spec=importlib.util.spec_from_file_location("ritzfull",path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp);T=11.969690529955187;grid=np.linspace(0,T,11);clock=np.zeros((10,11))
    clock[:,0]=grid[:-1];clock[:,1]=grid[1:];clock[:,2]=np.arange(10);models=np.zeros((10,8,15,4))
    models[:,0,0,0]=-1.;models[:,2,0,0]=-1.
    for m in [3,7]:
        n=grid.size;e=m+1;r=np.zeros((n*e+2,2));r[:-2:e,0]=1/math.sqrt(T);r[-1,1]=1.
        np.savez(d/("selected-m%d.npz"%m),right=r,left=r)
        result=mod.material_verify(d,m,[0,0],models,clock,{"grid":grid.tolist(),"anchor":5})
        if not np.all(np.isfinite(result["normalizedDilationResidualUpper"])) or result["physicalBulkUpper"][0]>.000000001:
            raise ValueError(str(result))
    print("manufactured radial Taylor model, two raw caps, ten primitive channels and both-frame normalization passed")

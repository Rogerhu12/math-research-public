"""Export outward time-polynomial enclosures of the frozen R522 quintics, runner-local."""
import importlib.util
import json
import sys
from pathlib import Path
import numpy as np
here=Path(__file__).parent
spec=importlib.util.spec_from_file_location("physical_ritz_polynomial",here/"2026-12-06-e68bc6c3-R487-low-schur-ritz-polynomial.py")
b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
dest=Path(sys.argv[1]); head=json.loads((dest/"directional-head.json").read_text())
grid=np.array(head["grid"]);anchor=int(head["anchor"]);w=np.diff(grid)
for m in [3,7]:
    raw=np.fromfile(dest/("phase-response-m%d-lambda.bin"%m),dtype="<f8"); y=raw[:-2].reshape(len(grid),m+1,1)
    sl,ss=b.slopes(y,grid,anchor)
    for slopes in [sl,ss]:
        z=(slopes[anchor-1,1]+slopes[anchor,0])/2
        slopes[anchor-1,1]=z;slopes[anchor,0]=z
    with (dest/("phase-quintic-%d.bin"%m)).open("wb") as out:
        for start in range(0,len(w),256):
            idx=np.arange(start,min(start+256,len(w))); l=grid[idx];r=grid[idx+1]
            vals=b.hfield(y,sl,ss,grid,idx,b.coordinates(l,r,l,r,True))[:2]
            data=np.zeros((len(l),m+1,2,7))
            for k,v in enumerate(vals):
                if len(v.c)>6:raise ValueError("quintic degree")
                for j,coef in enumerate(v.c):data[:,:,k,j]=coef[:,:,0]
                data[:,:,k,6]=np.broadcast_to(v.e,v.c[0].shape)[:,:,0]
            out.write(np.asarray(data,dtype="<f8").tobytes())
    (dest/("phase-quintic-%d.json"%m)).write_text(json.dumps({"grid":grid.tolist(),"eta":float(raw[-2]/16)}))

"""Read only two registered R327 endpoint-spectrum rows from compressed NumPy storage."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np
def digest(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        while block:=f.read(1<<16):h.update(block)
    return h.hexdigest()
def physical_ports(rp,collar,disk,height):
    br=rp.module("raised_formula","3f95_short_curvature_bridge.py")
    mat=rp.module("registered_k617","2ecf-r262-material-curvature-k617-cut.py")
    with np.load(collar,allow_pickle=False) as z:
        if str(z["materialSHA"])!=digest(rp.ROOT/"2ecf-r262-material-curvature-k617-cut.py"):
            raise ValueError("Different actual R327 material")
        mesh=z["mesh"][-2:].copy()
    with ZipFile(collar) as archive,archive.open("deltaSpectrum.npy") as f:
        version=np.lib.format.read_magic(f)
        if version==(1,0):shape,fortran,dtype=np.lib.format.read_array_header_1_0(f)
        elif version==(2,0):shape,fortran,dtype=np.lib.format.read_array_header_2_0(f)
        else:raise ValueError("Unexpected array version")
        if fortran or shape!=(257,3,3073,3) or dtype!=np.dtype("complex128"):
            raise ValueError("Unexpected registered spectrum shape")
        stride=int(np.prod(shape[1:]))*dtype.itemsize
        count=(shape[0]-2)*stride
        while count:
            chunk=f.read(min(65536,count))
            if not chunk:raise EOFError("Incomplete physical collar")
            count-=len(chunk)
        z=np.frombuffer(f.read(2*stride),dtype=dtype).reshape((2,)+shape[1:]).copy()
        if f.read(1):raise ValueError("Trailing spectrum bytes")
    ends=br.Endpoints.__new__(br.Endpoints)
    ends.core=br.upper.Collar(mat.NormalCurve(),mesh,z)
    ends.cs=[ends.core.coefficients([br.upper.L],i)[0] for i in range(3)]
    ends.port=json.loads(disk.read_text())
    co=np.asarray(ends.port["cylindricalRadialPVA"]).copy()
    co[0,2,0]+=height-ends.port["correctedAxisHeight"]
    ends.rm=[(i,3*j) for i in range(3) for j in range(co.shape[-1]) if j or i!=1]
    ends.rc=np.stack([co[:,i,k//3] for i,k in ends.rm],axis=1)
    ends.cache={}
    return br,mat,ends

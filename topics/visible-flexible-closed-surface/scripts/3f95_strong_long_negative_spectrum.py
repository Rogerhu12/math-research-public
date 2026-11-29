"""Stream the literal 6144-by-512 negative sleeve spectrum used for certificates."""
import argparse
import hashlib
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[key]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent
def run(o):
    path=ROOT/"3f95_strong_native_negative.py";s=path.read_text()
    if o.angles!=6144 or o.spans!=512 or o.end!=.32 or o.substeps!=12:raise ValueError("Use the actual long-sleeve level")
    marker="        c=jets(x,y) if j else c0"
    if s.count(marker)!=1:raise ValueError("Wrong native recorder")
    s=s.replace(marker,marker+"\n        f_spectrum.write(np.ascontiguousarray(c,dtype='<c16').tobytes())")
    with o.spectrum.open("xb") as f:
        np.lib.format.write_array_header_1_0(f,dict(descr="<c16",fortran_order=False,shape=(513,3,3073,3)))
        env=dict(__name__="record_full_spectrum",__file__=str(path),f_spectrum=f)
        exec(compile(s,str(path),"exec"),env);r=env["run"](o)
    digest=hashlib.sha256()
    with o.spectrum.open("rb") as f:
        while chunk:=f.read(1<<17):digest.update(chunk)
    print("literalSpectrumSHA",digest.hexdigest(),"terminal",r["endStateSHA"],"initial",r["registered6144"],flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("collar","port","spectrum"):p.add_argument(n,type=Path)
    p.add_argument("--end-state",type=Path)
    p.set_defaults(angles=6144,spans=512,substeps=12,end=.32,test_angles=389,second=.6,decay=.015)
    run(p.parse_args())

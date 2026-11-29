"""Emit the native R334 terminal array hash before attempting any R343 continuation.

A mismatch is a completed backend probe. The original R334/R343 physical
certificates continue to require their own registered input identities.
"""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import platform
import sys
from contextlib import redirect_stdout
from types import SimpleNamespace
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):os.environ[key]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent
EXPECTED="a12c05c108febef29fae707f90acaa3814424bb01742d892648a5aac654b632d"
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def arr(x):return hashlib.sha256(np.ascontiguousarray(x).view(np.uint8)).hexdigest()
def run():
    path=ROOT/"3f95_strong_native_negative.py"
    if digest(path)!="5b52983e2caffe3757da84459f12791801ee99bf851edb0f3fdb8d8557b7e680":raise ValueError("Different physical source")
    code=path.read_text()
    stop='    y,c0=ns["reconstructed_flow"](geom,n,n//24,8)'
    if code.count(stop)!=1:raise ValueError("Physical recorder marker changed")
    code=code.replace(stop,stop+'''
    return dict(traceSHA=arr(c0),frameSHA=arr(y),bias=float(geom.bias).hex(),axis=float(geom.A).hex(),
            curvatureChebyshevSHA=arr(geom.bpoly),positionChebyshevSHA=arr(geom.ppoly))
''')
    ns=dict(__name__="R343_trace_only",__file__=str(path),arr=arr)
    exec(compile(code,str(path),"exec"),ns)
    result=ns["run"](SimpleNamespace(angles=6144))
    with io.StringIO() as runtime:
        with redirect_stdout(runtime):np.show_runtime()
        return dict(**result,expected=EXPECTED,matched=result["traceSHA"]==EXPECTED,
               python=sys.version,numpy=np.__version__,machine=platform.machine(),
               openblasCoreType=os.environ.get("OPENBLAS_CORETYPE"),numpyRuntime=runtime.getvalue(),
               nativeSHA=digest(path),oldCollarRecorderSHA=digest(ROOT/"3f95_short_collar.py"))
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("out",type=Path)
    o=p.parse_args();result=run()
    with o.out.open("x") as fp:json.dump(result,fp,indent=2);fp.write("\n")
    print(json.dumps(result,sort_keys=True),flush=True)

"""Rebuild the literal long R327 sleeve using its registered quartic trace.

The original dual-port experiment uses its full M15 provider only to retrieve
the old quartic terminal block. For a sleeve-only independent replay that
comparison is equivalent to testing the complete block's registered SHA-256.
The public values gate the initial block, resulting full spectrum and endpoint.
"""
import argparse
import hashlib
import os
from pathlib import Path
from types import SimpleNamespace
for n in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[n]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent
TRACE="a12c05c108febef29fae707f90acaa3814424bb01742d892648a5aac654b632d"
FULL="03d71995f95903cffdb55feb00fc7301555226466895417ad9c3ed788648c6cc"
PORT="ca48686ce49473de177a853ec44e992098760cad1cf74d9c203542c3dc2ee7a0"
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        while chunk:=f.read(1<<17):h.update(chunk)
    return h.hexdigest()
def run(output,endpoint):
    native=ROOT/"3f95_strong_native_negative.py"
    if sha(native)!="5b52983e2caffe3757da84459f12791801ee99bf851edb0f3fdb8d8557b7e680":raise ValueError("Different native solver")
    src=native.read_text()
    a=src.index("    if n==6144:");b=src.index("    radius=1.23*o.end",a)
    src=src[:a]+'''    if hashtrace(c0)!=TRACE:raise ValueError("Wrong numerical backend for R334, actual initial trace SHA256 "+hashtrace(c0))
    reference=dict(registered=TRACE,native=hashtrace(c0),different=False)
'''+src[b:]
    at="        c=jets(x,y) if j else c0"
    if src.count(at)!=1:raise ValueError("Unexpected radial recorder")
    src=src.replace(at,at+"\n        stream.write(np.ascontiguousarray(c,dtype='<c16').tobytes())")
    options=SimpleNamespace(angles=6144,spans=512,substeps=12,end=.32,test_angles=389,second=.6,decay=.015,end_state=endpoint)
    with output.open("xb") as stream:
        np.lib.format.write_array_header_1_0(stream,dict(descr="<c16",fortran_order=False,shape=(513,3,3073,3)))
        ns=dict(__name__="standalone_native_R327",__file__=str(native),TRACE=TRACE,stream=stream)
        exec(compile(src,str(native),"exec"),ns);ns["run"](options)
    h,e=sha(output),sha(endpoint)
    print("actualTrace",TRACE,"actualSpectrum",h,"actualTerminal",e,flush=True)
    if h!=FULL:raise ValueError("Backend produced different physical coefficients")
    # FULL binds every real row regardless of ZIP container metadata. Check
    # both saved radial knots and all position/velocity/acceleration entries.
    width=3*3073*3*np.dtype("<c16").itemsize
    with output.open("rb") as f:
        f.seek(-2*width,2);terminal=f.read(2*width)
    with np.load(endpoint,allow_pickle=False) as z:
        if (int(z["nativeAngular"])!=6144 or float(z["end"])!=1.23*.32 or
                not np.array_equal(z["mesh"],np.linspace(0.,1.23*.32,513)[-2:]) or
                np.ascontiguousarray(z["deltaSpectrum"],dtype="<c16").tobytes()!=terminal):
            raise ValueError("Different actual two-knot physical endpoint")
    print("registeredTerminalBytes",e==PORT,"twoKnotPVA",hashlib.sha256(terminal).hexdigest(),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("spectrum",type=Path);p.add_argument("endpoint",type=Path)
    o=p.parse_args();run(o.spectrum,o.endpoint)

"""One public R343 run for the same complete finite sleeve and both consumers."""
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile

for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):os.environ[key]="1"
import mpmath
import numpy as np
import scipy

ROOT=Path(__file__).resolve().parent
TRACE="a12c05c108febef29fae707f90acaa3814424bb01742d892648a5aac654b632d"
FULL="03d71995f95903cffdb55feb00fc7301555226466895417ad9c3ed788648c6cc"
PORT="ca48686ce49473de177a853ec44e992098760cad1cf74d9c203542c3dc2ee7a0"
TANGENT="eca688666732dddea662923e9d079ad81ba6462422130619ddf01804a1e103c8"
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        while block:=f.read(1<<17):h.update(block)
    return h.hexdigest()
def run(label,argv,work):
    log=work/(label+".log")
    with log.open("wb") as fp:
        p=subprocess.run([str(a) for a in argv],stdout=fp,stderr=subprocess.STDOUT)
    if p.returncode:
        tail=log.read_bytes()[-2400:].decode(errors="replace")
        print(json.dumps(dict(stage=label,returncode=p.returncode,tail=tail)),flush=True)
        raise RuntimeError("Failed stage "+label)
def main():
    print(json.dumps(dict(python=sys.version,numpy=np.__version__,scipy=scipy.__version__,mpmath=mpmath.__version__,
           machine=platform.machine(),run=os.environ.get("GITHUB_RUN_ID"),scientificCommit=os.environ.get("GITHUB_SHA"))),flush=True)
    with tempfile.TemporaryDirectory(prefix="R343-",dir=os.environ.get("RUNNER_TEMP")) as temp:
        work=Path(temp);field=work/"sleeve.npy";port=work/"port.npz";tangent=work/"tangent.json";position=work/"position.json"
        run("record",[sys.executable,ROOT/"3f95_strong_long_negative_standalone.py",field,port],work)
        if sha(field)!=FULL:raise ValueError("Real physical spectrum identity changed")
        with np.load(port,allow_pickle=False) as z:
            actual=z["deltaSpectrum"][-1].copy()
        with field.open("rb") as fp:
            version=np.lib.format.read_magic(fp);shape,ordr,dt=np.lib.format.read_array_header_1_0(fp)
            if version!=(1,0) or shape!=(513,3,3073,3) or ordr or dt!=np.dtype("<c16"):raise ValueError("Wrong real stream")
            width=3*3073*3*dt.itemsize
            if hashlib.sha256(fp.read(width)).hexdigest()!=TRACE:raise ValueError("Original R334 joint changed")
            fp.seek(-width,2);term=fp.read(width)
            if term!=np.ascontiguousarray(actual).tobytes():raise ValueError("End state and terminal jets disagree")
        print(json.dumps(dict(inputTraceSHA=TRACE,spectrumSHA=FULL,terminalFileSHA=sha(port),registeredEndpointFile=(sha(port)==PORT),
                              terminalPVASHA=hashlib.sha256(term).hexdigest())),flush=True)
        failed=[]
        # Each observer consumes the same registered stream. A failed observer
        # is reported after the independent observer has also been attempted.
        try:
            run("tangent",["node",ROOT/"3f95_r327_tangent_enclosure.cjs","--nodes","16384","--panels","4096","--out",tangent],work)
            if sha(tangent)!=TANGENT:raise ValueError("Wrong true anchored tangent table")
            out=work/"gram.json";src=ROOT/"3f95_strong_long_negative_gram.py"
            run("gram",[sys.executable,src,field,tangent,out],work)
            g=json.loads(out.read_text())
            if g["stateSHA"]!=FULL or g["sourceSHA"]!=sha(src) or g["materialSHA"]!=TANGENT or not g["fullDomain"]:
                raise ValueError("Incomplete or mismatched Gram certificate")
            if sorted(g["spansCovered"])!=list(range(512)) or g["nodes"]!=16384:raise ValueError("Incomplete Gram grid")
            print(json.dumps(dict(observer="fullGram",spans=512,angles=g["nodes"],relative=g["relativeOperatorBound"],
                  absoluteEFG=g["absoluteEFG"],withinTarget=(g["relativeOperatorBound"]<=1e-6),receiptSHA=sha(out),consumerSHA=sha(src))),flush=True)
        except Exception as e:failed.append(("Gram",repr(e)))
        try:
            run("position",["node",ROOT/"3f95_r327_position_enclosure.cjs","--grid","circle","--nodes","8192","--panels","8192","--out",position],work)
            src=ROOT/"3f95_long_negative_geometry.py";out=work/"geometry.json"
            run("geometry",[sys.executable,src,field,position,out,"--angles","8192","--curvature","8.84"],work)
            g=json.loads(out.read_text())
            if g["fieldSHA"]!=FULL or g["sourceSHA"]!=sha(src) or g["frameSHA"]!=sha(position) or not g["wholeCircle"]:
                raise ValueError("Mismatched geometry certificate")
            if len(g["rows"])!=512 or [row["span"] for row in g["rows"]]!=list(range(512)) or g["checkedCells"]!=512*8192:
                raise ValueError("Incomplete geometry grid")
            print(json.dumps({**{k:v for k,v in g.items() if k!="rows"},"observer":"wholeGeometry","receiptSHA":sha(out)}),flush=True)
            if g["unresolved"]:failed.append(("geometry","unresolved physical boxes "+str(g["unresolved"])))
        except Exception as e:failed.append(("geometry",repr(e)))
        if failed:raise RuntimeError(str(failed))
if __name__=="__main__":main()

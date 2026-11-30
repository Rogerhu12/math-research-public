"""Recover the original verified c70 finite collar receipt from the b02 production's small scalar stdout."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np


ROOT=Path(__file__).resolve().parent
COLLAR="c70fd90c0a60114876312acc6626fb5c2d48af2966abd2e0562cecec0d1a787b"
RECEIPT="875de0d4a36059dd9f91e2a30ef81c7ac6f45e26e192c48cbacae4ab49742132"
SOURCES={"consumer":"3f95_strong_99958_current_geometry.py",
         "consumerSHA":"3f95_strong_r346_sleeve_certificate.py",
         "geometryHelperSHA":"3f95_long_negative_geometry.py",
         "gramHelperSHA":"3f95_finite_collar_gram.py"}


def sha(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()


def restore(log,collar,out):
    """A different collar is a distinct physical input and is sent to the ordinary consumer."""
    if sha(collar)!=COLLAR:return False
    matched=[];payments=[]
    with Path(log).open() as f:
        for line in f:
            i=line.find("{")
            if i<0:continue
            try:row=json.loads(line[i:])
            except json.JSONDecodeError:continue
            stage=row.pop("stage",None)
            if stage=="actual-new-whole-quartic-collar" and row.get("actualNPZ")==COLLAR:matched.append(row)
            if stage=="whole-collar-identity" and row.get("actual")==COLLAR:payments.append(row["qualification"])
    if len(matched)!=1 or not payments or set(payments)!={RECEIPT}:
        raise ValueError("The original production log does not reproduce the paid collar summary")
    row=matched[0]
    payload=(json.dumps(row,indent=2,allow_nan=False)+"\n").encode()
    if hashlib.sha256(payload).hexdigest()!=RECEIPT:raise ValueError("The original receipt bytes differ")
    for k,name in SOURCES.items():
        if sha(ROOT/name)!=row[k]:raise ValueError(("The scientific source identity changed",k))
    if not (row["unresolved"]==0 and row["wholeCircle"] and row["piece"]=="quartic" and row["spans"]==256
            and row["angles"]==16384 and row["cells"]==256*16384 and 0<=row["relativeGram"]<1e-6
            and row["minW"]>.115 and row["maxNorm"]<1.737 and row["maxMixed"]<3.590 and row["minHeight"]>.348):
        raise ArithmeticError("The original per-cell and global geometry or metric gates are missing")
    with ZipFile(collar) as archive,archive.open("deltaSpectrum.npy") as spectrum:
        if hashlib.file_digest(spectrum,"sha256").hexdigest()!=row["fieldSHA"]:
            raise ValueError("The literal spectrum supplied to the original proof differs")
    with np.load(collar,allow_pickle=False) as data:
        mesh=data["mesh"];b=io.BytesIO();np.save(b,mesh,allow_pickle=False)
        if (mesh.shape!=(257,) or mesh[0]!=0. or mesh[-1]!=.16 or
            str(data["materialSHA"])!=sha(ROOT/"2ecf-r262-material-curvature-k617-cut.py") or
            hashlib.sha256(b.getvalue()).hexdigest()!=row["meshSHA"]):
            raise ValueError("The actual material or the checked 256 axial spans differ")
    out=Path(out);out.parent.mkdir(parents=True,exist_ok=True)
    if out.exists():
        if out.read_bytes()!=payload:raise ValueError("Different certificate at the requested destination")
    else:
        with out.open("xb") as f:f.write(payload)
    print(json.dumps(dict(stage="restored-verbatim-original-c70-collar-receipt",original_run=46337706569,
                          original_job=141581772703,field=COLLAR,receipt=sha(out),cells=row["cells"],
                          relative_gram=row["relativeGram"],unresolved=row["unresolved"])),flush=True)
    return True


def install(solver,log):
    before=solver.current_collar
    def checked(o):
        if o.collar_proof is not None or sha(o.collar)!=COLLAR:return before(o)
        out=Path(o.collar).parent/"original-c70-cert"/"whole-collar-summary.json"
        if not restore(log,o.collar,out):return before(o)
        return before(SimpleNamespace(**dict(vars(o),collar_proof=out)))
    solver.current_collar=checked


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("log",type=Path);p.add_argument("collar",type=Path);p.add_argument("out",type=Path)
    o=p.parse_args()
    if not restore(o.log,o.collar,o.out):p.error("This physical collar requires its own current proof")

"""Recover literal certified canonical positions directly from the preceding run's compact controls."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"

import numpy as np

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("checked_canonical_controls",ROOT/"3f95_strong_99958_canonical_moments.py")
canon=importlib.util.module_from_spec(spec)
spec.loader.exec_module(canon)
CANONICAL_SHA="b2f94a9530977753e4733884d5f5c209de2a3014d4745de114cef97803efea00"


def read_receipt(path):
    """Read job stdout or a JSON-lines subset of its two unmodified record types."""
    stages={"exact-certified-predecessor-replayed", "actual-certified-fixed-chart-step"}
    records={}
    for raw in Path(path).read_text().splitlines():
        index=raw.find("{")
        if index<0:
            continue
        try:
            row=json.loads(raw[index:])
        except json.JSONDecodeError:
            continue
        stage=row.get("stage")
        if stage not in stages:
            continue
        if stage=="exact-certified-predecessor-replayed":
            level=int(row["level"])
            if not 1<=level<=4:
                raise ValueError(("Unexpected historic level",level))
            normalized=(row["stored"],float(row["alpha"]),row["mixing"],float(row["peak"]))
        else:
            if "canonical_level" not in row or "compact_mixing" not in row:
                continue
            level=int(row["canonical_level"])
            if level<5:
                raise ValueError(("Wrong physical-moment generation",level))
            normalized=(row["physical"],float(row["alpha"]),row["compact_mixing"],float(row["peaks"][0]))
        if level in records and records[level]!=normalized:
            raise ValueError(("Two different records for one canonical level",level))
        records[level]=normalized
    if sorted(records)!=list(range(1,len(records)+1)) or len(records)<4:
        raise ValueError(("Incomplete canonical history",sorted(records)))
    return [records[j] for j in sorted(records)]


def coefficients(item,size):
    stamps=item["signs"]
    ids=np.asarray(item["free_indices"],dtype=np.intp)
    if (not isinstance(stamps,str) or len(stamps)!=size or set(stamps)-{"+","-",".","x"} or
        [j for j,c in enumerate(stamps) if c=="x"]!=ids.tolist() or len(item["free_hex"])!=len(ids)):
        raise ValueError("The recorded compact physical controls do not match the reproduced basis")
    a=np.array([1. if x=="+" else -1. if x=="-" else 0. for x in stamps])
    a[ids]=[float.fromhex(v) for v in item["free_hex"]]
    if not np.isfinite(a).all() or np.max(abs(a),initial=0)>1.000000001:
        raise ValueError("Invalid historical box-constrained control")
    return a


def save_exact(F,path,C,parent,source_sha):
    with path.open("xb") as out:
        np.savez_compressed(out,overlapC=C,window=F.meta["window"],modes=F.M,seedSHA=F.ids[3],
                            frozenSHA=F.ids[2],previousSHA=F.ids[4],effectiveMouthSHA=F.meta["effectiveMouthSHA"],
                            sourceSHA=source_sha,previousOverlaySHA=parent,fixedMaterialChartSHA=F.ids[-1])


def recover(F,D,initial,records,work,expected):
    if canon.digest(ROOT/"3f95_strong_99958_canonical_moments.py")!=CANONICAL_SHA:
        raise ValueError("The frozen physical moment operator changed")
    legacy=canon.legacy
    if canon.digest(Path(legacy.__file__))!=canon.HIST:
        raise ValueError("The four-level physical operator changed")
    if len(expected)!=64 or records[-1][0]!=expected:
        raise ValueError("The requested final archive is absent in the literal receipt")
    selected=Path(initial)
    W=F.W.copy()
    energy=None
    for j,(stored,alpha,packet,peak) in enumerate(records,1):
        if j<=4 and (stored!=canon.accepted[j-1][2] or abs(alpha-canon.accepted[j-1][1])>0):
            raise ValueError(("Different registered four-level canonical predecessor",j,stored))
        q=legacy.components(D.V,D.U)
        p,_=D.scores(q)
        directions,_=D.basis(q,max(p))
        if j>4:
            if energy is None:
                energy=canon.Moment(F)
            values,rows=energy.measure(W,True)
            directions=np.concatenate((directions,energy.directions(rows,values,max(p))))
        mixing=coefficients(packet,len(directions))
        W=W+alpha*np.tensordot(mixing,directions,axes=1)
        path=work/f"receipt-replay-{j}.npz"
        if path.exists():
            raise FileExistsError(path)
        save_exact(F,path,W,canon.digest(selected),canon.HIST if j<=4 else CANONICAL_SHA)
        got=canon.digest(path)
        if got!=stored:
            raise ArithmeticError(("Literal replay changed position",j,got,stored))
        dV,dU=D.delta(W-F.W)
        D.V,D.U=D.V0+dV,D.U0+dU
        measured,sites=D.scores(legacy.components(D.V,D.U))
        if abs(measured[0]-peak)>3e-13:
            raise ArithmeticError(("Literal stored physical score differs",j,measured[0],peak))
        legacy.emit("compact-literal-canonical-history",level=j,stored=got,peak=measured[0],
                    previous=canon.digest(selected),source=canon.HIST if j<=4 else CANONICAL_SHA)
        selected=path
    return W,selected


def inputs(options):
    reco=canon.mod("3f95_strong_99958_resume_joint")
    inputs=(options.collar,options.port,options.frozen,options.seed,options.core,options.overlay)
    start,chart=reco.recover(inputs,options.work/"accepted-d1a2")
    F=canon.legacy.Field(options,start,chart)
    D=canon.legacy.Observer(F)
    records=read_receipt(options.history_log)
    W,position=recover(F,D,start,records,options.work,options.expect)
    return F,D,W,position,len(records)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ("collar","port","frozen","seed","core","overlay","work","history_log"):
        ap.add_argument(key,type=Path)
    ap.add_argument("--expect",required=True)
    opts=ap.parse_args()
    opts.work.mkdir(parents=True,exist_ok=True)
    field,observer,W,path,levels=inputs(opts)
    print(json.dumps(dict(stage="canonical-history-restored",levels=levels,physical=str(path),
                          sha256=canon.digest(path),frozen=field.ids[2],fixed_chart=field.ids[-1])),flush=True)

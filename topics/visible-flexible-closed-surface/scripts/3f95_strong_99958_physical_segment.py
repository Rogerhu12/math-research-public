"""Take an explicit coefficient segment between two bound physical strong bridge fields."""
import argparse,hashlib
from pathlib import Path
import numpy as np
def digest(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
if __name__=="__main__":
    a=argparse.ArgumentParser()
    for key in ("start","end","out"):a.add_argument(key,type=Path)
    a.add_argument("--factor",required=True,type=float);o=a.parse_args();weight=o.factor
    if not 0<=weight<=1:raise ValueError("The specified segment parameter is outside [0,1]")
    with np.load(o.start,allow_pickle=False) as a,np.load(o.end,allow_pickle=False) as b:
        data={k:a[k].copy() for k in ("window","modes","seedSHA","frozenSHA","previousSHA","effectiveMouthSHA")}
        if any(not np.array_equal(q,b[k]) for k,q in data.items()):raise ValueError("The physical input identities or bases differ")
        if a["overlapC"].shape!=b["overlapC"].shape:raise ValueError("Incompatible coefficient shapes")
        C=a["overlapC"]+weight*(b["overlapC"]-a["overlapC"])
    with o.out.open("xb") as f:np.savez_compressed(f,overlapC=C,**data,sourceSHA=digest(Path(__file__)),previousOverlaySHA=digest(o.start),towardOverlaySHA=digest(o.end),factor=weight)
    print(digest(o.out),flush=True)

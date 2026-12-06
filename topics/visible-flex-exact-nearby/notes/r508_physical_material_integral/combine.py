"""Combine every disjoint certified exterior panel with both genuine root boxes."""
import json
import sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
d=Path(sys.argv[1]);n=int(sys.argv[2]);rows=[json.loads((d/f"exterior-{i}.json").read_text()) for i in range(n)]
ends=json.loads((d/"roots.json").read_text());inner=[json.loads(s) for s in (d/"inner.log").read_text().splitlines() if s.startswith('{"side"')]
if sorted(r["side"] for r in inner)!=[0,1] or len(rows)!=n:raise ValueError("incomplete partition")
if any(r["shards"]!=n or r["shard"]!=i or r["range"]!=rows[0]["range"] for i,r in enumerate(rows)):raise ValueError("different clocks")
l,c,r=rows[0]["range"];parts=[]
for i in range(2):
    ref=Ball.endpoints(*ends[i]["root"]);B=(Ball(c)-ref)*(1-2*i)
    a=(Ball((l,r)[i])-ref)*(1-2*i)
    if a.c-a.r<=0 or a.c+a.r>=2e-6:raise ValueError('inner box does not cover exterior start')
    dd=Ball.endpoints(*next(x["all_t_2e-6_D2"] for x in inner if x["side"]==i))
    inner_integral=dd*a.sqrt()
    constant=-(Ball.endpoints(*ends[i]["d0"])*2)/(B*B.sqrt()*3)-(Ball.endpoints(*ends[i]["d1"])*2)/B.sqrt()
    val=constant+inner_integral
    for x in rows:val=val+Ball.endpoints(*x["side_integrals"][i])
    parts.append(val)
pi=Ball.endpoints(3.1415926535897927,3.141592653589794)
b=(parts[0]+parts[1])/(3*pi)
pair=lambda a:[float(np.nextafter(a.c-a.r,-np.inf)),float(np.nextafter(a.c+a.r,np.inf))]
out={"status":"directed material first-phase finite part at the fixed physical scalar","identity":"27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203","clock":"86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8","halves":[pair(x) for x in parts],"b":pair(b),"regularizedEndpointD2":inner,"outerCut":rows[0]["range"],"angularNodes":2048,"innerAngularCells":8192,"acceptedTimeBoxes":np.sum([r["accepted"] for r in rows],axis=0).tolist(),"scope":"fixed c=0 material mean; individual all-harmonic scattering remainder and the nonlinear inverse are separate"}
(d/"material-finite-part-receipt.json").write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out),flush=True)

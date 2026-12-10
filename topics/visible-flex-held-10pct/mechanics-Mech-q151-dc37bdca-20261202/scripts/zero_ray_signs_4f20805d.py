"""Project the two existing fixed-control forces of each zero field onto five rays."""
from hashlib import sha256
from pathlib import Path
from math import sqrt
import json

def read(p,h):
    d=Path(p).read_bytes()
    if sha256(d).hexdigest()!=h:
        raise ValueError(p)
    return json.loads(d)

src=read("parameters/free_section_stiffness_and_local_barrier_rates_4f20805d.json",
         "cd370de6ade363cd35d6b67fe69039e657b19d287cf8db5510e4abad1f553a34")
out=[]
for name,lock in src["fixed45"]:
    case=read(name,lock)
    def project(rule):
        f=case["source"][rule]["fixed"]
        if not (case["degree"]==45 and case["both_source_sections_positive"] and f["stationarity_pass"]):
            raise ValueError(name)
        a,b=f["canonical_two_reactions_N"]
        x=b*sqrt(3)/2
        return [a,a/2+x,b,-a/2+x,-a]
    a,b=project("G3"),project("G5")
    if not all(r[0]<0 and r[1]<0 and r[3]>0 and r[4]>0 for r in (a,b)):
        raise ValueError("changed sign")
    pct=max(100*abs(a[i]-b[i])/abs(b[i]) for i in (0,1,3,4))
    out.append([case["body_size"],case["h_mm"],b,pct,1000*case["source"]["G5"]["fixed"]["B_registered_rms_mm"]])
print(json.dumps(dict(deg=[0,30,45,60,90],
    columns=["size","h_mm","G5_canonical_projection_N","G3_vs_G5_max_pct_except_45","G5_RMS_to_B_um"],
    rows=out),allow_nan=False,separators=(",",":")))

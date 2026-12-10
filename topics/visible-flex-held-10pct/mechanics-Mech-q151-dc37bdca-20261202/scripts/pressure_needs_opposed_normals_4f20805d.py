"""Free translation of a shell between two spherical pads. Read original normals only."""
import csv
from hashlib import sha256
import json
from math import radians, sin, sqrt
from pathlib import Path

def read(ext,lock):
    p=Path("results/H150_yaw_only_two_tangencies_4f20805d."+ext)
    b=p.read_bytes()
    if sha256(b).hexdigest()!=lock:
        raise ValueError(p)
    return b.decode()

rows=list(csv.DictReader(read("csv","641e5e5a176cb87203a8dbed29992050a57d20f30efece9181b93a8cdcb58c71").splitlines()))
data=json.loads(read("json","e0425b927a89bcd612b3ffe37274d89c1373491fb5667afc233c48d2692e7216"))
R,s=10.,8.
if not R+s+.8/2 < .10325050*2.9798748*60.88:
    raise ValueError("exterior comparison ball too large")
def response(r):
    b=180-abs(float(r["normal_plus_deg"])-float(r["normal_minus_deg"]))
    if not 0<=b<180:
        raise ValueError("unexpected normal angles")
    z=4*R*s*sin(radians(b)/4)**2
    return [b,sin(radians(b)/2),z/(R+s+sqrt((R+s)**2-z))]
def pct(x,y):
    return [100*abs(a-b)/abs(b) for a,b in zip(x,y)]
groups={}
for p in data["profiles"]:
    angles={float(r["theta_deg"]):response(r) for r in rows if float(r["h_mm"])==p["h"]}
    if len(angles)!=21 or angles[0]!=[0.]*3:
        raise ValueError("missing or changed row")
    v=p["slope"]/p["D"]
    predicted=[v,R*s*v*v/(2*(R+s))]
    def sec(a):
        _,f,d=angles[a]
        t=radians(a)
        return [f/t,d/t**2]
    y=sec(.625)
    groups[p["h"]]=dict(selected=[angles[a] for a in (5,45,90)],
        limit=predicted,secants_1p25_vs_0p625_pct=pct(sec(1.25),y),
        finest_vs_limit_pct=pct(y,predicted))
print(json.dumps(dict(h_mm=groups,theta_deg=[5,45,90],
    selected_columns=["beta_deg","force_fraction","required_relative_change_mm"],
    limit_columns=["force_fraction_per_rad","relative_change_mm_per_rad2"]),
    allow_nan=False,separators=(",",":")))

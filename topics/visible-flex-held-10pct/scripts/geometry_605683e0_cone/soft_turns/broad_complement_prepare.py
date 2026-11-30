"""Prepare the exact source-matched local core chart at the already accepted physical state."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

from broad_complement_basis import reference
from broad_transport import read
from solve import digest,write

p=argparse.ArgumentParser(description=__doc__)
for name in ("source","seed","comparison","prepared","out"):p.add_argument("--"+name,type=Path,required=True)
a=p.parse_args()
r,x,y,par,pscale,s,poly=read(a.seed)
check=json.loads((a.comparison/"comparison.json").read_text())
if (check["local"]["raw"]!=r["raw_sha256"] or check["original"]["raw"]!=r["raw_sha256"]
    or check["full_original_F_difference"]>2e-9 or max(check["local"]["parameter_"+str(i)] for i in (1,r["modes"]//2,r["modes"]-1))>2e-4):
    raise ValueError("The actual complete native core change did not reproduce this state and its new columns")
a.prepared.mkdir(parents=True)
for name in ("state.npz","physical.npz","response.json","cap-field.npz"):shutil.copy2(a.seed/name,a.prepared/name)
r.update(complement_core_anchor=reference(r,par,pscale),basis_origin_summary_sha256=digest(a.seed/"summary.json"),
         basis_replay_sha256=digest(a.comparison/"comparison.json"))
write(a.prepared/"summary.json",r)
a.out.mkdir(parents=True)
subprocess.run([sys.executable,"-u",str(Path(__file__).with_name("broad_angle_response.py")),
                "--source",a.source,"--seed",a.prepared,"--out",a.out/"primary"],check=True)
subprocess.run([sys.executable,"-u",str(Path(__file__).with_name("broad_material_rates.py")),
                "--source",a.source,"--seed",a.prepared,"--out",a.out,"--family","core","--directions",a.out/"primary"],check=True)

"""Round the registered actual asymmetric sites to checked dyadics and certify every possible level point by exact inequalities."""
import hashlib
import io
import json
import subprocess
import sys
import time
import zipfile
from pathlib import Path
import numpy as np

Q=25*2**18

def main(cfg,out):
    tick=time.perf_counter()
    b=Path("input-frozen.zip").read_bytes()
    assert len(b)==cfg["archive_bytes"] and hashlib.sha256(b).hexdigest()==cfg["archive_sha256"]
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        key=next(a for a in z.namelist() if a.endswith("unequal-radius-long-cap-rad-02-0.npz"))
        with np.load(io.BytesIO(z.read(key))) as n:A=n["centers"]
        if not(len(A)==26904):raise ArithmeticError("different retained world body")
    ints=np.rint(A*Q).astype(np.int64)
    for a,b in zip(A.ravel(),ints.ravel()):
        num,den=a.as_integer_ratio()
        if 2*abs(Q*num-int(b)*den)>den:raise AssertionError("component rounding error above one half unit")
    np.savetxt("directed-sites.txt",ints,fmt="%d",header=f"{len(A)} {Q} {181*Q//200}",comments="")
    outp=out/"full-integer-level-cell-account.txt";pending=out/"unresolved-level-cubes.txt"
    subprocess.run(["./wells-directed","directed-sites.txt",str(outp),str(pending)],check=True)
    rows=outp.read_text().splitlines()
    header=list(map(int,rows[0].split()[1:]))
    bud=[list(map(int,x.split()[1:])) for x in rows if x.startswith("budget")]
    stats=[list(map(int,x.split()[1:])) for x in rows if x.startswith("node")]
    outstanding=[0]*len(bud)
    for line in pending.read_text().splitlines():
        if not line:continue
        mask=int(line.split()[-1])
        for j in range(len(bud)):outstanding[j]+=int(bool(mask & (1<<j)))
    result=dict(integer_header=header,integer_budget=bud,terminal_unresolved=outstanding,levels=stats,
                diameter_upper=header[-1]/Q,covered=[v==0 for v in outstanding],seconds=time.perf_counter()-tick,
                scope="Exact integer classifications at every cube and verified rational source rounding. The first budget rigorously includes the original stored finite centers, which can move by one integer unit each way. The second budget is conditional until independent continuous barycenter and variance transfer estimates exist.")
    np.savez_compressed(out/"complete-ordered-integer-sites-and-scale.npz",sites=ints,Q=Q)
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("EXACT_SKIN_ZERO_LEVEL_REACH",json.dumps({k:v for k,v in result.items() if k!="levels"}),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))

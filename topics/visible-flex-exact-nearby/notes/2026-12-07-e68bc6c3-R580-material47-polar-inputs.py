"""Build the new 47-mode design ports and enclose physical moments 25..46."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile

notes = Path(__file__).resolve().parent
area = Path(sys.argv[1]).resolve()
cache = area / "physical-input.v8"

def run(source, *args):
    with tempfile.NamedTemporaryFile(suffix=".mjs", mode="w", dir=notes) as script:
        script.write(source)
        script.flush()
        return subprocess.check_output(["node", "--max-old-space-size=6000", script.name, *args], text=True)

def once(text, old, new):
    if text.count(old) != 1:
        raise ValueError("source convention changed: " + old)
    return text.replace(old, new)

moment = (notes / "2026-12-07-e68bc6c3-R570-verified-polar-meridian.mjs").read_text()
moment = once(moment, "for(let j=1;j<=24;j++)intervals.push", "for(let j=25;j<=46;j++)intervals.push")
out = json.loads(run(moment, cache))
if [len(side["intervals"]) for side in out["rows"]] != [23, 23]:
    raise ValueError("each cap must supply its mean and 22 new moments")
(area / "material47-signed-caps.json").write_text(json.dumps(out, separators=(",", ":")))
print("SIGNED_CAP_MOMENTS", out["state"], [(r["rawWeakWiener"], r["primitiveRemainder"]) for r in out["rows"]], flush=True)
design = (notes / "2026-12-06-e68bc6c3-R487-low-schur-select-directions.mjs").read_text()
design = design[:design.index(" const raw=new Float64Array")] + design[design.index(" const V=mobiusCosineMatrix"):]
design = design[:design.index(" const bytes=Buffer.from")] + """
 writeFileSync(join(directory,'material47-polar-design.json'),JSON.stringify({ports,state:packet.stateSha256}));
}
selectPhysicalDirections(readVerifiedPhysicalCache(process.argv[2],
 '089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb'),process.argv[3],{angles:512,capModes:64,m:46});
"""
print(run(design, cache, area), end="")

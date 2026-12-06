"""Observe the five new rim selections needed for the two genuine strips."""
import json
import pathlib
import subprocess
import sys
import tempfile

here = pathlib.Path(__file__).resolve().parent
face = int(sys.argv[1])
plan = json.loads((here / "rim-sixteen-cases.json").read_text())
if plan != {"0":[-.125,0,.125],"1":[-.0625,-.03125]}:
    raise ValueError("trial selection list differs")
with tempfile.TemporaryDirectory() as work:
    paths = []
    for i, s in enumerate(plan[str(face)]):
        output = subprocess.check_output(["node", str(here/"rim-modes-only.mjs"), str(face), str(s)], text=True)
        anchor = json.loads(output)
        print("NEW_RIM_ANCHOR " + json.dumps(anchor,separators=(",",":")),flush=True)
        p = pathlib.Path(work) / f"knot-{i}.json"
        p.write_text(output)
        paths.append(p)
    if face==1:
        center=json.loads((here/"center-high-sixteen.json").read_text())["anchor"]
        if center["allRimPressureSHA256"]!="1bb2d1232d3f3bd5865016b035e0c945b3cfd8688a793658e4d7449bae3d5a34":
            raise ValueError("archived center changed")
        p=pathlib.Path(work)/"old-center.json"
        p.write_text(json.dumps(center))
        paths.append(p)
    out=subprocess.check_output([sys.executable,str(here/"rim-modes-sum.py"),str(face),*map(str,paths)],text=True)
    print("FINAL_RIM_ROWS "+out.strip(),flush=True)

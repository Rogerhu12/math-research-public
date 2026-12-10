"""Restore literal R1545 source files only. No scientific code is executed."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser()
g=p.add_mutually_exclusive_group(required=True)
g.add_argument("--raw",action="store_true")
g.add_argument("--selected",action="store_true")
p.add_argument("output")
a=p.parse_args()
topic=Path(__file__).resolve().parents[2]
out=Path(a.output).resolve();out.mkdir(parents=True,exist_ok=True)
sources=[
("scripts/r1539/world-source.json","76baf0fe637e44aead53d5129f3b3be7725a1ebf",7922),
("scripts/r1539/oblique-world-source.json","2a57c6c369844303e4523aca43a27f111c8ce769",16818),
("scripts/r1539/rolling-hull-source.json","b89547e846ffdc2d9bc25e35f75f23a3df6a3b17",8499),
("scripts/r1524/root-and-marks-original.json","3cfc8486532e14e269a2ab4260d34d2a52c8ef6a",9551),
("scripts/r1534/radial-completion-original.json","2f5a872c79a954910140f8e2569702f8cdb1cdab",9990)]
if a.raw:
    sources.append(("scripts/r1539/initial-rolling-slab-source.json","2c842a911f5ead700550bec1d80b5b7e97f68050",7519))
else:
    sources.append(("scripts/r1545/symmetric-initial-support-source.json","1507fe6fd32c4eb6dd873a186e5c3472c692a66e",7938))
def read(path,sha,size=None):
    b=(topic/path).read_bytes()
    assert size is None or len(b)==size
    assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==sha
    return b
for path,sha,size in sources:
    obj=json.loads(read(path,sha,size))
    for name,body in obj["files"].items():
        assert Path(name).name==name and name.endswith((".py",".js",".md"))
        (out/name).write_text(body,encoding="utf-8")
for name,sha in [
("quarter_screw_finite_seed_diameter.py","4b3af9a31e03c498ae0bd66cd855080227f2ac54"),
("quarter_screw_selected_symmetric_diameter.py","c423933abedb2dc9f42fac715342d556596f6a52")]:
    (out/name).write_bytes(read("scripts/r1545/"+name,sha))
print(json.dumps({"mode":"raw" if a.raw else "selected","packages":len(sources),"scientific_executions":0}))

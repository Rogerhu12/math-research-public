"""Tighten actual curvature on a complete paid original shoulder."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import time

def sha(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for data in iter(lambda:f.read(1<<20),b""):h.update(data)
    return h.hexdigest()
def read(path):return json.loads(Path(path).read_text())
def write(path,value):
    path=Path(path);tmp=path.with_name(path.name+".next")
    tmp.write_text(json.dumps(value,indent=2)+"\n");tmp.replace(path)
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--scripts",type=Path,required=True)
    ap.add_argument("--paid",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--expected-field",required=True)
    ap.add_argument("--angular-boxes",type=int,default=128)
    ap.add_argument("--heap",type=int,default=1024)
    ap.add_argument("--batch",type=int,default=32)
    a=ap.parse_args()
    if a.heap<256 or a.batch<1 or a.angular_boxes<4 or a.angular_boxes>4096 or a.angular_boxes&(a.angular_boxes-1):
        raise ValueError("Invalid resource or complete angular partition")
    scripts=a.scripts.resolve();paid=a.paid.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
    parent=read(paid/"certificate-manifest.json")
    if not parent["complete_original_shoulder"] or parent["identity"]["field_sha256"]!=a.expected_field:
        raise ValueError("A different or incomplete original shoulder was supplied")
    needed=["original-field.json","original.trial","original.trial.context.json.gz",
        "true-partition.jsonl.gz","metric.json","metric.json.checkpoint.json","metric.json.rows.jsonl"]
    for name in needed:
        if sha(paid/name)!=parent["outputs"][name]:raise ValueError("Paid original output differs: "+name)
    support=scripts/"parameters/keep-shared-shoulder/equator-support.json"
    if sha(support)!=parent["identity"]["inputs"]["support"]:raise ValueError("Original support input changed")
    source_names=["certify_angular_shoulder_geometry.cjs","certified_angular_shoulder_curvature.cjs",
        "certified_signed_angular_boxes.cjs","joint_positive_annulus_guard.cjs",
        "posterior_signed_geometry.cjs","verify_angular_shoulder_curvature.cjs","certify_paid_angular_geometry.py"]
    identity=dict(paid_manifest_sha256=sha(paid/"certificate-manifest.json"),field_sha256=a.expected_field,
        angular_boxes=a.angular_boxes,sources={n:sha(scripts/n) for n in source_names})
    book=out/"angular-geometry-manifest.json"
    if book.exists():
        record=read(book)
        if record["identity"]!=identity:raise ValueError("Angular geometry resume changed")
    else:record=dict(identity=identity,stages=[],closed_surface_complete=False);write(book,record)
    node=["node",f"--max-old-space-size={a.heap}","--max-semi-space-size=4"]
    def run(name,command):
        log=out/(name+".log")
        with log.open("a") as f:code=subprocess.run([str(x) for x in command],stdout=f,stderr=subprocess.STDOUT).returncode
        lines=log.read_text().splitlines()
        if code:
            print("\n".join(lines[-24:]),flush=True);raise subprocess.CalledProcessError(code,command)
        print(json.dumps(dict(stage=name,last_line=lines[-1] if lines else "",log_sha256=sha(log))),flush=True)
    if "checks" not in record["stages"]:
        run("independent-checks",node+[scripts/"verify_angular_shoulder_curvature.cjs"])
        record["stages"].append("checks");write(book,record)
    target=parent["partition"]["cells"];result=out/"angular-geometry.json";cp=Path(str(result)+".checkpoint.json");failures=0
    while True:
        count=read(cp)["cells"] if cp.exists() else 0
        if count>target:raise ValueError("Geometry exceeds the original complete interval")
        if count==target:break
        command=node+[scripts/"certify_angular_shoulder_geometry.cjs","--trial",paid/"original.trial",
            "--field",paid/"original-field.json","--partition",paid/"true-partition.jsonl.gz",
            "--support",support,"--metric-prefix",paid/"metric.json","--out",result,
            "--angular-boxes",str(a.angular_boxes),"--limit",str(min(target,count+a.batch))]
        if count:command+=["--resume","yes"]
        try:run("angular-geometry",command)
        except subprocess.CalledProcessError as exc:
            if exc.returncode not in (-9,137):raise
            failures+=1;print(json.dumps(dict(memory_retry=failures,checkpoint_preserved=True)),flush=True)
            time.sleep(min(60,5*failures));continue
        failures=0;record["geometry"]=read(result);write(book,record)
        print(json.dumps(dict(cells=record["geometry"]["completed_cells"],total=target,
            curvature=record["geometry"]["principal_curvature_decimal_upper"])),flush=True)
    record["geometry"]=read(result)
    if not record["geometry"]["actual_shoulder_curvature_certificate"]:raise ValueError("Original full curvature interval remains unpaid")
    record["complete_original_shoulder_curvature"]=True
    record["outputs"]={x.name:sha(x) for x in out.iterdir() if x.is_file() and x!=book};write(book,record)
    print(json.dumps(dict(complete_original_shoulder_curvature=True,
        curvature=record["geometry"]["principal_curvature_decimal_upper"],closed_surface_complete=False)),flush=True)
if __name__=="__main__":main()

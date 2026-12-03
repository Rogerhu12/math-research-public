"""Validate the same paid shoulder's full Cartesian support and radius."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import time

def sha(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda:f.read(1<<20),b""):h.update(b)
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
    ap.add_argument("--joint",type=Path)
    ap.add_argument("--heap",type=int,default=1024)
    ap.add_argument("--batch",type=int,default=32)
    a=ap.parse_args()
    if a.batch<1 or a.heap<256:raise ValueError("Invalid resource or batch parameter")
    scripts=a.scripts.resolve();paid=a.paid.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
    parent=read(paid/"certificate-manifest.json")
    if not parent["complete_original_shoulder"] or parent["identity"]["field_sha256"]!=a.expected_field:
        raise ValueError("The original full paid shoulder is not the requested field")
    field=paid/"original-field.json";body=paid/"original.trial";partition=paid/"true-partition.jsonl.gz";metric=paid/"metric.json"
    needed=[field,body,Path(str(body)+".context.json.gz"),partition,metric,Path(str(metric)+".checkpoint.json"),Path(str(metric)+".rows.jsonl")]
    for item in needed:
        if sha(item)!=parent["outputs"][item.name]:raise ValueError("Paid original output differs: "+item.name)
    pars=scripts/"parameters"
    inputs=dict(support=pars/"keep-shared-shoulder/equator-support.json",raw=pars/"keep-shared-cap/raw-100.json",
        fixed=pars/"keep-shoulder/fixed-target.json",physical=pars/"keep-shoulder/physical.json",
        joint=a.joint.resolve() if a.joint else pars/"keep-shared-shoulder/joint-cbb-free-equator-axes.json")
    for key,value in inputs.items():
        if sha(value)!=parent["identity"]["inputs"][key]:raise ValueError("Original physical input changed: "+key)
    names=["certified_free_equator_cartesian.cjs","fixed_chart_cartesian_trial.cjs",
        "build_cartesian_polynomial_trial.cjs","read_signed_shoulder_body.cjs","cartesian_polynomial_trial_reader.cjs",
        "scaled_cartesian_frame_residual.cjs","certify_cartesian_shoulder_geometry.cjs",
        "verify_cartesian_shoulder_geometry.cjs","certify_paid_cartesian_geometry.py"]
    identity=dict(paid_manifest_sha256=sha(paid/"certificate-manifest.json"),field_sha256=a.expected_field,
        original_curve=parent["identity"]["original_curve"],sources={n:sha(scripts/n) for n in names})
    book=out/"cartesian-certificate-manifest.json"
    if book.exists():
        record=read(book)
        if record["identity"]!=identity:raise ValueError("Cartesian resume identity differs")
    else:
        record=dict(identity=identity,stages=[],closed_surface_complete=False);write(book,record)
    node=["node",f"--max-old-space-size={a.heap}","--max-semi-space-size=4"]
    def run(name,command):
        log=out/(name+".log")
        with log.open("a") as f:code=subprocess.run([str(x) for x in command],stdout=f,stderr=subprocess.STDOUT).returncode
        lines=log.read_text().splitlines()
        if code:
            print("\n".join(lines[-24:]),flush=True);raise subprocess.CalledProcessError(code,command)
        print(json.dumps(dict(stage=name,last_line=lines[-1] if lines else "",log_sha256=sha(log))),flush=True)
    if "checks" not in record["stages"]:
        run("independent-checks",node+[scripts/"verify_cartesian_shoulder_geometry.cjs"])
        record["stages"].append("checks");write(book,record)
    trial=out/"cartesian.trial"
    if "trial" not in record["stages"]:
        if trial.exists():raise ValueError("Preserve an unfinished trial for explicit recovery")
        common=[v for k,p in inputs.items() for v in ("--"+k,str(p))]
        run("trial",node+[scripts/"build_cartesian_polynomial_trial.cjs","--trial",trial,
            "--degree","8","--subcells","2","--order","256","--field",field,"--field-sha256",a.expected_field,
            "--rays","1024","--step",".0005","--sub","3"]+common)
        record["trial"]=read(str(trial)+".manifest.json")
        record["stages"].append("trial");write(book,record)
    if sha(trial)!=record["trial"]["trial_sha256"]:raise ValueError("Finite Cartesian trial changed")
    target=parent["partition"]["cells"];result=out/"cartesian-geometry.json";cp=Path(str(result)+".checkpoint.json");failures=0
    while True:
        count=read(cp)["cells"] if cp.exists() else 0
        if count>target:raise ValueError("Cartesian prefix exceeds original full domain")
        if count==target:break
        command=node+[scripts/"certify_cartesian_shoulder_geometry.cjs","--trial",trial,"--body-trial",body,
            "--field",field,"--partition",partition,"--support",inputs["support"],"--metric-prefix",metric,
            "--out",result,"--limit",str(min(target,count+a.batch))]
        if count:command+=["--resume","yes"]
        try:run("cartesian-geometry",command)
        except subprocess.CalledProcessError as exc:
            if exc.returncode not in (-9,137):raise
            failures+=1;print(json.dumps(dict(memory_retry=failures,checkpoint_preserved=True)),flush=True)
            time.sleep(min(60,5*failures));continue
        failures=0;record["geometry"]=read(result);write(book,record)
        print(json.dumps(dict(cells=record["geometry"]["completed_cells"],total=target,
            radius=record["geometry"]["maximum_radius_decimal_upper"],support=record["geometry"]["minimum_support_decimal_lower"])),flush=True)
    record["geometry"]=read(result)
    if not record["geometry"]["whole_original_shoulder_spatial_certificate"]:raise ValueError("The original spatial domain is incomplete")
    record["complete_original_shoulder_spatial_certificate"]=True
    record["outputs"]={x.name:sha(x) for x in out.iterdir() if x.is_file() and x!=book}
    write(book,record)
    print(json.dumps(dict(complete_original_shoulder_spatial_certificate=True,
        radius=record["geometry"]["maximum_radius_decimal_upper"],support=record["geometry"]["minimum_support_decimal_lower"],
        material_axis_gap=record["geometry"]["axis_gap_decimal_lower"],closed_surface_complete=False)),flush=True)
if __name__=="__main__":main()

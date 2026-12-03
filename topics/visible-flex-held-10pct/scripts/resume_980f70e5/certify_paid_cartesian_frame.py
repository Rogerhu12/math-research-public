"""Pay the original Cartesian frame independently of the metric certificate."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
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
    ap.add_argument("--field",type=Path,required=True)
    ap.add_argument("--field-sha256",required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--joint",type=Path)
    ap.add_argument("--heap",type=int,default=1024)
    ap.add_argument("--batch",type=int,default=32)
    a=ap.parse_args()
    if a.heap<256 or a.batch<1:raise ValueError("Invalid resource or batch parameter")
    scripts=a.scripts.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
    if sha(a.field)!=a.field_sha256:raise ValueError("Original field SHA differs")
    pars=scripts/"parameters"
    inputs=dict(support=pars/"keep-shared-shoulder/equator-support.json",raw=pars/"keep-shared-cap/raw-100.json",
        fixed=pars/"keep-shoulder/fixed-target.json",physical=pars/"keep-shoulder/physical.json",
        joint=a.joint.resolve() if a.joint else pars/"keep-shared-shoulder/joint-cbb-free-equator-axes.json")
    source_names=["certified_free_equator_cartesian.cjs","fixed_chart_cartesian_trial.cjs",
        "build_cartesian_polynomial_trial.cjs","read_signed_shoulder_body.cjs","cartesian_polynomial_trial_reader.cjs",
        "scaled_cartesian_frame_residual.cjs","verify_cartesian_shoulder_geometry.cjs",
        "certify_cartesian_frame.cjs","partition_cartesian_polynomial_trial.py","certify_paid_cartesian_frame.py",
        "certify_signed_polynomial_trial.cjs","certified_signed_polynomial.cjs","certified_meridian_taylor.py",
        "fixed_chart_signed_body.cjs","free_equator_geometry.cjs","shared_raw_shoulder.cjs","keep_macro_variable_anisotropy.cjs"]
    identity=dict(field_sha256=a.field_sha256,original_curve=read(inputs["joint"])["canonical_sha256"],
        inputs={k:sha(v) for k,v in inputs.items()},sources={n:sha(scripts/n) for n in source_names},
        degree=8,subcells=2,retained_order=256,rays=1024,step=".0005",minimum_substeps=3)
    book=out/"frame-manifest.json"
    if book.exists():
        record=read(book)
        if record["identity"]!=identity:raise ValueError("Original frame resume identity differs")
    else:
        record=dict(identity=identity,stages=[],complete_original_frame=False,actual_surface_support_paid=False,closed_surface_complete=False)
        write(book,record)
    field=out/"original-field.json"
    if field.exists():
        if sha(field)!=a.field_sha256:raise ValueError("Original copied field changed")
    else:shutil.copyfile(a.field,field)
    saved=read(field)
    if saved["binding"]["raw"]!=identity["original_curve"] or saved["binding"]["equator"]!="free" or any(saved["field"]["z"]):
        raise ValueError("Original free-equator finite problem changed")
    node=["node",f"--max-old-space-size={a.heap}","--max-semi-space-size=4"]
    def run(name,command):
        log=out/(name+".log")
        with log.open("a") as f:status=subprocess.run([str(x) for x in command],stdout=f,stderr=subprocess.STDOUT).returncode
        lines=log.read_text().splitlines()
        if status:
            print("\n".join(lines[-24:]),flush=True);raise subprocess.CalledProcessError(status,command)
        print(json.dumps(dict(stage=name,last_line=lines[-1] if lines else "",log_sha256=sha(log))),flush=True)
    if "checks" not in record["stages"]:
        run("independent-checks",node+[scripts/"verify_cartesian_shoulder_geometry.cjs"])
        record["stages"].append("checks");write(book,record)
    trial=out/"cartesian.trial";partition=out/"cartesian-partition.jsonl.gz";result=out/"frame.json"
    if "trial" not in record["stages"]:
        if trial.exists():raise ValueError("Preserve an unfinished Cartesian trial for explicit recovery")
        common=[v for k,path in inputs.items() for v in ("--"+k,str(path))]
        run("trial",node+[scripts/"build_cartesian_polynomial_trial.cjs","--trial",trial,"--field",field,
            "--field-sha256",a.field_sha256,"--degree","8","--subcells","2","--order","256",
            "--rays","1024","--step",".0005","--sub","3"]+common)
        record["trial"]=read(str(trial)+".manifest.json");record["stages"].append("trial");write(book,record)
    if sha(trial)!=record["trial"]["trial_sha256"]:raise ValueError("Original Cartesian trial changed")
    if "partition" not in record["stages"]:
        run("partition",[sys.executable,scripts/"partition_cartesian_polynomial_trial.py",
            "--trial",trial,"--field",field,"--out",partition])
        record["partition"]=read(str(partition)+".manifest.json");record["stages"].append("partition");write(book,record)
    if sha(partition)!=record["partition"]["artifact_sha256"]:raise ValueError("Original true frame partition changed")
    target=record["partition"]["cells"];cp=Path(str(result)+".checkpoint.json");failures=0
    while True:
        paid=read(cp)["cells"] if cp.exists() else 0
        if paid>target:raise ValueError("Frame prefix exceeds the original domain")
        if paid==target:break
        command=node+[scripts/"certify_cartesian_frame.cjs","--trial",trial,"--field",field,
            "--partition",partition,"--support",inputs["support"],"--out",result,"--limit",str(min(target,paid+a.batch))]
        if paid:command+=["--resume","yes"]
        try:run("frame",command)
        except subprocess.CalledProcessError as exc:
            if exc.returncode not in (-9,137):raise
            failures+=1;print(json.dumps(dict(memory_retry=failures,checkpoint_preserved=True)),flush=True)
            time.sleep(min(60,5*failures));continue
        failures=0;record["frame"]=read(result);write(book,record)
        print(json.dumps(dict(cells=record["frame"]["completed_cells"],total=target,
            radius=record["frame"]["maximum_radius_decimal_upper"],
            frame_support=record["frame"]["minimum_frame_support_decimal_lower"])),flush=True)
    record["frame"]=read(result)
    if not record["frame"]["whole_original_frame_certificate"]:raise ValueError("Original whole frame remains unpaid")
    record["complete_original_frame"]=True
    record["outputs"]={x.name:sha(x) for x in out.iterdir() if x.is_file() and x!=book}
    write(book,record)
    print(json.dumps(dict(complete_original_frame=True,radius=record["frame"]["maximum_radius_decimal_upper"],
        frame_support=record["frame"]["minimum_frame_support_decimal_lower"],actual_surface_support_paid=False)),flush=True)
if __name__=="__main__":main()

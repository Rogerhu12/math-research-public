"""Certify one already-paid original shoulder; no nonlinear solve is run here."""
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
        for b in iter(lambda:f.read(1<<20),b""):h.update(b)
    return h.hexdigest()
def read(path):
    return json.loads(Path(path).read_text())
def write(path,value):
    path=Path(path);temp=path.with_name(path.name+".next")
    temp.write_text(json.dumps(value,indent=2)+"\n");temp.replace(path)
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--scripts",type=Path,required=True)
    ap.add_argument("--field",type=Path,required=True)
    ap.add_argument("--field-sha256",required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--joint",type=Path)
    ap.add_argument("--heap",type=int,default=1024)
    ap.add_argument("--batch",type=int,default=32)
    args=ap.parse_args()
    if args.heap<256 or args.batch<1:raise ValueError("Positive batch and adequate heap required")
    scripts=args.scripts.resolve();out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
    if sha(args.field)!=args.field_sha256:raise ValueError("Original paid field SHA differs")
    parameters=scripts/"parameters"
    inputs=dict(support=parameters/"keep-shared-shoulder/equator-support.json",
        raw=parameters/"keep-shared-cap/raw-100.json",
        fixed=parameters/"keep-shoulder/fixed-target.json",
        physical=parameters/"keep-shoulder/physical.json",
        joint=args.joint.resolve() if args.joint else parameters/"keep-shared-shoulder/joint-cbb-free-equator-axes.json")
    source_names=["build_signed_polynomial_trial.cjs","fixed_chart_signed_body.cjs",
        "read_signed_shoulder_body.cjs","shared_raw_shoulder.cjs","free_equator_geometry.cjs",
        "partition_signed_polynomial_trial.py","certified_meridian_taylor.py",
        "certify_signed_polynomial_trial.cjs","certified_signed_polynomial.cjs",
        "scaled_chart_body_residual.cjs","verify_signed_polynomial_inputs.cjs",
        "keep_macro_variable_anisotropy.cjs","verify_posterior_signed_geometry.cjs",
        "posterior_signed_geometry.cjs","certified_signed_curvature.cjs",
        "certify_signed_shoulder_geometry.cjs","verify_signed_curvature.cjs",
        "certify_paid_signed_shoulder.py"]
    identity=dict(field_sha256=args.field_sha256,inputs={k:sha(v) for k,v in inputs.items()},
        sources={n:sha(scripts/n) for n in source_names},
        original_curve=read(inputs["joint"])["canonical_sha256"],
        degree=8,subcells=2,retained_order=192,rays=1024,step=".00025",minimum_substeps=3)
    book=out/"certificate-manifest.json"
    if book.exists():
        record=read(book)
        if record["identity"]!=identity:raise ValueError("Resume source or input identity differs")
    else:
        record=dict(identity=identity,completed_stages=[],complete_original_shoulder=False,closed_surface_complete=False)
        write(book,record)
    field=out/"original-field.json"
    if field.exists():
        if sha(field)!=args.field_sha256:raise ValueError("Saved original field changed")
    else:shutil.copyfile(args.field,field)
    saved=read(field)
    if saved["binding"]["raw"]!=identity["original_curve"] or saved["binding"]["equator"]!="free" or any(saved["field"]["z"]):
        raise ValueError("Original curve or free-equator problem changed")
    node=["node",f"--max-old-space-size={args.heap}","--max-semi-space-size=4"]
    def run(name,command):
        log=out/(name+".log")
        with log.open("a") as f:
            status=subprocess.run([str(x) for x in command],stdout=f,stderr=subprocess.STDOUT).returncode
        lines=log.read_text().splitlines()
        if status:
            print("\n".join(lines[-20:]),flush=True)
            raise subprocess.CalledProcessError(status,command)
        print(json.dumps(dict(stage=name,last_line=lines[-1] if lines else "",log_sha256=sha(log))),flush=True)
    trial=out/"original.trial";partition=out/"true-partition.jsonl.gz"
    common=[item for key,value in inputs.items() for item in ("--"+key,str(value))]
    if "trial" not in record["completed_stages"]:
        if trial.exists():raise ValueError("Preserved unfinished trial requires explicit recovery, not replacement")
        run("trial",node+[scripts/"build_signed_polynomial_trial.cjs","--trial",trial,
            "--degree","8","--subcells","2","--order","192","--field",field,
            "--field-sha256",args.field_sha256,"--rays","1024","--step",".00025","--sub","3"]+common)
        record["trial"]=read(str(trial)+".manifest.json")
        record["completed_stages"].append("trial");write(book,record)
    if sha(trial)!=record["trial"]["trial_sha256"]:raise ValueError("Paid finite trial changed")
    if "partition" not in record["completed_stages"]:
        run("partition",[sys.executable,scripts/"partition_signed_polynomial_trial.py",
            "--trial",trial,"--field",field,"--out",partition])
        record["partition"]=read(str(partition)+".manifest.json")
        record["completed_stages"].append("partition");write(book,record)
    if sha(partition)!=record["partition"]["artifact_sha256"]:raise ValueError("True partition changed")
    if "independent_checks" not in record["completed_stages"]:
        run("input-checks",node+[scripts/"verify_signed_polynomial_inputs.cjs","--trial",trial,
            "--field",field,"--support",inputs["support"],"--out",out/"input-checks.json"])
        run("posterior-checks",node+[scripts/"verify_posterior_signed_geometry.cjs"])
        run("curvature-checks",node+[scripts/"verify_signed_curvature.cjs"])
        record["completed_stages"].append("independent_checks");write(book,record)
    total=record["partition"]["cells"];metric=out/"metric.json";geometry=out/"geometry.json"
    shared=["--trial",trial,"--field",field,"--partition",partition,"--support",inputs["support"]]
    cp=Path(str(metric)+".checkpoint.json");gp=Path(str(geometry)+".checkpoint.json")
    failures=0
    while True:
        paid=read(cp)["cells"] if cp.exists() else 0
        geom=read(gp)["cells"] if gp.exists() else 0
        if paid>total or geom>paid:raise ValueError("Certificate prefix exceeds original partition")
        target=min(total,paid+args.batch)
        try:
            if paid<total:
                command=node+[scripts/"certify_signed_polynomial_trial.cjs"]+shared+["--out",metric,"--limit",str(target)]
                if paid:command+=["--resume","yes"]
                run("metric",command)
                paid=read(cp)["cells"]
            if geom<paid:
                command=node+[scripts/"certify_signed_shoulder_geometry.cjs"]+shared+["--metric-prefix",metric,"--out",geometry,"--limit",str(paid)]
                if geom:command+=["--resume","yes"]
                run("geometry",command)
            record["paid_metric_cells"]=paid;record["paid_geometry_cells"]=read(gp)["cells"]
            record["metric"]=read(metric);record["geometry"]=read(geometry)
            write(book,record)
            failures=0
            print(json.dumps(dict(paid_metric_cells=paid,paid_geometry_cells=record["paid_geometry_cells"],
                total_cells=total,metric=record["metric"]["metric_decimal_upper"],
                curvature=record["geometry"]["principal_curvature_decimal_upper"])),flush=True)
            if paid==total:break
        except subprocess.CalledProcessError as exc:
            if exc.returncode not in (-9,137):raise
            failures+=1
            print(json.dumps(dict(memory_retry=failures,checkpoint_preserved=True)),flush=True)
            time.sleep(min(60,5*failures))
    record["complete_original_shoulder"]=bool(record["metric"]["whole_shoulder_metric_certificate"]
        and record["geometry"]["actual_shoulder_curvature_certificate"])
    if not record["complete_original_shoulder"]:raise ValueError("The original full physical interval remains unpaid")
    record["outputs"]={x.name:sha(x) for x in out.iterdir() if x.is_file() and x!=book}
    write(book,record)
    print(json.dumps(dict(complete_original_shoulder=True,closed_surface_complete=False,
        field_sha256=args.field_sha256,metric=record["metric"]["metric_decimal_upper"],
        curvature=record["geometry"]["principal_curvature_decimal_upper"])),flush=True)
if __name__=="__main__":main()

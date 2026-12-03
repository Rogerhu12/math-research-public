"""Pay the original Cartesian frame independently of the metric certificate."""
import argparse
import gzip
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

def recover_paid_trial(paid,parent_sha,scripts,out,identity):
    """Reuse a complete trial from the known pre-first-row consumer failure.

    The only changed source files may be this orchestration file and the
    consumer's literal local-variable rename. All scientific words and source
    files remain bound to the exact parent manifest.
    """
    paid=paid.resolve();manifest=paid/"frame-manifest.json"
    if out==paid or paid in out.parents:raise ValueError("Use a distinct recovery output directory")
    if sha(manifest)!=parent_sha:raise ValueError("Paid frame manifest SHA differs")
    parent=read(manifest)
    if parent.get("stages")!=["checks","trial","partition"] or any(parent.get(k) is not False for k in
            ["complete_original_frame","actual_surface_support_paid","closed_surface_complete"]) or "frame" in parent:
        raise ValueError("Recovery is only for a complete trial before the first frame row")
    if (paid/"frame.json").exists() or (paid/"frame.json.checkpoint.json").exists():
        raise ValueError("Preserve already-paid frame work with its own exact resume identity")
    empty=paid/"frame.json.rows.jsonl"
    if not empty.is_file() or empty.stat().st_size!=0:raise ValueError("Expected exactly zero old frame rows")
    old=parent["identity"]
    if {k:v for k,v in old.items() if k!="sources"}!={k:v for k,v in identity.items() if k!="sources"}:
        raise ValueError("Original inputs, finite problem, or trial parameters changed")
    allowed={"certify_cartesian_frame.cjs":"bd8d5e27f1137c95b555affcf0f2f6d449ed70ff6ea225d94f1fc09bee866393",
        "certify_paid_cartesian_frame.py":"abc3c76ed7c55be884cac3b03d9ad10a85ccf70b4e84ebd603318777649817a7"}
    if old["sources"].keys()!=identity["sources"].keys():raise ValueError("Scientific source set changed")
    for name,want in old["sources"].items():
        if name in allowed:
            if want!=allowed[name]:raise ValueError("Unknown prior consumer or orchestration source")
        elif identity["sources"][name]!=want:raise ValueError("Frozen scientific source changed: "+name)
    restored=(scripts/"certify_cartesian_frame.cjs").read_bytes().replace(b"supportLower",b"support")
    if hashlib.sha256(restored).hexdigest()!=allowed["certify_cartesian_frame.cjs"]:
        raise ValueError("Consumer changes extend beyond the exact support-variable rename")
    trial=parent["trial"];partition=parent["partition"]
    if read(paid/"cartesian.trial.manifest.json")!=trial or read(paid/"cartesian-partition.jsonl.gz.manifest.json")!=partition:
        raise ValueError("Embedded paid manifests differ")
    if trial["completed_cells"]!=trial["cells"] or trial["trial_bytes"]!=(paid/"cartesian.trial").stat().st_size or not partition["full_partition"]:
        raise ValueError("Original trial or true partition is incomplete")
    if partition["trial_sha256"]!=trial["trial_sha256"] or trial["field_sha256"]!=identity["field_sha256"] or partition["field_sha256"]!=identity["field_sha256"]:
        raise ValueError("Paid trial, partition and original field differ")
    with (paid/"cartesian.trial").open("rb") as f:
        if f.readline()!=b"HELD10-CARTESIAN-TRIAL-v1\n":raise ValueError("Unknown paid trial format")
        header=json.loads(f.readline())
    if any(trial.get(k)!=v for k,v in header.items()):raise ValueError("Paid trial header differs from its manifest")
    context_name=trial["context_file"]
    if context_name!="cartesian.trial.context.json.gz":raise ValueError("Unexpected trial context path")
    context_bytes=gzip.decompress((paid/context_name).read_bytes())
    if hashlib.sha256(context_bytes).hexdigest()!=trial["context_sha256"]:raise ValueError("Paid context changed")
    context=json.loads(context_bytes)
    if context["field_sha256"]!=identity["field_sha256"] or context["source_sha256"]!=trial["source_sha256"]:
        raise ValueError("Original context sources differ")
    for name,want in trial["source_sha256"].items():
        if identity["sources"].get(name)!=want:raise ValueError("Paid trial source changed: "+name)
    expected={"original-field.json":identity["field_sha256"],"cartesian.trial":trial["trial_sha256"],
        "cartesian-partition.jsonl.gz":partition["artifact_sha256"],"cartesian.trial.readback.json":trial["readback_sha256"]}
    for name,want in expected.items():
        if sha(paid/name)!=want:raise ValueError("Paid scientific file changed: "+name)
    names=list(expected)+[context_name,"cartesian.trial.manifest.json","cartesian-partition.jsonl.gz.manifest.json",
        "cartesian.trial.checkpoint.json","independent-checks.log","trial.log","partition.log"]
    hashes={name:sha(paid/name) for name in names}
    for name in names:
        dest=out/name
        if dest.exists():
            if sha(dest)!=hashes[name]:raise ValueError("Recovery destination differs: "+name)
        else:shutil.copyfile(paid/name,dest)
        if sha(dest)!=hashes[name]:raise ValueError("Recovery copy differs: "+name)
    shutil.copyfile(manifest,out/"paid-frame-manifest.json")
    shutil.copyfile(paid/"frame.log",out/"paid-frame-failure.log")
    record={**parent,"identity":identity,"paid_trial_recovery":dict(parent_manifest_sha256=parent_sha,
        files=hashes,old_consumer_sources=allowed,new_consumer_sources={k:identity["sources"][k] for k in allowed},
        scientific_words_unchanged=True,old_frame_rows=0,trial_regenerated=False,partition_regenerated=False)}
    write(out/"frame-manifest.json",record)
    print(json.dumps(dict(stage="recover_paid_trial",trial_sha256=trial["trial_sha256"],partition_sha256=partition["artifact_sha256"],
        context_sha256=trial["context_sha256"],cells=partition["cells"],old_frame_rows=0,trial_regenerated=False)),flush=True)
    return record

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--scripts",type=Path,required=True)
    ap.add_argument("--field",type=Path,required=True)
    ap.add_argument("--field-sha256",required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--joint",type=Path)
    ap.add_argument("--heap",type=int,default=1024)
    ap.add_argument("--batch",type=int,default=32)
    ap.add_argument("--paid-trial",type=Path)
    ap.add_argument("--paid-manifest-sha256")
    a=ap.parse_args()
    if a.heap<256 or a.batch<1:raise ValueError("Invalid resource or batch parameter")
    if bool(a.paid_trial)!=bool(a.paid_manifest_sha256):raise ValueError("Paid trial and exact parent manifest SHA are required together")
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
        if a.paid_trial and record.get("paid_trial_recovery",{}).get("parent_manifest_sha256")!=a.paid_manifest_sha256:
            raise ValueError("Different recovered parent manifest")
    elif a.paid_trial:
        record=recover_paid_trial(a.paid_trial,a.paid_manifest_sha256,scripts,out,identity)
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

"""Consume the completed own Cartesian frame; never rebuild any field or trial."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

FIELD="6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac"
TRIAL="79354b1f1695e20359c6386f6d3e3e82f09d0ccee8bd5b8912ad32cb49ddb92b"
ROWS="d32b53b82744e91e8f61a36de78836bdc1707955458fbaf77d6d765e69ba6772"
CONTEXT="d2536e6c7717ff906b25313613d853c5634a0b45663dace69ef27d314823f3a9"

def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        while b:=f.read(1<<20):
            h.update(b)
    return h.hexdigest()

def unique(root,name,expected=None):
    files=[p for p in root.rglob(name) if p.is_file() and (expected is None or sha(p)==expected)]
    if len(files)!=1:
        raise ValueError((name,"unique authenticated input required",len(files)))
    return files[0]

def main():
    p=argparse.ArgumentParser()
    for key in ["scripts","paid","out"]:
        p.add_argument("--"+key,type=Path,required=True)
    a=p.parse_args()
    s,paid,out=a.scripts.resolve(),a.paid.resolve(),a.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    trial=unique(paid,"cartesian.trial",TRIAL)
    field=unique(paid,"original-field.json",FIELD)
    rows=unique(paid,"frame.json.rows.jsonl",ROWS)
    frame=unique(paid,"frame.json")
    certificate=json.loads(frame.read_bytes())
    if not certificate["whole_original_frame_certificate"] or certificate["completed_cells"]!=1182:
        raise ValueError("Incomplete original frame")
    if certificate["identity"]["cartesian_context_sha256"]!=CONTEXT or certificate["rows_sha256"]!=ROWS:
        raise ValueError("Changed original frame proof")
    support=s/"parameters/keep-shared-shoulder/equator-support.json"
    if sha(support)!="a0551daba6345e4594edaac454987025e4817c9e89a8f469fb6708daed6ab626":
        raise ValueError("Original angular chart differs")
    preview=out/"shoulder-preview.json"
    subprocess.run(["node","--max-old-space-size=1024",str(s/"sample_registered_shoulder_trial.cjs"),
                    str(trial),str(field),str(support),str(frame),str(rows),str(preview),"32"],check=True,cwd=s)
    check=out/"shoulder-preview-check.json"
    subprocess.run(["node","--max-old-space-size=1024",str(s/"verify_registered_shoulder_preview.cjs"),
                    str(preview),str(check)],check=True,cwd=s)
    shutil.copyfile(frame,out/"original-frame.json")
    record={"schema":"HELD10-PAID-SHOULDER-PREVIEW-ASSETS-v1",
            "original_artifact":15697753376,"original_run":47052684562,
            "field":FIELD,"trial":TRIAL,"frame":sha(frame),"rows":ROWS,"context":CONTEXT,
            "preview":sha(preview),"check":sha(check),
            "parent_members":{k:str(v.relative_to(paid)) for k,v in
                              {"trial":trial,"field":field,"frame":frame,"rows":rows}.items()},
            "source_sha256":sha(Path(__file__)),
            "sampler_source_sha256":sha(s/"sample_registered_shoulder_trial.cjs"),
            "scope":"Read only the completed own frame and original finite polynomial; no field solve, new trial, repeated certificate, or completed closed surface."}
    (out/"assets.json").write_text(json.dumps(record,indent=2)+"\n")
    print(json.dumps({"complete_paid_shoulder_preview":True,**record},allow_nan=False),flush=True)

if __name__=="__main__":
    main()

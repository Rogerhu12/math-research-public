"""Compare both final small tables inside one exact old Actions ZIP to its snapshot."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify(path,manifest,label):
    case=next(v for v in manifest["cases"] if v["label"]==label)
    artifact=case["terminal_artifact"]
    if digest(path.read_bytes())!=artifact["sha256"]:
        raise ValueError("original terminal artifact does not match its Actions digest")
    out=dict(terminal_artifact=artifact,prior_job=case["job_id"],prior_run=manifest["source_run"],
             verifier_sha256=digest(Path(__file__).read_bytes()),label=label,tables={})
    passed=True
    with zipfile.ZipFile(path) as z:
        for name,field,count_key,key in (("sections.json","sections_sha256","expected_sections","sections"),
                      ("seed_from_A.json","seed_sha256","expected_seeds","records")):
            found=[f for f in z.infolist() if not f.is_dir() and Path(f.filename).name==name]
            if len(found)!=1 or not 1<=found[0].file_size<=8_000_000:
                raise ValueError("a terminal numerical table is missing, ambiguous or oversized")
            raw=z.read(found[0]);doc=json.loads(raw);rows=doc[key]
            actual=digest(raw)
            ok=actual==case[field] and len(rows)==case[count_key]
            passed=passed and ok
            record=dict(expected_sha256=case[field],actual_sha256=actual,expected_count=case[count_key],
                        actual_count=len(rows),matches_snapshot=ok)
            if rows:
                tail=rows[-1]
                record["last_field"]=dict(C_mm=tail.get("C_mm"),h_mm=tail.get("h_mm"),
                                          state_sha256=tail.get("state",{}).get("sha256"))
            out["tables"][name]=record
    out["status"]=("terminal_tables_match_frozen_snapshot" if passed else "terminal_tables_differ_keep_original_artifact_and_stop")
    return out,passed


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--zip",type=Path,required=True);p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--label",required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    result,ok=verify(a.zip,json.loads(a.manifest.read_text()),a.label)
    a.out.write_text(json.dumps(result,indent=2)+"\n")
    raise SystemExit(0 if ok else 4)

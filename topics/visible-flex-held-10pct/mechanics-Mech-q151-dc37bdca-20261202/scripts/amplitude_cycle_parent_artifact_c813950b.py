"""Verify the original Actions ZIP and sealed native-cycle prefix before checkpoint preparation."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import tempfile
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener, urlopen
import zipfile


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def file_digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def fingerprint(obj):
    return digest(json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False).encode())


def pinned_digest(value):
    require(isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value), "Missing SHA-256 pin")
    return value


def metadata_gate(meta, req):
    run = str(req["resume_run_id"])
    require(run.isdigit() and type(req["parent_artifact_id"]) is int and req["parent_artifact_id"]>0,
            "Invalid parent run or artifact ID")
    require(meta["id"]==req["parent_artifact_id"] and str(meta["workflow_run"]["id"])==run
            and meta["name"]=="q151-c813950b-native-cycle-"+run and meta["expired"] is False
            and meta["digest"]=="sha256:"+pinned_digest(req["parent_artifact_sha256"])
            and type(meta["size_in_bytes"]) is int and meta["size_in_bytes"]>0,
            "Actions artifact metadata differs from the pinned parent")


def original_pins(req, project):
    proof = req.get("parent_artifact_verification", {})
    run = str(req["resume_run_id"])
    if req.get("phase_migration_path"):
        path = (project/req["phase_migration_path"]).resolve()
        require(path.is_relative_to(project.resolve()/"parameters")
                and file_digest(path)==pinned_digest(req["phase_migration_sha256"]), "Changed reviewed migration")
        m = json.loads(path.read_text())
        require(m["parent_run_id"]==run and m["new_source"]==req["source_ref"], "Wrong source transition")
        return (pinned_digest(m["parent_segment_sha256"]),m["old_fingerprint"],m["old_source"],
                m["prior_last_entry_sha256"],m["prior_last_state_sha256"],m["prior_accepted"])
    require(proof.get("action_service_zip_sha256")==req["parent_artifact_sha256"], "Inconsistent ZIP pins")
    return (pinned_digest(proof["parent_segment_sha256"]),pinned_digest(req["parent_fingerprint"]),
            req["source_ref"],pinned_digest(proof["prior_last_entry_sha256"]),
            proof.get("local_last_accepted_state_sha256"),None)


def component(name):
    path=PurePosixPath(name)
    require(not path.is_absolute() and path.as_posix()==name and ".." not in path.parts
            and "\\" not in name and len(path.parts)<=2, "Unsafe ZIP member name")
    return path


def check_journal(journal, segment, last_entry, last_state):
    require(journal["fingerprint"]==segment["fingerprint"]==fingerprint(journal["recipe"])
            and journal["recipe"]["numerical_source_commit"]==segment["numerical_source"]
            and journal["status"]==segment["status"] and len(journal["steps"])==segment["accepted_entries"],
            "Native trajectory recipe or sealed entry count differs")
    parent_event=parent_state=None
    for i,step in enumerate(journal["steps"]):
        row=step["record"]
        payload={k:step[k] for k in ("branch","record","parent_entry_sha256")}
        require(row.get("accepted_step") is True and step["parent_entry_sha256"]==parent_event
                and fingerprint(payload)==step["entry_sha256"]
                and (not i or row["parent_native_state_sha256"]==parent_state),"Broken accepted predecessor chain")
        fields=[row["state"],row["solver_state_before_native_polish"]]
        fields += [c["state"] for c in row.get("step_selection",{}).get("candidate_records",[]) if c.get("native_stable")]
        for f in fields:
            name=f["file"]
            require(component(name).name==name and name.endswith(".npy")
                    and segment["files_sha256"].get("states/"+name)==f["sha256"],"Unsealed native state or candidate")
        parent_event=step["entry_sha256"]
        parent_state=row["state"]["sha256"]
    require(parent_event==segment["last_entry_sha256"]==last_entry and
            (last_state is None or parent_state==last_state), "Last accepted equilibrium differs")
    return parent_state


def verify_extract(zip_path, meta, req, project, bundle):
    """Promote only a complete, independently pinned archive into the worker's bundle."""
    metadata_gate(meta,req)
    require(zip_path.stat().st_size==meta["size_in_bytes"] and file_digest(zip_path)==req["parent_artifact_sha256"],
            "Downloaded ZIP bytes differ from the request and Actions digest")
    sha_segment, key, source, last_entry, last_state, expected_count = original_pins(req, project)
    bundle.parent.mkdir(parents=True,exist_ok=True)
    require(not bundle.exists() or (bundle.is_dir() and not any(bundle.iterdir())), "Nonempty destination bundle")
    with tempfile.TemporaryDirectory(dir=bundle.parent,prefix="verify-parent-") as temp, zipfile.ZipFile(zip_path) as z:
        original=z.read("segment.json")
        require(digest(original)==sha_segment, "Original segment bytes differ from the request")
        segment=json.loads(original)
        require(str(segment["run_id"])==str(req["resume_run_id"]) and segment["numerical_source"]==source
                and segment["workflow_commit"]==meta["workflow_run"]["head_sha"]
                and segment["fingerprint"]==key and segment["status"].startswith("paused_at_complete_native_step")
                and segment["accepted_entries"]>0 and (expected_count is None or segment["accepted_entries"]==expected_count),
                "Original source, fingerprint or accepted segment boundary differs")
        sealed=segment["files_sha256"]
        names=[i.filename for i in z.infolist() if not i.is_dir()]
        envelope={"segment.json"}
        archived_launch_sha=None
        if "launch_request.json" in names:
            launch_raw=z.read("launch_request.json")
            launch=json.loads(launch_raw)
            settings=segment["settings"]
            require((launch["case_id"],launch["level"],launch["step_deg"],launch["source_ref"])==
                    (settings["case"],settings["level"],settings["step"],source)
                    and str(launch.get("resume_run_id") or "")==str(segment.get("parent_run_id") or "")
                    and all(settings.get(k)==v for k,v in launch.get("options",{}).items()),
                    "Archived original launch metadata differs from segment settings")
            archived_launch_sha=digest(launch_raw)
            envelope.add("launch_request.json")
        require(len(names)==len(set(names)) and set(names)==set(sealed)|envelope, "ZIP member set differs from seal")
        root=Path(temp)/"bundle"
        root.mkdir()
        for item in z.infolist():
            if item.is_dir():
                component(item.filename.rstrip("/"))
                continue
            path=component(item.filename)
            require(not stat.S_ISLNK(item.external_attr>>16), "Linked member in native archive")
            target=root/path
            target.parent.mkdir(exist_ok=True)
            with z.open(item) as inp,target.open("xb") as out:
                shutil.copyfileobj(inp,out)
            if item.filename in sealed:
                require(file_digest(target)==pinned_digest(sealed[item.filename]), "Member digest differs: "+item.filename)
        journals=list((root/"out").glob("*_checkpoint.json"))
        require(len(journals)==1, "Expected one accepted native trajectory")
        journal=json.loads(journals[0].read_text())
        state=check_journal(journal,segment,last_entry,last_state)
        if bundle.exists():
            bundle.rmdir()
        root.rename(bundle)
    return dict(status="verified_original_parent_zip_before_native_step",run_id=str(req["resume_run_id"]),
                parent_artifact_id=meta["id"],parent_artifact_name=meta["name"],zip_bytes=meta["size_in_bytes"],
                official_zip_sha256=req["parent_artifact_sha256"],segment_sha256=sha_segment,
                verified_members=len(sealed),archived_launch_request_sha256=archived_launch_sha,accepted_entries=segment["accepted_entries"],fingerprint=key,
                numerical_source=source,last_entry_sha256=last_entry,last_state_sha256=state,
                verifier_sha256=file_digest(Path(__file__)),resuming_worker_run_id=os.environ.get("GITHUB_RUN_ID"))


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        return None


def download(req,repo,token,path):
    require(re.fullmatch(r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+",repo) and bool(token), "Missing repository or runner token")
    aid=req["parent_artifact_id"]
    require(type(aid) is int and aid>0, "Invalid artifact ID")
    api="https://api.github.com/repos/"+repo+"/actions/artifacts/"+str(aid)
    headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json","User-Agent":"q151-cycle-parent",
             "X-GitHub-Api-Version":"2022-11-28"}
    client=build_opener(NoRedirect())
    with client.open(Request(api,headers=headers),timeout=60) as resp:
        meta=json.load(resp)
    metadata_gate(meta,req)
    try:
        response=client.open(Request(api+"/zip",headers=headers),timeout=120)
    except HTTPError as err:
        if err.code not in (301,302,303,307,308):
            raise
        location=err.headers["Location"]
        err.close()
        require(urlsplit(location).scheme=="https" and urlsplit(location).hostname, "Invalid signed artifact URL")
        # Open the signed download without repository credentials.
        response=urlopen(Request(location,headers={"User-Agent":"q151-cycle-parent"}),timeout=120)
    with response,path.open("xb") as out:
        shutil.copyfileobj(response,out)
    return meta


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project",required=True,type=Path)
    p.add_argument("--request",required=True,type=Path)
    p.add_argument("--bundle",required=True,type=Path)
    p.add_argument("--receipt",required=True,type=Path)
    a=p.parse_args()
    req=json.loads(a.request.read_text())
    a.bundle.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.bundle.parent,prefix="original-zip-") as temp:
        archive=Path(temp)/"parent.zip"
        meta=download(req,os.environ["GITHUB_REPOSITORY"],os.environ["Q151_ARTIFACT_TOKEN"],archive)
        data=verify_extract(archive,meta,req,a.project, a.bundle)
    a.receipt.write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps(data),flush=True)


if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Record the actually uploaded complete original artifact, then continue its exact budget."""
import argparse,json,os,sys,urllib.request,datetime
from pathlib import Path
from observe_run156_static_ellipse import Publisher,TOP,REPO,ident,put

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--request",required=True)
    args=ap.parse_args()
    request=json.loads(Path(args.request).read_text())
    params=json.loads(Path(request["parameters"]["path"]).read_text())
    out=Path(os.environ.get("RUN156_OUTPUT","run156-output")).resolve()
    run=os.environ["GITHUB_RUN_ID"];attempt=os.environ.get("GITHUB_RUN_ATTEMPT","1")
    state=json.loads((out/"continuation-state.json").read_text()) if (out/"continuation-state.json").exists() else None
    history=json.loads((out/"worker-history.json").read_text()) if (out/"worker-history.json").exists() else []
    root_run=state["root_run"] if state else (history[-1]["root_run"] if history else run)
    source=state["source_commit"] if state else (os.environ.get("RUN156_SOURCE_COMMIT") or os.environ["GITHUB_SHA"])
    result=json.loads((out/"worker-result.json").read_text()) if (out/"worker-result.json").exists() else {}
    artifact_id=os.environ.get("RUN156_ARTIFACT_ID","")
    if not artifact_id:raise RuntimeError("No actual uploaded artifact ID")
    uploaded={"id":int(artifact_id),"name":"run156-full-"+run+"-"+attempt,
        "workflow_run":run,"attempt":attempt,"source_commit":source,
        "artifact_digest":os.environ.get("RUN156_ARTIFACT_DIGEST") or None,
        "url":os.environ.get("RUN156_ARTIFACT_URL") or None,
        "actual_uploaded_utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}
    continue_needed=os.environ.get("RUN156_CONTINUE_NEEDED")=="true" and result.get("handoff") is True
    if (out/"actual-rule-change.json").exists():continue_needed=False
    note_name="notes/run156-static-ellipse-"+root_run+".json"
    publisher=Publisher(out,request,params,note_name)
    publisher.actual_pull()
    note_path=publisher.path/TOP/note_name
    if note_path.exists():
        note=json.loads(note_path.read_text())
    else:
        note={"schema":"run156-uploaded-original-worker-artifact-v1","root_run":root_run,
              "source_commit":source,"all_original_worker_history":history,
              "topic_completion_claimed":False}
    publisher.pulls=note.get("actual_worker_pull_history",[])+publisher.pulls
    artifacts=note.get("actual_uploaded_original_artifacts",[])
    if not any(x["id"]==uploaded["id"] for x in artifacts):artifacts.append(uploaded)
    note["actual_uploaded_original_artifacts"]=artifacts
    note["artifact_upload_state"]="actual upload succeeded"
    note["continuation_dispatch_after_this_publication"]={
        "requested":continue_needed,"not_yet_claimed_dispatched":True,
        "preserves_original_source_commit":source,"preserves_original_artifact_id":uploaded["id"],
        "scientific_budget_complete":bool(result.get("scientific_budget_complete"))}
    publisher.publish(note)
    put(out/"actual-upload-receipt.json",uploaded)
    if continue_needed:
        # This future entrypoint is inert until root binds the dedicated administrative workflow.
        admin_ref=os.environ["RUN156_ADMIN_DISPATCH_REF"]
        admin_workflow=os.environ["RUN156_ADMIN_WORKFLOW_NAME"]
        admin_source=os.environ["RUN156_ADMIN_SOURCE_COMMIT"]
        if admin_ref in ("main","visible-larger-root-recovery"):
            raise RuntimeError("Future administrative continuation must use its dedicated immutable control branch")
        payload={"ref":admin_ref,"inputs":{"source_commit":source,"parent_run":run,
            "parent_attempt":attempt,"root_run":root_run,"admin_source_commit":admin_source}}
        request_url="https://api.github.com/repos/"+REPO+"/actions/workflows/"+admin_workflow+"/dispatches"
        data=json.dumps(payload).encode()
        req=urllib.request.Request(request_url,data=data,method="POST",
            headers={"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"],
                "Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28",
                "Content-Type":"application/json"})
        with urllib.request.urlopen(req) as response:
            status=response.status
        if status!=204:raise RuntimeError("Actual continuation dispatch returned "+str(status))
        put(out/"actual-continuation-dispatch.json",{"http_status":status,"payload":payload,
            "original_uploaded_artifact":uploaded,
            "scientific_completion_claimed":False})
        print(json.dumps({"actual_continuation_dispatch":status,"root_run":root_run,"parent_run":run}))
    return 0
if __name__=="__main__":sys.exit(main())

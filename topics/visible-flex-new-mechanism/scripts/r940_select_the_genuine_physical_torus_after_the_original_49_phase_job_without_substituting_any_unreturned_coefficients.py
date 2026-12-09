"""Select an authenticated torus checkpoint after the original 49-phase job concludes."""
import json
from datetime import datetime
import os
import time
from urllib.error import HTTPError, URLError
from pathlib import Path
from urllib.request import Request, urlopen


ROOT_RUN = 48180737026
THIRD_RUN = 48177594168
ORIGINAL_HEAD = "5cd258db0c93fe0dee07f71eb7da834c5cc8b0d7"
THIRD_ARTIFACT = 16223994871
FOURTH_NAME = "full-49-phase-world-affine-local-and-material-tensor-correction"
FOURTH_NPZ = "the-full-same-material-torus-after-lexicographic-physical-and-tensor-steps.npz"
SELECTION = "actual-centered-torus-physical-source-selection.json"


def select_checkpoint():
    import numpy as np
    files = list(Path(".").rglob(FOURTH_NPZ))
    notes = list(Path(".").rglob(SELECTION))
    if len(files)>1 or len(notes)>1:
        raise ValueError("ambiguous physical checkpoint")
    if notes:
        note = json.loads(notes[0].read_text())
        if note["attempted_root_run"] != ROOT_RUN or note["attempted_head"] != ORIGINAL_HEAD:
            raise ValueError("the source decision is for another root")
        if note["use_returned_result"]:
            if len(files)!=1:
                raise ValueError("the returned root coefficient archive is missing")
        else:
            if note["root_conclusion"]=="cancelled" and not note.get("verified_230_minute_receipt"):
                raise ValueError("an unexplained cancellation cannot select a scientific state")
            if files or note["root_conclusion"] not in ("failure","timed_out","cancelled") or note["selected_third_artifact_id"]!=THIRD_ARTIFACT:
                raise ValueError("unexpected retained input")
            if note["named_root_artifact_ids"]:
                raise ValueError("a root artifact was available and must be inspected")
            old = list(Path(".").rglob("world-material-and-all-actual-rolling-pairs-on-the-selected-torus-registration.npz"))
            if len(old)!=1:
                raise ValueError("cannot locate the completed third physical field")
            with np.load(old[0]) as parent:
                if "world_controls" not in parent or "material_controls" not in parent:
                    raise ValueError("the selected third field has no genuine shape/registration")
            return None
    if len(files)!=1:
        raise ValueError("supply the original physical return or an explicit authoritative source decision")
    return np.load(files[0])


def github(route):
    repo=os.environ["GITHUB_REPOSITORY"]
    req=Request("https://api.github.com/repos/"+repo+route,headers={
        "Authorization":"Bearer "+os.environ["SOURCE_GITHUB_TOKEN"],
        "Accept":"application/vnd.github+json","User-Agent":"actual-torus-source-selection"})
    deadline=time.monotonic()+1200
    for attempt in range(5):
        try:
            with urlopen(req,timeout=60) as result:
                return json.load(result)
        except HTTPError as err:
            body=err.read().decode(errors="replace")
            quota=err.code in (403,429) and ("rate limit" in body.lower() or err.headers.get("X-RateLimit-Remaining")=="0")
            if not quota and err.code not in (500,502,503,504):
                raise
            pause=min(60.,4.*2**attempt)
            if quota:
                pause=max(pause,float(err.headers.get("Retry-After","0") or 0),
                          float(err.headers.get("X-RateLimit-Reset","0") or 0)-time.time()+2.)
        except (URLError,TimeoutError):
            pause=min(60.,4.*2**attempt)
        if attempt==4 or time.monotonic()+pause>deadline:
            raise RuntimeError("the original artifact inventory did not return inside the bounded retry window")
        print("Waiting for the original authenticated artifact inventory",round(pause,1),flush=True)
        time.sleep(pause)


def main():
    event=json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    run=event.get("workflow_run") or github("/actions/runs/"+str(ROOT_RUN))
    if int(run["id"])!=ROOT_RUN or run["head_sha"]!=ORIGINAL_HEAD or int(run["run_attempt"])!=1:
        raise ValueError("unexpected root job identity")
    conclusion=run["conclusion"]
    verified_budget=False
    if conclusion=="cancelled":
        record=json.loads(Path("params/use-the-last-returned-torus-after-the-expired-49-phase-compute-budget.json").read_text())
        stamp=lambda key:datetime.fromisoformat(run[key].replace("Z","+00:00"))
        seconds=(stamp("updated_at")-stamp("run_started_at")).total_seconds()
        if (record["run"]!=ROOT_RUN or record["job"]!=147882680499 or record["third_artifact"]!=THIRD_ARTIFACT
                or record["head"]!=ORIGINAL_HEAD or record["reported_conclusion"]!="cancelled"
                or record["artifacts"]!=[] or seconds<230*60):
            raise ValueError("the prescribed completed cancellation and retained root must match")
        verified_budget=True
    if conclusion not in ("success","failure","timed_out","cancelled"):
        raise ValueError("only a completed numerical attempt can transfer a field")
    ids=[]
    if conclusion!="success":
        result=github("/actions/runs/"+str(ROOT_RUN)+"/artifacts?per_page=100")
        if result["total_count"]>len(result["artifacts"]):
            raise ValueError("the root artifact inventory is incomplete")
        matches=[x for x in result["artifacts"] if x["name"]==FOURTH_NAME]
        if any(x["expired"] for x in matches):
            raise ValueError("a returned result expired before inspection")
        ids=[int(x["id"]) for x in matches]
        if len(ids)>1:
            raise ValueError("ambiguous named physical return")
    use=conclusion=="success" or bool(ids)
    note=dict(attempted_root_run=ROOT_RUN,attempted_head=ORIGINAL_HEAD,root_conclusion=conclusion,
              use_returned_result=use,named_root_artifact_ids=ids,verified_230_minute_receipt=verified_budget,
              selected_third_artifact_id=None if use else THIRD_ARTIFACT,
              retained_physical_run=None if use else THIRD_RUN)
    Path(SELECTION).write_text(json.dumps(note,indent=2))
    with open(os.environ["GITHUB_OUTPUT"],"a") as out:
        print("restore="+str(int(use)),file=out)
    print("ACTUAL PHYSICAL SOURCE "+json.dumps(note,separators=(",",":")),flush=True)


if __name__=="__main__":
    main()

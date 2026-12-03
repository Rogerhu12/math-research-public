"""Clone and pull each main in isolation, then fingerprint only the designated README files."""
import argparse
import base64
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


PUBLIC = "https://github.com/Rogerhu12/math-research-public.git"
PRIVATE = "https://github.com/Rogerhu12/math-research.git"
PUBLIC_ROOT = "7995ed481ede27c17bd5bc67b80604612403a328"
PRIVATE_ROOT = "ed9da425aff9f33396e31bb43abfdf086c20f3f7"
TOPIC = "topics/visible-flex-held-10pct/README.md"
TOPIC_BLOB = "97184886944bc839ebc52d95162523125f9608c8"


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def inspect(private, work):
    root = PRIVATE_ROOT if private else PUBLIC_ROOT
    paths = {"README.md": root}
    if not private:
        paths[TOPIC] = TOPIC_BLOB
    record = dict(repository="private" if private else "public", started_utc=utc(), actual_pull_succeeded=False,
                  expected_readme_blob=paths)
    credential = os.environ.get("Q151_PRIVATE_READ_TOKEN") if private else None
    if private and not credential:
        record.update(status="private_credential_unavailable", finished_utc=utc())
        return record
    # Each child gets a clean Git environment. The header is passed to Git through its environment.
    env=dict(PATH=os.environ["PATH"], GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
             GIT_TERMINAL_PROMPT="0", GIT_ASKPASS="/bin/false", GIT_LFS_SKIP_SMUDGE="1", LC_ALL="C")
    binary=["git","-c","credential.helper=","-c","core.hooksPath=/dev/null","-c","protocol.file.allow=never"]
    if credential:
        basic=base64.b64encode(("x-access-token:"+credential).encode()).decode()
        env["Q151_READ_HEADER"]="AUTHORIZATION: Basic "+basic
        binary+=["--config-env=http.https://github.com/.extraheader=Q151_READ_HEADER"]
    def git(argv, folder=work, input_text=None):
        # Do not expose repository content, error strings or any authorization header.
        return subprocess.run(binary+argv,cwd=folder,env=env,input=input_text,stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE,check=True,timeout=75).stdout
    try:
        record["operation"]="partial_clone"
        task_git_dir=work/"checkout"
        git(["clone","--quiet","--no-checkout","--filter=blob:none","--depth=1","--single-branch","--branch","main",
             PRIVATE if private else PUBLIC,str(task_git_dir)])
        record["operation"]="sparse_checkout"
        patterns="".join("/"+name+"\n" for name in paths)
        git(["sparse-checkout","set","--no-cone","--stdin"],task_git_dir,patterns.encode())
        git(["checkout","--quiet","main"],task_git_dir)
        record["head_before_pull"]=git(["rev-parse","HEAD"],task_git_dir).decode().strip()
        record["operation"]="git_pull_rebase_origin_main"
        record["pull_started_utc"]=utc()
        git(["pull","--rebase","--no-stat","origin","main"],task_git_dir)
        record["pull_completed_utc"]=utc()
        record["actual_pull_succeeded"]=True
        record["head_after_pull"]=git(["rev-parse","HEAD"],task_git_dir).decode().strip()
        if git(["status","--porcelain","--untracked-files=no"],task_git_dir).strip():
            raise ValueError("unexpected tracked worktree differences")
        record["operation"]="read_worktree_and_compare_git_blobs"
        identity={}
        for name in paths:
            body=(task_git_dir/name).read_bytes()
            actual=hashlib.sha1(b"blob "+str(len(body)).encode()+b"\0"+body).hexdigest()
            if actual!=git(["rev-parse","HEAD:"+name],task_git_dir).decode().strip():
                raise ValueError("working README does not correspond to its commit")
            identity[name]=actual
        record["observed_readme_blob"]=identity
        record["status"]="readme_blobs_match" if identity==paths else "readme_blob_changed"
    except subprocess.CalledProcessError as exc:
        record.update(status="git_operation_failed",exit_code=exc.returncode)
    except subprocess.TimeoutExpired:
        record.update(status="git_operation_timed_out")
    except (OSError,ValueError) as exc:
        record.update(status="readme_verification_failed",error_type=type(exc).__name__)
    record["finished_utc"]=utc()
    return record


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",required=True,type=Path)
    a=parser.parse_args()
    with TemporaryDirectory() as t:
        base=Path(t)
        rows=[]
        for role in ("public","private"):
            work=base/role;work.mkdir()
            rows.append(inspect(role=="private",work))
    report=dict(run_id=os.environ.get("GITHUB_RUN_ID"),at_utc=utc(),results=rows)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2)+"\n")


if __name__=="__main__":
    main()

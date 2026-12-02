"""Exercise the narrow historical fold backup; no actual checkpoint values printed."""
import argparse
import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
from unittest.mock import patch

import numpy as np

from amplitude_fold_log_checkpoint_c813950b import (RUN,SOURCE,REPOSITORY,MARK,
        declared,decode,encoded_line,publish,read_state,recover_payload,sha,validate_npy)


def expect_rejection(fn):
    try:
        fn()
    except (OSError,ValueError,SyntaxError,TypeError):
        return
    raise AssertionError("invalid record was accepted")


def audit():
    with tempfile.TemporaryDirectory() as td:
        parent=Path(td)
        states=parent/"states";out=parent/"output"
        states.mkdir();out.mkdir()
        n=574;label="fold-H150-a30-P-F24-L12x16"
        mesh=dict(name="P-F24-L12x16",n_meridian=12,n_angular=16,frame="polar_caps",
                  family_order=24,gauge_n_angle=1024,control_n_angle=1024)
        def write_npy(name,x):
            p=states/name
            with p.open("wb") as stream:
                np.save(stream,x,allow_pickle=False)
            return dict(file=name,sha256=sha(p.read_bytes()),coefficients=n)
        x=np.linspace(-.01,.01,n,dtype="<f8")
        s=write_npy("seed_0.npy",x)
        same=write_npy("section_000.npy",x)
        section=write_npy("section_001.npy",x**2)
        seed=dict(run_id=RUN,source_commit=SOURCE,size="H150",branch="fixed",mesh=mesh,
                  continuation_direction="from_A",records=[dict(alpha_deg=30,state=s)])
        seedfile=out/"seed_from_A.json";seedfile.write_text(json.dumps(seed)+"\n")
        dark=dict(run=RUN,source=SOURCE,size="H150",alpha_deg=30,mesh=mesh,seed_sha256=sha(seedfile.read_bytes()),
                  sections=[dict(native_stationarity_pass=True,energy_and_tangent="original_span",nested=dict(state=i))
                            for i in (same,section)])
        (out/"sections.json").write_text(json.dumps(dark)+"\n")
        assert declared(out,label)=={i["file"]:(i["sha256"],n) for i in (s,same,section)}
        env=dict(GITHUB_ACTIONS="true",GITHUB_RUN_ID=RUN,GITHUB_SHA=SOURCE,GITHUB_REPOSITORY=REPOSITORY,
                 GITHUB_JOB="fold",RUNNER_TEMP=str(parent))
        log=io.StringIO()
        with patch.dict(os.environ,env,clear=True),contextlib.redirect_stdout(log):
            assert publish(out,states,label)==2
            assert publish(out,states,label)==0
            with patch.dict(os.environ,{"GITHUB_ACTIONS":"false"}):
                assert publish(out,states,label)==0
            with patch.dict(os.environ,{"GITHUB_SHA":"0"*40}):
                assert publish(out,states,label)==0
            assert publish(out,states,"other-job")==0
        lines=["2026-12-02T20:00:03.1234567Z "+i+"\n" for i in log.getvalue().splitlines() if i.startswith(MARK)]
        assert len(lines)==2
        result=decode(lines,out,parent/"decoded",label)
        assert not result["missing"] and sorted(result["restored"])==sorted((s["file"],same["file"],section["file"]))
        for i in (s,same,section):
            assert (parent/"decoded"/i["file"]).read_bytes()==(states/i["file"]).read_bytes()
        partial=decode(lines[:1],out,parent/"partial",label)
        assert partial["missing"]
        row=json.loads(lines[0].split(MARK,1)[1]);counts={s["sha256"]:n,section["sha256"]:n}
        expect_rejection(lambda:recover_payload(dict(row,data=row["data"][:-4]),counts))
        expect_rejection(lambda:recover_payload(dict(row,sha256="0"*64),counts))
        expect_rejection(lambda:recover_payload(dict(row,coefficients=2254),counts))
        (states/"section_002.npy").symlink_to(states/s["file"])
        os.link(states/s["file"],states/"section_003.npy")
        fd=os.open(states,os.O_RDONLY|os.O_DIRECTORY)
        try:
            for name in ("../outside.npy","/tmp/else.npy","secret.npy","section_002.npy","section_003.npy"):
                expect_rejection(lambda:read_state(fd,name,s["sha256"],n))
            expect_rejection(lambda:read_state(fd,section["file"],"0"*64,n))
        finally:
            os.close(fd)
        for invalid in (np.zeros((n,1)),np.zeros(n,dtype="int64"),np.full(n,np.nan),np.zeros(n+1)):
            tmp=io.BytesIO();np.save(tmp,invalid,allow_pickle=False)
            expect_rejection(lambda:validate_npy(tmp.getvalue(),n))
        hijack=json.loads(seedfile.read_text())
        hijack["records"][0]["state"]["file"]="../external.npy"
        seedfile.write_text(json.dumps(hijack)+"\n")
        expect_rejection(lambda:declared(out,label))
        return dict(status="passed",scope="manufactured genuine float64 NPY arrays; no shell equilibrium implied",
           unique_numeric_arrays=2,declared_matching_names=3,restored_byte_for_byte=True,
           duplicate_content_sent_once=True,incomplete_log_reported=True,invalid_paths_and_symlinks_refused=True,
           hardlinked_file_refused=True,wrong_sha_refused=True,wrong_shape_dtype_or_nonfinite_refused=True,
           local_and_unrelated_run_disabled=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path)
    a=p.parse_args()
    d=audit()
    if a.out:
        a.out.parent.mkdir(parents=True,exist_ok=True)
        a.out.write_text(json.dumps(d,indent=2)+"\n")
    print(json.dumps(d))

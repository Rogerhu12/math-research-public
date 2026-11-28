#!/usr/bin/env python3
"""Run four independent complete R797 physical fits, supervise real pulls and publish their small conclusions."""
import argparse
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import time
from datetime import datetime,timezone
from publish_r734_exact_conclusion import (
    CREDENTIAL,HANDOFF,LIMIT,REPOSITORY,TOPIC,blob_at,check_rules,complete_tree_bytes,
    git,optional_blob,revision,sha,
)

HERE=TOPIC+"/scripts/resume_20261126/"
NAMES=(
    "r740_rolled_disk_seed.py",
    "r742_tilted_disk_two_jets.py",
    "r744_extruded_closed_two_jets.py",
    "r754_coherent_mirror_bowed_walls_two_jets.py",
    "r756_return_elbows_preloaded_exact_rolls.py",
    "r758_curved_outer_collars_and_fixed_elliptical_crowns.py",
    "r760_cartesian_curved_crown_and_lower_rate_walls.py",
    "r764_corrugated_pre_roll_and_movable_complete_caps.py",
    "solve_r764_corrugated_whole_sphere.py",
    "r766_positive_boundary_curvature_and_exact_signed_ribbons.py",
    "r769_closed_turn_redistribution_and_complete_rolls.py",
    "r769_full_unit_meridian_shooting.py",
    "solve_r769_complete_meridian_spheres.py",
    "r771_convex_complete_meridian_coordinates.py",
    "r774_common_left_body_and_complete_caps.py",
    "solve_r774_shared_pose_complete_spheres.py",
    "r777_bent_complete_caps_and_true_terminal_collars.py",
    "publish_r734_exact_conclusion.py",
    "r780_exact_bent_caps_and_closed_spatially_shifted_center.py",
    "r780_complete_ring_arclength_and_physical_jets.py",
    "fit_r780_two_remaining_complete_roll_components.py",
    "solve_r780_exact_crowns_and_normalized_whole_rolls.py",
    "r787_long_left_wall_and_complete_initial_disks.py",
    "r787_preloaded_two_complete_caps_and_four_returning_meridians.py",
    "r787_complete_material_graph_paths.py",
    "r787_complete_cartesian_cap_basis_pullback.py",
    "solve_r787_preloaded_long_wall_full_physical_families.py",
    "run_r787_preloaded_long_wall_whole_fits.py",
    "r792_full_width_rectifying_center_shooting.py",
    "r792_rectifying_central_cylinder_and_complete_closed_shoulders.py",
    "solve_r792_full_width_centers_with_complete_shoulders.py",
    "run_r792_rectifying_central_cylinder_complete_families.py",
    "r795_bour_complete_meridian_and_two_developed_nonflat_caps.py",
    "r795_forced_helical_central_strips_and_two_end_closure.py",
    "r795_two_entire_developed_caps_and_both_complete_rolls.py",
    "solve_r795_bour_caps_and_both_complete_closed_shoulders.py",
    "run_r795_bour_caps_and_both_closed_rolls.py",
    "r797_two_concave_ports_complete_cap_developments.py",
    "r797_forced_two_true_end_closures.py",
    "r797_two_entire_caps_and_true_standard_rolls.py",
    "r797_full_signed_bilateral_gauss_codazzi_and_frame_closure.py",
    "solve_r797_two_concave_ports_and_entire_physical_spheres.py",
    "run_r797_two_concave_ports_whole_spheres.py",
)
MARK=b"<!--r797-publish-->"


class NetworkReadError(RuntimeError):
    pass


class RulesChanged(RuntimeError):
    pass


def pull(records,ledger):
    previous=revision("HEAD");got=git("pull","--rebase","origin","main",check=False)
    base=revision("FETCH_HEAD")
    if got.returncode:
        conflicts={s.decode() for s in git("diff","--name-only","--diff-filter=U","-z").stdout.split(b"\0") if s}
        if not conflicts or not conflicts.issubset({HANDOFF,ledger,*records}):
            message=(got.stdout+got.stderr).decode(errors="replace")
            if not conflicts and any(s in message.lower() for s in (
                    "could not resolve host","connection timed out","connection reset","remote end hung up",
                    "couldn't connect","failed to connect","requested url returned error: 5",
                    "http 502","http 503","http 504","tls connection was non-properly terminated")):
                raise NetworkReadError(message)
            raise RuntimeError(message)
    print(git("diff",previous,base,"--","README.md",TOPIC+"/README.md").stdout.decode(errors="replace"),flush=True)
    try:
        check_rules(previous,base)
    except RuntimeError as exc:
        if str(exc).startswith("Changed README at "):
            raise RulesChanged(str(exc)) from exc
        raise
    if got.returncode:
        for name in conflicts:
            body=(optional_blob(base,name) or b"") if name in (HANDOFF,ledger) else records[name]
            if name not in (HANDOFF,ledger) and optional_blob(base,name)!=body:
                raise ValueError("different remote run conclusion")
            Path(name).parent.mkdir(exist_ok=True,parents=True);Path(name).write_bytes(body)
            git("add","--",name)
        rc=git("diff","--cached","--quiet",check=False).returncode
        if rc not in (0,1):
            raise RuntimeError("rebased index inspection")
        git("rebase","--continue" if rc else "--skip")
    return base


def supervise(tdir):
    base=publish({},None,"freeze",{})
    trigger=os.environ["GITHUB_SHA"]
    frozen=tdir/"frozen";frozen.mkdir(exist_ok=True)
    ids={}
    for name in NAMES:
        body=blob_at(trigger,HERE+name);(frozen/name).write_bytes(body)
        ids[name]=[len(body),sha(body)]
    env=dict(os.environ,R797_SOURCE_COMMIT=trigger,R797_RULES_COMMIT=base)
    env.pop("GITHUB_TOKEN",None)
    active={};status={}
    for key in ("retained24","retained46","released24","released46"):
        program="solve_r797_two_concave_ports_and_entire_physical_spheres.py"
        options=["--mode",key]
        out=tdir/key;out.mkdir(parents=True,exist_ok=True)
        cmd=[sys.executable,"-u",str(frozen/program),*options,"--folder",str(out)]
        proc=subprocess.Popen(cmd,env=env);active[key]=proc
        print("R797 frozen source",trigger,"separate rules HEAD",base,"started",key,"PID",proc.pid,flush=True)
    next_pull=time.monotonic()+2700
    while active:
        for key,proc in list(active.items()):
            rc=proc.poll()
            if rc is not None:
                status[key]=rc;active.pop(key);print("R797 natural return",key,rc,flush=True)
        if active and time.monotonic()>=next_pull:
            try:
                publish({},None,"periodic",{k:p.pid for k,p in active.items()});next_pull=time.monotonic()+2700
            except NetworkReadError as exc:
                print("R797 transient network read",str(exc),flush=True);next_pull=time.monotonic()+60
            except Exception:
                # A changed rule cannot authorize continuing this older source.
                # Keep existing outputs, identify each still-live PID and propagate the failure.
                for name,proc in active.items():
                    print("R797 stopping old source",name,proc.pid,flush=True);proc.terminate()
                for proc in active.values():
                    proc.wait()
                raise
        if active:
            time.sleep(10)
    (tdir/"branches.json").write_text(json.dumps({"base":trigger,"rules":base,"sources":ids,"status":status},sort_keys=True)+"\n")
    return status


def collect(tdir):
    meta=json.loads((tdir/"branches.json").read_bytes());records={};branches={}
    run,attempt=os.environ["GITHUB_RUN_ID"],os.environ["GITHUB_RUN_ATTEMPT"]
    prefix=TOPIC+"/notes/r797-run60-entire-dual-port-spheres-"+run+"-"+attempt
    inventory=[]
    for file in sorted(tdir.rglob("*")):
        if not file.is_file() or "frozen" in file.relative_to(tdir).parts:
            continue
        h=sha256()
        with file.open("rb") as stream:
            for chunk in iter(lambda:stream.read(1048576),b""):
                h.update(chunk)
        inventory.append({"runner_path":str(file.relative_to(tdir)),
                          "bytes":file.stat().st_size,"sha256":h.hexdigest()})
    invbody=(json.dumps(inventory,separators=(",",":"),sort_keys=True)+"\n").encode()
    invinfo={"count":len(inventory),"bytes":len(invbody),"sha256":sha(invbody),
             "scope":"Whole canonical inventory of actual runner files, excluding the separately identified frozen sources. No original output is copied, fragmented or uploaded."}
    if len(invbody)<26000:
        invinfo["entries"]=inventory

    def scalar(value):
        if isinstance(value,(int,float)) and not isinstance(value,bool):
            return value if math.isfinite(value) else str(value)
        return None

    def extreme(rows,key,choose):
        valid=[(r["phase"],r[key]) for r in rows if isinstance(r.get(key),(int,float))
               and math.isfinite(r[key])]
        nonfinite=sum(isinstance(r.get(key),(int,float)) and not math.isfinite(r[key]) for r in rows)
        pair=choose(valid,key=lambda x:x[1]) if valid else None
        return {"value":pair[1] if pair else None,"phase":pair[0] if pair else None,
                "nonfinite":nonfinite}

    for key,rc in sorted(meta["status"].items()):
        subs={}
        for level in range(3):
            for kind in ("shoot","caps","ports","geometry","stage"):
                file=tdir/key/f"{kind}-{level}.json"
                if not file.exists():
                    if not rc:
                        raise ValueError("zero natural return lacked own complete resolution")
                    continue
                body=file.read_bytes();rep=json.loads(body)
                if (rep["run"],rep["attempt"],rep["source_commit"],rep["branch"],rep["level"])!=(run,attempt,meta["base"],key,level):
                    raise ValueError("different run, mode or resolution")
                row=rep["rows"][-1]
                item={"runner_path":str(file.relative_to(tdir)),"bytes":len(body),"sha256":sha(body),
                      "phase_count":len(rep["rows"]),"last_phase":row["phase"]}
                if kind=="ports":
                    last=[dict(zip(rep["port_columns"],r)) for r in row["independent_both_ports"]]
                    item.update(last_otherside=[[x["port"],scalar(x["real_other_rim_position_error"]),
                        scalar(x["real_other_rim_frame_error"])] for x in last],
                        last_port_maxima=[x["maximum_signed_gauss_codazzi1_codazzi2_principal"] for x in last])
                elif kind=="caps":
                    finite=[r for r in row["rows"] if math.isfinite(r[1])]
                    worst=max(finite,key=lambda x:x[1]) if finite else None
                    item.update(last_maximum_latitude=row["maximum_latitude"],
                        last_component_count=len(row["rows"]),
                        last_worst_component=None if worst is None else
                            {"chart":worst[0],"relative_gram":worst[1],"material_address":worst[2:4]},
                        last_nonfinite_components=sum(not math.isfinite(r[1]) for r in row["rows"]),
                        last_sixjet_alignment=scalar(row["alignment_sixjet_error"]),
                        last_placed_cap_gap=scalar(row["two_caps_projection_gap_common_placed_axis"]))
                elif kind=="shoot":
                    item["last_shooting"]=[[scalar(z["endpoint_chord_defect"]),
                        scalar(z["orientation_frob"])] for z in row["independent"]]
                else:
                    measures={"max_metric":max,"max_principal":max,"min_support":min,
                              "min_relative_area":min,"maximum_pre_meridian_chord_minus_path":max}
                    item["all_sampled_phases"]={name:extreme(rep["rows"],name,op) for name,op in measures.items()}
                    item.update(last_signed_flux=scalar(row["volume"]),
                        last_held_sample=scalar(row["initial_witness_sampled_distance"]))
                subs[f"{kind}-{level}"]=item
        branches[key]={"exit":rc,"resolutions":subs}
    index={"schema":"R797-four-whole-families-output-identities-and-finite-conclusions-v2",
        "run":run,"attempt":attempt,"source_commit":meta["base"],"rules_read_commit":meta["rules"],
        "trigger_commit":os.environ["GITHUB_SHA"],"sources":meta["sources"],"branches":branches,
        "all_runner_output_inventory":invinfo,
        "scope":"All sixty original logical reports are computed with the unchanged full budgets. Every level retains all seven phases and six midpoints. Both whole signed ports and all thirteen physical charts remain in the original reports. This index publishes whole identities and necessary finite conclusions only; all native arrays, complete stage JSON, meshes and stdout remain on the runner, with no artifact or Release upload and no fragmentation. Digests are not a cross-job coordinate parent."}
    def finite_json(value):
        if isinstance(value,float) and not math.isfinite(value):
            return str(value)
        if isinstance(value,list):
            return [finite_json(v) for v in value]
        if isinstance(value,dict):
            return {k:finite_json(v) for k,v in value.items()}
        return value
    idxname=prefix+"-index.json";records[idxname]=(json.dumps(finite_json(index),separators=(",",":"),sort_keys=True,allow_nan=False)+"\n").encode()
    if len(records[idxname])>=100000:
        raise ValueError("finite conclusions index exceeds repository individual-text limit")
    print("R797_COMPLETE_INDEX_IDENTITY",len(records[idxname]),sha(records[idxname]),flush=True)
    return records,idxname


def marker(old,base,index,ledger):
    lines=old.splitlines(keepends=True)
    if sum(l.startswith(MARK) for l in lines)>1:
        raise ValueError("duplicate R797 marker")
    retain=b"".join(l for l in lines if not l.startswith(MARK))
    if retain and not retain.endswith(b"\n"):
        retain+=b"\n"
    note=Path(ledger).name
    target=("[全部返回](notes/"+Path(index).name+") ") if index else ""
    for label in (target+"[每次双README真读](notes/"+note+") ","[历次真读](notes/"+note+") "):
        new=retain+MARK+("R797 "+label+base+"\n").encode()
        if len(new)<10000:
            return new
    return None


def publish(final_records,index,stage,pids):
    git("config","user.name","math-research Actions")
    git("config","user.email","41898282+github-actions[bot]@users.noreply.github.com")
    run=os.environ["GITHUB_RUN_ID"];attempt=os.environ["GITHUB_RUN_ATTEMPT"]
    ledger=TOPIC+"/notes/r797-run60-entire-dual-port-spheres-"+run+"-"+attempt+"-reads.json"
    local_journal=Path(os.environ["RUNNER_TEMP"])/("r797-reads-"+run+"-"+attempt+".jsonl")
    while True:
        base=pull(final_records,ledger)
        entry={"ordinal":0,"commit":base,"utc":datetime.now(timezone.utc).isoformat(),"stage":stage,
               "live_pids":dict(sorted(pids.items())),"rules":"both exact SHA256 and actual git diff read"}
        entries=[json.loads(x) for x in local_journal.read_bytes().splitlines()] if local_journal.exists() else []
        entry["ordinal"]=len(entries)+1
        with local_journal.open("ab") as log:
            log.write((json.dumps(entry,separators=(",",":"))+"\n").encode())
        entries.append(entry)
        oldledger=optional_blob(base,ledger)
        if oldledger:
            pushed=json.loads(oldledger)["checked_pulls"]
            if pushed!=entries[:len(pushed)]:
                raise RuntimeError("different published journal at the same run/attempt")
        journal={"run":run,"attempt":attempt,"source_commit":os.environ["GITHUB_SHA"],
                 "checked_pulls":entries}
        records={**final_records,ledger:(json.dumps(journal,separators=(",",":"))+"\n").encode()}
        if len(records[ledger])>=100000:
            raise ValueError("rules journal exceeds individual report limit")
        remote=blob_at(base,HANDOFF);h=marker(remote,base,index,ledger)
        if h is None:
            print("R797 waiting for handoff space",flush=True);time.sleep(15);continue
        total=complete_tree_bytes(revision(base+":"+TOPIC))+len(h)-len(remote)
        for name,body in records.items():
            old=optional_blob(base,name)
            if name!=ledger and old not in (None,body):
                raise ValueError("different remote branch at same run")
            total+=len(body)-len(old or b"")
        print("R797 checked remote bytes including four logical fits",total,base,flush=True)
        if total>LIMIT:
            time.sleep(15);continue
        local=revision("HEAD")!=base
        if local:
            changed=set(git("diff","--name-only",base,"HEAD").stdout.decode().splitlines())
            if not changed.issubset({HANDOFF,*records}) or git("rev-list","--count",base+"..HEAD").stdout.strip()!=b"1":
                raise ValueError("unrelated local commits")
        for name,body in {HANDOFF:h,**records}.items():
            Path(name).parent.mkdir(exist_ok=True,parents=True);Path(name).write_bytes(body)
        git("add","--",HANDOFF,*records)
        rc=git("diff","--cached","--quiet",check=False).returncode
        if rc==1:
            if local:
                git("commit","--amend","--no-edit")
            else:
                git("commit","-m","Record R797 "+stage+" and every actual checked rules pull")
        elif rc:
            raise RuntimeError("index inspection")
        elif not local:
            return base
        p=git("-c","credential.helper=","-c","credential.helper="+CREDENTIAL,"push","origin","HEAD:refs/heads/main",check=False)
        if not p.returncode:
            print("R797 published",revision("HEAD"),index or ledger,flush=True);return base
        msg=(p.stdout+p.stderr).decode(errors="replace")
        if not any(s in msg for s in ("non-fast-forward","fetch first","cannot lock ref","remote ref updated",
                                       "failed to update ref","stale info")):
            raise RuntimeError(msg)
        print("Remote advanced; ordinary rebase and push retry",flush=True)


if __name__=="__main__":
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument("mode",choices=("sync","run","publish"));cmd=arg.parse_args().mode
    if os.environ.get("GITHUB_ACTIONS")!="true" or os.environ.get("GITHUB_REPOSITORY")!=REPOSITORY:
        raise RuntimeError("public project Actions required")
    os.chdir(os.environ["GITHUB_WORKSPACE"]);tmp=Path(os.environ["RUNNER_TEMP"])/"r797-whole-four"
    if cmd=="sync":
        publish({},None,"bootstrap",{})
    elif cmd=="run":
        tmp.mkdir(exist_ok=True);supervise(tmp)
    else:
        rec,idx=collect(tmp);publish(rec,idx,"complete",{})
        if any(json.loads(rec[idx])["branches"][b]["exit"] for b in json.loads(rec[idx])["branches"]):
            sys.exit("at least one original process returned nonzero; all recorded")

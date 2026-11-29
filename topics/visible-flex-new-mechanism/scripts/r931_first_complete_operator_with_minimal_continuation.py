"""Start the complete R931 joint operator from the selected physical vectors; retain the active continuation."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys

from r851_native_paid_book import plain, save_json
from r929_first_joint_operator_before_the_next_complete_seed import run_priority
from r931_registered_alternating_bridge_and_two_remaining_shoulders import Candidate
from r931_two_grid_signed_arch_physical_variations import fit
from r931_direct_registered_world_from_selected_checkpoints import ROOT,read,setup

KEEP = frozenset({
    "R931_all_original_and_current_shoulder_columns_on_frozen_rows","R931_whole_original_and_new_shoulder_matrix",
    "R931_complete_Householder_and_full_spectrum","R931_independent_complete_two_sided_or_inward_direction",
    "R931_complete_bounded_physical_shape_proposal",
})
COMPACT = Path("r931-current-continuation")


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def export():
    COMPACT.mkdir(exist_ok=True)
    for name in ("input-identity.json","checkpoint.json","physical-starts.json","selected-inputs.json",
                 "partial-readout.json","final.json"):
        src=ROOT/name
        if src.is_file():
            shutil.copyfile(src,COMPACT/name)
    proof=ROOT/"original-90-control-proof"/"received.json"
    if proof.is_file():
        shutil.copyfile(proof,COMPACT/"public-controls.json")
    counters,seconds=Counter(),Counter()
    native=ROOT/"cost.jsonl"
    checkpoint=read(ROOT/"checkpoint.json") if (ROOT/"checkpoint.json").exists() else {}
    active=checkpoint.get("active")
    row=checkpoint.get("branches",{}).get(plain(active[0]),{}) if active else {}
    current={row["id"]["sha256"]} if row.get("id") else set()
    saved=[]
    if native.is_file():
        with native.open("rb") as f:
            for line in f:
                record=json.loads(line)
                key=record["kind"]
                counters[(record["event"],key)]+=1
                if record["event"] in ("saved","failed"):
                    seconds[key]+=record["seconds"]
                if record["event"]!="saved" or key not in KEEP:
                    continue
                context=record["key"]
                if len(context)>=4 and isinstance(context[3],dict) and context[3].get("sha256") in current:
                    saved.append(record)
    bin_dir=COMPACT/"units"
    bin_dir.mkdir(exist_ok=True)
    inventory=[]
    with (COMPACT/"selected-cost.jsonl").open("wb") as ledger:
        for row in saved:
            source=ROOT/"units"/row["file"]
            dest=bin_dir/source.name
            if not dest.exists():
                os.link(source,dest)
            ledger.write((plain(row)+"\n").encode())
            inventory.append(dict(file=source.name,bytes=source.stat().st_size,sha256=digest(source)))
    save_json(COMPACT/"retained-operator-members.json",inventory)
    save_json(COMPACT/"cost-summary.json",dict(
        run=os.environ["GITHUB_RUN_ID"],events=[(ev,k,n) for (ev,k),n in sorted(counters.items())],
        exclusive_seconds_by_kind=dict(seconds),full_transient_ledger_sha256=digest(native) if native.is_file() else None,
        old_scientific_fees_charged_as_current=False,selected_restart_units=len(inventory)))


def main():
    sys.set_int_max_str_digits(1000000)
    p=argparse.ArgumentParser()
    p.add_argument("--request-path",type=Path,required=True)
    p.add_argument("--config",type=Path,required=True)
    args=p.parse_args()
    req,opt=read(args.request_path),read(args.config)
    if digest(args.config)!=req["source_sha256"][str(args.config)]:
        raise ValueError("different joint physical schedule")
    receipt=read(ROOT/"original-90-control-proof"/"received.json")
    if receipt["original"]!=req["scope"]["public_R931_control_evaluation"]["whole"] or receipt["signed_count"]!=90:
        raise ValueError("missing public R931 control evidence")
    try:
        out=run_priority(req,opt,ROOT,setup,Candidate,fit,"R931")
        out["public_control_table_sha256"]=receipt["control_table_sha256"]
        out["public_control_scope"]="fixed initiating marked point and one sign polynomial"
        out["source_of_active_shape"]="actual R893 registered checkpoint and original candidate vectors"
        save_json(ROOT/"final.json",out)
        print("R931_DIRECT_MARKED_JOINT "+plain(out),flush=True)
    finally:
        export()


if __name__=="__main__":
    main()

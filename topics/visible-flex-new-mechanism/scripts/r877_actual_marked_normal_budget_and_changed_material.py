"""Read the entire preserved R874 account. Pay the two-arc and new-material tests."""
import argparse
import hashlib
import json
from pathlib import Path
from time import monotonic_ns
from r874_actual_first_turn_and_complete_central_material import Book,Pause,plain,write
from r877_two_arc_and_long_negative_material import native_test,first_design


def digest(b):
    return hashlib.sha256(b).hexdigest()


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("--config",type=Path,required=True)
    cli.add_argument("--request-path",type=Path,required=True)
    args=cli.parse_args()
    req=json.loads(args.request_path.read_bytes())
    opt=json.loads(args.config.read_bytes())
    if digest(args.config.read_bytes())!=req["source_sha256"][str(args.config)]:
        raise ValueError("different R877 configuration")
    out=Path("r877-paid-state")
    donor=out/"original-r874"
    base=donor/"state"
    receipt=json.loads((donor/"complete-original-cost.json").read_bytes())
    oldfinal=json.loads((base/"final.json").read_bytes())
    pin=req["scope"]["parent"]
    original=pin["identity"]
    if original!=oldfinal["identity"] or receipt["all_units"]!=oldfinal["new_units"] or receipt["all_exclusive_nanoseconds"]!=oldfinal["new_exclusive_nanoseconds"]:
        raise ValueError("original R874 account differs")
    adopted=set()
    def read(kind,key):
        id0=digest(plain([original,kind,key]).encode("ascii"))
        row=json.loads((base/"units"/(id0+".json")).read_bytes())
        if row["kind"]!=kind or row["key"]!=key or row["identity"]!=original or digest(plain(row["value"]).encode("ascii"))!=row["value_sha256"]:
            raise ValueError("wrong original operand")
        adopted.add(id0)
        return row["value"],id0
    paths=opt["numerical_sources"]+[str(args.config)]
    identity=digest(plain([original,[(p,req["source_sha256"][p]) for p in paths]]).encode("ascii"))
    ident_file=out/"scientific-identity.json"
    if ident_file.exists() and json.loads(ident_file.read_bytes())["identity"]!=identity:
        raise ValueError("incompatible resumed R877 identity")
    write(ident_file,{"identity":identity,"parent":original,"input_hashes":{p:req["source_sha256"][p] for p in paths}})
    book=Book(out,identity,opt["seconds"])
    start=monotonic_ns()
    report={"parent_run":pin["archive"],"parent_identity":original,"original_complete_receipt":receipt,
            "R851":oldfinal["original_R851_native_cost_fields"],"R858":oldfinal["inherited_R858_native_receipt"],
            "original_R874_complete_central_sign_slots":oldfinal["central_unresolved"],"original_replays":0}
    try:
        first=json.loads((base/"first-change.json").read_bytes())
        central=json.loads((base/"central-coverage.json").read_bytes())
        proof=book.once("original_true_positive_latitude_rolling_ball_test",opt["angles"],
                        lambda:native_test(read,first,central,book.once,opt["angles"]))
        write(out/"actual-two-arc-proof.json",proof)
        report["original_range"]={k:proof[k] for k in ("true_ell","true_D_U_at_positive_endpoint","positive_K","static_actual_chord_exact","first_positive_true_t")}
        report["original_exact_C2_gate"]={k:{"strict":v["strict_original_marked_C2_rejection"],
                "strongest_hemisphere_eligible":max((row for row in v["rows"] if row["hemisphere_certified"]),
                key=lambda row:int(row["excess_over_proposed_budget"][0]),default=None)}
                for k,v in proof["tests"].items()}
        original_keys=set(k for _,_,v in proof["overlap_segments"] for k in v["old_units"])
        design=book.once("complete_longer_negative_fixed_material",[opt["new_design_intervals"]],
                    lambda:first_design(book.once,read,opt["new_design_intervals"]))
        write(out/"new-fixed-material.json",design)
        report["new_distinct_fixed_material"]=design
        report["positive_K_world_join_proved"]=False
        original_keys.add(design["original_outer_cut_unit"])
        report["identified_old_cells_in_complete_material_and_interval_outputs"]=sorted(original_keys)
    except Pause:
        report["budget_reached"]=True
    finally:
        report.update(identity=identity,next_unstarted=book.front,new_units=book.new,cache_reads=book.hit,
                      old_distinct_units_actually_read_this_invocation=len(adopted),
                      new_exclusive_nanoseconds=book.cost,io_nanoseconds_this_invocation=book.io,
                      run_wall_nanoseconds=monotonic_ns()-start)
        write(out/"final.json",report)
        print("R877_FINAL "+plain(report),flush=True)


if __name__=="__main__":main()

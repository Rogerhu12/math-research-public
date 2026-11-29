"""Execute the fixed R858 material interval schedule and retain all paid operands."""
import argparse
import hashlib
import json
import os
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

from r874_original_shoulder_coefficients import REAL_NATIVE,TEN
from r874_certified_first_parabolic_circle import solve
from r874_true_infinite_outer_meridian import develop
from r874_whole_central_curvature_and_outer_rotational_collar import partition,rotating_prefix


def plain(x):
    return json.dumps(x,ensure_ascii=True,sort_keys=True,separators=(",",":"),allow_nan=False)


def digest(b):
    return hashlib.sha256(b).hexdigest()


def write(path,obj):
    tmp=path.with_suffix(".pending")
    tmp.write_text(plain(obj)+"\n",encoding="utf-8")
    os.replace(tmp,path)


class Pause(Exception):
    pass


class Book:
    def __init__(self,path,identity,seconds):
        self.path=path
        self.units=path/"units"
        self.units.mkdir(parents=True,exist_ok=True)
        self.identity=identity
        self.started=monotonic_ns()
        self.budget_ns=seconds*10**9
        self.frames=[]
        self.new=self.hit=self.cost=self.io=0
        self.front=None

    def name(self,kind,key):
        return digest(plain([self.identity,kind,key]).encode("ascii"))

    def read(self,kind,key):
        mark=monotonic_ns()
        row=json.loads((self.units/(self.name(kind,key)+".json")).read_bytes())
        if row["identity"]!=self.identity or row["kind"]!=kind or row["key"]!=key:
            raise ValueError("stored scientific unit has a different identity")
        if digest(plain(row["value"]).encode("ascii"))!=row["value_sha256"]:
            raise ValueError("stored scientific value differs from its receipt")
        duration=monotonic_ns()-mark
        self.io+=duration
        if self.frames:self.frames[-1][0]+=duration
        return row["value"]

    def log(self,row):
        with (self.path/"events.jsonl").open("a",encoding="utf-8") as stream:
            stream.write(plain(row)+"\n")

    def once(self,kind,key,work):
        unit=self.name(kind,key)
        file=self.units/(unit+".json")
        if file.exists():
            self.hit+=1
            return self.read(kind,key)
        if monotonic_ns()-self.started>=self.budget_ns:
            self.front=[kind,key]
            raise Pause
        begin=monotonic_ns()
        child=[0]
        self.frames.append(child)
        try:
            value=work()
        except BaseException as exc:
            elapsed=monotonic_ns()-begin-child[0]
            self.log({"kind":kind,"key":key,"status":type(exc).__name__,"exclusive_nanoseconds":elapsed})
            self.cost+=elapsed
            raise
        else:
            elapsed=monotonic_ns()-begin-child[0]
            row={"kind":kind,"key":key,"value":value,"identity":self.identity,
                 "value_sha256":digest(plain(value).encode("ascii")),"exclusive_nanoseconds":elapsed}
            before_io=monotonic_ns()
            write(file,row)
            self.log({"kind":kind,"unit":unit,"status":"saved","exclusive_nanoseconds":elapsed})
            self.io+=monotonic_ns()-before_io
            self.cost+=elapsed
            self.new+=1
            return value
        finally:
            self.frames.pop()
            if self.frames:self.frames[-1][0]+=monotonic_ns()-begin


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("--config",type=Path,required=True)
    cli.add_argument("--request-path",type=Path,required=True)
    args=cli.parse_args()
    opt=json.loads(args.config.read_bytes())
    req=json.loads(args.request_path.read_bytes())
    if digest(args.config.read_bytes())!=req["source_sha256"][str(args.config)]:
        raise ValueError("different numerical configuration")
    native=Path(opt["r851_complete_original_native"]).read_bytes()
    if digest(native)!=REAL_NATIVE:raise ValueError("original numerical terminal differs")
    donor=json.loads(native)
    # Administrative workflow/scope and the two rule-read commit stamps may
    # change on transport/resume. All numerical inputs and kernels stay bound.
    keys=opt["scientific_identity_paths"]+[str(args.config)]
    identity=digest(plain([[p,req["source_sha256"][p]] for p in keys]).encode("ascii"))
    out=Path("r874-paid-state")
    out.mkdir(exist_ok=True)
    old=out/"scientific-identity.json"
    if old.exists() and json.loads(old.read_bytes())["identity"]!=identity:
        raise ValueError("different inherited R874 scientific identity")
    write(old,{"identity":identity,"source_hashes":{p:req["source_sha256"][p] for p in keys}})
    book=Book(out,identity,opt["seconds"])
    archive={"reference_identity":"R858 fixed binary_source_lift",
             "original_R851_native":REAL_NATIVE,"original_ten_coefficients":TEN,
             "inherited_R851_units":donor["new_units"],"inherited_R851_seconds":donor["scientific_seconds"],
             "original_R851_native_cost_fields":{k:donor[k] for k in ("new_units","scientific_seconds","archive_io_seconds","wall_seconds","reused_original_reads","identity")},
             "inherited_R858_native_receipt":req["scope"]["R858"],"original_scientific_replays":0,
             "completed":[],"global_closed_shell_qualified":False}
    try:
        tail=book.once("infinite_outer_meridian_summary",opt["tail"],
                       lambda:develop(book.once,*opt["tail"]))
        write(out/"outer-deep.json",tail)
        archive["completed"].append("complete infinite outer cap")
        def first_result():
            return solve(native,book.once,opt["first"]["max_depth"],Fraction(opt["first"]["target"]),Fraction(opt["first"]["band"]))
        inner=book.once("first_inner_change_and_disk_radius",opt["first"],first_result)
        write(out/"first-change.json",inner)
        archive["completed"].append("first signed change and sufficient covered inner disk")
        controls=book.read("true_fixed_structural_controls",[TEN])
        def central():
            p=opt["central"]
            return partition(native,book.once,controls,p["max_depth"],Fraction(p["target"]),p["bins"])
        coverage=book.once("complete_central_sign_partition",opt["central"],central)
        write(out/"central-coverage.json",coverage)
        archive["completed"].append("complete central sign or unresolved classification")
        prefix=book.once("connected_real_outer_revolution",[],lambda:rotating_prefix(coverage,book.read,book.once,tail["height_at_original_T0"]))
        write(out/"connected-outer-six.json",prefix)
        archive["completed"].append("all certified central circles connected to the exterior")
        archive.update(first_inner_crossing=inner["unique_first_zero"],inner_prefix_unresolved=inner["unresolved"],
                       guaranteed_inner_collar=inner["best_sufficient_collar"],central_rows=len(coverage),
                       central_unresolved=[sum(s[i] is None for _,_,s in coverage) for i in range(3)],
                       central_transverse_zero_rows=[[a,b,i] for a,b,s in coverage for i in range(3)
                                                     if s[i] and s[i].get("unique_root")],
                       first_uncovered_outer_circle=prefix["first_uncovered"],outer_intervals=len(prefix["outer_six"]),
                       true_all_depth_geometry=tail["unbounded_depth_uniform_geometry"])
    except Pause:
        archive["budget_reached"]=True
    finally:
        archive.update(identity=identity,next_unstarted=book.front,new_units=book.new,cache_reads=book.hit,
                       new_exclusive_nanoseconds=book.cost,io_nanoseconds_this_invocation=book.io,
                       run_wall_nanoseconds=monotonic_ns()-book.started)
        write(out/"final.json",archive)
        print("R874_FINAL "+plain(archive),flush=True)


if __name__=="__main__":
    main()

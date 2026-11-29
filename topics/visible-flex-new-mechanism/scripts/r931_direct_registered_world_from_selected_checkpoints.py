"""Construct the original registered finite world from selected native coordinates and source primitives."""
import json
from fractions import Fraction as Q
import sys
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
from completed_artifact_prefetch_20261128 import require, verified_metadata
from r754_ranged_zip import RangedArchive
from r851_native_paid_book import aid, plain, sha, save_json
from r858_book_and_completed_donor import Paid, adopt_compact, original, digest_file
from r859_completed_r858_scientific_operands import Source
from r879_receive_two_geometric_endpoints_and_true_R877_material import material
from r884_verified_parent_operands_and_true_seam_height import (
    floating_shared, freeze_coefficients, FastCollar, CanonicalWorld, Footprint, one_metric,
    union, Material, certified_reference, shoulder_clock, height, ends, SlopeShoulders)
from r895_refined_target_read_and_outgoing_cone import prepare as refine_target

R879_NATIVE = Path("topics/visible-flex-new-mechanism/computations/r879-actual106-whole-positive-clock-original-return-20261129.json")
ROOT = Path("r931-alternating-arch-whole-state")


def read(path):
    return json.loads(Path(path).read_bytes())


def scoped(req,name):
    path = Path(name)
    require(digest_file(path)==req["source_sha256"][str(path)],"different bound scientific input "+str(path))
    return read(path)


def selected(spec,names):
    verified_metadata(spec)
    with RangedArchive(spec,authenticated=True) as stream, ZipFile(stream) as z:
        values = {}
        for name,pin in names.items():
            same = [f for f in z.infolist() if f.filename==name or f.filename.endswith("/"+name)]
            if pin is None:
                same = [f for f in same if f.filename==name]
            else:
                same = [f for f in same if f.file_size==pin["bytes"]]
            require(same,"missing selected checkpoint "+name)
            candidates = [(f.filename,z.read(f)) for f in same]
            if pin is not None:
                candidates = [(n,d) for n,d in candidates if sha(d)==pin["sha256"]]
            require(len(candidates)==1,"ambiguous selected native member "+name)
            actual,data = candidates[0]
            values[name] = json.loads(data)
        return values,dict(source=spec,selected_members=list(names),downloaded_bytes=stream.bytes_received,
                           http_ranges=stream.ranges,strong_etag=stream.etag)


def effective(path):
    sys.set_int_max_str_digits(1000000)
    schedule=read(path)
    base=Path(schedule["shared_scientific_request"])
    require(digest_file(base)==schedule["shared_request_sha256"],"different original common material schedule")
    req=read(base)
    for name,expected in schedule["source_sha256"].items():
        require(digest_file(Path(name))==expected,"different direct scientific input "+name)
    req["source_sha256"].update(schedule["source_sha256"])
    req["scope"]=dict(req["scope"],active_spatial_input="R931",public_R931_control_evaluation=schedule["public_controls"])
    req["scope"]["scientific_bindings"]=dict(req["scope"]["scientific_bindings"],**schedule["source_sha256"])
    req["common_parameters"]=dict(req["common_parameters"],config=schedule["config"])
    return req


def receive_inputs(req):
    scope = req["scope"]
    prov = scoped(req,scope["complete_ancestor_provider"])
    dest = Path("r879-completed-r877")
    material(prov,dest)  # the small R877 archive contains the actual R874 deep cells needed by the current target
    warm = {}
    receipts = []
    def keep(case,cp,expected,identity,a=0.,b=0.):
        q=np.asarray(cp["q"],dtype="<f8")
        require(q.shape==(346,) and np.all(np.isfinite(q)) and aid(q)==expected and cp["identity"]==identity,
                "different spatial state "+case)
        warm[case]=dict(q=q.tolist(),q_id=expected,a=float(a),b=float(b),source_identity=identity)
    for case in ("861","864"):
        parent=prov["R"+case]
        record=parent["original_printed_full_metadata"]
        docs,receipt=selected(parent["original_source"],{"checkpoint.json":record["original_roots"]["checkpoint.json"]})
        keep(case,docs["checkpoint.json"],record["current"],record["identity"])
        receipts.append(receipt)
    old=scoped(req,scope["original_R893_provider"])
    end=scoped(req,scope["original_R893_final"])
    require(old["original"]==scope["actual_r893"] and old["identity"]==end["identity"],"different R893 input")
    docs,receipt=selected(old["original"],{"checkpoint.json":None,"final.json":old["native_final"]})
    cp=docs["checkpoint.json"]
    require(docs["final.json"]==end and cp["q_id"] in end["original_candidate_fields"],"different original R893 shape")
    keep("893",cp,cp["q_id"],end["identity"],cp["a"],cp["b"])
    receipts.append(receipt)
    prior=scoped(req,R879_NATIVE)
    same=next((v for v in warm.values() if v["q_id"]==prior["current_q"]),None)
    if same is None:
        dp,rr=selected(end["complete_R879_original"]["official_whole"],{"checkpoint.json":None})
        keep("879",dp["checkpoint.json"],prior["current_q"],prior["identity"])
        receipts.append(rr)
    else:
        warm["879"]=dict(q=same["q"],q_id=prior["current_q"],a=0.,b=0.,source_identity=prior["identity"])
    pin884=scoped(req,scope["original_R884_provider"])
    d,rr=selected(scope["actual_r884"],{"checkpoint.json":None,"final.json":pin884["native_final"]})
    cp=d["checkpoint.json"]
    require(d["final.json"]["identity"]==pin884["identity"]==cp["identity"],"different R884 state")
    if cp.get("q") is not None:
        require(aid(np.asarray(cp["q"],dtype="<f8"))==cp["q_id"],"wrong R884 warm")
        keep("884",cp,cp["q_id"],cp["identity"],cp["a"],cp["b"])
    receipts.append(rr)
    save_json(ROOT/"physical-starts.json",warm)
    save_json(ROOT/"selected-inputs.json",receipts)


class Book:
    def __init__(self,fresh,source,previous):
        self.fresh=fresh
        self.r893=source
        self.previous=previous
        self.r893_hits=set()
        self.active_hits=set()
    def unit(self,kind,key,make):
        return self.fresh.unit(kind,key,make)
    def __getattr__(self,name):
        return getattr(self.fresh,name)


def setup(req,opt,root,opening):
    scope=req["scope"]
    source_dir=Path(opt["completed_source_directory"])
    provider=adopt_compact(source_dir,opt["parent"],scope["completed_r851_provider"])
    net,q0,ancestor=original(source_dir,provider)
    source=Source(opt["completed_r858_directory"],scope["completed_r858_artifact"],ancestor,net,q0)
    slope_id=scope["completed_r859_native_receipt"]["scientific_identity"]
    bits=read(Path("r879-completed-r877")/"selected-original-material-primitives.json")
    warm=read(root/"physical-starts.json")
    result=scoped(req,scope["original_R893_final"])
    identity=dict(scientific_bindings=scope["scientific_bindings"],registered_metric=scope["active_metric_variant"],
                  spatial_input=scope["active_spatial_input"],frozen=aid(q0[-10:]),net=ancestor["fingerprint"],
                  warm={name:[v["q_id"],v["a"],v["b"]] for name,v in warm.items()},slope_source=slope_id)
    fresh=Paid(root,identity,opt["science_seconds"])
    native=SimpleNamespace(used=set())
    opening.update(fresh=fresh,native=native)
    book=Book(fresh,dict(source=scope["actual_r893"],identity=result["identity"],next=result["exact_next"]),
              dict(official_whole=scope["actual_r884"]))
    modes=source.all_modes(book)
    knots,c,_=book.unit("R859_numerical_image_of_all_exact_shared_source_jets",source.fp,lambda:floating_shared(net,modes))
    coef=source.get("R858_missing_structural_constants_of_original_frozen_g",source.fp)
    if coef is None:
        coef=book.unit("R859_missing_structural_target_constants",source.fp,
                       lambda:freeze_coefficients(SimpleNamespace(tail=SimpleNamespace(kind="R851"))))
    tail=FastCollar(book,slope_id,opt["slope_order"],opt["slope_depth"],source)
    book.unit("R859_shared_exact_axial_parent_and_terminal_rounding",[slope_id,opt["slope_depth"]],tail.seam_debits)
    world=CanonicalWorld(knots,c,tail,opt["degree"],opt["design_degree"])
    world.initial_q=q0
    world.footprint=Footprint(world,scoped(req,opt["completed_r857_valley"]),source)
    world.footprint.tighten_bottom(book,opt["stationary_mass_quadrature"])
    frozen=SimpleNamespace(q=q0,design_degree=4,tail=SimpleNamespace(kind="R851"))
    def outer(lo,hi):
        values=one_metric(frozen,coef,lo,hi,"binary_source_lift")
        return [union(Q(np.asarray(v.lo).item()),Q(np.asarray(v.hi).item())) for v in values]
    first=[(Q(a),Q(b),v) for a,b,v in bits["first"]]
    law=Material(bits["design"],first,bits["right"],outer)
    ref=certified_reference(book,law,np.r_[world.knots,world.cut,.63,.74,.78,opt["original_peak_radii"]],opt["reference_cells"])
    clock=shoulder_clock(law,Q(1,20))
    z0,z1=ends(height(book,bits["design"],bits["right"]))
    joined=SlopeShoulders(book,clock,float((z0+z1)/2),opt["cone_half_order"])
    refined,port=refine_target(book,law,first,bits["right"],joined)
    seeds=[(k,np.asarray(v["q"],dtype="<f8")) for k,v in warm.items()]
    require(all(np.array_equal(q[-10:],q0[-10:]) for _,q in seeds),"changed frozen final ten coordinates")
    amplitudes={k:(v["a"],v["b"]) for k,v in warm.items()}
    # An empty original factor index selects the original full physical factor/response code in R879.
    factors=SimpleNamespace(factors={})
    return SimpleNamespace(book=book,native=native,world=world,coef=coef,q0=q0,law=law,ref=ref,
             precision_law=refined,precision_port=port,joined=joined,zcut=[str(z0),str(z1)],seeds=seeds,
             seed_amplitudes=amplitudes,donors=(factors,factors))


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--request",type=Path,required=True)
    args=parser.parse_args()
    ROOT.mkdir(exist_ok=True)
    effective_req=effective(args.request)
    save_json(ROOT/"effective-request.json",effective_req)
    receive_inputs(effective_req)

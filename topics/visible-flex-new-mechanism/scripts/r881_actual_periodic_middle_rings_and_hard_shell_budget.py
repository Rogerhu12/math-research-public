"""Full-cost continuation of the completed R877 material with actual labelled R881 curves."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns
from r874_actual_first_turn_and_complete_central_material import Book,Pause,plain,write
from r881_exact_finite_fourier_middle_cauchy_circles import fixed_cut
from r881_middle_circle_physical_tests import Shape,Shift,stored_coefficients,quick,point,pack
from r881_entire_angular_cover_and_normal_pairs import angular_cover,known_geometry,reflected_rings


def sha(raw):return hashlib.sha256(raw).hexdigest()


def cfg_tags(opt):
    m=list(opt["frequencies"])
    if m!=list(range(6,15)):raise ValueError("incomplete absolute angular-frequency list")
    return [[sign*k,w,b,z] for k in m for sign in (1,-1) for w in opt["low_factors"]
            for b in opt["phase_sixteenths"] for z in opt["vertical_centers"]]


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--config",type=Path,required=True)
    p.add_argument("--request-path",type=Path,required=True)
    args=p.parse_args()
    req=json.loads(args.request_path.read_bytes());opt=json.loads(args.config.read_bytes())
    if sha(args.config.read_bytes())!=req["source_sha256"][str(args.config)]:raise ValueError("configuration mismatch")
    root=Path("r881-paid-state");donor=root/"original-r877";old=donor/"state"
    parent=json.loads((old/"final.json").read_bytes());receipt=json.loads((donor/"complete-original-cost.json").read_bytes())
    hold=req["scope"]["parent"]
    if (parent["identity"]!=hold["identity"] or receipt["all_units"]!=1826 or
        receipt["all_exclusive_nanoseconds"]!=569395741 or parent["next_unstarted"] is not None):
        raise ValueError("original R877 account is incomplete")
    if not all(row["strict"] for row in parent["original_exact_C2_gate"].values()):
        raise ValueError("the source material distinctions are not the natural R877 ones")
    mat=parent["new_distinct_fixed_material"]
    if mat["new_material"]!="R877-a1over25-w6over25-fixed-two-angle-shoulder-v1":
        raise ValueError("different prescribed material")
    source_hashes={p:req["source_sha256"][p] for p in [*opt["numerical_sources"],str(args.config)]}
    identity=sha(plain([parent["identity"],source_hashes]).encode("ascii"))
    identity_file=root/"scientific-identity.json"
    if identity_file.exists() and json.loads(identity_file.read_bytes())["identity"]!=identity:
        raise ValueError("different resumed operator")
    write(identity_file,dict(identity=identity,parent=parent["identity"],source_hashes=source_hashes))
    b=Book(root,identity,opt["seconds"]);start=monotonic_ns()
    original_ids=set()
    def original(kind,key):
        oid=sha(plain([parent["identity"],kind,key]).encode("ascii"))
        row=json.loads((old/"units"/(oid+".json")).read_bytes())
        if (row["identity"]!=parent["identity"] or row["key"]!=key or row["kind"]!=kind or
            sha(plain(row["value"]).encode("ascii"))!=row["value_sha256"]):
            raise ValueError("the named original R877 operand failed")
        original_ids.add(oid)
        return row["value"]
    tags=cfg_tags(opt);strict=[];partial=[];survivors=[];full=[]
    report={"parent_identity":parent["identity"],"parent_complete_cost":receipt,
        "original_R874_complete_receipt":parent["original_complete_receipt"],"R851":parent["R851"],"R858":parent["R858"],
        "original_R877_true_rejections":parent["original_exact_C2_gate"],"candidate_count":len(tags),
        "accepted_full_closed_shells":0,"fixed_material":mat,"old_scientific_evaluations":0}
    try:
        cut=b.once("certified_true_U_one_middle_and_target_derivatives",[mat["new_material"]],lambda:fixed_cut(mat))
        report["cut"]=cut
        def make(base):
            rows=b.once("complete_actual_Laurent_operands_before_translation",base,
                        lambda:stored_coefficients(cut,base))
            return Shape(cut,base,rows)
        bases=[list(x) for x in dict.fromkeys(tuple(t[:3]) for t in tags)]
        for j,base in enumerate(bases):
            model=make(base)
            try:
                offers=b.once("real_proposal_angles_for_all_translated_candidates",
                              [base,opt["proposal_n"],opt["vertical_centers"]],
                              lambda:model.scout(opt["proposal_n"],opt["vertical_centers"]))
                for z in opt["vertical_centers"]:
                    tag=[*base,z]
                    check=b.once("rigorous_condition_at_actual_proposed_material_labels",[tag,opt["proposal_n"]],
                                 lambda:quick(Shift(model,z),offers[z]))
                    if check["strict"]:strict.append([tag,check["reason"]])
                    else:survivors.append(tag)
            finally:model.cell.cache_clear()
            if j%12==0:write(root/"screen-progress.json",dict(next_shape=j+1,strict_count=len(strict),survivors=survivors))
        write(root/"every_first_strict_witness_index.json",strict)
        write(root/"remaining_registered_cauchy_circles.json",survivors)
        rings=[]
        if survivors:
            N=opt["original_right_cells"]
            originals=[original("fixed_right_turn_signed_radius_increment",[mat["original_outer_cut_unit"],j,N]) for j in range(N)]
            rings=b.once("new_reflected_outside_meridian_height_bounds_using_original_signed_radius",[N],
                         lambda:reflected_rings(mat,originals))
        for ix,tag in enumerate(survivors):
            base_model=make(tag[:3]);model=Shift(base_model,tag[3])
            try:
                ac=b.once("complete_continuous_angle_or_its_exact_unpaid_frontier",[tag,opt["angular_limit"]],
                          lambda:angular_cover(b,model,tag,opt))
                if not ac["passed"]:
                    partial.append([tag,"angular or known diameter frontier"]);continue
                pairs=b.once("new_full_nonlocal_curve_and_marked_hard_body_frontier",
                             [tag,opt["pair_limit"],opt["per_root_boxes"]],
                             lambda:known_geometry(b,model,tag,ac,rings,opt))
                if not pairs["passed"]:
                    partial.append([tag,"ordered known-geometry frontier"]);continue
                n=opt["export_quarter_nodes"]
                # Rational material labels and all 2-jets are supplied; no old spatial basis truncation.
                rows=b.once("all_complete_periodic_cartesian_Cauchy_traces",
                            [tag,n],lambda:[pack(point(model,i,n)) for i in range(4*n)])
                name="cauchy-"+sha(plain(tag).encode())+".json"
                write(root/name,dict(tag=tag,quadrant_denominator=n,cut=cut,
                     exact_recipe="r881_exact_finite_fourier_middle_cauchy_circles.py::explicit_series",
                     grid="quadrant then tan((phi-quadrant*pi/2)/2)=j/n",rows=rows))
                full.append([tag,name])
            finally:
                base_model.cell.cache_clear()
                write(root/"geometry-progress.json",dict(active_index=ix,unresolved=partial,certified_middle_circles=full))
    except Pause:
        report["budget_reached"]=True
    finally:
        report.update(identity=identity,new_units=b.new,cache_reads=b.hit,new_exclusive_nanoseconds=b.cost,
            io_nanoseconds_this_invocation=b.io,run_wall_nanoseconds=monotonic_ns()-start,
            next_unstarted=b.front,distinct_old_right_cell_reads=len(original_ids),
            strict_count=len(strict),strict_types={v:sum(t==v for _,t in strict) for v in sorted(set(t for _,t in strict))},
            point_screen_survivors=len(survivors),unresolved_continuous_candidates=partial,
            certified_middle_circles=full,whole_spatial_closure=False,
            upper_diameter_assumption="Future connector lies in the certified cylinders' convex hull",
            full_self_and_mixed_root_frontier_saved=True)
        write(root/"final.json",report)
        print("R881_FINAL "+plain(report),flush=True)


if __name__=="__main__":main()

"""Attach already-paid actual curvature to the same complete Cartesian shoulder.

This only joins receipts. It does not integrate the frame, compute residuals,
subdivide angle boxes, or change the physical placement.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import shutil

SPATIAL_SOURCE="f6cd2ece3219641493c1657be0f510718751636dacb8ca83af911f5eafb796a2"
def sha(file):
    h=hashlib.sha256()
    with Path(file).open("rb") as f:
        for block in iter(lambda:f.read(1<<20),b""):h.update(block)
    return h.hexdigest()
def read(file):return json.loads(Path(file).read_text())
def rows(file):
    with Path(file).open() as f:return [json.loads(line) for line in f if line.strip()]
def ratio(word):return Fraction(int(word[0]),int(word[1]))
def require(test,message):
    if not test:raise ValueError(message)
def verify_sources(scripts,source_map):
    for name,want in source_map.items():
        require(Path(name).name==name,"Unexpected scientific source path")
        require(sha(scripts/name)==want,"Changed scientific source: "+name)
def verified_rows(folder,book,name,report):
    file=folder/name
    require(sha(file)==book["outputs"][name]==report["rows_sha256"],"Changed complete rows: "+name)
    return rows(file)
def run(scripts,paid,frame,angles,spatial):
    scripts=scripts.resolve();paid=paid.resolve();frame=frame.resolve();angles=angles.resolve();spatial=spatial.resolve()
    require(sha(scripts/"combine_cartesian_shoulder_geometry.cjs")==SPATIAL_SOURCE,"Changed original Cartesian combination source")
    metric_book=read(paid/"certificate-manifest.json");frame_book=read(frame/"frame-manifest.json")
    angle_book=read(angles/"angular-geometry-manifest.json")
    metric=read(paid/"metric.json");frame_report=read(frame/"frame.json");curvature=read(angles/"angular-geometry.json");position=read(spatial)
    require("paid_curvature" not in position,"The spatial receipt already has an explicit curvature attachment")
    require(metric_book["complete_original_shoulder"] and frame_book["complete_original_frame"] and
        angle_book["complete_original_shoulder_curvature"],"An original complete certificate remains unpaid")
    require(metric["whole_shoulder_metric_certificate"] and frame_report["whole_original_frame_certificate"] and
        curvature["actual_shoulder_curvature_certificate"] and curvature["complete_original_domain"] and
        position["whole_original_shoulder_spatial_certificate"],"A whole original domain is incomplete")
    for folder,book,name in [(paid,metric_book,"metric.json"),(frame,frame_book,"frame.json"),(angles,angle_book,"angular-geometry.json")]:
        require(sha(folder/name)==book["outputs"][name],"Changed paid report: "+name)
    require(angle_book["geometry"]==curvature,"Angular result differs from its completed manifest")
    require(angle_book["identity"]["paid_manifest_sha256"]==sha(paid/"certificate-manifest.json"),"Curvature used another metric manifest")
    require(position["identity"]["metric_manifest_sha256"]==sha(paid/"certificate-manifest.json") and
        position["identity"]["frame_manifest_sha256"]==sha(frame/"frame-manifest.json"),"Spatial result used different complete inputs")
    require(position["identity"]["source_sha256"]==SPATIAL_SOURCE,"Spatial report has another mathematical source")
    field=metric_book["identity"]["field_sha256"];curve=metric_book["identity"]["original_curve"]
    require(frame_book["identity"]["field_sha256"]==field==angle_book["identity"]["field_sha256"]==
        metric["identity"]["field_sha256"]==frame_report["identity"]["field_sha256"]==position["identity"]["field_sha256"],"Different original finite fields")
    require(curvature["identity"]["metric"]==metric["identity"],"Curvature and metric trial or true partition differ")
    require(frame_book["identity"]["original_curve"]==curve==frame_report["identity"]["curve"]==position["identity"]["curve"],"Different original Cartesian curve")
    require(all(frame_book["identity"]["inputs"].get(k)==v for k,v in metric_book["identity"]["inputs"].items()),"Different original problem inputs")
    require(metric["initial"]["exact_mean_shift"]==frame_report["initial"]["exact_mean_shift"],"Different original constant mean")
    require(curvature["identity"]["angular_boxes"]==angle_book["identity"]["angular_boxes"],"Different complete angle partition")
    for source_map in [angle_book["identity"]["sources"],curvature["identity"]["sources"],metric["identity"]["source_sha256"],frame_report["identity"]["source_sha256"]]:
        verify_sources(scripts,source_map)
    require(all(report["scale_bits"]==240 for report in [metric,frame_report,curvature,position]),"Different exact integer scales")
    count=metric_book["partition"]["cells"]
    require(all(report["completed_cells"]==count for report in [metric,frame_report,curvature,position]) and
        curvature["paid_metric_cells"]==count,"Different complete cell counts")
    end=ratio(metric["physical_end"])
    require(all(ratio(report["physical_end"])==end for report in [frame_report,curvature,position]) and
        ratio(curvature["covered_end"])==end,"Different original physical endpoints")
    metric_rows=verified_rows(paid,metric_book,"metric.json.rows.jsonl",metric)
    frame_rows=verified_rows(frame,frame_book,"frame.json.rows.jsonl",frame_report)
    angle_rows=verified_rows(angles,angle_book,"angular-geometry.json.rows.jsonl",curvature)
    spatial_rows_file=Path(str(spatial)+".rows.jsonl")
    require(sha(spatial_rows_file)==position["rows_sha256"],"Changed complete spatial rows")
    spatial_rows=rows(spatial_rows_file)
    require(all(len(v)==count for v in [metric_rows,frame_rows,angle_rows,spatial_rows]),"Missing common closed cells")
    previous=Fraction(0);largest=0
    for i,(mr,fr,kr,sr) in enumerate(zip(metric_rows,frame_rows,angle_rows,spatial_rows)):
        left=ratio(mr["left"]);right=ratio(mr["right"])
        require(left==previous and right>left,"Gap or overlap in the original physical partition")
        for row in [mr,fr,kr,sr]:
            require(row["cell"]==i and row["scale_bits"]==240 and ratio(row["left"])==left and
                ratio(row["right"])==right,"Paid angle and Cartesian cells do not agree")
        require(kr["state"]["A"]==mr["A"] and kr["state"]["B"]==mr["B"],"Original posterior propagation changed")
        k=int(kr["curvature_upper"]);require(k>=0 and int(kr["hmin"])>0,"Unpaid actual tangent orientation")
        largest=max(largest,k);previous=right
    require(previous==end and largest==int(curvature["principal_curvature_upper"]),"Incomplete actual curvature maximum")
    original_sha=sha(spatial);copy=spatial.with_name(spatial.stem+".spatial-only"+spatial.suffix)
    if copy.exists():require(sha(copy)==original_sha,"Preserve the original spatial-only receipt")
    else:shutil.copyfile(spatial,copy)
    attached=dict(complete_same_original_shoulder=True,field_sha256=field,original_curve=curve,
        angular_manifest_sha256=sha(angles/"angular-geometry-manifest.json"),angular_result_sha256=sha(angles/"angular-geometry.json"),
        angular_rows_sha256=curvature["rows_sha256"],angular_boxes=curvature["identity"]["angular_boxes"],completed_cells=count,
        principal_curvature_upper=str(largest),principal_curvature_decimal_upper=curvature["principal_curvature_decimal_upper"],
        scale_bits=240,spatial_only_sha256=original_sha,spatial_only_file=copy.name,join_source_sha256=sha(__file__),
        recomputed_frame=False,recomputed_curvature=False,physical_alignment_changed=False)
    output={**position,"paid_curvature":attached,"principal_curvature_upper":str(largest),
        "principal_curvature_decimal_upper":curvature["principal_curvature_decimal_upper"],
        "whole_original_shoulder_curvature_certificate":True,"closed_surface_complete":False}
    temp=spatial.with_name(spatial.name+".next");temp.write_text(json.dumps(output,indent=2)+"\n");temp.replace(spatial)
    print(json.dumps(dict(stage="join_paid_cartesian_and_curvature",field=field,completed_cells=count,
        radius=output["maximum_radius_decimal_upper"],support=output["minimum_support_decimal_lower"],
        curvature=output["principal_curvature_decimal_upper"],sha256=sha(spatial),closed_surface_complete=False)),flush=True)
    return output
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ["scripts","paid","frame","angles","spatial"]:ap.add_argument("--"+name,type=Path,required=True)
    a=ap.parse_args();run(a.scripts,a.paid,a.frame,a.angles,a.spatial)
if __name__=="__main__":main()

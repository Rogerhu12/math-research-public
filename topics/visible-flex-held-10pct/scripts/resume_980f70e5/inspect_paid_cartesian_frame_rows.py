"""Read paid Cartesian rows and separate their exact propagation ledger.

This never changes a trial or computes new residuals. Decimal entries are directed
enclosures of exact rational sums. Fourier discard is only the stored diagnostic.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

def sha(p):
    h=hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda:f.read(1<<20),b""):h.update(b)
    return h.hexdigest()
def read(p):return json.loads(Path(p).read_text())
def ceil(q):return -((-q.numerator)//q.denominator)
def ratio(q):return F(int(q[0]),int(q[1]))
def decimal(q,digits=24):
    ten=10**digits
    lo=(q.numerator*ten)//q.denominator
    hi=ceil(q*ten)
    def fmt(v):
        s=str(abs(v)).zfill(digits+1)
        return ("-" if v<0 else "")+s[:-digits]+"."+s[-digits:]
    return [fmt(lo),fmt(hi)]
def pair(q):return [str(q.numerator),str(q.denominator)]
def require(b,m):
    if not b:raise ValueError(m)
def run(root,out):
    book=read(root/"frame-manifest.json");report=read(root/"frame.json")
    for name in ["frame.json","frame.json.rows.jsonl","cartesian.trial.manifest.json"]:
        require(sha(root/name)==book["outputs"][name],"Changed paid file: "+name)
    require(report["whole_original_frame_certificate"] and report["complete_original_domain"],"Incomplete original frame")
    require(sha(root/"frame.json.rows.jsonl")==report["rows_sha256"],"Changed rows")
    trial=read(root/"cartesian.trial.manifest.json")
    require(trial["trial_sha256"]==report["identity"]["cartesian_trial_sha256"] and trial["context_sha256"]==report["identity"]["cartesian_context_sha256"],"Different finite trial")
    rows=[json.loads(x) for x in (root/"frame.json.rows.jsonl").read_text().splitlines() if x.strip()]
    require(len(rows)==report["completed_cells"],"Incomplete paid rows")
    scale=1<<240
    E=int(report["initial"]["frame_error"]);X=int(report["initial"]["position_error"])
    startE=E;startX=X;previous=F(0)
    integrals={k:F(0) for k in ["frame_defect","position_defect","position_from_frame","position_local_frame_growth","frame_rounding","position_rounding"]}
    detail=[]
    for i,row in enumerate(rows):
        left=ratio(row["left"]);right=ratio(row["right"]);w=right-left
        require(row["cell"]==i and row["scale_bits"]==240 and left==previous and w>0,"Changed physical closed cells")
        ef=int(row["frame_residual"]);ex=int(row["position_residual"])
        require(ef>=0 and ex>=0,"Negative residual majorant")
        de=ceil(ef*w);dx=ceil((E+ex)*w)+ceil(ef*w*w/2)
        require(E+de==int(row["frame_error"]) and X+dx==int(row["position_error"]),"Original recurrence does not reproduce exactly")
        terms={"frame_defect":ef*w,"position_defect":ex*w,"position_from_frame":E*w,"position_local_frame_growth":ef*w*w/2,
               "frame_rounding":F(de)-ef*w,"position_rounding":F(dx)-(E+ex)*w-ef*w*w/2}
        for k,v in terms.items():integrals[k]+=v/scale
        detail.append(dict(cell=i,original_cell=row["original_cell"],subcell=row["subcell"],left=row["left"],right=row["right"],
            width=pair(w),frame_residual=ef,position_residual=ex,frame_increment=de,position_increment=dx))
        E+=de;X+=dx;previous=right
    require(previous==ratio(report["physical_end"]) and E==int(report["final_frame_error"]) and X==int(report["final_position_error"]),"Final exact propagation mismatch")
    def top(key):
        return [{**{k:v for k,v in z.items() if k not in ["frame_residual","position_residual","frame_increment","position_increment"]},
                 key:str(z[key]),"decimal_enclosure":decimal(F(z[key],scale))} for z in sorted(detail,key=lambda z:z[key],reverse=True)[:12]]
    answer=dict(kind="HELD10-PAID-FRAME-LEDGER-v1",frame_manifest_sha256=sha(root/"frame-manifest.json"),frame_report_sha256=sha(root/"frame.json"),
        identity=report["identity"],rows_sha256=report["rows_sha256"],complete_original_domain=True,cells=len(rows),scale_bits=240,
        original_recurrence_reproduced_exactly=True,
        initial_frame_error=decimal(F(startE,scale)),initial_position_error=decimal(F(startX,scale)),
        final_frame_error=decimal(F(E,scale)),final_position_error=decimal(F(X,scale)),
        integrated_terms={k:{"rational":pair(v),"decimal_enclosure":decimal(v)} for k,v in integrals.items()},
        top_frame_increment=top("frame_increment"),top_frame_residual=top("frame_residual"),top_position_increment=top("position_increment"),
        original_trial=dict(degree=trial["degree"],subcells=trial["subcells"],retained_order=trial["order"],rays=trial["rays"],
            largest_discarded_sample_coefficient=trial["largest_discarded_sample_coefficient"],maximum_step=trial["maximum_step"],
            numerical_discard_is_not_an_enclosure=True),
        residual_component_decomposition_available=False,recomputed_residuals=False,recomputed_frame=False,
        uniform_errors_are_C0_only=True,source_sha256=sha(__file__))
    out.write_text(json.dumps(answer,indent=2)+"\n")
    print(json.dumps({k:answer[k] for k in ["kind","frame_report_sha256","cells","initial_frame_error","initial_position_error","final_frame_error","final_position_error","integrated_terms","original_trial"]}),flush=True)
    return answer
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--frame",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
    a=ap.parse_args();run(a.frame,a.out)

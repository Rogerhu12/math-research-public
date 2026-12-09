"""A sharper continuous initial diameter of the selected physical update, using only its frozen difference body and coefficients."""
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
from math import ceil
import json
import numpy as np
from flint import arb,ctx
import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as exact
import r940_keep_directional_torus_support_widths_joint_with_both_registered_control_hulls_under_every_actual_affine_update as joint

BASE="initial-affine-shape-and-local-material-update-on-the-true-121-phase-torus"
JOIN="joined-material-shears-and-recentered-true-affine-torus-worlds"
CHILD="whole-physical-successor-of-the-two-marked-periodic-shears-and-two-real-affine-shape-steps"
OUT="projected-residual-widths-and-the-actual-refined-initial-torus-diameter"
def A(q):
    if isinstance(q,Q):return arb(q.numerator)/q.denominator
    return arb(int(q))
def upper(x):
    den=10**10;y=ceil(float(x.upper())*den)
    while not arb(y)/den>=x:y+=1
    return Q(y,den)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mag(a):return dot(a,a).sqrt()
def row(x,M):return [dot(x,c) for c in zip(*M)]
def coeff(x):return np.vectorize(exact.exact,otypes=[object])(x)
def main():
    ctx.prec=171
    bank=json.loads(exact.unique("true-initial-difference-body-directional-cover.json").read_text())
    report=json.loads(exact.unique(CHILD+".json").read_text())
    if not report["complete"] or not report["best"] or report["source"]!=48233595510:raise ValueError("missing actual physical choice")
    with np.load(exact.unique(BASE+".npz")) as g,np.load(exact.unique(JOIN+".npz")) as j,np.load(exact.unique(CHILD+".npz")) as c:
        before=[g["physical_material_coefficients"],*j["physical_layers"]];after=c["physical_material_coefficients"]
    B=np.zeros((138,3),object)
    for field in before:
        u=coeff(field[0]);B=B+B@u[135:]+u
    v=coeff(after[0]);tail=np.eye(3,dtype=int)+v[135:]
    ca=(B[:135]@tail).tolist();cb=v[:135].tolist();delta=(np.eye(3,dtype=int)+B[135:])@tail-np.eye(3,dtype=int)
    M=[[A(a) for a in rr] for rr in delta]
    norm=mag(sum(M,[]));osc=exact.control_diameter(ca)+exact.control_diameter(cb)
    bank2=SimpleNamespace(unit=[],margin=A(Q(bank["ambient_margin"])))
    for q,m,b in bank['directions']:
        z=[A(x) for x in q];n=mag(z)
        bank2.unit.append(([x/n for x in z],A(Q(b,bank['unit'])),2*arb(2).sqrt()/m))
    core=SimpleNamespace(dot=dot);parent=SimpleNamespace(upper=upper,row_vector=row,magnitude=mag)
    proof=joint.price(bank2,M,ca,cb,osc,norm,core,parent,SimpleNamespace(A=A))
    old=report['best']['directed_endpoints'];Dold=Q(old["global_D0_upper"]);Dnew=proof['upper']
    if abs(Dold-proof['separate'])>Q(1,10**9) or Dnew>Dold:raise ArithmeticError(("frozen physical reference",Dold,proof))
    E=Q(old["global_image_motion_lower"])+(Dold-Dnew)/2
    mat=Q(old["global_material_motion_lower"])
    out=dict(physical_run=48234142864,difference_body_source=48229319216,reference_upper=str(Dold),sharper_upper=str(Dnew),
             improvement=str(Dold-Dnew),material_lower=str(mat),image_lower=str(E),macro_slack_lower=str(mat-3*Dnew/10),
             sufficient_reach_for_this_physical_initial_diameter=str(Dnew/10),working_radius="191/200",
             genuine_direction_count=proof["directions"],directions_requiring_residual_widths=proof["refined"],
             scalar_separation_upper=str(proof["separate"]),no_global_reach_inference=True)
    Path(OUT+".json").write_text(json.dumps(out,indent=2))
    print("RESULT "+json.dumps(out,separators=(",",":")),flush=True)
if __name__=="__main__":
    main()

"""New whole hard-region diameter bound from the already certified true waist cache."""
import hashlib,json,math,sys,time
from pathlib import Path
from fractions import Fraction
import numpy as np
from flint import arb,ctx
from directed_waist_primitives import binary
from direct_core_certificate import lower,upper
from directed_core_ring import I

def sha(path):
    with path.open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()

def save(path,value):path.write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_bytes());out.mkdir(exist_ok=True)
    began=time.perf_counter();ctx.prec=cfg["precision_bits"]
    for key in ("waist_Taylor","first_bounds","world"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("An actual retained input changed: "+key)
    waist=json.loads((root/cfg["waist_summary_member"]).read_bytes())
    first=json.loads((root/cfg["first_summary_member"]).read_bytes())
    waist_input=json.loads((root/"waist_parent/resolved-effective-input.json").read_bytes())
    first_input=json.loads((root/"first_parent/resolved-effective-input.json").read_bytes())
    if waist["true_waist_Taylor_sha256"]!=cfg["waist_Taylor_sha256"]:raise ArithmeticError("True waist cache binding changed")
    if waist["actual_position_sha256"]!=cfg["position_sha256"] or first["actual_position_sha256"]!=cfg["position_sha256"]:
        raise ArithmeticError("The inherited continuous waist certificates belong to another object")
    if first["status"]!="complete_continuous_entrance_bounds" or first["unproved_rectangles"]!=0 or first["depth_cell"]!=0:
        raise ArithmeticError("The inherited complete entrance certificate is missing")
    if first["bounds_sha256"]!=cfg["first_bounds_sha256"]:raise ArithmeticError("The inherited curvature array binding changed")
    for effective in (waist_input,first_input):
        if effective["primitive_sha256"]!=cfg["primitive_sha256"]:raise ArithmeticError("The true primitive waist changed")
    if first_input["waist_Taylor_sha256"]!=cfg["waist_Taylor_sha256"]:raise ArithmeticError("The entrance uses another waist cache")
    with np.load(root/cfg["first_bounds_member"],allow_pickle=False) as data:
        if int(data["angular_cells"])!=16384 or not np.all(data["proved_mask"]):
            raise ArithmeticError("The inherited full-angle curvature cover is incomplete")
        kaplo=float(np.min(data["kappa_lower"]))
    if not kaplo>0:raise ArithmeticError("The true initial curvature is not bounded away from zero")
    with np.load(root/cfg["waist_Taylor_member"],allow_pickle=False) as data:
        lo=data["low"].copy();hi=data["high"].copy();rem=data["remainder"].copy()
        if int(data["angular_cells"])!=16384 or int(data["total_degree"])!=6 or lo.shape!=(4,3,7,16384):
            raise ArithmeticError("The actual true-waist Taylor convention changed")
    if not np.all(np.isfinite(lo)) or not np.all(np.isfinite(hi)) or not np.all(np.isfinite(rem)) or np.any(rem<0):
        raise ArithmeticError("Invalid certified Taylor arrays")
    # Each stored polynomial is valid on the entire normalized angular cell [-1,1].
    # All seven coefficients and its full retained remainder are used.
    U=I(-1.,1.);coordinates=[]
    for component in (0,2):
        value=I(lo[0,component,6],hi[0,component,6])
        for degree in range(5,-1,-1):value=value*U+I(lo[0,component,degree],hi[0,component,degree])
        value=value+I(-rem[0,component],rem[0,component]);coordinates.append(value)
    radius2=coordinates[0].square()+coordinates[1].square()
    radius2_upper=float(np.max(radius2.hi))
    with np.load(root/cfg["world_member"],allow_pickle=False) as data:
        if str(data["exact_waist_primitive_sha256"])!=cfg["primitive_sha256"]:raise ArithmeticError("World and true waist disagree")
        height=float(data["exact_Cauchy_height"])
        if float(data["blend_core"])!=.02 or float(data["blend_end"])!=.45:raise ArithmeticError("The actual physical Cauchy interface changed")
    if not math.isfinite(height) or height<0:raise ArithmeticError("Invalid frozen physical height")
    lam=arb(3)/25;Z=arb(9)/20;M=arb(303);M0=1/binary(kaplo)
    J2=1+lam**2*Z**4/6;eta=1-M0**2*lam**4*Z**6/9
    if not lower(eta)>0:raise ArithmeticError("The existing regular continuation comparison is not positive")
    true_M=M0*J2.sqrt()/eta.sqrt()
    if not upper(true_M)<303:raise ArithmeticError("The same existing true GC continuation does not fit M=303")
    displacement=M*lam**2*Z**4/12
    cylinder_radius=(binary(radius2_upper)+binary(height)**2).sqrt()
    shoulder_reference_radius=(binary(radius2_upper)+(binary(height)+Z)**2).sqrt()
    hard_radius=shoulder_reference_radius+displacement;diameter=2*hard_radius
    exact_disp=Fraction(303)*Fraction(3,25)**2*Fraction(9,20)**4/12
    hn,hd=height.as_integer_ratio()
    np.savez_compressed(out/"actual-whole-waist-radius-squared-upper.npz",
        squared_radius_upper=radius2.hi,angular_cells=np.asarray(16384),all_cells_proved=np.ones(16384,dtype=bool))
    result=dict(status="complete_continuous_hard_column_and_true_shoulder_bound",
        primitive_sha256=cfg["primitive_sha256"],waist_Taylor_sha256=cfg["waist_Taylor_sha256"],
        inherited_entrance_bounds_sha256=cfg["first_bounds_sha256"],actual_height_source_world_sha256=cfg["world_sha256"],
        angular_cells=16384,all_true_waist_cells_enclosed=True,
        actual_height_binary_numerator=hn,actual_height_binary_denominator=hd,
        whole_true_waist_radius_squared_upper=radius2_upper,whole_true_waist_radius_upper=upper(binary(radius2_upper).sqrt()),
        reused_whole_waist_curvature_lower=kaplo,existing_true_GC_continuation_M_upper=upper(true_M),
        exact_M=303,lambda_numerator=3,lambda_denominator=25,depth_numerator=9,depth_denominator=20,
        true_normal_turn_position_error_upper=upper(displacement),
        exact_position_budget_numerator=exact_disp.numerator,exact_position_budget_denominator=exact_disp.denominator,
        bare_column_diameter_upper=upper(2*cylinder_radius),
        full_true_shoulder_reference_diameter_upper=upper(2*shoulder_reference_radius),
        entire_bare_column_and_both_true_shoulders_diameter_upper=upper(diameter),
        strict_diameter_below_89_over_10=bool(diameter<arb(89)/10),
        radius_array_sha256=sha(out/"actual-whole-waist-radius-squared-upper.npz"),
        only_actual_retained_certificate_arrays_read=True,no_old_PDE_DFT_curvature_cover_or_world_optimization_repeated=True,
        position_bound_uses_only_V_z_equals_nN_over_J=True,
        no_outer_cap_whole_closed_diameter_reach_or_completion_claimed=True,
        wall_seconds=time.perf_counter()-began)
    save(out/"actual-whole-hard-region-diameter-summary.json",result)
    print("ACTUAL_WHOLE_HARD_REGION_DIAMETER_RESULT",json.dumps(result,allow_nan=False),flush=True)

if __name__=="__main__":main()

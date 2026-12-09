"""Measure a rigorous nonzero residual of the frozen shared-jet C2 core.

This pays the distinct lower-residual question; it does not repeat the
already completed 4096-cell upper certificate or solve any Cauchy PDE.
"""
import hashlib,json,math,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
from direct_core_certificate import TrueWaist,exact_cell,six_control_nets,binary,dot,upper,lower

def sha(path):
    with Path(path).open("rb") as handle:return hashlib.file_digest(handle,"sha256").hexdigest()
def center_value(net):
    nz,nu=net.shape[:2];out=np.array([arb(0) for _ in range(3)],dtype=object)
    for i in range(nz):
        for j in range(nu):
            weight=arb(math.comb(nz-1,i)*math.comb(nu-1,j))/2**(nz+nu-2)
            out+=net[i,j]*weight
    return out
def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter();ctx.prec=cfg["precision_bits"]
    for key in ("primitive","shared"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("A frozen exact-core input changed")
    with np.load(root/cfg["shared_member"],allow_pickle=False) as f:
        shared=np.asarray(f["shared_correction_jets"]);z=np.asarray(f["exact_binary_z_nodes"])
        N=int(f["angular_node_count"])
        if not bool(f["angular_nodes_are_exact_two_pi_k_over_N"]):raise ArithmeticError("The exact angular grid changed")
        if str(f["exact_waist_primitive_sha256"])!=cfg["primitive_sha256"]:raise ArithmeticError("The exact shared core's waist changed")
    waist=TrueWaist(root/cfg["primitive_member"],N);R=waist.R;hu=2*arb.pi()/N
    lam=arb(cfg["lambda_numerator"])/cfg["lambda_denominator"];c=lam**2/6
    best=arb(0);best_record=None;lower_rows=[];upper_rows=[]
    for iu in range(N):
        # This tiny certified angle interval includes the exact middle point.
        # Its extra width is retained in every interval, never discarded.
        _,T,_,_=waist.on_angular_box(iu,60,2**59)
        for iz in range(len(z)-1):
            left=binary(z[iz]);hz=binary(z[iz+1])-left;zz=left+hz/2
            nets=six_control_nets(exact_cell(shared,iz,iu,hz,hu),hz,hu)
            _,U,V,_,_,_=[center_value(net) for net in nets]
            j2=1+c*zz**4;ellz=1/j2.sqrt()
            e11=(2*R*dot(T,U)+dot(U,U)-R**2*c*zz**4)/(R**2*j2)
            e12=(R*dot(T,V)+ellz*U[1]+dot(U,V))/R
            e22=j2*(2*ellz*V[1]+dot(V,V))
            entries=(e11,e12,e22)
            lo=max(abs(e).lower() for e in entries)
            lower_rows.append([lower(e) for e in entries]);upper_rows.append([upper(e) for e in entries])
            if lo>best:
                best=lo
                best_record=dict(angular_cell=iu,depth_cell=iz,
                    exact_angle_over_two_pi_numerator=2*iu+1,exact_angle_over_two_pi_denominator=2*N,
                    exact_depth_numerator=str(((Fraction.from_float(float(z[iz]))+Fraction.from_float(float(z[iz+1])))/2).numerator),
                    exact_depth_denominator=str(((Fraction.from_float(float(z[iz]))+Fraction.from_float(float(z[iz+1])))/2).denominator),
                    exact_depth_expression="(binary(left_saved_z_node)+binary(right_saved_z_node))/2",
                    original_left_z=float(z[iz]),original_right_z=float(z[iz+1]),
                    full_relative_Gram_entries=[str(e) for e in entries],
                    entry_absolute_value_strict_lower=lower(lo),
                    spectral_norm_at_this_actual_exact_point_strict_lower=lower(lo))
    np.savez_compressed(out/"frozen-shared-core-center-residual-enclosures.npz",
                        relative_Gram_entry_lowers=np.asarray(lower_rows),
                        relative_Gram_entry_uppers=np.asarray(upper_rows))
    result=dict(exact_frozen_shared_jet_member_sha256=cfg["shared_sha256"],
                exact_primitive_member_sha256=cfg["primitive_sha256"],precision_bits=cfg["precision_bits"],
                tested_exact_interior_points=N*(len(z)-1),best_actual_point=best_record,
                whole_core_error_has_this_strict_lower=lower(best),
                the_existing_whole_core_one_ppm_upper_certificate_is_unchanged=True,
                exact_shared_Hermite_definition_not_modified=True,
                no_Cauchy_PDE_or_old_direction_repeated=True,
                no_pointwise_lower_bound_transferred_to_all_other_material_registrations=True,
                no_claim_against_the_exact_analytic_Gauss_Codazzi_solution=True,
                sample_enclosures_sha256=sha(out/"frozen-shared-core-center-residual-enclosures.npz"),
                wall_seconds=time.perf_counter()-began)
    (out/"frozen-shared-core-positive-residual-summary.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print("FROZEN_SHARED_HERMITE_CORE_ACTUAL_RESIDUAL_LOWER",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":main()

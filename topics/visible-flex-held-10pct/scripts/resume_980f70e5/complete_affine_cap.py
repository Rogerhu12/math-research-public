"""Enclose the actual finite polar cap with its own metric, physical frame, curvature, and positional support."""
import argparse
from fractions import Fraction as Q
from math import isqrt, inf, nextafter
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "resume_a1252693"
sys.path.insert(0, str(OLD / "twofold"))
from e459_feedback import digest, read, run, write


def sqrt_upper(x):
    """Round the nonnegative rational square root upward to 220 fractional bits."""
    assert x >= 0
    scale = 1 << 220
    sq = x * scale**2
    root = isqrt(sq.numerator // sq.denominator)
    return Q(root + int(root**2 < sq), scale)


def upper(x):
    return nextafter(float(x), inf)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("field", "geometry", "out"):
        parser.add_argument("--"+name, type=Path, required=True)
    parser.add_argument("--native", type=Path, help="Authenticated quad native view from quad_affine_native.py")
    parser.add_argument("--template-certificate", type=Path)
    parser.add_argument("--phase", choices=("all", "annulus", "core"), default="all")
    parser.add_argument("--curvature-sub", type=int, default=3)
    parser.add_argument("--quarter", type=int, default=1024)
    parser.add_argument("--pole-height", type=Q,
                        help="Place the polar origin this exact height above a chosen Cartesian origin and enclose its own rim")
    a = parser.parse_args()
    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    field, geometry = a.field.resolve(), a.geometry.resolve()
    fsha, gsha = digest(field), digest(geometry)
    with np.load(field) as ds:
        metric = str(ds["geometry"].item())
        radius = Q(float(ds["R"]))
    rows = [r for r in read(field.parent/"history.json") if r.get("accepted") and r.get("field_sha256")==fsha]
    assert len(rows)==1 and rows[0]["metric"]==metric and rows[0]["geometry_file_sha256"]==gsha
    request = dict(field=fsha,geometry=gsha,metric=metric,curvature_sub=a.curvature_sub,quarter=a.quarter)
    if (out/"annulus-input.json").is_file():
        assert request == read(out/"annulus-input.json")
    else:
        write(out/"annulus-input.json",request)
    ledger = out/"commands.jsonl"
    def produce(path, module, *args):
        if not path.is_file():
            run(ledger,module.name,module,*args)
        return read(path)
    geo, tail = OLD/"geometry", OLD/"tail"
    cartan, curvature = out/"cartan.json", out/"curvature.json"
    if a.phase in ("annulus","all"):
        cart = produce(cartan,geo/"affine_macro_cartan.py","--field",field,"--geometry",geometry,"--bits",224,"--out",cartan)
        assert cart["field_sha256"]==fsha and cart["geometry_file_sha256"]==gsha and cart["geometry_sha256"]==metric
        cur = produce(curvature,geo/"affine_macro_curvature.py","--field",field,"--geometry",geometry,"--metric",cartan,
                      "--sub",a.curvature_sub,"--quarter",a.quarter,"--out",curvature)
        assert cur["field_sha256"]==fsha and cur["cartan_sha256"]==digest(cartan)
        assert cur["physical_radius_height_jets_sha256"]==cart["physical_radius_height_jets_sha256"]
        if a.phase=="annulus":
            return
    if a.native is None or a.template_certificate is None:
        parser.error("--native and --template-certificate are required for the physical core")
    view = a.native.resolve()
    native, root, jets = view/"native", view/"root", view/"jets"
    cut, wire = view/"independent-cut/boundary.npz", view/"final-wire"
    status = read(view/"result.json")
    assert (status["field"],status["geometry"],status["metric"])==(fsha,gsha,metric)
    assert status["reentry"]["accepted"] and max(status["original_blocks"].values())<1e-9
    cert = a.template_certificate.resolve()
    assert read(cert)["config_sha256"]==read(native/"binding.json")["template"]
    for name,key in ((root/"verified-state.npz","root"),(root/"node-tangents.npz","tangents"),
                     (wire/"004.input","input"),(wire/"004.output","output"),(cut,"cut"),
                     (root/"return.json","quad_return")):
        assert digest(name)==status[key]
    core_request = dict(**request,root=status["root"],cut=status["cut"],quad_return=status["quad_return"],
                        input=status["input"],output=status["output"],template_certificate=digest(cert))
    if (out/"core-input.json").is_file():
        assert core_request==read(out/"core-input.json")
    else:
        write(out/"core-input.json",core_request)
    collar, circles = out/"canonical", out/"circles"
    c = produce(collar/"return.json",tail/"q151_canonical_collar.py","--native",native,"--root",root,
                "--boundary",cut,"--field",field,"--wires",wire,"--out",collar)
    assert c["source_state"]==status["root"] and c["original_FJ_wire_pair_verified"] and c["cut_boundary"]==status["cut"]
    produce(circles/"return.json",tail/"q151_core_circle_readback.py","--work",native,"--root",root,
            "--cut-jets",jets/"jets.json","--collar",collar,"--out",circles)
    deep_file, seam_file = out/"continuous.json",out/"repaired-first-span.json"
    deep=produce(deep_file,tail/"q151_core_hull.py","--work",native,"--circles",circles,"--collar",collar,
                 "--geometry",geometry,"--template-certificate",cert,"--out",deep_file)
    assert deep["field"]==fsha and deep["metric"]==metric and deep["source_state"]==status["root"]
    assert deep["original_FJ_input"]==status["input"] and deep["original_FJ_output"]==status["output"]
    seam=produce(seam_file,tail/"q151_splice_first_span.py","--field",field,"--geometry",geometry,
                 "--deep-frame",deep_file,"--circles",circles,"--cut-jets",jets/"jets.json","--work",native,"--out",seam_file)
    assert seam["left_common_vertical_twojet"] and seam["right_common_vertical_twojet"] and seam["exact_target_meridian_common_twojet"]
    if a.phase=="core":
        return
    actual_file = out/"registered-cap.json"
    joint=produce(actual_file,geo/"rebind_repaired_first_span.py","--field",field,"--geometry",geometry,
                  "--cartan",cartan,"--curvature",curvature,"--deep-frame",deep_file,
                  "--native-return",cut.with_name("return.json"),"--corrected-first-span",seam_file,"--out",actual_file)
    assert joint["source_state"]==status["root"] and joint["corrected_first_span"]==digest(seam_file)
    maxima=deep["maxima"]
    eps=max(Q(maxima["metric"]["dyadic_upper"]),Q(joint["complete_registered_annular_metric_upper"]))
    K=max(Q(maxima["K"]["dyadic_upper"]),Q(joint["complete_registered_annular_curvature_upper"]))
    assert 0<=eps<1 and 0<Q(cart["lower_D"])<=1
    # On [r1,R] the measured height is unchanged and the horizontal frame is the real transported frame.
    # g_rr=1+w^2. The tensor metric bound gives |X_r| <= sqrt((1+eps)*g_rr).
    # g^{-1}(df,df)=1-D_f gives |f_r| <= sqrt(g_rr*(1-D_f)).
    r1=Q(seam["frame_radius"])
    assert 0<r1<radius
    E=1+Q(cart["max_abs_background_slope"])**2
    length=(radius-r1)*sqrt_upper((1+eps)*E)
    height=(radius-r1)*sqrt_upper(E*(1-Q(cart["lower_D"])))
    rho=max(Q(maxima["radius_support"]["dyadic_upper"]),Q(seam["horizontal_radius_support"])+length)
    Z=max(Q(maxima["absolute_Z_support"]["dyadic_upper"]),Q(seam["absolute_Z_support"])+height)
    # |proj_xy n|^2 is the induced-metric squared gradient of the height.
    # In the small genuine inner disk, start with the vertical normal on the fixed flat cuff
    # and integrate |dn/ds| <= K along a material radius of length <= deep_length.
    # The actual deep cutoff is strictly below the first shared knot r1.
    lower_D=min(Q(seam["lower_D"]),Q(cart["lower_D"]))
    deep_length=r1*sqrt_upper((1+eps)*(1+Q(deep["background_abs_w"])**2))
    tilt=max(K*deep_length,sqrt_upper((1-lower_D)/(1-eps)))
    assert 0<=tilt<1
    ns=sqrt_upper(1-tilt*tilt)
    if ns*ns>1-tilt*tilt:
        ns-=Q(1,1<<220)
    assert 0<ns and ns*ns<=1-tilt*tilt
    # For an origin a units below the pole and a>=Z, support is >= a*ns-(Z*ns+rho*tilt).
    support_loss=Z*ns+rho*tilt
    result=dict(**core_request, cartan=digest(cartan), curvature=digest(curvature), deep=digest(deep_file),
                splice=digest(seam_file), registered=digest(actual_file), metric_upper=upper(eps), K_upper=upper(K),
                positive_fixed_cuff=deep["fixed_cuff_bounds"], left_vertical_twojet=seam["left_common_vertical_twojet"],
                right_vertical_twojet=seam["right_common_vertical_twojet"], physical_radial_jet=seam["exact_target_meridian_common_twojet"],
                polar_horizontal_radius_upper=upper(rho), polar_absolute_height_upper=upper(Z),
                polar_containing_radius_upper=upper(sqrt_upper(rho*rho+Z*Z)),
                horizontal_unit_normal_upper=upper(tilt), upward_unit_normal_lower=nextafter(float(ns),-inf),
                support_affine_origin_below_pole=dict(minimum_vertical_offset=upper(Z),
                    offset_coefficient_lower=nextafter(float(ns),-inf),subtracted_constant_upper=upper(support_loss)),
                radial_length_from_first_shared_knot_to_rim_upper=upper(length),
                absolute_height_change_from_first_shared_knot_to_rim_upper=upper(height),
                frame=deep["frame_gauge"], field_scope="One finite reconstructed C2 polar disk with its own exact metric target and frame; the physical outer shoulder seam is open.")
    write(out/"cap.json",result)
    if a.pole_height is not None:
        from cap_meridian_budget import calculate
        from geodesic_cap_budget import budget
        t=a.pole_height
        assert t>=Z, "The specified Cartesian origin must lie below the full cap"
        H=t+Z
        sup=t*ns-support_loss
        assert sup>=0, "R184 requires a nonnegative rim support lower bound in this placement"
        # |P x n| <= |P_xy| + |P_z| |n_xy|. All five quantities are for this very cap.
        rim=dict(cap=digest(out/"cap.json"),pole_height=str(t),horizontal_radius_upper=upper(rho),
                 absolute_z_upper=upper(H),vertical_tangent_upper=upper(tilt),
                 support_lower=nextafter(float(sup),-inf),tangential_position_upper=upper(rho+H*tilt))
        write(out/"placed-rim.json",rim)
        meridian=calculate(field,geometry,cert,str(eps))
        write(out/"placed-meridian.json",meridian)
        geodesic=budget(rim,meridian["induced_length_upper_if_metric_bound"],upper(K))
        write(out/"placed-cap.json",dict(cap=digest(out/"cap.json"),rim=digest(out/"placed-rim.json"),
              meridian=digest(out/"placed-meridian.json"),pole_height=str(t),
              direct_radius_upper=upper(sqrt_upper(rho*rho+H*H)),direct_support_lower=nextafter(float(sup),-inf),
              geodesic=geodesic,scope="Placement of this finite polar cap at the chosen Cartesian origin."))
    print("NEW_COMPLETE_AFFINE_CAP",result,flush=True)


if __name__=="__main__":
    main()

"""Summarize existing fixed-gap H150 h=.6 mm free-pole 80° fields. No shell solves.
Run from the engineering directory with Python 3.10+ and save stdout as JSON.
"""
import hashlib
import json
import math
from pathlib import Path


inputs = {}
def read(file, expected):
    key = "results/" + file
    raw = Path(key).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("Changed input " + key)
    inputs[key] = expected
    return json.loads(raw)


def indentation(run, case, expected):
    return read(f"runs/{run}/extension-1-contact-H060-fixed-out80-{case}/output/actual_contact_indentation.json", expected)


def depth(field):
    # Compare two sampling densities on exactly the same two pairs of annuli.
    rows = []
    for f in field["fingers"]:
        def terms(n):
            z = f["measurements"][str(n)]
            for r in z["two_orthogonal_chord_sags"]:
                for axis in ("meridional", "orthogonal"):
                    a = r["axis_sags"][axis]
                    assert a["two_endpoints_clear_of_both_fingers"]
                    yield dict(method=axis, radii_mm=[r["radius_mm"]], increase_mm=a["increase_mm"])
            for a in z["annular_quadratic_fits"]:
                assert a["fit_rank"] == 6 and a["all_sampled_ring_points_clear_of_both_fingers"]
                yield dict(method="quadratic", radii_mm=a["radii_mm"], increase_mm=a["increase_mm"])
        coarse, fine = list(terms(32)), list(terms(64))
        assert len(coarse) == len(fine) == 6
        assert all(a["radii_mm"] == b["radii_mm"] for a,b in zip(coarse, fine))
        # The two diameters use identical endpoints at both densities.
        assert coarse[:4] == fine[:4]
        rows.append(dict(active_area_mm2=f["contact_area_mm2"], chord_and_fit_64=fine,
                         max_fit_relative_32_to_64=max(relative(a,b) for a,b in zip(coarse[4:],fine[4:]))))
    return dict(x=field["x_sha256"], plus=rows[0], minus=rows[1])


def relative(a,b):
    assert a["method"] == b["method"] and a["radii_mm"] == b["radii_mm"]
    return abs(a["increase_mm"] - b["increase_mm"]) / abs(b["increase_mm"])


def near_pad(row, centers):
    # Reference tangent coordinates at the pressure peak, not deformed surface distances.
    q = row["measured_location"]
    def distance(center):
        p, G = center["pressure_peak"], center["reference_metric"]
        assert q["chart"] == p["chart"] == "shoulder"
        ds = q["side"]*q["q"] - p["side"]*p["q"]
        du = math.remainder(q["u_rad"]-p["u"], math.tau)
        return math.sqrt(G[0][0]*ds**2 + 2*G[0][1]*ds*du + G[1][1]*du**2)
    m = min(centers, key=distance)
    return dict(strain=q["strain"], material=q, nearest_pressure_peak=m["pressure_peak"],
                natural_tangent_distance_mm=distance(m))


def local_face(z):
    # Same linear plane-stress formula as contact_F15_held_face_peaks_4f20805d.
    E, nu = 1300., .38
    eps = z["extrema"]["interior_max"]["strain"]
    return dict(interior_max=eps, exterior_min=z["extrema"]["exterior_min"]["strain"],
                vm_lower_at_interior_tensile_peak_MPa=math.sqrt(3)*E*abs(eps)/(2*math.sqrt(1-nu+nu**2)),
                independently_maximized_inner_vm_MPa=z["envelope"]["interior_von_mises_MPa"])


def main():
    i2 = indentation(47271945242,"pressure36-G5-1024-to-2048","899bac065d7e1cd842cf059d6a8168d282261fd9b5d42ab25259584143c5f6c4")
    i4 = indentation(47284809603,"pressure36-actual-G5-2048-to-4096","27bc755bec14ce9dea492bfe303e4eb7c4d6051b650f5f6cdde434545470afbc")
    j4 = indentation(47360470464,"two-radii-resume-4185-G5-gradient","45edc0ad3c1715a9377fcf93606648c4d3bac851256ac7bf26e07ae6e6149a81")
    r = read("contact_H060_pressure36_actual_4096_endpoint_4f20805d.json",
             "4268b8c354a1a8a513c39163b4e1077922338934ba8495d7808bff083fd68b29")
    s = read("contact_H060_80_two_radii_G5_4096_terminal_4f20805d.json",
             "031ed0337c5c9ca3dde058a8b418e21a5bd3467386cbf944d48c8f66757002e8")
    a = read("contact_H060_fixed_free_out80_4197_stationary_on_actual_4096_sources_4f20805d.json",
             "fb551faa6aa98425ae04f16f264f2333a25982dc871448e5c21ad89a68cbd249")
    b = read("contact_H060_fixed_free_out80_completed_4197_source8192_and_actual_face_peaks_4f20805d.json",
             "e34eb53218a90c221ea0b62633b60b3052460a468c79d460b96e91b76c1dc479")
    c = read("runs/48021038067/extension-1-read-H060-fixed-free80-after-the-461-signed-replay-and-independent-sources/output/actual_H060_replayed_8192_field_independent_sources_and_original_face.json",
             "4059ef706768fb6db1fd3180255ee6a8bae83b507e4bde1e569b634f0fe4e9a5")
    assert r["registered_2048_parent"]["x_sha256"] == i2["x_sha256"]
    assert r["archive_endpoint"]["x_sha256"] == i4["x_sha256"]
    assert s["field"]["x_sha256"] == j4["x_sha256"]
    assert r["allowed_displacements"] == s["old_allowed"] == 4149 and s["retained"] == 4185
    d2, d4, e4 = map(depth,(i2,i4,j4))
    rel = [relative(lo,hi) for pad in ("plus","minus")
           for lo,hi in zip(d2[pad]["chord_and_fit_64"],d4[pad]["chord_and_fit_64"])]
    # The 4185-field radii have changed. There is no like-for-like spatial convergence test.
    assert e4["plus"]["chord_and_fit_64"][0]["radii_mm"] != d4["plus"]["chord_and_fit_64"][0]["radii_mm"]
    rule = a["finger_vectors"]["actual"]
    x = a["physical_x"]
    assert x == rule["x_sha256"] == b["physical_field"]["x"] == b["retained_4096_field"]["x_sha256"]
    assert a["physical_frame"]["allowed"] == [4185,4197]
    assert c["face"]["receipt"]["owner"]["x"] == c["accepted"]["field"]["x_sha256"] != x
    assert c["all_required_sources_stationary"] and not b["complete_8192_rule"]["stationary"]
    # Only fixed centers and undeformed reference metrics are borrowed, at the identical labels.
    p = j4["sphere_centers_world_mm"]
    for group in (i2,i4,j4):
        assert group["sphere_centers_world_mm"] == p
        assert group["theta_rad"] == rule["theta_radians"] and group["finger_travel_mm"] == a["final"]["finger_travel_mm"] == [0,0]
        assert [w["pressure_peak"] for w in group["fingers"]] == [v["peak_material"] for v in a["hand"]["fingers"]]
        assert [w["reference_metric"] for w in group["fingers"]] == [w["reference_metric"] for w in j4["fingers"]]
    force = {v["label"]: v["resultant_on_finger_world_N"] for v in rule["fingers"]}
    assert p[0][1] > 0 > p[1][1] and force["plus"][1] > 0 > force["minus"][1]
    moment = sum(q[0]*force[k][1]-q[1]*force[k][0] for k,q in zip(("plus","minus"),p))/1000
    upper = a["final"]["upper_drive_torque_Nm"]
    y = c["face"]["receipt"]
    return dict(input_sha256=inputs, fixture=a["fixture"],
        scope="Original stationary fields and fixed-pad geometry only. Neither a full cycle nor a life prediction.",
        indentation_4149=dict(g5t2048=d2,g5t4096=d4,max_relative_all_12_source_comparisons=max(rel)),
        indentation_4185=dict(g5t4096=e4,projected_inf=s["field"]["projected_inf"],spectrum=s["spectrum_at_endpoint"],
                              producer_step=s["origin"]["producer_solver_step"], spatial_convergence_at_common_radius=None),
        field_4197_before_8192_correction=dict(x=x,force_on_finger_N=force,sphere_centers_mm=p,
            moment_from_pads_Nm=moment,upper_Nm=upper,difference_Nm=moment-upper,
            r10_each_tip_tangential_N=abs(upper)/.020,
            plus_inplane_deflection_deg=math.degrees(math.atan2(abs(force["plus"][0]),force["plus"][1])),
            reference_tangent_offsets={k:near_pad(v,j4["fingers"]) for k,v in b["measured_peak_locations"].items()},
            g5t4096_inf=a["final"]["projected_inf"],g5t8192_inf=b["complete_8192_rule"]["actual"]["projected_inf"],
            measurements=local_face(b["independent_face"])),
        field_4197_after_8192_correction=dict(x=y["owner"]["x"],g5t8192_inf=c["accepted"]["field"]["projected_inf"],
            independent_inf={k:v["observed"]["projected_inf"] for k,v in c["current_sources"].items()},
            measurements=local_face(y),matching_pressure_centers_measured_here=False),
        new_equilibrium_solves=0, new_shell_integrations=0)


if __name__ == "__main__":
    print(json.dumps(main(), ensure_ascii=False, allow_nan=False, indent=2))

"""Transfer the certified initial diameter and both endpoint motions through two actual material-coordinate shape updates."""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as endpoint


def read_json(name):
    return json.loads(endpoint.unique(name).read_text())


def accepted_controls(data, accepted):
    name = "physical_material_coefficients"
    if (name in data) != bool(accepted):
        raise ArithmeticError("the position coefficients disagree with the physical decision")
    if not accepted:
        return None
    controls = data[name]
    if controls.shape != (13, 135, 3) or not np.all(np.isfinite(controls)):
        raise ArithmeticError("the geometry requires thirteen common time knots of 15 by 9 world controls")
    return controls


def transfer_weighted_certificate(note, reduced, full_controls):
    import r940_certify_the_full_orthogonal_procrustes_lower_bound_from_interval_coordinates_by_a_rational_positive_matrix as score
    ids = np.asarray(note["stations"], dtype=int)
    labels = np.asarray(note["coordinates"])
    if len(set(ids.tolist())) != len(ids) or not np.array_equal(reduced["material"][ids], labels):
        raise ValueError("the stored weighted material labels belong to another reduced state")
    numerators = note["numerators"]
    den = note["denominator"]
    if not np.array_equal(reduced["real_macro_weights"][ids], np.asarray(numerators)/den):
        raise ValueError("the reduced state and its certified material masses disagree")
    labels = [[endpoint.exact(v) for v in row] for row in labels]
    out = []
    for t in (0, 1):
        if full_controls is None:
            shifts = [[Q(0)]*3 for _ in labels]
        else:
            C = [list(map(endpoint.exact, array)) for array in full_controls[-1 if t else 0]]
            shifts = endpoint.value(C, labels, 15, 9)
        base = note["complete_endpoint_boxes"][t]
        if len(base) != len(labels):
            raise ValueError("partial certified weighted position table")
        out.append([dict(center_box=[[str(Q(a)+d),str(Q(b)+d)] for (a,b),d in zip(box["center_box"], delta)],
                         euclidean_error=box["euclidean_error"]) for box,delta in zip(base, shifts)])
    bounds = score.certified_score(out, numerators, den, endpoint.sqrt_enclosure)
    return dict(**bounds,labels=note["coordinates"], world_boxes=out,numerators=numerators,denominator=den)


def main():
    baseline = read_json("current-centered-materials-and-affine-image-motion.json")
    cover = read_json("entire-initial-diameter-and-intrinsic-cover-of-the-current-torus.json")
    if baseline["stage"] != cover["stage"]:
        raise ArithmeticError("the initial diameter and the endpoint boxes have different physical parents")
    reduced_note = read_json("full-matrix-normal-equation-material-coordinate-torus-step.json")
    final_note = read_json("full-sparse-material-tensor-actual-97-phase-result.json")
    if final_note.get("complete") is not True:
        raise ValueError("the independent tensor and geometry exchange is incomplete")
    reduced = np.load(endpoint.unique("true-c4-material-coordinate-world-motion-and-common-tensor-controls.npz"))
    full = np.load(endpoint.unique("full-sparse-material-tensor-actual-97-phase-result.npz"))
    reduced_controls = accepted_controls(reduced, reduced_note["accepted"])
    full_controls = accepted_controls(full, final_note["best"])
    held_paths = sorted(Path(".").rglob("independent-97-phase-torus-*.npz"))
    if not held_paths:
        raise ValueError("the earlier reduced shape and the final shape need their joint physical registry")
    phases = {}
    for filename in held_paths:
        with np.load(filename) as held:
            expected = np.zeros((13,135,3)) if reduced_controls is None else reduced_controls
            if not np.array_equal(held["controls"], expected) or not np.array_equal(held["material"], full["material"]):
                raise ArithmeticError("the independently reconstructed geometry is not the saved reduced state")
            if not np.array_equal(held["H_two"], full["raw_common_two"]):
                raise ArithmeticError("the final solve starts from a different frozen material metric")
            for q, ix in enumerate(held["indices"]):
                ix = int(ix)
                if ix in phases:
                    raise ValueError("repeated held time")
                phases[ix] = held["registered_six"][q, :2, 0].copy() if ix in (0, 96) else None
    if set(phases) != set(range(97)) or not np.array_equal(full["phase"], np.arange(97)/96):
        raise ValueError("the actual held geometry contains a different time family")
    labels = [[endpoint.exact(x) for x in pair] for pair in baseline["registered_marks"]]
    if len(labels) != 2 or any(labels != [[endpoint.exact(x) for x in row] for row in a["material"][:2]] for a in (reduced, full)):
        raise ArithmeticError("the actual two materials failed to persist through both registrations")
    names = ["reduced", "full"]
    accepted = [reduced_controls is not None, full_controls is not None]
    parents = [reduced_controls, full_controls]
    worlds, diameters, chords, numerical_checks = [], [], [], []
    for phase in (0, 1):
        # Both increments are additive in the SAME centered material chart.
        # Summing as rational numbers preserves exact binary input coefficients.
        controls = [[sum((endpoint.exact(array[-1 if phase else 0, i, j]) for array in parents if array is not None), Q(0))
                     for j in range(3)] for i in range(135)]
        if full_controls is not None:
            delta = [list(map(endpoint.exact, array)) for array in full_controls[-1 if phase else 0]]
            delta = np.asarray(endpoint.value(delta, labels, 15, 9), dtype=float)
            reproduced = phases[96*phase] + delta
            numerical_checks.append(float(abs(reproduced-full["final_six"][96*phase, :2, 0]).max()))
            if numerical_checks[-1] > 3.e-11:
                raise ArithmeticError("the reported final world positions use a different material spline")
        if phase == 0:
            initial_controls = controls
        shifts = endpoint.value(controls, labels, 15, 9)
        points, chord = endpoint.move_endpoint(baseline["true_mark_centers_and_ball_errors"][phase], shifts)
        worlds.append([dict(center_box=[[str(a), str(b)] for a, b in box], euclidean_error=str(radius))
                       for box, radius in points])
        diameters.append(endpoint.control_diameter(controls))
        chords.append(chord)
    d0 = Q(baseline["D0_upper"])
    if cover["complete"]:
        d0 = min(d0, Q(cover["diameter_upper"]))
    initial = d0 + diameters[0]
    terminal = max(Q(0), Q(baseline["end_diameter_lower"]) - diameters[1], chords[1][0])
    material = max(Q(0), chords[1][0] - chords[0][1], chords[0][0] - chords[1][1]) / 2
    image = max(Q(0), (terminal - initial) / 2)
    margin = material - 3*initial/10
    out = dict(stages=dict(zip(names, accepted)), centered_raw_stage=baseline["stage"],
               both_proved=bool(margin >= 0 and image > 0), material_labels=baseline["registered_marks"],
               exact_coefficient_to_saved_position_errors=numerical_checks, registered_world_boxes=worlds, exact_endpoint_chord_bounds=[[str(x) for x in pair] for pair in chords],
               joint_control_hull_diameters=[str(x) for x in diameters], raw_D0_upper=str(d0),
               D0_upper=str(initial), terminal_diameter_lower=str(terminal), delta_E_lower=str(image),
               delta_mat_lower=str(material), macro_margin=str(margin),
               display=[float(v) for v in (initial, terminal, material, image, margin)])
    weighted_paths = list(Path(".").rglob("enclosed-endpoint-markers-and-full-orthogonal-motion.json"))
    if len(weighted_paths)>1:
        raise ValueError("ambiguous reduced-phase rational multi-marker certificate")
    if weighted_paths:
        weighted = json.loads(weighted_paths[0].read_text())
        out["weighted_witness"] = transfer_weighted_certificate(weighted, reduced, full_controls)
        material = max(material, Q(out["weighted_witness"]["delta_material_lower"]))
        margin = material-3*initial/10
        out.update(delta_mat_lower=str(material),macro_margin=str(margin),both_proved=bool(margin>=0 and image>0),
                   display=[float(v) for v in (initial,terminal,material,image,margin)])
    net_files=[]
    if cover["complete"] and diameters[0] and (margin<0 or image<=0 or initial>Q(477,50)):
        from r940_bound_the_diameter_of_the_updated_torus_from_the_joint_directional_widths_of_its_true_intrinsic_net_and_material_control_hull import enclose
        net=endpoint.unique("directed-initial-position-normal-and-material-grid.npz")
        net_files.append(net)
        direction=enclose(cover,net,initial_controls,endpoint.sqrt_enclosure)
        initial=min(initial,Q(direction["diameter_upper"]))
        image=max(Q(0),(terminal-initial)/2)
        margin=material-3*initial/10
        out.update(joint_directional_width=direction,D0_upper=str(initial),delta_E_lower=str(image),
                   macro_margin=str(margin),both_proved=bool(margin>=0 and image>0),
                   display=[float(v) for v in (initial,terminal,material,image,margin)])
    out["required_radius_upper"]=str(initial/10)
    names_to_hash = ["current-centered-materials-and-affine-image-motion.json",
                     "entire-initial-diameter-and-intrinsic-cover-of-the-current-torus.json",
                     "full-matrix-normal-equation-material-coordinate-torus-step.json",
                     "full-sparse-material-tensor-actual-97-phase-result.json",
                     "full-sparse-material-tensor-actual-97-phase-result.npz",
                     "true-c4-material-coordinate-world-motion-and-common-tensor-controls.npz"]
    out["sha256"] = {}
    for filename in [endpoint.unique(v) for v in names_to_hash]+held_paths+weighted_paths+net_files:
        with filename.open("rb") as stream:
            out["sha256"][filename.name] = hashlib.file_digest(stream,"sha256").hexdigest()
    Path("two-actual-material-updates-directed-endpoint-motion.json").write_text(json.dumps(out, indent=2))
    print("RESULT "+json.dumps({k:out[k] for k in ("stages", "both_proved", "display")}), flush=True)


if __name__ == "__main__":
    main()

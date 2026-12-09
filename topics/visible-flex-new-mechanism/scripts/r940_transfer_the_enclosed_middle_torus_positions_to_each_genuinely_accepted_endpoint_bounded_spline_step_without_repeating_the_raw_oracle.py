"""Transfer certified zero jets through actual material-spline displacements on a returned torus."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from flint import ctx
import r940_enclose_true_middle_phase_positions_of_the_moved_material_torus_and_test_all_rolling_normals_by_rational_chord_slabs as enclosed
import r940_test_every_possible_unit_normal_against_enclosed_world_chords_at_an_actual_material_point_of_a_closed_surface as normals
import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as material


def sum_controls(layers,knot):
    return [[sum((material.exact(layer[knot,i,c]) for layer in layers),Q(0)) for c in range(3)] for i in range(135)]


def at_step(base,supplement,layers,endpoint):
    quant=base["quantization"]
    if quant!=enclosed.QUANT:
        raise ValueError("position quantization changed")
    control=sum_controls(layers,6)
    all_initial=sum_controls([supplement["reduced_controls"],supplement["complete_controls"],*layers],0)
    diam=Q(base["diameter_lower_before_registered_splines"])-material.control_diameter(all_initial)
    required=diam/10
    labels=[[material.exact(x) for x in r] for r in endpoint["material_labels"]]
    hull=[];chords=[]
    for phase,knot in enumerate((0,-1)):
        local=sum_controls(layers,knot)
        hull.append(material.control_diameter(local))
        shifts=material.value(local,labels,15,9)
        _,chord=material.move_endpoint(endpoint["registered_world_boxes"][phase],shifts)
        chords.append(chord)
    initial_hi=min(Q(endpoint["D0_upper"])+hull[0],Q(endpoint["raw_D0_upper"])+material.control_diameter(all_initial))
    terminal_lo=max(Q(endpoint["terminal_diameter_lower"])-hull[1],chords[1][0])
    macro=max(Q(0),chords[1][0]-chords[0][1],chords[0][0]-chords[1][1])/2
    image=(terminal_lo-initial_hi)/2
    endpoint_result=dict(diameter_upper=str(initial_hi),terminal_diameter_lower=str(terminal_lo),
                         material_motion_lower=str(macro),image_motion_lower=str(image),display=list(map(float,(initial_hi,terminal_lo,macro,image))))
    positions=[]
    for w,z in zip(base["all_world_boxes"],base["material_boxes"],strict=True):
        site=[enclosed.ball_from_ints(*p) for p in z]
        offset=enclosed.interval_value(control,site,15,9)
        positions.append([enclosed.box(enclosed.ball_from_ints(*x)+v) for x,v in zip(w,offset,strict=True)])
    tests=[]
    for start,end in base["groups"]:
        rows=positions[start:end]
        checks=[]
        for r in sorted(set((required,Q(191,200),Q(19,20)))):
            checks.append(dict(radius=str(r),**normals.price(rows,quant,r)))
        tests.append(checks)
    return dict(accepted_layers=len(layers),initial_diameter_lower=str(diam),required_radius_lower=str(required),directed_endpoints=endpoint_result,
                all_registered_world_boxes=positions,all_normal_tests=tests)


def main():
    ctx.prec=200
    base=json.loads(material.unique("interval-middle-phase-world-chords-and-all-normal-cones.json").read_text())
    report=json.loads(material.unique("post-interval-contact-torus-continuation.json").read_text())
    endpoint=json.loads(material.unique("two-actual-material-updates-directed-endpoint-motion.json").read_text())
    if base["source"]!=48216376570 or report["parent"]!=base["source"] or not report["complete"]:
        raise ValueError("the physical source identities are inconsistent")
    with np.load(material.unique("post-interval-contact-torus-continuation.npz")) as candidate, np.load(material.unique("supplemental-directed-curvature-materials-on-the-actual-torus.npz")) as old:
        data=candidate["extra_world_layers"]
        if len(data)!=report["accepted_count"] or data.shape[1:]!=(13,135,3):raise ValueError("physical control shape")
        result=dict(base_run=base["source"],accepted_count=len(data),fixed_material_groups=base["groups"],steps=[])
        for j in range(1,len(data)+1):
            step=at_step(base,old,data[:j],endpoint)
            result["steps"].append(step)
            print("INTERVAL CONTACTS",j,step["required_radius_lower"],step["directed_endpoints"]["display"],
                  [[q["strict_exclusion"] for q in station] for station in step["all_normal_tests"]],flush=True)
    Path("all-normal-certificates-of-the-accepted-torus-continuations.json").write_text(json.dumps(result,indent=2))
    print("RESULT "+json.dumps(dict(actual_accepted_steps=result["accepted_count"],groups=base["groups"],
        endpoint_and_normal_results=[dict(required=step["required_radius_lower"],end=step["directed_endpoints"]["display"],
            normals=[[q["strict_exclusion"] for q in row] for row in step["all_normal_tests"]]) for step in result["steps"]])),flush=True)


if __name__=="__main__":
    main()

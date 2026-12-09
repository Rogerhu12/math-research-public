"""Locate the selected O(3) witnesses on both entire torus images with directed world errors."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import os
import subprocess
import tarfile

import numpy as np
from flint import arb,ctx
import r940_enclose_the_two_actual_released_material_markers_in_their_straight_guides_and_every_following_torus_world_map as oldmarks
import r940_enclose_the_same_two_material_witnesses_after_the_certified_centered_chart_and_the_actual_full_affine_world_step as centered
import r940_correct_all_49_true_torus_material_slices_with_both_rolling_feet_first_and_real_affine_local_world_and_registration_fields as correction
import r940_certify_the_full_orthogonal_procrustes_lower_bound_from_interval_coordinates_by_a_rational_positive_matrix as score
import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as final

A = oldmarks.A
base = oldmarks.base


def phase_sine(v, offset):
    p = 2*arb.pi()*v
    if offset==0.:
        return p.sin()
    if offset==np.pi/2:
        return p.cos()
    raise ValueError("unrecognized material Fourier phase")


def inverse_sine(material, co, target, incoming):
    numeric = np.array([[float(x) for x in target]])
    point = numeric.copy()
    for _ in range(30):
        v,J = material.apply(point,co)
        residual = correction.family.wrap(v-numeric)
        if abs(residual).max()<3.e-14:
            break
        point -= np.linalg.solve(J[0].T,residual[0])
    sample = [Q(round(x*2**50),2**50) for x in point[0]]
    pins = [[final.exact(v) for v in row] for row in material.pins]
    axis = list(map(int,material.dir))
    dot = lambda x,y: sum(a*b for a,b in zip(x,y))
    pv = [phase_sine(A(dot(p,axis)),material.phase) for p in pins]
    gap = pv[1]-pv[0]
    if not abs(gap)>A(Q(1,10000)):
        raise ValueError("uncertified cardinal denominator")
    h = (phase_sine(A(dot(sample,axis)),material.phase)-pv[0])/gap
    answer = [A(x) for x in sample]
    for wave,offset,row in zip(material.wave,material.offset,co):
        w = list(map(int,wave))
        wn = 2*arb.pi()*A(dot(w,w)).sqrt()
        av,bv = [phase_sine(A(dot(p,w)),offset)/wn for p in pins]
        diff = bv-av
        B = 1+abs(diff)*2*arb.pi()/abs(gap)
        coefficient = (phase_sine(A(dot(sample,w)),offset)/wn-av-h*diff)/B
        for j in range(2):
            answer[j] += coefficient*A(final.exact(row[j]))
    errors = [v-A(q)-round(float(v-A(q))) for v,q in zip(answer,target)]
    residual_bound = oldmarks.chain.ep.dom.upper(sum(abs(v) for v in errors),10**17)
    lip = sum(final.sqrt_enclosure(sum(final.exact(x)**2 for x in row))[1] for row in co)
    if lip>=1:
        raise ArithmeticError("the complete material inverse is not certified")
    return sample,(residual_bound+incoming)/(1-lip)


def restore_labels(z, maps, controls, original, t):
    co = original["coefficients"][t*24].reshape(oldmarks.old.atlas.NX,oldmarks.old.atlas.NY,2)
    inverse_bound = (Q(4)+4*(oldmarks.old.atlas.NX+oldmarks.old.atlas.NY)*Q(int(np.max(abs(co))),oldmarks.old.Q))/oldmarks.old.DET
    origins = [A(final.exact(v)) for v in original["origins"][t*24]]
    raw = []
    for x in z:
        p = [final.exact(v) for v in x]
        error = Q(0)
        for m,c in reversed(list(zip(maps,controls))):
            p,error = inverse_sine(m,c[-1 if t else 0],p,error)
        # First enclose the inverse at the rational center. The global inverse
        # norm then transports the residual material ball across the same lift.
        target = [A(v)+o for v,o in zip(p,origins)]
        q,e = oldmarks.inverse(co,target,inverse_bound)
        raw.append((q,e+2*error*inverse_bound))
    return raw


def compile_points():
    base_source = getsource(base.write_cpp).split("    Path('prove-new-endpoint-pair.cpp')")[0]
    base_source = base_source.replace('def write_cpp():','def common():')+'    return core+cc+geom\n'
    scope = {"chain":oldmarks.chain,"Path":Path,"__file__":base.__file__}
    exec(base_source,scope)
    remainder = Path(base.__file__).with_suffix(".cpp").read_text().split("J actual(")[0].replace("groups[3]","groups[4]")
    point = Path(oldmarks.__file__).with_suffix(".cpp").read_text().split("int main(")[0]
    main = """
int main(int argc,char** argv){
    if(argc!=2)return 2;
    phase=atoi(argv[1]);read_parameters();nets();
    ifstream scales("all-terminal-scale-factors.txt");
    scale0=readI(scales);scale1=readI(scales);scale2=readI(scales);
    ifstream g("new-groups.txt");
    for(auto& row:groups){
        int n;g>>n;
        for(int k=0;k<n;k++){
            Term a;g>>a.degree;a.center=readV(g);a.axis=readV(g);a.direction=readV(g);
            a.coefficient=readI(g);a.iv=inv(sq(readI(g)));row.push_back(a);
        }
    }
    ifstream in("weighted-raw-parameter-boxes.txt");int n=0;in>>n;
    if(!scales||!g||!in||n<1||n>16)return 3;
    ofstream out("weighted-directed-normal-ray-points.txt");
    for(int k=0;k<n;k++){
        PNT p=raw_point(in);V x=finished(add(p.x,mul(I(17)/I(625),p.n)));
        for(auto& a:x)write_interval(out,a);
    }
    return (!in||!out)?4:0;
}
"""
    Path("weighted-current-materials.cpp").write_text(scope["common"]()+remainder+point+main)
    subprocess.run(["g++","-std=c++17","-O3","-fno-fast-math","-ffp-contract=off","weighted-current-materials.cpp","-o","current-weighted-points"],check=True)


def main():
    ctx.prec = 176
    read = base.read
    inherited = json.loads(final.unique("current-centered-materials-and-affine-image-motion.json").read_text())
    physical = np.load(final.unique("true-c4-material-coordinate-world-motion-and-common-tensor-controls.npz"))
    status = json.loads(final.unique("full-matrix-normal-equation-material-coordinate-torus-step.json").read_text())
    ordinary = json.loads(final.unique("registered-material-spline-endpoint-motion.json").read_text())
    markers = status["weighted_markers"]
    ids,numerators,den = markers["stations"],markers["numerators"],markers["denominator"]
    z = physical["material"][ids]
    if len(set(ids))!=len(ids) or not np.array_equal(physical["real_macro_weights"][ids],np.asarray(numerators)/den):
        raise ValueError("the actual world weights must match the recorded integer coefficients")
    root = read("actual-complete-torus-registered-with-one-physical-origin-and-one-smooth-tensor.npz")
    if float(root["shear_amplitude"])!=1 or np.any(root["translation"]):
        raise ValueError("this proof uses the cancelling inherited pair of time shears")
    original = read("positive-marked-material-lifts-and-the-complete-unfiltered-area-on-the-parallel-torus.npz")
    if Q(*oldmarks.old.atlas.exact_orientation(original["coefficients"]))!=oldmarks.old.DET:
        raise ArithmeticError("the positive raw material atlas changed")
    model = read("whole-continuous-shear-and-genuine-shape-six-jets-on-released-torus-markers.npz")
    raw = read("released-endpoint-parabolic-shape-controls.npz")
    saved = read("true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz")
    one = read("joint-released-marker-torus-world-and-positive-metric-step.npz")
    two = read("joint-material-two-moving-marker-neighborhoods-and-common-metric.npz")
    three = read("world-material-and-all-actual-rolling-pairs-on-the-selected-torus-registration.npz")
    from r940_select_the_genuine_physical_torus_after_the_original_49_phase_job_without_substituting_any_unreturned_coefficients import select_checkpoint
    saved_fourth=select_checkpoint()
    four={} if saved_fourth is None else saved_fourth
    maps,controls = [correction.a.MaterialMap(root["macro_material"])],[three["material_controls"]]
    if "world_controls" in four:
        maps.append(correction.Material(root["macro_material"]))
        controls.append(four["material_controls"])
    if inherited["stage"]!=2+len(maps):
        raise ValueError("the ball and displacement certificates concern different source shapes")
    with tarfile.open(next(Path("original-directed-scales").rglob("terminal-gradient-oracle.tgz"))) as f:
        Path("all-terminal-scale-factors.txt").write_bytes(f.extractfile("all-terminal-scale-factors.txt").read())
    compile_points()
    positions = []
    for t in (0,1):
        os.environ.update(TRUE_STATE=str(t),TRUE_PART="0")
        oldmarks.chain.ep.prepare(include_marks=False,all_rows=True)
        oldmarks.chain.add_fields(saved,t)
        oldmarks.prepare_groups(t,model,raw,one,two,three)
        pp = restore_labels(z,maps,controls,original,t)
        words = [str(len(pp))]
        for center,error in pp:
            words.extend(oldmarks.coords(center,error))
        Path("weighted-raw-parameter-boxes.txt").write_text("\n".join(words)+"\n")
        subprocess.run(["./current-weighted-points",str(t)],check=True)
        rows = [tuple(Q(int(v),oldmarks.Q) for v in row.split()) for row in Path("weighted-directed-normal-ray-points.txt").read_text().splitlines()]
        if len(rows)!=3*len(z):
            raise ValueError("incomplete directed material coordinates")
        lip = Q(inherited["endpoint_transfer"][2*t]["raw_to_world_lipschitz_upper"])
        err = Q(2201,100000)
        e0 = Q(17,625)*lip*(err+2*err*err)
        if "physical_material_coefficients" in physical:
            C = [list(map(final.exact,row)) for row in physical["physical_material_coefficients"][-1 if t else 0]]
            offsets = final.value(C,[[final.exact(v) for v in q] for q in z],15,9)
        else:
            offsets = [[Q(0)]*3 for q in z]
        items = []
        for i,shift in enumerate(offsets):
            world,_,_,_,stretch = centered.world(four,t,rows[3*i:3*i+3])
            box = [[str(a+d),str(b+d)] for (a,b),d in zip(world,shift)]
            items.append(dict(center_box=box,euclidean_error=str(e0*stretch),
                              raw_parameter=[list(map(str,pp[i][0])),str(pp[i][1])]))
        positions.append(items)
    result = score.certified_score(positions,numerators,den,final.sqrt_enclosure)
    combined = max(Q(ordinary["delta_mat_lower"]),Q(result["delta_material_lower"]))
    gap = combined-3*Q(ordinary["D0_upper"])/10
    result.update(stations=ids,numerators=numerators,denominator=den,complete_endpoint_boxes=positions,
                  coordinates=z.tolist(),combined_material_motion_lower=str(combined),
                  D0_upper=ordinary["D0_upper"],image_motion_lower=ordinary["delta_E_lower"],macro_margin=str(gap),
                  simultaneous_macro_certified=bool(gap>=0 and Q(ordinary["delta_E_lower"])>0))
    Path("enclosed-endpoint-markers-and-full-orthogonal-motion.json").write_text(json.dumps(result,indent=2))
    print("RESULT "+json.dumps(dict(marks=len(ids),weighted=float(Q(result["delta_material_lower"])),
          combined=float(combined),margin=float(gap),image=float(Q(ordinary["delta_E_lower"])),
          simultaneous=result["simultaneous_macro_certified"])),flush=True)


if __name__=="__main__":
    main()

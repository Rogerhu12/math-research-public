"""Enclose genuine principal curvatures of the middle-phase physical image of the third torus."""
from fractions import Fraction
from inspect import getsource
from pathlib import Path
import hashlib
import json
import os
import subprocess
import tarfile

import numpy as np
from flint import ctx
import r940_certify_the_complete_initial_torus_diameter_using_stationary_diameter_feet_and_a_directed_intrinsic_cover as initial

chain = initial.chain
base = initial.base
marks = initial.marks


def single(name):
    paths = list(Path(".").rglob(name))
    if len(paths) != 1:
        raise ValueError((name, paths))
    return paths[0]


def checked(source, before, after):
    if source.count(before) != 1:
        raise ValueError(("unknown inherited definition", before))
    return source.replace(before, after)


def middle_fields():
    # Reuse the complete rational core at the original 16-knot phase 8.
    module = chain.ep
    generator = checked(getsource(module.prepare), "int(os.environ['TRUE_STATE'])*16", "8")
    scope = dict(module.__dict__)
    exec(generator, scope)
    k, _ = scope["prepare"](include_marks=False, all_rows=True)
    if k != 8:
        raise ValueError("wrong middle phase")
    saved = base.read("true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz")
    builder = checked(getsource(chain.add_fields), "j=t*8", "j=int(t*8)")
    builder = checked(builder, "k=t*32", "k=int(t*32)")
    scope = dict(chain.__dict__)
    exec(builder, scope)
    counts = scope["add_fields"](saved, Fraction(1, 2))

    model = base.read("whole-continuous-shear-and-genuine-shape-six-jets-on-released-torus-markers.npz")
    raw = base.read("released-endpoint-parabolic-shape-controls.npz")
    one = base.read("joint-released-marker-torus-world-and-positive-metric-step.npz")
    two = base.read("joint-material-two-moving-marker-neighborhoods-and-common-metric.npz")
    three = base.read("world-material-and-all-actual-rolling-pairs-on-the-selected-torus-registration.npz")
    # Both endpoint fields act on the same input with weight one half.
    # The remaining three deformations are evaluated at the exact 4th knot.
    generator = checked(getsource(marks.prepare_groups), "k=8*t", "k=int(8*t)")
    start = generator.index("    x0=zip(")
    end = generator.index("    n=len(one[", start)
    generator = generator[:start] + """    blend=[]
    for j in (0,1):
        x0=zip(*[raw[name+str(j)] for name in ('centers','tangents','normals','coeff')])
        blend.extend(term(2,c,e,n,Fq(v)*Fq(model['physical_steps'][j])/2,Fq(raw['width'])) for c,e,n,v in x0)
    sets.append(blend)
""" + generator[end:]
    # The global diameter estimates in the original helper are irrelevant to
    # these directed point-only curvature tests.
    generator = checked(generator, "return [clique_bound([v for _,v in s]) for s in sets]", "return [len(s) for s in sets]")
    scope = dict(marks.__dict__)
    exec(generator, scope)
    sizes = scope["prepare_groups"](Fraction(1, 2), model, raw, one, two, three)
    if len(sizes) != 4:
        raise ValueError(sizes)
    return counts, sizes


def main():
    ctx.prec = 144
    os.environ.update(TRUE_PART="0")
    width = json.loads(single("entire-initial-diameter-and-intrinsic-cover-of-the-current-torus.json").read_text())
    if width["stage"] != 3 or not width["complete"]:
        raise ValueError("different physical source")
    r = Fraction(width["net_diameter"][0]) / 10
    target = (r.numerator * 2**20) // r.denominator
    source = single("actual-initial-focal-oracle-and-verified-world-inputs.tgz")
    with tarfile.open(source) as archive:
        manifest = json.load(archive.extractfile("initial-focal-input-manifest.json"))
        for name, record in manifest.items():
            if Path(name).name != name:
                raise ValueError(name)
            raw = archive.extractfile(name).read()
            if hashlib.sha256(raw).hexdigest() != record["sha256"] or len(raw) != record["bytes"]:
                raise ValueError(name)
            Path(name).write_bytes(raw)
    # Reuse the authentic normalization integrator. Only its point rule is
    # needed if the initial area constant was absent from the earlier archive.
    engine = checked(Path("initial-diameter-net.cpp").read_text(), "int main(){\n    phase=0;read_parameters();nets();",
                     "int previous_diameter_entry(){\n    phase=0;read_parameters();nets();")
    program = engine + "\n" + Path(__file__).with_suffix(".cpp").read_text()
    Path("middle-physical-focal.cpp").write_text(program)
    subprocess.run(["g++", "-std=c++17", "-O3", "-fno-fast-math", "-ffp-contract=off",
                    "middle-physical-focal.cpp", "-o", "middle-physical-focal"], check=True)
    precalculated = single("terminal-gradient-oracle.tgz")
    with tarfile.open(precalculated) as old:
        covered = "initial-exact-area-rule.txt" in old.getnames()
        if covered:
            Path("initial-exact-area-rule.txt").write_bytes(old.extractfile("initial-exact-area-rule.txt").read())
    if not covered:
        chain.grid(0)
        subprocess.run(["./middle-physical-focal", "initial"], check=True)
    counts, groups = middle_fields()
    chain.grid(1)
    subprocess.run(["./middle-physical-focal", "middle", str(target)], check=True)
    values = Path("one-middle-physical-focal-station.txt").read_text().split()
    n, unit, up, sid, iu, iv = map(int, values[:6])
    excluded = up <= target
    info = dict(phase="1/2", geometry_stage=3, initial_diameter_lower=width["net_diameter"][0],
                required_radius_lower=str(r), point_radius_upper=str(Fraction(up, 2**20)) if up<=8*2**20 else None,
                strict_physical_exclusion=excluded, stations_processed=n, raw_patch=sid,
                within_patch_rational_center=[f"{iu}/{unit}",f"{iv}/{unit}"],
                raw_material=[str(Fraction((sid//32)*unit+iu,96*unit)),str(Fraction((sid%32)*unit+iv,32*unit))],
                two_interval_area_normalizations=Path("all-terminal-scale-factors.txt").read_text().splitlines(),
                physical_field_sizes=[list(counts),groups],
                interval_coordinate_pencils_at_witness=values[6:], certified_original_area_constant=covered)
    Path("middle-phase-third-torus-certified-focal-witness.json").write_text(json.dumps(info,indent=2))
    print("RESULT "+json.dumps(info,separators=(",",":")),flush=True)


if __name__=="__main__":
    main()

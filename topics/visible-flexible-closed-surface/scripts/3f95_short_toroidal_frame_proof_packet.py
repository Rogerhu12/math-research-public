"""Extract the whole clamped frame-integrated torus position into exact common-knot Bernstein controls."""
import argparse
import importlib
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
C=importlib.import_module("3f95_short_toroidal_composite_packet")
E=C.E


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("base","spectral-work","update","report","out"):ap.add_argument("--"+k,type=Path,required=True)
    o=ap.parse_args()
    parent=json.loads(o.base.read_bytes());sr=json.loads((o.spectral_work/"actual-torus-spectral-96.json").read_bytes())
    rr=json.loads(o.report.read_bytes());sha=E.sha
    if (parent["schema"]!="real-torus-fit-and-frozen-reference-bernstein-v1" or parent["fitted_archive"]!=sr["child"]
        or parent["fitted_coefficient"]!=sr["child_coefficient"] or parent["target"]!=sr["target"]
        or parent["reference_archive"]!=sr["target_packet"] or not rr["strict_seven"]):
        raise ValueError("Parent or actual observations changed")
    with np.load(o.update,allow_pickle=False) as a:
        c=a["c"].copy()
        if (sha(o.update)!=rr["field"] or str(a["target_sha"])!=parent["target"] or str(a["parent_sha"])!=parent["fitted_archive"]
            or str(a["reference_sha"])!=parent["reference_archive"] or str(a["parent_coefficient"])!=sr["child_coefficient"]
            or str(a["coefficient"])!=C.ar(c) or tuple(a["space"])!=(176,92) or c.shape!=(175,278)
            or str(a["formula"])!="registered96+clamped176x92-position"):raise ValueError("Actual physical update changed")
    fields=[p for p in (o.spectral_work/"spectral-96").glob("step-*.npz") if sha(p)==parent["fitted_archive"]]
    if len(fields)!=1:raise ValueError("Missing true parent position")
    with np.load(fields[0],allow_pickle=False) as a:
        x=a["x"].copy()
        if (C.ar(x)!=sr["child_coefficient"] or tuple(a["space"])!=(96,39)
            or a["shape"].tolist()!=parent["actual"]["shape"] or str(a["target_sha"])!=parent["target"]):raise ValueError("Different fitted field")
    pieces=[C.Piece([x.reshape(95,119)],range(40),1.,92),C.Piece([c],range(93),1.,92)]
    mesh=sorted({v for p in pieces for v in p.mesh})
    if mesh[0]!=0 or mesh[-1]!=1 or any(Q(float(v))!=v for v in mesh):raise ArithmeticError("Common partition changed")
    grid=[Q(j,5) for j in range(6)]
    inv=E.invert([[math.comb(5,j)*u**j*(1-u)**(5-j) for j in range(6)] for u in grid])
    blocks=[]
    for left,right in zip(mesh,mesh[1:]):
        a=[[Q(0)]*278 for _ in range(6)]
        for p in pieces:p.add(left,right,inv,a)
        blocks.append([[E.float_box(v) for v in row] for row in a])
    old=parent["actual"]
    result=dict(parent,parent=old,parent_archive=sr["child"],parent_coefficient=sr["child_coefficient"],
                actual=dict(mesh=list(map(float,mesh)),space=[len(mesh)-1,92],shape=old["shape"],bernstein=blocks),
                fitted_archive=sha(o.update),fitted_coefficient=C.ar(c),source=sha(Path(__file__)),
                tensor_sum=dict(parent_packet=sha(o.base),parent=sr["child"],parent_coeff=sr["child_coefficient"],
                                increment=C.ar(c),update=sha(o.update),report=sha(o.report)))
    with o.out.open("x") as out:json.dump(result,out,separators=(",",":"),allow_nan=False)
    print(json.dumps(dict(stage="actual_integrated_frame_exact_mesh",packet=sha(o.out),parent=sr["child"],field=rr["field"],
               coefficient=C.ar(c),reference=sr["target_packet"],target=sr["target"],space=result["actual"]["space"])))


if __name__=="__main__":main()

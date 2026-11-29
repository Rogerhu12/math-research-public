#!/usr/bin/env python3
"""Signed background derivative of the original R21 physical radial graph."""
from fractions import Fraction
import json
from pathlib import Path

from db6f_tail_interval_source import Jet
from db6f_tail_interval_source_stable import FrozenSource
from db6f_tail_background_primitive import ProfilePrimitive
from db6f_tail_interval_elementary import I

import gzip


HERE = Path(__file__).resolve().parent
PRIMITIVE_NAME = "2026-11-09-db6f-tail-background-primitive-stable-depth2.json.gz"
PRIMITIVE_SHA = "6a828623f4727a11e4ef46e0522fd651b910a54b3fbe4df873bcbc896faf34c5"
DEFINITION = {
    "calibrations": "bcfaba00aec62290b5b29432836c9e76ef6cf0d582b06c046677b0f8688ca9f4",
    "alpha": "04aae85c19f78fd82808ac32b104537dbb584c39cac8a648107722c855685c62",
    "checkpoint": "d23b03e4ce5cd7aaf4ac9d1134f8a23ee274be3a1d0a0192a7b294f1195e43f0",
    "cell_zero_A": "2f41f4a2a5879e9363f4e12aa52576aaa758a860c338f19e959e6f387c1b33de",
    "inner_A": "23f67ca7d0bfb981b29f9bddd5bbdd3f8fbb55720c0866c67db3194c858f7bba",
    "outer_B": "53676270742794da8af79d539aece0b7f88dc98d1c73ab1668157ebe700ba185",
}


def endpoints(box):
    return [float(box.lo), float(box.hi)]


class SignedBackground:
    def __init__(self, old, work, packet, nearby):
        ids = packet["background_definition_hashes"]
        if {k: row["sha256"] for k, row in ids.items()} != DEFINITION:
            raise ValueError("R21 background definition differs from the original R17/R18 source")
        path = old.material(work, PRIMITIVE_NAME, PRIMITIVE_SHA, nearby)
        with gzip.open(path, "rt") as stream:
            archive = json.load(stream)
        if not archive["finished"] or archive["sourceModelModule"] != "db6f_tail_interval_source_stable.py":
            raise ValueError("Different or incomplete radial primitive")
        for name in DEFINITION:
            if archive["inputs"][name]["sha256"] != DEFINITION[name]:
                raise ValueError("Different exact background or calibration in the radial primitive")
        for name in ("db6f_tail_interval_source.py", "db6f_tail_interval_source_stable.py",
                     "db6f_tail_background_primitive.py", "db6f_tail_interval_elementary.py",
                     "db6f-audit-continuous-hermite.py"):
            if old.sha(HERE / name) != archive["sources"][name]:
                raise ValueError("Source differs from the audited original " + name)
        def get(name):
            return json.loads(old.material(work, Path(ids[name]["file"]).name, DEFINITION[name], nearby).read_text())
        bound = get("alpha")["exactRadialAlpha"]
        if list(bound) != list(archive["alpha"]) or not 0 < bound[0] <= bound[1]:
            raise ValueError("Primitive uses a different normalization interval")
        self.alpha = I(*bound)
        self.source = FrozenSource(archive["parameters"], get("calibrations"))
        needed = {(0,3),(0,5),(0,7),(1,3)}
        selected = [r for r in archive["profiles"] if (r["n"],r["segment"]) in needed]
        if sorted((r["n"],r["segment"]) for r in selected) != sorted(needed):
            raise ValueError("Incomplete original raw profiles")
        self.profiles = [ProfilePrimitive(record) for record in selected]
        self.profile = next(p for p in self.profiles if p.j == 7)
        self.metadata = dict(primitive=PRIMITIVE_SHA, background=DEFINITION, alpha=bound,
            raw0_seg7_source_points={str(x):endpoints(self.profile.point(float(x)))
                                     for x in (Fraction(99,1024),Fraction(99,256))})

    def pull(self, left, right):
        choices = [p for p in self.profiles if Fraction(p.anchors["left"][1]) < left <= right
                   < Fraction(p.anchors["right"][0])]
        if len(choices) != 1:
            raise ValueError("Requested physical interval lacks a unique strong original profile cover")
        p, = choices
        inv = p.inverse_cover(left, right)
        xl,xr = endpoints(inv)
        if Fraction(float(p.point(xl).hi)) > left or Fraction(float(p.point(xr).lo)) < right:
            raise ArithmeticError("Physical radius enclosure did not bracket the request")
        evaluated = self.source.evaluate(p.n,p.j,Jet.variable(inv,0))
        rx = evaluated["A"].c[0] + self.alpha*evaluated["B"].c[0]
        if rx.lo <= 0:
            raise ArithmeticError("Cannot divide by the physical radial derivative")
        w,wd = evaluated["w"].c[0],evaluated["wd"].c[0]
        wr = wd/rx
        energy = 1+w.square()
        power = energy*energy.sqrt()
        radial = wr/power
        def overlap(a,b):
            l,h = max(float(a.lo),float(b.lo)),min(float(a.hi),float(b.hi))
            if l > h:
                raise ArithmeticError("Disagreement between exact expressions for the weighted derivative")
            return I(l,h)
        # All selected signatures have chi=1, A=abs(wd)/(6 E^(3/2)).
        # Divide in the signed quotient after cancelling the common abs(wd).
        # If wd changes sign, the original separate quotient and R17 still apply.
        radial = overlap(radial,I(-6.,6.))
        if wd.lo > 0 or wd.hi < 0:
            scale = self.alpha*evaluated["B"].c[0]*power
            magnitude = I(1)/(I(1)/I(6)+scale/wd.abs())
            radial = overlap(radial,magnitude if wd.lo > 0 else -magnitude)
            wr = overlap(wr,radial*power)
        return dict(raw=[p.n,p.j],x=endpoints(inv),radius=[str(left),str(right)],w=endpoints(w),
                    wd=endpoints(wd),rx=endpoints(rx),wr=endpoints(wr),kr=endpoints(radial))

    def polynomials(self, f, left, right, old_w, old_wr):
        proof = self.pull(left,right)
        merged = []
        for name, previous in (("w",old_w),("wr",old_wr)):
            prior = f.value_range(previous)
            lo,hi = proof[name]
            lo,hi = max(lo,float(prior.lo)),min(hi,float(prior.hi))
            if lo > hi:
                raise ArithmeticError("Independent enclosures disagree for " + name)
            merged.append(f.P.scalar(f.I(lo,hi)))
        return (*merged,proof)

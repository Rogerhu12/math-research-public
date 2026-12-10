"""Freeze a simultaneous physical cubic and fifth root, then independently
audit the same cap's higher equations and finite Cartesian Gram entries.
"""
from pathlib import Path
from unittest.mock import patch
import json
import os

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

import regular

ROOT_GRIDS = ((86, 3.8), (156, 4.7), (268, 5.5))
AUDIT_GRIDS = ((380, 5.9), (530, 6.25))
OFFSETS = {"b": (0.000025, 0.002), "c": (0.00008, 0.002)}
TIMES = (0.002, 0.01, 0.025, 0.05, 0.1, 0.2, 0.35, 0.6)


def primary(word, k):
    return regular.through(word, k, 3)["trace"][3][2][0]


def solve_level(tag, critical, n, cutoff):
    cache = {}

    def evaluate(beta):
        if beta not in cache:
            J, witness, word = regular.design_for(tag, beta, n, cutoff)
            k = brentq(lambda scale: primary(word, scale), 1.28, 2.14, xtol=2e-12)
            result = regular.through(word, k, 5)
            cache[beta] = dict(beta=beta, J=J, sixth_line=witness, k=k,
                               cubic=primary(word, k), fifth=result["trace"][5][2][0],
                               degree_six=result["trace"][3][6], diameter=result["D"],
                               curvature_diameter=result["CD"])
        return cache[beta]

    lo, hi = [critical + v for v in OFFSETS[tag]]
    left, right = evaluate(lo), evaluate(hi)
    if left["fifth"] * right["fifth"] >= 0:
        return dict(n=n, cutoff=cutoff, guard="no same-side fifth bracket",
                    endpoints=[left, right])
    root = brentq(lambda beta: evaluate(beta)["fifth"], lo, hi, xtol=3e-13)
    return dict(n=n, cutoff=cutoff, root=evaluate(root), endpoints=[left, right],
                physical_evaluations=len(cache))


def cartesian_audit(site, lam, H, R, max_degree):
    # Give the actually sampled positions a concrete C2 realization on the
    # computed polar interval. Differentiate their interpolants independently
    # of the algebraic polar jets. Zeroth vertical modes use their true
    # primitive, whose additive constant is fixed by the mirror waist.
    dz = H * site.r**2 / R**2
    angles = 2 * np.pi * (np.arange(67) + 1/3) / 67
    layers = {}
    seam = []
    for order in range(1, max_degree + 1):
        rows = []
        for j, jet in site.fields[order].items():
            a, ap, b, bp, f, fp = jet.T
            if j == 0:
                f = cumulative_simpson(fp * dz, x=lam, initial=0.)
            world = np.stack((a, b, f), axis=1)
            algebra = np.stack((ap, bp, fp), axis=1)
            independent = CubicSpline(lam, world, axis=0)(lam, 1) / dz[:, None]
            rows.append((j, world, independent, algebra))
            seam.append([order, j, float(abs(f[0])), float(abs(ap[0])),
                         float(abs(bp[0])), float(abs(independent[0, 0])),
                         float(abs(independent[0, 1]))])
        layers[order] = rows
    reports = []
    for t in TIMES:
        curves = []
        for col, name in ((2, "position_spline"), (3, "algebraic_jet")):
            maxima = np.zeros(3)
            for lo in range(0, len(lam), 192):
                sl = slice(lo, min(len(lam), lo + 192))
                r = site.r[sl, None]
                rp = site.rp[sl, None]
                shape = (len(r), len(angles), 3)
                Fz, Fq = np.zeros(shape), np.zeros(shape)
                Fz[:, :, 0] = rp
                Fz[:, :, 2] = 1.
                Fq[:, :, 1] = r
                for order, components in layers.items():
                    power = t**order
                    for row in components:
                        j, raw = row[:2]
                        co, si = np.cos(j*angles), np.sin(j*angles)
                        a, b, f = (raw[sl, h, None] for h in range(3))
                        ap, bp, fp = (row[col][sl, h, None] for h in range(3))
                        Fz[:, :, 0] += power * ap * co
                        Fz[:, :, 1] += power * bp * si
                        Fz[:, :, 2] += power * fp * co
                        Fq[:, :, 0] -= power * (j*a+b) * si
                        Fq[:, :, 1] += power * (a+j*b) * co
                        Fq[:, :, 2] -= power * j*f * si
                Ez, Eq = 1. + rp**2, r**2
                errors = (np.sum(Fz*Fz, axis=-1)/Ez-1,
                          np.sum(Fz*Fq, axis=-1)/np.sqrt(Ez*Eq),
                          np.sum(Fq*Fq, axis=-1)/Eq-1)
                maxima = np.maximum(maxima, [np.max(np.abs(x)) for x in errors])
            curves.append([name, maxima.tolist()])
        marks = [abs(sum(t**order * row[1][0, 0] * np.cos(row[0]*q)
                         for order, rows in layers.items() for row in rows))
                 for q in (0., np.pi/2)]
        reports.append(dict(t=t, gram=curves, opposite_mark_lower=max(marks)))
    return dict(seam=seam, finite=reports)


def audit(tag, beta, k, n, cutoff):
    J, witness, word = regular.design_for(tag, beta, n, cutoff)
    captured = []
    parent = regular.Site

    def capture(*args, **kwargs):
        site = parent(*args, **kwargs)
        captured.append(site)
        return site

    with patch.object(regular, "Site", side_effect=capture):
        completed = regular.through(word, k, 7)
    # The seventh residual is measured before its resonant field is filled.
    # All six lower fields remain available to the independent world audit.
    H0, R, cc, geom, six = word
    measure = cartesian_audit(captured[0], geom[0], H0/k, R, 6)
    return dict(n=n, cutoff=cutoff, beta=beta, k=k, J=J, sixth_line=witness,
                polar_cut_radius=float(geom[2][-1]), recursive=completed, **measure)


def save(record):
    Path("joint.json").write_text(json.dumps(record, allow_nan=False) + "\n")


def main():
    tag = os.environ["SCIENCE_INPUT"]
    critical = brentq(lambda b: regular.design_for(tag, b, 0, 0)[1],
                      *regular.RANGES[tag], xtol=5e-15)
    record = dict(tag=tag, critical=critical, construction=[], audits=[])
    save(record)
    for n, cut in ROOT_GRIDS:
        try:
            level = solve_level(tag, critical, n, cut)
        except (ValueError, RuntimeError, ArithmeticError, np.linalg.LinAlgError) as exc:
            level = dict(n=n, cutoff=cut, guard=repr(exc))
        record["construction"].append(level)
        save(record)
        print("FROZEN_ROOT", tag, n, json.dumps(level), flush=True)
    final = record["construction"][-1].get("root")
    if final is None:
        print("FROZEN_AUDIT_GUARD", tag, "highest construction grid lacks a root", flush=True)
        return
    for n, cut in AUDIT_GRIDS:
        try:
            returned = audit(tag, final["beta"], final["k"], n, cut)
            save({**record, "audits":record["audits"]+[returned]})
            print("FROZEN_AUDIT", tag, n, final["beta"], final["k"],
                  [returned["recursive"]["trace"][p][2][0] for p in (3,5,7)],
                  returned["recursive"]["D"], returned["recursive"]["CD"],
                  returned["seam"][-1], returned["finite"], flush=True)
        except (ValueError, RuntimeError, ArithmeticError, np.linalg.LinAlgError) as exc:
            returned = dict(n=n, cutoff=cut, guard=repr(exc))
            print("FROZEN_AUDIT_GUARD", tag, n, repr(exc), flush=True)
        record["audits"].append(returned)
        save(record)


if __name__ == "__main__":
    main()

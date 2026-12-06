"""Reproduce a closed, cap-matched sphere on the chosen larger fixed-width input."""
import argparse
import hashlib
import importlib
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
import json

import numpy as np

solver = importlib.import_module("199e704e_normal_closed_gc")
world = importlib.import_module("199e704e_normal_closed_world")
radius_sha = "b711b6486b1dbbf50035d1b25d2dac725722f334e611cc14f926b407ea67ef2e"
selected_width = .5586728621141176


def build(waist, folder):
    if hashlib.sha256(waist.read_bytes()).hexdigest() != radius_sha:
        raise ValueError("waist identity")
    folder.mkdir(parents=True, exist_ok=True)
    solver.branch(SimpleNamespace(waist=waist, folder=folder, orders=[6]))
    a = SimpleNamespace(waist=waist, state=folder / "degree-6.npz", cap_order=8,
                        modes=6, hold="gap", tol=1.5e-5, bctol=5e-9, max_nodes=1600,
                        stations=121, radial=105)
    for gap in (.33, .36):
        a.gap = gap
        a.out = folder / f"gap-{gap:.4f}.npz"
        solver.main(a)
        a.state = a.out
    seed = dict(np.load(a.state))
    seed["x"][-1] = selected_width
    a.state = folder / "selected-input.npz"
    np.savez_compressed(a.state, **seed)
    a.hold, a.cap_order, a.tol, a.bctol = "width", 9, 5e-7, 1e-10
    a.max_nodes, a.stations = 2500, 161
    for order in (8, 10, 12, 14):
        a.modes, a.out = order, folder / f"degree-{order}.npz"
        solver.main(a)
        a.state = a.out
    sphere = folder / "world.npz"
    world.run(SimpleNamespace(waist=waist, branch=a.out, out=sphere, angles=256,
                              cap_stations=280, collar=.12, fine=0.))
    return sphere


def witness(path):
    sphere = np.load(path, allow_pickle=False)
    coeff = sphere["waist_center_jet"][0, 0]
    Q = Fraction
    y = abs(-2 * sum((0, 1, 0, -1)[k % 4] * Q(float(coeff[k, 1].imag))
                     for k in range(1, len(coeff) - 1)))
    z = abs(Q(float(coeff[0, 2].real)) + Q(float(coeff[-1, 2].real))
            + 2 * sum(Q(float(row[2].real)) for row in coeff[1:-1]))
    gap = abs(y - z)
    pole_chord = 2 * abs(Q(float(sphere["disk_jet"][0, 0, 0, 0].real)))
    if gap <= Q(".35996") or pole_chord <= Q("2.6187"):
        raise ValueError("waist or pole witness")
    print(json.dumps({"sha": hashlib.sha256(path.read_bytes()).hexdigest(),
                      "exact_quarter_witness": str(gap), "exact_pole_chord": str(pole_chord)}))



def uniform_bound(path):
    gram = importlib.import_module("199e704e_normal_closed_sphere_gram")
    data = np.load(path, allow_pickle=False)
    maximum = Fraction()
    for name, axis in (("waist_center_jet", "meridional"), ("disk_jet", "disk_radial")):
        bank = data[name]
        knots = [Fraction(float(value)) for value in data[axis]]
        for i, (left, right) in enumerate(zip(knots, knots[1:])):
            endpoint = gram.jet(bank[i:i + 2])
            if name == "waist_center_jet" and i + 2 == len(knots):
                endpoint[1] = gram.seam(data)
            control, _ = gram.k.controls(*endpoint, right - left)
            if (control[:, :, 0, 1].any() or control[:, :, 1, 0].any()
                    or control[:, :, 2, 1].any() or control[:, [0, -1], 1:].any()):
                raise ValueError("unexpected mirror or endpoint coefficient")
            x, y, z = control[:, :, 0, 0], control[:, :, 1, 1], control[:, :, 2, 0]
            axial = 4 * np.abs(x[:, 1:-1]).sum(axis=1) + 2 * np.abs(x[:, -1])
            transverse = 2 * (np.abs(y[:, 2:-1] + z[:, 2:-1]).sum(axis=1)
                              + np.abs(z[:, 1:-1] - y[:, 1:-1]).sum(axis=1))
            maximum = max(maximum, max(axial**2 + transverse**2))
    pole = 2 * Fraction(abs(float(data["disk_jet"][0, 0, 0, 0].real)))
    if maximum >= (pole * Fraction(".155239"))**2:
        raise ValueError("uniform material bound")
    print(json.dumps({"sha": hashlib.sha256(path.read_bytes()).hexdigest(),
                      "uniform_upper_squared": str(maximum), "pole_chord": str(pole)}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("build")
    p.add_argument("waist", type=Path)
    p.add_argument("folder", type=Path)
    p = commands.add_parser("witness")
    p.add_argument("world", type=Path)
    p = commands.add_parser("upper")
    p.add_argument("world", type=Path)
    args = parser.parse_args()
    if args.command == "upper":
        uniform_bound(args.world)
    else:
        witness(build(args.waist, args.folder) if args.command == "build" else args.world)

"""Reprice the original scalar source in the certified quarter reserve."""
import argparse
import hashlib
import io
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from zipfile import ZipFile

import numpy as np


def read(path, name, sha):
    with ZipFile(path) as archive:
        member, = [entry for entry in archive.namelist() if Path(entry).name == name]
        raw = archive.read(member)
    if hashlib.sha256(raw).hexdigest() != sha:
        raise ValueError(f"different material data in {name}")
    with np.load(io.BytesIO(raw)) as data:
        return dict(data)


def upper_root(x):
    scale = 10**48
    n = isqrt(x.numerator * scale**2 // x.denominator)
    return F(n + int(n*n*x.denominator < x.numerator*scale**2), scale)


def measure(weights, extra):
    base = read(weights, "installed-weights.npz", "3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231")
    surplus = read(extra, "extra-physical-principal-weights.npz", "1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3")
    if not np.array_equal(base["nodes"], surplus["nodes"]):
        raise ValueError("different material meshes")
    p = base["principal"]
    key = "%g:%g:%d:%g:%g" % (4.79154174e-10, 2.1e-6, 9, .90, .065)
    r = surplus["extra"][surplus["key"].tolist().index(key)]
    if p.shape != (4119, 3) or r.shape != (4119, 2) or min(p.min(), r.min()) < 0:
        raise ValueError("different principal or surplus array")
    mu = F("4.79154174e-10")
    maxima = []
    for k in range(3):
        cases = []
        for i in range(4119):
            coef = F(float(p[i,k]))
            gain = F(float(r[i,k]))/16 if k < 2 else F(0)
            old = F("1.0000002") * (coef/34 + mu)
            quarter = F(".999999") * (coef/(2*(1 + 1/F(".82"))) + mu + gain)
            cases.append((old/quarter, i))
        maxima.append(max(cases))
    ratio = upper_root(max(v for v, i in maxima))
    beta = 18*(1 + 1/F(".065"))/F(".0998")
    retained = ratio*F("5.807254e-14")
    z = F("5.498117e-16") + F("8.218105e-19")
    sigma = upper_root(retained**2 + beta*z*z)
    xi = F("1.503783e-9")
    flat = (sigma + xi*F("3.479143e-6"))/F(".0001")
    gain = upper_root((F("41973.42")*F(".068610431"))**2 + F(".538602")**2 + F(".001303690")**2)
    gc = F("2.241e-20") + xi*F("3.074358e-18")
    pulse = F("1.236115e-5") + F("3.358096e-11")*F("31.433103") + F("1.002192e-11")*F("95.329815")
    restored = gain*gc + F("4.395e-17") + xi*pulse
    assert ratio < F(".932810") and sigma < F("6.189063e-14")
    assert restored < F("1.870001e-14") and flat < F("6.712251e-10")
    assert flat+restored < F("6.712438e-10") and flat+restored+F(".0036")*xi < F("6.766574e-10")
    return dict(squaredRatios=[str(v) for v, i in maxima], elements=[i for v, i in maxima],
                transferredRetained=str(retained), source=str(sigma), scalarResponse=str(flat),
                gaugeGain=str(gain), restoration=str(restored), unheld=str(flat+restored),
                held=str(flat+restored+F(".0036")*xi))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("weights", type=Path)
    parser.add_argument("extra", type=Path)
    args = parser.parse_args()
    print(json.dumps(measure(args.weights, args.extra), sort_keys=True))

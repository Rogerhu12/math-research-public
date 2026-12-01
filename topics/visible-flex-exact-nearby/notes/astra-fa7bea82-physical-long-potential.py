"""Directed finite terminal-Ai source with the full potential on its analytic disk."""
import argparse
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
import multiprocessing
from pathlib import Path
import subprocess
import sys

TOPIC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOPIC / "scripts"))
from flint import acb, arb, ctx
import fourfold_codazzi_collar_laurent_owner as owner
from fourfold_codazzi_collar_laurent_terminal import (
    combined_physical, terminal, geometry,
)
from fourfold_codazzi_collar_signed_laurent_enclosure import angular_taylor
import fourfold_codazzi_correlated_collar_reference as reference

SOURCES = {
    "fourfold_codazzi_collar_laurent_terminal.py": "ac9e7b224d93d2a126a60fe5e8a40769635ab69f8b33be1cb1033971b37257e2",
    "fourfold_codazzi_correlated_collar_reference.py": "2f7f1b88e411726b9098ce98264d6e7778b03dbc7dbdb557bb6537fd6a16af53",
    "fourfold_codazzi_collar_signed_laurent_enclosure.py": "e797145349273c8cb0b659ae208722159c2422f1ce63fd63ddaf4fde38f48d5f",
    "fourfold_codazzi_collar_laurent_receiver.py": "7ba5fbbbfcec269d19ae97472b18d3b36e63904f336a8bcdc96d7b02c2fd60dd",
    "fourfold_codazzi_collar_signed_inputs.py": "e854d245cd066379986c25fd7b932129553cc13af56d51919de538e5592377a1",
}
INPUT_SHA = "8c7e3995ea38d81af07a664866d9e6fd34735f29e1cb3a04ee5c9b9d59e71763"
SLABS = 16
PRECISION = 320
DIGITS = 26


def potential(coeff, angle):
    """128 actual coefficients or full Cauchy disks, before both derivatives."""
    radial_scale = owner.exact(reference.R)
    values = reference.bounded_potential(coeff, 128)
    average = [value / (2 * k + 1) for k, value in enumerate(values)]
    bound = arb(276)
    return (
        angular_taylor(angle, values, bound),
        angular_taylor(angle, values, bound, 1).scale(1 / radial_scale),
        angular_taylor(angle, average, bound),
        angular_taylor(angle, average, bound, 1).scale(1 / radial_scale),
        angular_taylor(angle, average, bound, 2).scale(1 / radial_scale**2),
    )


def terminal_ai_source(fields, original_scalar_jets, lo, hi):
    frequency = arb(4 * lo).union(arb(4 * hi))
    inverse = owner.exact(Fraction(1, 4 * hi)).union(owner.exact(Fraction(1, 4 * lo)))
    angle = fields["T"].scale(1 / owner.exact(reference.R))
    coeff = reference.scaled_potential(original_scalar_jets, lo, hi)
    params = potential(coeff, angle)
    columns, shear = terminal(angle, coeff, lo, hi)
    _, phase_field = fields["chi"].separated_mean()
    rows = []
    for sign in (1, -1):
        height, derivative = combined_physical(fields, inverse, params, sign)
        phase = phase_field.scale(acb(0, sign) * frequency).exponential()
        pure, companion = [(height * v + derivative * d) * phase for v, d in columns]
        rows.append(pure + companion.scale(shear))
    return rows


def decimal_ceiling(value):
    return int((value.upper() * 10**DIGITS).upper().ceil().unique_fmpz())


def slab(i):
    coeff, fields, major, numerator, tail, outer, _ = DATA
    left, right = map(Fraction, owner.ROOT)
    rho = owner.exact((left - owner.CUT) * Fraction(i, SLABS)).union(
        owner.exact((right - owner.CUT) * Fraction(i + 1, SLABS))
    )
    geo = geometry(fields, major, numerator, tail[owner.WIDTH], outer, rho)
    result = owner.W.zero()
    for lo, hi in owner.bands():
        rows = terminal_ai_source(geo, coeff, lo, hi)
        caps = [[abs(f.coeff(h)).upper() for h in range(-128, 129)] for f in rows]
        error = max(f.error for f in rows).upper()
        result = owner.W.merge(result, owner.W.band({True: (caps, error)}, lo, hi, True))
    return i, decimal_ceiling(owner.W.full_cost(result))


if __name__ == "__main__":
    cmd = argparse.ArgumentParser(description=__doc__)
    cmd.add_argument("--jobs", default=3, type=int)
    args = cmd.parse_args()
    assert 1 <= args.jobs <= SLABS
    assert version("python-flint") == "0.9.0"
    for name, digest in SOURCES.items():
        assert sha256((TOPIC / "scripts" / name).read_bytes()).hexdigest() == digest
    ctx.prec, ctx.cap = PRECISION, 9
    repo = TOPIC.parents[1]
    def read(commit, path):
        return subprocess.check_output(["git", "show", commit + ":" + path], cwd=repo)
    DATA = owner.receive(read)
    assert len(DATA[-1]) == 112 and sha256(owner.canonical(DATA[-1])).hexdigest() == INPUT_SHA
    levels = owner.bands()
    assert len(levels) == 41 and levels[0][0] == 97 and levels[-1][1] == 2**20
    assert all(x[1] + 1 == y[0] for x, y in zip(levels, levels[1:]))
    assert owner.DEGREE == 128 and owner.WIDTH == Fraction(1,512)
    with multiprocessing.get_context("fork").Pool(args.jobs) as pool:
        rows = []
        for index, upper in pool.imap(slab, range(SLABS)):
            rows.append(upper)
            print("slab", index, upper, flush=True)
    length = Fraction(owner.ROOT[1]) - owner.CUT
    finite_pre_j = length * sum(rows) / (SLABS * 10**DIGITS)
    full = owner.exact(finite_pre_j)**2 + owner.exact(length) * arb(".06613")**2
    natural = arb(".571") * arb("4.394308") * full.sqrt()
    raw = arb("12.4") * natural
    right = arb("10.611") * arb("1.061") * (arb(".097")**2+arb(".022")**2).sqrt()/arb("1.1") * natural
    print(json.dumps(dict(
        kind="full_terminal_ai_with_128_potential_coefficients",
        scalar_bound_numerator=sum(rows), digits=DIGITS, slabs=SLABS, bands=len(levels),
        finite_pre_J_upper=str(finite_pre_j), natural_waist_upper_numerator=decimal_ceiling(natural),
        raw_common_upper_numerator=decimal_ceiling(raw), normalized_right_upper_numerator=decimal_ceiling(right),
        input_sha=INPUT_SHA, source_sha=sha256(Path(__file__).read_bytes()).hexdigest()
    ), sort_keys=True), flush=True)

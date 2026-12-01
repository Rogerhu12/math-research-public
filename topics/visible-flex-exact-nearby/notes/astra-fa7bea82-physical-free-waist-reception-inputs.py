"""Original endpoint inputs for the R274 physical projection and its first correction."""
from fractions import Fraction
from pathlib import Path
import subprocess
import sys

from flint import arb, ctx

topic = Path(__file__).resolve().parents[1]
repo = topic.parents[1]
sys.path.insert(0, str(topic / "scripts"))
import fourfold_codazzi_true_characteristic_seed_admission as seed
import fourfold_codazzi_root_Laurent_Taylor_algebra as laurent
from fourfold_codazzi_true_ratio_label_quadrature import selected_model_inputs
from fourfold_codazzi_true_phase_signed_speed import restricted
from fourfold_codazzi_signed_density_transport_arithmetic import exact

ctx.prec = 256


def historical(commit, path):
    return subprocess.check_output(["git", "show", commit + ":" + path], cwd=repo)


stages, _, _ = seed.admit(historical, ["complete-background-root-series"])
background = stages["complete-background-root-series"]
assert all(background[k] for k in ("complete_mean_at_all_orders_retained",
                                   "original_65_and_193_rows_retained",
                                   "zero_bump_germ_and_fixed_eta0",
                                   "positive_order_value_repair_derivatives_exactly_zero"))


def root(k):
    return laurent.unpack_series(background["series"][k])[0]


def wiener(poly, derivative):
    return sum((abs(z).upper() * (4 * abs(h))**derivative
                for h, z in enumerate(poly.c, poly.lo)), arb(0))


F = (root("u") * root("v")) * (root("beta").scalar_value() / root("eta").scalar_value())
print("root", [str(wiener(F, i)) for i in range(4)], flush=True)

inputs, _, _, _ = selected_model_inputs(repo)
l, _, k, i = inputs.plan[-1]
assert l == 0
_, _, (u, v, _, gamma, q) = inputs.nominal((l, l, k, i), 0, True)
u, v = u + inputs.du, v + inputs.dv
eta = -gamma * v.mean()
centre, models = inputs.rows[i]
qrr = 2 * restricted(models["q"], exact(-centre), 2)
br = restricted(models["beta"], exact(-centre), 1)
r_plus = u + v * q
sr = (qrr/(2*q) + br*(1 + r_plus*r_plus)) * (1/(2*eta*q))
print("waist", [str(x) for x in (q, eta, qrr, br)], [str(sr.a(i)) for i in range(4)], flush=True)


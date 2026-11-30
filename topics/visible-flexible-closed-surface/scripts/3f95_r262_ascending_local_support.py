"""Search genuine compactly supported displacement columns on the ascending crown."""
from fractions import Fraction
from types import SimpleNamespace

import numpy as np


LEFT = Fraction(5, 8)
RIGHT = Fraction(15, 16)


def support_rows(fixed, spans):
    knots = fixed.nested.knot_vector(spans)
    # Controls 0, 1, 2 and the last three are fixed at zero. Free row i is
    # global control i+3; its degree-five support is [knot[i+3],knot[i+9]].
    return np.asarray([i for i in range(spans - 1)
                       if LEFT <= knots[i + 3] and knots[i + 9] <= RIGHT],
                      dtype=int)


def check_radial_zeros(model, rows):
    radial = model["ops"][0]
    outside = (model["t"] <= float(LEFT)) | (model["t"] >= float(RIGHT))
    for derivative in radial:
        if np.any(derivative[outside][:, rows] != 0):
            raise ArithmeticError("The selected displacement has an active exterior jet")
    return int(outside.sum())


def directions(fixed, curvature, models, jets, observations, raw, jac, x):
    radial, angular = models[0]["ops"]
    spans = radial[0].shape[1] + 1
    channels = angular[0].shape[-1]
    modes, remainder = divmod(channels - 2, 3)
    if remainder or x.size != (spans - 1) * channels:
        raise ValueError("Unexpected clamped physical crown degrees of freedom")
    rows = support_rows(fixed, spans)
    exterior_samples = [check_radial_zeros(model, rows) for model in models]
    receipt = dict(support=[str(LEFT), str(RIGHT)], radial_rows=rows.tolist(),
                   exterior_radial_samples=exterior_samples,
                   Gram_hot_t=[o["gram_at"][0] for o in observations],
                   K_hot_t=[o["K_at"][0] for o in observations],
                   K_hotspots_outside=sum(not float(LEFT) < o["K_at"][0] < float(RIGHT)
                                          for o in observations))
    if not len(rows) or any(not float(LEFT) < o["gram_at"][0] < float(RIGHT)
                            for o in observations):
        return [], receipt
    peak = max(o["gram"] for o in observations)
    out = []
    for limit in sorted({min(6, modes), modes}):
        count = 3 * limit + 2
        active = (channels * rows[:, None] + np.arange(count)).ravel()
        J = jac[:, :, active]
        local = []
        for m, original in zip(models, jets):
            R, A = m["ops"]
            local.append(dict(m, ops=([r[:, rows] for r in R], [a[:, :, :count] for a in A]),
                              original_jets=original))
        # All nonlinear baseline jets are evaluated from the parent with every
        # mode; only the tangent columns use the smaller control array.
        parent = SimpleNamespace(physical=lambda m, _: m["original_jets"])
        candidates, _ = curvature.directions(parent, local, np.zeros(len(active)),
                                              observations, raw, J, True)
        candidates.append(("spectral", fixed.exchange(raw, J, peak)))
        candidates.append(("rms22", fixed.propose(raw, J, peak, 22)))
        for name, small in candidates:
            if small is None:
                continue
            full = np.zeros_like(x)
            full[active] = small
            out.append((f"support-{spans}-{limit}-{name}", full))
    return out, receipt

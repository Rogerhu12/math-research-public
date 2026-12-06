"""Select an exact rational angular trace from the rounded two-dimensional trial.
The generated integers define new data. The accompanying rational verification
and the R466 existence theorem operate independently of this floating observer.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np

SOURCE = "2026-12-06-e68bc6c3-two-real-polar-port-positive-pole.py"
spec = importlib.util.spec_from_file_location("positive_pole", Path(__file__).with_name(SOURCE))
pole = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pole)
METRIC = [2.2825243771163497,-0.012599232334899624,-2.629373543263175,-1.9122196464547287,-2.6901367093175095,0.8478493641136977,-2.2870431522177217,-2.5758819036760414,-2.8030806981879333,-2.535115213471465,-2.830313543676951,-1.6645393571159155]

def observe(lower_file):
    n, nc = 72, 64
    lower = pole.mid.helper.read_port(lower_file)
    obj, data = pole.continued(lower, .626, 5., 12., .025, .04, 0., METRIC, n, nc, 4.25)
    info = obj.solve()
    assert info["achieved"] == 1
    field = obj.x[:-1].reshape(obj.m + 1, obj.width)
    alpha, beta = data["capAlpha"], data["capBeta"]
    qref = obj.qrot[nc:]
    rad = np.sqrt(2*qref**2 / (alpha + np.sqrt(alpha**2 + 4*beta*qref**2)))
    cs = np.cos(np.pi * np.outer(np.arange(1, n), np.arange(n) + .5) / n)
    sn = np.sin(np.pi * np.outer(np.arange(1, n), np.arange(1, n)) / n)
    output = []
    for cut in (.5, .25):
        j = np.flatnonzero(rad >= cut)[-1]
        eta = (rad[j] - cut) / (rad[j] - rad[j + 1])
        v = (1-eta)*field[nc + j] + eta*field[nc + j + 1]
        q = cut*np.sqrt(alpha + beta*cut**2)
        p = np.sqrt((alpha + 2*beta*cut**2)/(alpha + beta*cut**2))
        coeff = (2/n)*(cs @ v[:n])/q
        mixed = (2/n)*(sn @ v[n:])/(p*q)
        denominator = 10**12
        frozen = np.rint(denominator*coeff).astype(np.int64)
        output.append(dict(x=cut, denominator=denominator, cosine_numerators=frozen.tolist(),
                           floating_cut_indices=[int(nc+j),int(nc+j+1)],
                           floating_normalized_mixed_plus_cosine_l1=float(sum(abs(mixed+coeff))),
                           floating_normalized_mixed_sine_head=mixed[:6].tolist(),
                           floating_nonconstant_q_sup=float(np.max(abs(v[:n]-v[:n].mean()))),
                           floating_p_sup=float(np.max(abs(v[n:])))))
    return dict(angles=n,central_cells=nc,tail_target=4.25,actual_inner_ratio=data["radiusRatio"],
                reference_u="313/500",reference_right_k="1/25",cuts=output)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lower")
    parser.add_argument("output")
    args = parser.parse_args()
    result = observe(args.lower)
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, separators=(",",":")))

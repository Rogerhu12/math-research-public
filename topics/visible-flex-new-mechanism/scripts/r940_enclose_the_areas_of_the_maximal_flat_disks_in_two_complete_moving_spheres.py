"""Price the two endpoint flat disks using their complete waist line integrals."""
import argparse
import json
from flint import arb, ctx
from r940_certify_the_polar_area_slack_for_the_strictly_curved_closed_waist_and_two_exact_negative_shoulders import prepare, phase_area, rat, read_value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("config")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    with open(args.config, encoding="utf8") as stream:
        cfg = json.load(stream)
    ctx.prec = cfg["precision_bits"]
    extent = rat("399/401")
    cells, _, perimeter = prepare(cfg["cells_each_bend"], extent)
    eta = rat("3/500")
    smoothing = eta * perimeter + arb.pi() * eta**2
    values = []
    for phase in (-extent, rat("49/50")):
        area = phase_area(cells, phase, phase)
        values.append(area + arb(0, smoothing.abs_upper()))
    difference = values[1] - values[0]
    # The parallel-disk area A-P*u+pi*u^2 decreases for u <= 7/8.
    umax = rat("7/8")
    assert perimeter > 2 * arb.pi() * umax
    face = min(area.lower() for area in values) - perimeter * umax + arb.pi() * umax**2
    mix = perimeter * rat("1/25") * rat("101/100")
    report = {
        "waist_area_intervals": [[read_value(x, False), read_value(x, True)] for x in values],
        "complete_flat_face_difference_lower": read_value(difference, False),
        "either_flat_face_area_lower": read_value(face, False),
        "mix_annulus_area_upper": read_value(mix, True)
    }
    print("R940_INTRINSIC_FLAT_FACE_AREAS", json.dumps(report), flush=True)
    with open(args.out, "w", encoding="utf8") as stream:
        json.dump(report, stream)
    if not (difference > rat("1/2") and face > mix):
        raise ArithmeticError("directed global component distinction did not close")


if __name__ == "__main__":
    main()

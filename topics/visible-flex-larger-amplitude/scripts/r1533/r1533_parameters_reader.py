"""Read the nine frozen R1533 hardware inputs, with the two original rounding rules."""
from fractions import Fraction
from pathlib import Path
import json
import sys


def exact_parameters(case):
    return [Fraction.from_float(float(case[key])) for key in ("a", "R", "H", "b", "d")]


def old_graph_margins(case):
    a, radius, height, side_bend, offset = exact_parameters(case)
    conservative_tube = (radius + side_bend) / 5
    trial = Fraction((1000 * conservative_tube).__floor__(), 1000)
    margins = [
        conservative_tube - trial,
        2 * trial - (radius - a),
        height - 2 * trial - Fraction(27, 25) * side_bend,
        radius**2 - (abs(offset) + trial)**2 - a**2,
    ]
    return {
        "index": case["index"],
        "trial": str(trial),
        "lower_millionths": [(margin * 1000000).__floor__() for margin in margins],
        "strict": all(margin > 0 for margin in margins),
    }


def crown_graph_margins(case):
    a, radius, height, side_bend, offset = exact_parameters(case)
    down = lambda x: (1000 * x).__floor__()
    up = lambda x: -down(-x)
    trial_milli = (down(radius) + down(side_bend)) // 5
    gap = 2 * trial_milli - up(radius) + down(a)
    height_gap = 25 * (down(height) - 2 * trial_milli) - 27 * up(side_bend)
    center_gap = down(radius)**2 - (up(abs(offset)) + trial_milli)**2 - up(a)**2
    return {
        "index": case["index"],
        "tMilli": trial_milli,
        "gapMilli": gap,
        "heightOver25000": height_gap,
        "centerOverMillion": center_gap,
        "strict": min(gap, height_gap, center_gap) > 0,
    }


if __name__ == "__main__":
    default = Path(__file__).with_name("r1533-signed-cap-hardware-parameters.json")
    with (Path(sys.argv[1]) if len(sys.argv) > 1 else default).open() as stream:
        words = json.load(stream)
    print(json.dumps({"old": [old_graph_margins(case) for case in words["old"]["cases"]],
                      "crown": [crown_graph_margins(case) for case in words["crown"]["cases"]]}, indent=2))

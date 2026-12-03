"""Exact rational comparisons for the bf5e two-ended meridian bounds."""
from fractions import Fraction


def main():
    q = Fraction
    error = q("1e-11")
    radius = q(".297")
    min_support = q("1.18239")
    max_norm = q("1.278")
    cosine = q(".692")
    cap_length = q(".430")
    speed = 1 + error
    assert (min_support - radius) / max_norm > cosine
    assert (radius / cosine) ** 2 < (1 - error) * cap_length**2
    assert speed**2 >= 1 + error

    cap_rim = q(".141")
    shoulder_exit = q(".063802")
    bridge_length = q(".324")
    cap_bound = cap_rim / 2 + speed * cap_length
    bridge_bound = (cap_rim + shoulder_exit) / 2 + speed * bridge_length
    shoulder_bound = q(".510303")
    assert cap_bound < q(".501") < shoulder_bound
    assert bridge_bound < q(".427") < shoulder_bound
    diameter = q("2.97972755")
    material_ratio = shoulder_bound / diameter
    assert material_ratio == q(10206060, 59594551)
    assert material_ratio < q(".171259")
    marker_height = q(3326397, 8192000000 * 10**72)
    shape_ratio = marker_height / diameter
    assert shape_ratio < q("1.363e-76")
    print("cap, connection, material/D, shape/D", cap_bound, bridge_bound,
          material_ratio, shape_ratio)
    print("approximate figures", *(float(x) for x in (
        cap_bound, bridge_bound, material_ratio, shape_ratio)))


if __name__ == "__main__":
    main()

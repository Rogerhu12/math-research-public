from fractions import Fraction as Q
import json
D = Q("2.979727742894692521814109")
d_min = Q("0.299771200788193418520782")
d_max = Q("0.299771200788193418520783")
reach = Q(100000, 328327)
h = Q(3326397, 8192000000 * 10**72)
checks = {
    "normal_segment_inside_global_tube": d_max < Q(3, 10) < reach,
    "held_ratio_strict": d_min > Q("0.10060355") * D,
    "true_plane_height": Q("1.1823901949") - h > Q("1.18"),
    "grip_diameter_ratio_strict": Q("2.36") > Q("0.79") * D,
    "grip_inside_planar_cuff": Q(5, 4) < 20,
    "grip_outside_north_markers": Q(35, 124) < Q(3, 4),
    "grip_outside_south_marker": Q(1, 31) < Q(3, 4),
    "reach_ratio_strict": reach > Q("0.1022") * D,
    "metric_error_only_approximate": Q(600171258471, 10**23) > 0,
}
assert all(checks.values()), checks
print(json.dumps(checks, sort_keys=True))

"""Exact arithmetic for the last numerical budgets in R529."""

from fractions import Fraction as F

q_min = F(".88092939")
q_max = F("1.10505216")
shape = max(1 / q_min - 1, 1 - 1 / q_max)
assert shape < F(".13517")
target = F(".7")
change = max(target - F(".69887212277"), F(".70084146260") - target)
assert change < F(".001128")
pi_upper = F(355, 113)
single = F(".102482393314") + 3 * pi_upper * F(".001128") * F(".13517")
roundtrip = F(".058404984225") + 2 * pi_upper * F(".001128") * F(".13517")
assert single < F(".103920") < F(".105")
assert roundtrip < F(".059364") < F(".060")

# Twice integrating the metric bump after collecting the q_t and q terms.
power = F(7, 2)
mean_prefactor = (2 * F(5, 2) - F(5, 2)) * power * (power + 1) / (32 * 3)
assert mean_prefactor == F(105, 256)
print("R529: the single and roundtrip limits are below .103920 and .059364")

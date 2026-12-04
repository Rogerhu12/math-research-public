"""Exact scalar checks for the longer cylinder in R395. Run with Python 3."""
from fractions import Fraction as F


def sin_lower(x):
    return x - x**3 / 6 + x**5 / 120 - x**7 / 5040


def cos_lower(x):
    return 1 - x**2 / 2 + x**4 / 24 - x**6 / 720


old_h, new_h, phase = map(F, (".650", ".900", ".940"))
diameter = F("4.182") + new_h - old_h
tube = F(".135")
translation = F("2.72") * sin_lower(phase / 2) * cos_lower(F(".5"))
harmonic = F(2, 3) * F(".96") * F("1.129") * sin_lower(phase) * sin_lower(F(1))
tail = (2 * F(".871") / 63 + F(".0456") / 3) / F(".9772")
support = F(".15") * (translation + harmonic - tail)
assert diameter == F("4.432")
assert phase < F("1.02610") and new_h > diameter / 5
assert tube * F("7.33") < 1 and tube > F(".03") * diameter
separation = 2 * F(".87") * F("1.5") * F(".32") * (1 - F(".738")**2 / 2)
assert separation > F(".6") > 2 * tube

for name, error, gate in [
    ("frozen", F(".001402"), F(".2236225")),
    ("finite-order waist", F(".001412"), F(".2235825")),
]:
    held = min(new_h / 2, support - 4 * error)
    assert held > gate > diameter / 20
    print(name, "whole-image held >", gate, "required", diameter / 20)

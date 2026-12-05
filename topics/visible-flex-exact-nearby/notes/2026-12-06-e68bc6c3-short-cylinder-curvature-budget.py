"""Outward lower bound on the two focal distances on the 4.10-diameter sphere."""
from math import isqrt

scale = 10**12
subdivisions = 6400
radius = 2050 * scale // 1000
length = 1659 * scale // 1000
rim_low = 1036 * scale // 1000
rim_high = 1250 * scale // 1000
rim_height = 804 * scale // 1000
extreme_rim = 1151 * scale // 1000
pole_height = 1998772 * scale // 10**6
assert (pole_height - rim_height)**2 > length**2 - extreme_rim**2
assert radius % subdivisions == 0

least = 10 * scale
for cell in range(subdivisions):
    lo = radius * cell // subdivisions
    hi = radius * (cell + 1) // subdivisions
    height = isqrt(radius**2 - hi**2)
    radial_gap = max(0, rim_low - hi, lo - rim_high)
    first = isqrt(radial_gap**2 + max(0, height - rim_height)**2)
    second = isqrt(lo**2 + max(0, height - pole_height)**2)
    least = min(least, first + second)

assert least > length
print(least, scale)

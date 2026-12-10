# The larger compact mark after regularizing its actual radial speed

Use [the accepted larger physical chord](2026-12-10-the-physical-chord-grows-but-the-free-radial-mean-nearly-collapses.md) as the literal position input to the [next equations](../scripts/r940_repair_the_free_radial_gauge_on_the_already_extended_physical_chord.py) with [these settings](../computations/20261210-same-cumulative-cap-and-increased-chord-with-controlled-radial-mean.json). In the work residual replace the radial squared-speed error $e-\bar e$ by $e-(1-.0007)\bar e$, with the same change in both derivative blocks. This prices departures of the radial profile from the previous clock; it is **not** added in the physical audit. The derivative and quadratic directional checks had relative errors below $1.65\,10^{-13}$ and $1.08\,10^{-15}$. The first eight corrections keep the accepted increased chord. The radial profile range on the 960-angle check changes from [.12016,2.12321] to [.99999929,1.00006215]. On that same grid the new results are as follows. The [three-coordinate bound](../results/R940-one-octant-orbit-certifies-the-entire-three-coordinate-quarter-displacement-for-both-rigid-components.md) uses componentwise absolute values.

| field | steps | fixed height difference | sampled orbit bound | Gram peak | sampled curvature |
|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 0.040582636 | 0.05495968 | 5.565061e-7 | 3.176775 |
| 1 | 8 | 0.040932636 | 0.05541657 | 1.536029e-6 | 3.232996 |
| 2 | 8 | 0.041432636 | 0.05608901 | 3.224696e-6 | 3.317930 |
| 3 | 8 | 0.042432636 | 0.05743097 | 6.181159e-6 | 3.412941 |
| 4 | 7 | 0.045432636 | 0.06151760 | 1.487895e-5 | 3.923116 |
| 5 | 3 | 0.050432636 | 0.06827922 | 3.866950e-5 | 4.483130 |
| 6 | 8 | 0.065432636 | 0.08932952 | 1.671237e-4 | 6.268060 |
| 7 | 7 | 0.090432636 | 0.12429888 | 3.149811e-4 | 9.597469 |

The sampled maximum position norm is 1.0528367. With the two mirrors and reflection in the waist this also lower bounds the half diameter, up to rounding. Thus even the printed last orbit bound falls well short of the required displacement, and a principal curvature above $5/1.0528367$ would already preclude the prescribed tube. This is a set of sampled static disks at different profiles. No refinement or global moving carrier follows. All eight fields are retained in reflected-physical-positions.npz, artifact 16416883519, SHA256 e8fdb05a3e88555a63f7babf07448a7380462bea6ea0c9217537822c769638c9.

# Two moving physical lids with a common nonradial tensor

Numerical evidence. Use the [script](../scripts/r940_solve_a_nonradial_material_metric_and_the_true_moving_space_lids_in_the_rotating_angular_chart.py) and [parameters](../computations/20261210-a-moving-two-mode-metric-at-the-actual-tilted-negative-mouth.json) for run 48665032088. The imported position coefficients of the earlier short-window solve are re-evaluated with the corrected angular support. This changes the actual surfaces. The full sweep tests on the two sides return errors below $1.23\cdot10^{-15}$. The [time representation](../results/R940-moving-the-two-complete-lids-in-a-rotating-chart-forces-a-finite-nonradial-material-spectrum-and-a-time-enclosure.md) is used on the moving charts, with both signs of phase, and with a target translating in those coordinates but fixed at material labels. The first solve has one time harmonic and the next two have two, with both physical charts moving. This is a change of trial functions and fitted tensor, not a convergence test at frozen coefficients.

| order | north independent Gram | south independent Gram | north time bound | south time bound | initial diameter sample |
|---|---:|---:|---:|---:|---:|
| 1 | .110448 | .073292 | .112176 | .074335 | 2.952319 |
| 2 | .124601 | .070074 | .138376 | .075120 | 2.943854 |
| 2 | .118609 | .067377 | .132637 | .072071 | 2.941967 |

The last independent grids have 102366 spatial sites per chart and 48 phases. The worst north Gram site has meridian fraction .037352 and angular coordinate zero at phase zero. In the south it is .076265 at the same angle and phase. The corresponding independent focal maxima are 1.015319 and 1.053587. The latter is at fraction .002965 and angle .939947. The south working sample had reported .991554, missing this violation.

The [tube estimates](../results/R940-a-full-time-estimate-for-every-direction-of-the-shape-operator-and-both-chord-orders-on-the-moving-two-lid-sphere.md) on 1850 spatial samples and 224 phases give last measured ratios 1.002791 for focus and .970258 for the two-point test, with respective time bounds 1.009298 and .978049 on that grid. The separate spatial peak above shows why the temporal estimate at these fixed points does not settle even the curvature requirement. The volume quadrature changes from 8.708972 to 8.755311, without validation. The common Gram error fails by a wide margin. Freeing the second mode with this restricted angular and pole parametrization did not beat the [corrected radial carrier fit](./2026-12-10-the-full-required-angular-sweep-in-the-physical-two-lid-problem-and-its-southern-focal-peak.md).

Generated fields in artifact 16468777599 (SHA-256 d9923e79a1ea72d45a13ffac60a25e71334bf64246a21704a9eb3eb20d738462) with individual SHA-256

- `physical-motion-0.npz` 6e94bc6267579f96993983c86bbbcfd0a32a6b9850ecf51c808cc852a1d0539e
- `physical-motion-1.npz` d544b84236039dd0b2a023bd5a6970ec95a52651ca00e2c40b8be50fd162522b
- `physical-motion-2.npz` d4c54838bba57883261e3747663ea4c4eef182aa4b0aab4ee769ac64c272aefd

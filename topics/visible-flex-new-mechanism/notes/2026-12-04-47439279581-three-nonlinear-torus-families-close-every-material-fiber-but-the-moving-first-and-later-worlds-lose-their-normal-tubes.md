# Three nonlinear torus families close every transverse fiber and fail the metric and tube tests

**Measured outcome.** The first surface, the later surfaces and the choice of fixed metric all changed in this experiment. Every transverse material curve is closed and has length $2\pi\rho$ at all times by the defining formula, with $\rho=.348$. The remaining two metric components did not agree with those of the selected first surface. The largest stroke contracted a registered half-chord by $.995$. Its nine stored time slices on the two independent layouts reached relative Gram errors $1.48177$ and $1.52182$, principal curvatures $524.180$ and $12{,}508.416$, and signed normal-ball penetrations $.32407$ and $.32766$. Even its first surface exceeded the allowed curvature. These are new position functions built on a different physical radius and different initial geometry from the [six linear displacements](2026-12-04-47435906179-periodic-displacements-of-the-actual-helix-torus-fibers-reach-a-large-chord-change-and-lose-the-metric-and-tube.md).

## Geometry, common labels and a movable reference

Use the explicit periodic Frenet frame $\mathcal R(q)$ of the R1273 center $\gamma$ on the whole longitudinal circle. In that frame take trigonometric vector functions $C(q,t), S(q,\alpha,t)$ with no constant angular term in $S$. At the seed the transverse curve in the normal plane has the term $-(e^{i\alpha}+.012e^{-2i\alpha})$. This threefold oval is not centrally symmetric. Its coefficients and center may change in the first surface. Put
$$
 \ell(q,t)=\frac{1}{2\pi}\int_0^{2\pi}|S_\alpha|\,d\alpha,\qquad
 v=\pi+\int_0^\alpha\frac{|S_\beta|}{\ell}\,d\beta,\qquad
 Y=\gamma+\mathcal R\left(C+\frac{\rho}{\ell}S\right)+d(t)\cos q .
$$
Whenever $S_\alpha\ne0$, the material angle is a degree-one diffeomorphism and
$|Y_v|=\rho$ identically. The initial vector $d(0)=0$. At each time $d(t)$ acts on the two material points $(0,\pi),(\pi,\pi)$ with opposite signs. It is computed from their current uncorrected Cartesian difference so that their corrected half-chord is the initial half-chord minus the designated stroke times $t$. The check uses the two actual positions. These endpoints have $\alpha=0$ identically.

The real Fourier coefficients split into a freely fitted first frame, an endpoint contribution multiplied by $t$, and an independent intermediate contribution multiplied by $4t(1-t)$. Their respective sizes are 30, 93 and 39. The metric associated to one set of coefficients is the complete first surface's pullback on its own true arclength labels. The three successive stages select different coefficients and different candidate metrics. For fixed coefficients the reference in the report is the same for every time slice.

For an angle map $v=A(q,\alpha,t)$ define $u=Y_\alpha/(\rho A_\alpha)$ and $l=Y_q-(A_q/A_\alpha)Y_\alpha$. Put $f=l\cdot u$ and $h=|l-fu|$. At any common material label, set $\sigma=h_t/h_0$ and $e=(f_t-f_0)/h_0$. In the initial orthonormal frame the exact relative Gram is
$$
 \begin{pmatrix}\sigma^2+e^2&e\\e&1\end{pmatrix}.
$$
The numerical source evaluated the two scalar columns on each frame's own raw grid, then interpolated to common material angles. Curvature and normal-ball tests used the Cartesian derivatives and the physical points before relabeling. The angular mean and primitive were approximated by the respective layout's periodic trapezoidal and Fourier rules. The identity for the angular coefficient holds for the defining continuous integral. It does not certify that every layout uses exactly its continuous normalization. The test recorded actual minimum raw section speed, angular steps and material heights.

## Independent physical tests

The work grid used 13 longitudinal stations and 40 raw angular nodes, with 20 material-angle samples. The nonlinear fit used the first frame and $t=.375,.75,1$. The independent reports used $41\times96$ and $59\times160$ separately shifted physical layouts with 38 and 54 material-angle nodes and nine times $0,1/8,\ldots,1$. The study checked the complete physical first and second derivatives, two signs of the normal ball, both relative metric eigenvalues, the source diameter, and the actual material half-chord. The maxima in the table extend over all nine times on their respective held layout.

| terminal stroke | work objective before / after | residual calls | initial sampled diameter, fine | initial origin diameter upper expression | full Gram peaks | curvature peaks | maximum two-sign penetration at $.1D_{\rm lower}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| .275 | 1.32183 / .22412 | 817 | 3.23240 | 3.26341 | 1.00901 / 1.22001 | 12.903 / 14.087 | .14061 / .14861 |
| .600 | 2.42448 / .59616 | 981 | 3.28163 | 3.33470 | 1.56042 / 1.59016 | 31.466 / 49.169 | .14963 / .22735 |
| .995 | 7.05680 / 2.08539 | 982 | 3.28656 | 3.33970 | 1.48177 / 1.52182 | 524.180 / 12508.416 | .32407 / .32766 |

The two fine-layout first-frame curvature peaks at the second and third stages were $5.324$ and $5.023$; the first stage already gave $4.481$. Thus a genuine failure appears before the terminal displacement. The terminal stage had minimum sampled raw section speeds $.82011/.81990$, so well-resolved movement around each fiber alone did not prevent severe loss of immersion quality in the two-dimensional surface. The much larger curvature on the finer independent layout prevents using the first of the two values as its limiting maximum. The $.995$ stroke exceeds $.3$ times the sampled first diameter but is less than $.3$ times the computed general upper envelope. Neither the macro ratio nor continuous embedding is certified for a qualified complete family.

## Reproduction

[Official job](https://github.com/Rogerhu12/math-research-public/actions/runs/47439279581/job/145412422566) · [Coefficient sets and per-frame reports](https://github.com/Rogerhu12/math-research-public/actions/runs/47439279581/artifacts/15895689137) · [New source](../scripts/r938_close_every_spatial_torus_fiber_at_true_arclength_while_moving_the_initial_metric_and_the_entire_periodic_world.py) · [Frozen configuration](../computations/registered-closed-arclength-torus-with-movable-initial-fibers-and-three-physical-strokes-20261204.json).

The trigger was `9dae2b31ecec9b7ae651309426e8d80aea6ca0e1`, source `61bca21b84b8c56b175a9e9eb3afe3257c6334c2` and configuration SHA-256 `d7e8449520afd2d84b29036cc90292a490039275997dd7e88b1bbeae2243bacf`. The 17,443-byte artifact has SHA-256 `98b4399017d63d1a90169d87dd10154ae5c0c917daeb348dec12666f91e137e8`. The 69,923-byte summary has SHA-256 `c5c59d619b476ef929c00aaa572e5b8e53e57225d65bf83f74f78df78ccc52b8`. The contained scientific runtime was $32.169128405$ s and the outer runtime including import was $32.707698784$ s. Each NPZ supplies all three temporal coefficient sets, the radius, the initial seed and the stroke. They define a continuous-time formula at both true periodic identifications. No earlier comparison field, tube PDE, or linear bending fit was executed again.

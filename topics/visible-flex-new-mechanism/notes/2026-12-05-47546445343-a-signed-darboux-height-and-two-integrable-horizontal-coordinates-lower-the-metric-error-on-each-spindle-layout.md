# A signed Darboux height and two integrable horizontal coordinates lower the metric error on each spindle layout

[Run 47546445343](https://github.com/Rogerhu12/math-research-public/actions/runs/47546445343), job 145756013653, used the [five accepted physical layouts](2026-12-05-47544387677-three-integrable-directional-changes-of-the-anisotropic-spindle-reduce-the-largest-fixed-metric-error-and-leave-a-focal-excess.md) and their common initial induced tensor. The [intervening anisotropic line-field test](2026-12-05-47545361525-three-anisotropic-spatial-line-fields-have-regular-metric-roots-but-their-integrable-fits-fail-the-whole-spindle-test.md) admitted zero changes.

For each fixed world direction $n$ the height $z=n\cdot X+f$ varies by one real scalar spline. With the true initial connection and curvature the solver takes a finite Newton correction of the height equation $\det_g\nabla^2 z=K_g(1-|dz|_g^2)$. It uses the signed normal component $w$, $k=|dz|_g$, the unit material directions $E_1=\nabla z/k$, $E_2=JE_1$ and their duals $\theta^1,\theta^2$. When $0<k<1$, an exact physical horizontal differential has the form $wT\theta^1+JT\theta^2$ for a planar unit vector $T$ at angle $\psi$. The signed tangent equation is
\[
       kw\,d\psi=\nabla^2 z(E_2,\cdot).
\]
Indeed $dX(E_1)=(wT,k)$ and $dX(E_2)=(JT,0)$, whose frame connection on direction $i$ equals $w\,d\psi(i)$ and also $\nabla^2z(E_2,i)/k$. The computation fits a correction to the actual source bearing over its regular region. A final fit of the planar differential gives two globally single-valued horizontal Cartesian positions. All three resulting coordinate increments are regular material splines vanishing on the open caps and at the initial time. The signed local reconstruction motivates the fit. The fully reconstructed spatial positions and second derivatives determine its measured metric and geometry.

The first attempt 47546115925 stopped at the initial metric read because the field name differed from the shared evaluator. Run 47546237988 completed the first height, bearing and planar fits, then stopped when its summary encountered a NumPy integer. Its [852,082-byte artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47546237988/artifacts/15943259538), SHA-256 192a4739812ba632cd0f5ff29ceed6655c297a03c53827b693f2bdbeebce1915, stored all three coordinate systems and solutions. The successful continuation recovered those matrices, computed six further systems for the other axes and measured seven amplitudes for each of the three directions. The per-frame root diagnostics of the first three systems were unavailable after the interrupted summary. The matrices, coefficients and actual physical measurements were recovered.

The first input direction was proportional to $(.28,-.45,.848)$ and the combined gate accepted amplitude .025. At .06 the five-layout maximum strain was smaller, .19871505, but that amplitude gave a worse combined metric, bending and ball score. The directions proportional to $(.85,.40,-.34)$ and $(-.26,.91,.32)$ failed the gate. Their solved bearing fits included 126,040 and 126,822 regular samples. Their largest measured scalar Darboux residuals before the respective fits were 1.338624 and 1.642822.

| Layout | Relative fixed-metric error | Maximum absolute principal curvature | Opposite-ball penetration at .716 |
|---:|---:|---:|---:|
| 0 | 0.199326430 | 1.880168440 | 0.026310349 |
| 1 | 0.199227620 | 1.841082314 | 0.025662680 |
| 2 | 0.199608822 | 1.719505958 | 0.026144150 |
| 3 | 0.199622109 | 1.870402433 | 0.025304842 |
| 4 | 0.200071114 | 1.840711702 | 0.023447987 |

The five-layout maximum fell from .20161746 to .20007112. The full family still exceeds both the curvature and rolling-ball budgets. The [kernel](../scripts/r939_fit_the_darboux_height_and_both_integrable_horizontal_coordinates_of_the_true_five_layout_spindle.py) is Git blob 22af34f9d5c7e6024eca76aab175a7c880cc738a. The [configuration](../computations/recovered-three-darboux-systems-and-the-five-physical-spindle-layouts-20261205.json) has SHA-256 74ce9e3a24030ff23cfd7180054746ac5857441f775cda59293305ab44d15b24. The [129,630,368-byte archive](https://github.com/Rogerhu12/math-research-public/actions/runs/47546445343/artifacts/15943901278) has SHA-256 4a4046faacc315352d813e3ed6aa725e833099177d4b547b2f4fc00351ff5d13 and stores all five new physical layouts, the three sets of coordinate systems and the nine scalar/vector coefficients. Its 32,676-byte summary has SHA-256 57a9c10f2966c60f8a1aaf7d8532c3f62c4b96693a752a0e2e25a12e4b80054b.

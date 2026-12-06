# Positive line averages of inherited focal corrections

Let $f\in C^2_c(\mathbb R^3)$, let $w$ be a unit vector and let $L>0$. Replace the spatial field $f$ by
$$\bar f(X)=\int_0^1 f(X-sLw)\,ds.$$
It has compact support contained in $\operatorname{supp}(f)+[0,Lw]$. Both derivatives through order two commute with this integral. In particular
$$D^2\bar f(w,v)=\frac{D_v f(X)-D_v f(X-Lw)}{L}.$$
Thus this component of the averaged Hessian has absolute value at most $2\|Df\|_\infty|v|/L$. Taking $w_z\geq 0$ preserves the original lower bound on the support height.

For a fixed output vector $e$, if $1+D_ef\geq\delta>0$ then the positive convex mix $F=\operatorname{Id}+e[(1-\alpha)f+\alpha\bar f]$, $0\leq\alpha\leq1$, has the same lower derivative bound along every $e$-line. Each such line maps onto itself since the displacement vanishes at infinity, so $F$ is a global diffeomorphism.

For simultaneous fields with different output vectors $e_i$ and different shifts $a_i$, enclose the translated union of the $i$th support in a ball centered at $C_i+a_i/2$ of radius $R_i+|a_i|/2$. Its vertical half-width is at most $h_i+|(a_i)_z|/2$ when the original half-width is $h_i$. Join two indices if both enclosing balls and both vertical intervals intersect. At every point the active fields belong to a clique. If $L_i$ bounds $|c_i|\|e_i\|\|Df_i\|_\infty$, the maximum of the sums of $L_j$ over each closed graph neighborhood bounds the derivative norm of the sum of the mixed displacements. The individual summands have this bound for all $\alpha_i\in[0,1]$. A maximum strictly below one proves global injectivity and surjectivity by the contraction mapping theorem applied to the displacement. For time-dependent coefficients, the original unattenuated physical coefficients bound all their later gates. The upper cap still requires a true clearance from the union of all translated supports.

At the two adverse physical layers of the registered spindle the original functions are polynomials of degree at most twelve along straight lines on each radial piece. The source-anchored quadratic uses an inner sphere of radius $5R/8$ as well as the outer sphere. The flattened quadratic uses the original ellipsoid. Splitting the segment at every such intersection allows seven-point Gauss–Legendre integration to give the exact value, gradient and Hessian in exact arithmetic. Numerical structural checks, including source inversion and every original full material and mesh test, use floating point. The single physical layer computed at an anchor has to be tested against its actual focal curvatures, original comparison metric and both normal-ball orders.

The integral and expanded-support certificate are implemented in `scripts/r940_spread_a_compact_spindle_focal_field_along_a_true_line_segment_without_losing_positive_speed_and_recover_its_two_jet.py`, Git blob `8157d352855c15f84308fffbe6bb417bed8802ce`. The two actual source layers were identified in `R940-tracing-two-adverse-shoulder-curvatures-to-their-physical-source-and-refitting-to-the-true-hard-clearance.md`.

## Measurements on the two source layers

Run 47618606856, job 145984331103, evaluated 48 candidate combinations on each intermediate physical source. It recovered the source six-jets of the two dense patches and all six or eight material and triangular layouts. Ninety previously recovered source jets were reused. The largest discrepancies against the retained composed jets were $1.37\,10^{-11}$ at anchor 3 and $6.43\,10^{-12}$ at anchor 8.

| Anchor | Accepted source mixture | Patch maximum before and after | Independent patch maximum after | Short-chord inverse radius after |
|---|---|---:|---:|---:|
| 3 | .30 averaged along the recorded tangent, length .22 of the enclosing radius | 3.0531891 to 2.9631456 | 2.9440554 | 2.9174663 |
| 8 | .70 averaged vertically, length .22 of the enclosing radius | 3.1916091 to 2.9197382 | 2.9183513 | 2.8042029 |

The final axial coefficients on the two selected moving-material area rules were $-1.41204\,10^{-7}$ and $-2.83270\,10^{-8}$. Both changes passed the finite whole-layout area, curvature, material metric, closed spectral and ordered ball checks. The highest measured dense-patch curvatures still exceed the necessary curvature bound. Artifact 15975030673, 304988379 bytes, SHA-256 `3541851af38fc1e4537dda28a3679c7a785c455dd8bc98813084c3b59f347d84`, retains the incoming source jets, both accepted fields and the resulting dense and full layouts.

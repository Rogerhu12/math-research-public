# Recentering one integral and using the null direction on seventeen closed positions

**Proved.** For the [seventeen eighth-level positions](./R940-seventeen-closed-positions-at-77-ppm-and-a-simultaneous-exact-five-integral-correction.md), one can preserve the middle values of area and all three mirror lengths exactly and give every position the **same** integrated mean curvature
$$
              M_*=(1-.0442229150444\cdot10^{-6})M(18).
$$
After exact simultaneous corrections the Gram error against the original fixed central tensor is below **89.966 ppm**. Alternatively a different common choice for all five entries gives **89.794 ppm**. Either choice retains $D_0<2.987100$, reach $>.1000145D_0$ everywhere and marked change $>.3000190D_0$. This improves 113.004 ppm for the previous five-integral construction. The uncorrected 77 ppm positions do not have these exact five equalities.

## Reproduction and the linear box

Run [the target and right-inverse script](https://github.com/Rogerhu12/math-research-public/blob/4af9246eba80a37e3dd10f7afa84e0536712719e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4af9246eba80a37e3dd10f7afa84e0536712719e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49097099043, archive 16673278026 SHA-256 d2c363806c4b03cc941a189a3fa02d834ae584e7513da9a34e8f3648fc836dcb, centers.json SHA-256 ed95f1def61c8ca30c3b31b7ed2173e9fd157e5d7ccacf6a966c3fa6f99cd600. Use sections.json SHA-256 499f31b676ed41f8b33a5f7a7e699583830862726804f26d1510b6508d167088 from the [eighth integral calculation](./R940-an-eighth-physical-correction-brings-the-five-integrals-into-a-single-contraction-box.md). Each of the nine independent labels uses the actual integral and six variation columns of that proof. In $I=(A,L_x,L_y,L_w,M)$ take common relative offsets to the middle, in ppm,
$$
 C=(0,0,0,0,-.0442229150444)
$$
or
$$
 C=(.1965432908507,.3,.3,-.3,.1182812083754).
$$
In particular the two exchanged rows have identical targets. The linear program is used only to propose these centers and coefficients $u$ in ppm. There is no optimality assumption. With $f=I(18)/I(j)$ and $J$ as in the integral calculation, set
$$
   P=J^\top(JJ^\top)^{-1},\qquad
   y=10^6(f-1)+f C,\qquad
   x=10^{-6}\{u+P(y-Ju)\}.
$$
The product $f C$ is componentwise. Thus $Jx=10^{-6}y$ exactly, while keeping the null component of the proposal. This is important when minimizing the physical slopes. The ball arithmetic uses the decimal proposals, includes uncertainty in the integrated data and verifies the inversions anew.

For the correction by diagonal ambient cubics the three slopes relative to identity are $x_i+r x_{i+3}$ with $0\le r=(X_i/s)^2\le3.24$. Bound their absolute values and the row sums for the same combinations of $P$ at **both** ends. The script gives the following strict upper bounds over all nine labels. The last two columns refer only to the cubic coefficients. The first line is included to isolate the effect of moving the target.

| released entries | slope $10^6 D$ | slope variation $B$ | $10^6L_0$ | $L_1$ |
|---|---|---|---|---|
| none | 10.662 | 308.411 | 4.032 | 94.925 |
| fifth | 6.440 | 308.411 | 2.434 | 94.925 |
| all | 6.354 | 308.411 | 2.740 | 94.925 |

Here $D$ bounds the slopes of $x$, $B$ the slope operator norm of $P$ on infinity balls, $L_0=\max_i|x_{i+3}|$ and $L_1$ bounds the corresponding operator norm of the last three rows. Affine dependence on $r$ gives the intervening estimates by convexity. All target, slope and coefficient bounds also apply after the exchange.

## Simultaneous nonlinear correction

Apply the [five-row contraction](./R940-the-mixed-second-variation-of-integrated-mean-curvature-and-the-fifth-ambient-row.md) on the affine box $x+P e$ for $\|e\|_\infty\le1.31\cdot10^{-10}=\eta$. The proof there applies verbatim since the linear term of this box is the desired normalized increment plus $e$. Its convex hull with zero has slopes bounded by $D+B\eta<\delta$ and Hessian bounded by $3.6(L_0+L_1\eta)/.93233$. For the two stated choices use respectively
$$
              \delta=6.482\cdot10^{-6},\qquad 6.396\cdot10^{-6}.
$$
With original reach $\ge .29876$, area $<23.071$, $M>18$, we obtain in each case
$$
 \begin{aligned}
 R_*&\ge\frac{(1-\delta)^2}{(1+\delta)/.29876+
               3.6(L_0+L_1\eta)/.93233}>.2987533,\\
 Q&<4.291,\qquad 3.1\delta^2<\eta,\qquad 6.3 B\delta<.013 .
 \end{aligned}
$$
Thus the corrected embeddings exist with all five equations exact. The extra positions are obtained by exchange. At the middle, if a symmetric correction is desired, average the proposal and its exchange before linear projection. The bounds persist by equivariance and convexity, and the contraction then preserves the symmetry.

The upper Gram error is at most $(1+.000077)(1+\delta)^2-1$, which dominates the analogous lower error. This gives the quoted values. The same calculation for chords gives
$$
 \begin{aligned}
 D_0&\le 2.98708(1+\delta),\\
 \delta_{\rm mat}&>.89619836482-\delta(1.33523548794+.43903712312)
                        >.3000190\cdot 2.98708(1+\delta)
 \end{aligned}
$$
using the two opposite pairs of marked waist points of the original construction. Dividing the tube bound above by the diameter estimate proves the remaining claim. This is a result for seventeen positions. Interpolation and convergence on a continuous parameter interval are separate questions.

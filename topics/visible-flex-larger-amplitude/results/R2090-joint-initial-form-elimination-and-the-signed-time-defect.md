# R2090. Eliminate the shared initial-form blocks and measure the signed interpolation defect

**Identity and numerical evidence.** Keep the initial position unknown and fit the common form at all time interpolation nodes. This saves the dense factorization across time. It exposes a separate error in the interior of each time interval even when the first, middle and last times have very small residuals.

## Exact effect between nodes

Let $n+1$ be the number of time nodes, $d$ the fixed positive denominator, and $\ell_i$ the Lagrange polynomials. Put $w_i(t)=\ell_i(t)d(t_i)/d(t)$. For a full position $P$ with numerator of degree at most $n$, including the affine background times $d$, one has $P=\sum_i w_iP_i$ and $\sum_iw_i=1$. For $J_i$ the spatial differential in any common frame and $g_i=J_i^TJ_i$, expansion of both products gives
$$
 g(t)-g_0=\sum_iw_i(g_i-g_0)-
 \sum_{i<j} w_i w_j (J_i-J_j)^T(J_i-J_j).
$$
The second term need not be positive or negative since the $w_i$ need not be nonnegative. In particular a good residual at an interpolated position requires control of this signed sum, in addition to nodal accuracy.

## Shared initial surface

Use the relative residual of [R2054](R2054-full-relative-form-after-bernstein-elevation.md) with the same soft geometric guards. Elevate section 0 after its 185th accepted update in space and in numerator degree. Keep the degree-ten denominator. At each node softly retain the corresponding signed horizontal coordinate of the original marked waist point with multiplier .22. If $A_i$ is the damped spatial normal block, $S_i$ the block against the initial position, and $u_i$ the gradient, only the initial block couples distinct times. All reference derivatives enter before elimination. With $A_i=L_iL_i^T$, $Z_i=L_i^{-1}S_i$, $v_i=L_i^{-1}u_i$ for $i>0$, the updates satisfy
$$
 \left(A_0-\sum Z_i^TZ_i\right)p_0=-u_0+\sum Z_i^Tv_i,
 \qquad p_i=-L_i^{-T}(v_i+Z_ip_0).
$$
This follows by substitution in each noninitial block. It computes the damped joint step. Accept only after evaluating the nonlinear cost. The centered checks of both the directional gradient and the normal quadratic form were below $8.0\cdot10^{-8}$ in the scaled test at $10^{-10}$.

Run 48804447363 at 37c21075bcd6eec9c24edff10051a6b1c772b0ee. Use [the producer](../scripts/r2090/source.py) with the same inputs and environment as R2054 except for its section 0 archive and three BLAS threads, WORD 0 and PART waist.

| Section | $D,M,K$ | Shoulder, disk, quarter | $n$ | $\eta$ ppm | Accepted |
|---|---|---|---|---|---|
| 0 | 23,21,11 | 49,32,33 | 14 | 2 | 122 |
| 1 | 24,21,13 | 52,35,34 | 21 | 1 | 85 |
| 2 | 28,25,14 | 59,39,39 | 15 | 1.5 | 76 |

Use 121 shoulder and 63 disk radii, 288 full angles, $32n+1$ cosine times and $6n+1$ equally spaced times. The second time grid supplies curvature, chords and initial diameters in the table. In section 0 the exact middle time is a solve node. Its measured operator error is 3.1284 ppm and the last time gives 4.3334 ppm. The peak on the cosine test at time .444018, near the waist at $x=.019699$, gives 69.0793 ppm. For section 2 the last time gives only 1.0644 ppm but the peak near time .29663 is ten ppm. Section 1 gives the best whole-path sample and still fails. All stated times are rounded. These comparisons motivate controlling the high time coefficients of the physical trajectory.

| Section | Operator ppm, cosine grid | Operator ppm, uniform grid | Initial diameter | First and last half-chord | Largest curvature |
|---|---|---|---|---|---|
| 0 | 69.07932 | 68.80104 | 3.3055859 | 1.37513238, 0.71013242 | 3.002183 |
| 1 | 7.42278 | 7.35542 | 3.3054151 | 1.37513237, 0.71013244 | 2.995609 |
| 2 | 10.07360 | 10.00730 | 3.3050629 | 1.37513239, 0.71013241 | 3.013450 |

Uncommitted output archives in table order. Each line gives the Actions artifact, accepted updates and ZIP SHA256.

- 16535404217  122  f12d196b19e53913c3bd0512dec4d3ee773e2c8a3aa35998c9fec2920e98eaed
- 16535867236  85  bf78c1aeafc5d6853cbb01a1d281ce5ad58f91291f05b107bb2fc4e7ab99d052
- 16537781367  76  d999b2546ac67f43cea097badd7acf5a9821ad1619c539f7c3d06d746dcfc05f

# The complete finite tail gives a large second response to the matched long-cap mode

The [returned long cap](R940-the-actual-longer-cap-matches-both-tail-lines-and-exposes-a-feasible-projection-problem.md) now has a numerical second response through all 512 physical layers. Its large exterior load is an actual obstruction to using the computed quadratic polynomial at macroscopic amplitude. The finite nonlinear family and the infinite forced continuation remain unproved.

Normalize the first height by f(c)=1 at c=1.285. With
\(A=-w(rf'-4f)/3\), the first field is
\[
 V=A\cos2\theta\,e_r-\tfrac12A\sin2\theta\,e_\theta+f\cos2\theta\,e_z.
\]
The [actual mean/fourth-mode equations](R940-the-regular-polar-twofold-mode-has-an-exact-mean-response-and-two-additional-natural-morse-tail-lines.md) determine
\[
 W=(P_0+B\cos4\theta)e_r+C\sin4\theta e_\theta
                         +(v_0+v_4\cos4\theta)e_z.
\]
Every actual finite interval contributes its quadratic forcing. The code uses an augmented system for products of the first field, solves the fourth-mode two-end problem by sparse multiple shooting, and integrates the mean and B backward. The cross equation is independently checked. The real positive Morse7 germ is included.

The homogeneous fourth-mode end uses the center of its true natural cone. The forced continuation beyond that end is not enclosed here. Underflow in the very small first field is counted; it is not declared exact flatness. The true-cut balanced residuals were below 3.76e-13, so no correction of the parent's actual 25 coefficients was required. Its height remains 2.73661075599425.

## Actual return

| Quantity | First mesh | Finer mesh |
|---|---:|---:|
| Nominal cap/tail panels | 8192/96 | 16384/192 |
| Actual intervals | 531026 | 571050 |
| Fourth-mode unknowns | 1062054 | 1142102 |
| Scaled sparse residual | 1.90e-16 | 1.87e-16 |
| First-field cut derivative mismatch | 4.86e-8 | 1.46e-9 |
| First full-field maximum | 1.771609196 | 1.771609191 |
| Second full-field sampled maximum | 2.475429258e9 | 2.475429616e9 |
| Mean-height maximum | 2.327754492e9 | 2.327754827e9 |
| Fourth-height maximum | 2.557861916e8 | 2.557863837e8 |
| Scaled second cross-equation maximum | .001795691 | .000016426 |

The full second-field maximum is sampled at r=1.3662083333333335 in the old entry, at angle zero. The cross residual is largest at the inner numerical cut r=.01. The absolute sparse residual is about 2.7e-6: its small scaled value is relative to a very large solution. Neither is a continuous bound.

On 4097 common cap radii, the fourth heights differ by at most .000474168, or 8.92e-7 relative to one plus their cap maximum. The mean differs by about 335.578, or 1.45e-7 on the same relative scale. These are finite-response comparisons, not frozen nonlinear refinement.

For the actual polynomial F0+qV+q²W, the finer sample gives:

| q | Relative Gram error against the original radial metric | Raw phase point displacement |
|---|---:|---:|
| 1e-8 | 3.53e-11 | 3.55e-8 |
| 1e-7 | 3.25e-7 | 3.55e-7 |
| 1e-6 | .003220 | 3.55e-6 |
| 1e-5 | 32.171 | 3.55e-5 |

The raw point displacement is not a lower bound after arbitrary ambient alignment. At larger q, subtraction in the smaller Gram eigenvalue loses digits; its negative printed values do not establish a negative exact Gram eigenvalue. The upper errors already reject those polynomial trials.

## Releasing the mean and changing the actual thin layer

The final radial metric may be selected with the nonlinear input and then frozen throughout its phase family. Choosing the mean vertical second displacement to vanish and writing E(q,r)=E0(r)+q²e(r)+... gives
\[
 P_0=-9A^2/(16r)-f^2/r,\qquad
 e=2P_0'+\tfrac58A'^2+\tfrac12f'^2.
\]
There is no division by w in this mean equation. It does not cancel the fourth-harmonic load.

On a constant positive slope w, the linear mode is f=ar+b. Its exact fourth equation reduces to
\[
 v_4''=\frac{2(1+w^2)b^2}{w r^3}.
\]
A particular solution is (1+w²)b²/(wr). Thus reducing the slope can improve attenuation while enlarging this fixed-reference quadratic response, even after releasing the radial mean. The load vanishes for the conical direction f=ar, or rf'/f=1. This supplies a concrete new matching target, in conjunction with the [new positive-join width budgets](R940-a-smooth-normal-slope-interpolant-spends-separate-width-budgets-on-curvature-and-inverse-slope.md). It does not rule out a different nonlinear branch or metric.

## Reproduction

[Source](../scripts/r940_compute_the_actual_long_cap_second_response_with_its_full_finite_tail_forcing.py), blob 58b0056f5f8219c2335bed89f23925715a3a7eb7. [Configuration](../computations/20261209-actual-long-cap-second-response-and-full-physical-tail-forcing.json), blob f5de6159b151f5685cc92dcc4d55ceb2edf45d98.

Run 48387238230, job 148600935462, trigger a171402eb69ff5becb48867e3590f8593e6ea379; scientific time 238.971758576 seconds. Artifact 16326934134, 37622164 bytes, SHA-256 b5b8bfb6b1f782515ce2a6eb3dbb4a87c9aed43325047bb4edef3d38509d791e. Report SHA-256 b5ef995bfb2a7dc19fd548fef72063ca6a2b014d2b352fff999e454fd5cae3b9. Finer array SHA-256 2fc7132c8429957c9b1cd5e7d060f81a93b711961f8579a5d62c6223052624dc.

Run 48386535912 stopped before solving the response: an absolute 1e-18 assertion had been applied to a cancelling double-precision polar identity. The exact identity was retained and the subsequent run used the actual 128-epsilon sum-of-terms roundoff budget, returning 5.56e-17 against 1.34e-14. The first failure remains recorded.

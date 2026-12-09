# New compact central radius fields and their unmatched two-mode boundary data

## What was actually changed

The new whole-line mixed-port coefficients are already proved in [the directed central result](R940-the-new-central-two-mode-rigid-port-has-strictly-positive-whole-line-tilt-and-shift-coefficients.md). Their radius spans more than 1e28 even between X=-6 and X=6. This experiment changes the actual unit-frequency radius solution, rather than changing a material chart or rescaling that old solution.

Keep A=7/5, a²=18/5 and the exact modes f2=exp(aX-X²), f3=X exp(aX-3X²/2). Restrict to a new interval [-T,T]. Set r(T)=1 and r_X(T)=q_R, then solve r_XX=2ar_X+(X²-A)r backwards. The already proved invariant strip in [the two-mode construction](R940-two-resonant-angular-heights-and-the-quadratic-rigid-pose-of-an-inner-flat-port.md) is
\[
a-\sqrt{a^2-A+T^2}\le r_X/r\le a-\sqrt{a^2-A}.
\]
It is strictly positive for T<sqrt(A). Thus all these actual radii are positive and increasing and their ratio is at most exp(2T(a-sqrt(a²-A))). The 15 new inputs take T=1,1.1,1.15 and the five fractions 0,1/4,1/2,3/4,1 across that exact endpoint strip. Their observed radius ratios range from 1.781397025879 to 2.028667162096.

This is still only a central interval. Its mode values and derivatives do not vanish at the two cuts. In particular its integrated mixed force must not be called the motion of a rigid flat plate.

## Actual mode matching data

The true logarithmic radial slopes at the cuts are
\[
k_2(\pm T)=(a\mp2T)/q(\pm T),\qquad
k_3(\pm T)=(a\mp3T\pm1/T)/q(\pm T).
\]
The new actual ODE solves give:

| T | Fraction selecting q_R | Radius ratio | k2 at left | k3 at left | k2 at right | k3 at right |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1.1 | 1/4 | 1.851182404821 | 21.893091513093 | 22.913158939310 | -2.137350634827 | -3.485647489675 |
| 1.15 | 0 | 1.807727341335 | 25.886051543671 | 27.615552427390 | -19.607981987780 | -33.264971479685 |
| 1.15 | 1/2 | 1.911835235980 | 25.868472821788 | 27.596799234576 | -1.852631596665 | -3.142992341783 |

These numbers identify the actual two boundary lines to be matched. The existence proof using distant central cuts and long positive cones gives no short connector for these data.

For the same vertical mixed-force formulas with U(-T)=0, the three central integrals (tilt force, shift force) are respectively approximately (258.70119,124.65299), (6477.55658,3610.24325) and (483.16825,239.19687). They are not the old 0.10655 and 0.23369. Their nonflat endpoint terms and the eventual replacement tails matter; none of these large central numbers is used as a macroscopic motion.

## Necessary core geometry on the true reference

For each input set w(r(X))=lambda exp(-2aX)r_X and u_X=lambda exp(-2aX)r_X². Nine positive lambda values set the actual left slope to 1/16,1/8,1/4,1/2,1,2,4,8,16. The real reference is the rotational annulus (r cos(theta),r sin(theta),u). Its principal curvatures are evaluated from that same position:
\[
\kappa_m=\frac{\lambda e^{-2aX}(X^2-A)}{q(1+w^2)^{3/2}},
\qquad
\kappa_p=\frac{w}{r\sqrt{1+w^2}}.
\]
The actual diameter of a monotone meridian annulus is the maximum over X of sqrt((r(X)+r(T))²+(u(T)-u(X))²). For any pair ordered by increasing radius, increasing its larger parameter to T increases both summands of the opposite-angle squared distance. The source samples this one-dimensional maximum, so the resulting value is a lower bound for every eventual closed installation.

For a source radius ri, target radius rj and relative cosine c, the normal-chord test is
\[
\frac{2R\,|w_i(r_i-r_jc)+(u_j-u_i)|}
{\sqrt{1+w_i^2}\,[r_i^2+r_j^2-2r_ir_jc+(u_j-u_i)^2]}.
\]
Its numerator before absolute value and its positive denominator are affine in c. On each sign interval the quotient is monotone; the zero of the numerator is a minimum. Therefore its maximum over c in [-1,1] is at an endpoint. The coincident limiting local directions are covered by the two principal curvatures. This reduces all relative angles exactly to c=+1,-1. The radial variables are still only a finite bank.

The source used 2049 actual meridian nodes for curvature and diameter and 321 radial nodes for the two-foot test, with R equal to one tenth of the sampled core diameter. Some nontrivial-height cores have finite reserves:

| T / fraction | Left slope | Reference height | Sampled core diameter | Largest sampled R abs(kappa) | Largest sampled normal-chord quotient |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1.1 / 1/4 | 4 | 0.300413088579 | 2.000000000000 | 0.974743202692 | 0.974723542664 |
| 1.15 / 0 | 4 | 0.316583955641 | 2.000000000000 | 0.948833925114 | 0.948808965030 |
| 1.15 / 1/2 | 1/2 | 0.037631754847 | 2.000000000000 | 0.899018140102 | 0.898985980303 |

The smallest slopes have larger finite margins but almost no reference height. A slope increase need not monotonically worsen the focal product, because the meridian curvature contains (1+w²)^(-3/2). The table therefore keeps the real slope and height alongside the products.

All values in the two tables are finite numerical observations. They do not establish an entire closed-body reach, an entire continuous core tube, the geometry of its eventual tails, or a fixed-g nonlinear family. In particular a connector increasing the outer radius or height also changes the actual diameter scale and can consume the displayed margins.

## Actual receipt and continuation

Native run [48291602747](https://github.com/Rogerhu12/math-research-public/actions/runs/48291602747), job 148260214152, trigger a9a19550d4990d6fcc19202259bc96541b0d649d completed all 15 new inputs and 135 actual reference slopes.

- Source scripts/r940_price_new_compact_central_radii_mode_slopes_and_necessary_full_angle_geometry.py, blob 3b9cf6fa2674100293dabd5e47c71bbf7f9997b5.
- Config computations/20261209-new-compact-central-radii-and-necessary-geometry.json, blob e9feac22aaee8eb6e9dc02550e83637053dd2072; SHA256 8c7d586012fab9e6fbf22e79416cdbae7b591772410aa641238a9953bda0dbbd.
- Artifact 16278695882, 18784 bytes, SHA256 97d6810b6ede01a33b9e6e4537f5202af55c7db13cf9caaaf5e89ac4ca4ae1e2.
- Main output SHA256 1d808da077bad25f21cab7bfc82d28ccc1393171cacb890d5e0b4b44db17f856.
- Actual scientific runtime 1.161252921 seconds; independent backward and forward integrations returned r(T) and r_X(T) within their stated checks.

The active next operation is to match these two mode lines using genuinely new connectors while carrying their actual slope, position and curvature. The already proved large-cut two-flat-end nonzero port remains separate and valid. Neither case yet meets the complete closed-family requirements.

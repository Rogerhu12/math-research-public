# Directed full spacetime correction jets

The source `scripts/3f95_root_complete_correction_interval.cjs`, SHA-256 64b2dda94fcbd56d1e53bbc6941babf8c363da9e54d96e4e9d196fdf05871fca, encloses the actual finite correction used by the full six-chart solver. Its coefficient input is the literal binary64 tensor, with independent time, radial, angular and Cartesian indices. It retains every coefficient. This is a continuous consumer for the correction, not a certificate for the native parent or a complete accepted surface.

## Defining representation

For n radial spans, the periodic basis is
\[
N_i(q)=\sum_{k\in\mathbb Z}B_5(nq+5-i-kn).
\]
On one closed radial cell \(nq=r+t\), \(0\le t\le1\), the six active controls are \(i=r,\ldots,r+5\) modulo n. Their exact local polynomials are the cardinal truncated-power formula
\[
B_5(t+5-j)=\frac1{120}\sum_{k=0}^{5-j}(-1)^k{6\choose k}(t+5-j-k)^5.
\]
The same formula after one or two differentiations supplies q jets, with the factors n and n squared. Rational knots define the field; the consumer does not reinterpret them as independently rounded floating knots.

The time basis is the actual Legendre basis \(P_l(2h/H-1)\), where H is the one declared fixed phase endpoint. The consumer treats the supplied binary64 H literally and does not silently replace it by another endpoint. World-rotation rates 0, 1 and 3/2 are supported. The correction is evaluated in the rotating frame at angle \(u-ah\), then multiplied by \(Q(ah)\).

For each radial cell and time interval, the two polynomial factors are converted to a tensor Bernstein form. Their control vectors still have all original Fourier coefficients. The exact correction at every point is a convex combination of these vector-valued Fourier polynomials. Evaluating each polynomial with directed trigonometric intervals and taking the componentwise convex hull gives an enclosure on the whole cell, including crossed knots and the periodic seam. The bound does not discard mixed Cartesian or angular components.

The caller provides directed enclosures for the defining material arc \(q,q_x,q_{xx}\). They may come directly from `3f95_root_complete_arc_certificate.cjs::canonicalArc`. The native spatial jets are obtained by the exact rules
\[
\Delta_x=\Delta_q q_x,\qquad
\Delta_{xx}=\Delta_{qq}q_x^2+\Delta_q q_{xx},\qquad
\Delta_{xu}=\Delta_{qu}q_x.
\]
Position and both pure angular jets are evaluated in the same operation. The output contains all six jets in both the rotating and world frames.

## Directed arithmetic and trigonometric bounds

All endpoints are integers in units of \(2^{-128}\), using the independent binary-interval kernel at 10da9b3adc893eb77f6adcf2a449d7407f59c397. Polynomial conversion, multiplication, division and every coefficient import round outwards.

A directed value of pi is obtained from the alternating rational series for \(16\arctan(1/5)-4\arctan(1/239)\), with each remainder included. The exact integer identity \((5+i)^4(239-i)=114244(1+i)\), together with the indicated angle in \((0,1)\), selects pi/4. Its integer enclosure is

```text
[1069028584064966747859680373161870782716,
 1069028584064966747859680373161870783824] / 2^128.
```

A floating estimate only proposes an integer quadrant. The subsequent directed check must place the shifted interval in [-1,1]. Otherwise the consumer returns the full [-1,1] trigonometric range. Degree-41 sine and degree-40 cosine polynomials include the respective Lagrange remainders of orders 43 and 42. No floating trigonometric value is used as a rigorous endpoint.

## Executed independent checks

The committed source was evaluated directly in V8. The exact checker at 58a1d38198c4789d0ed53c4fedf4e9b8677ed854, source SHA-256 3ebb8bc55287e837aedc7a0ef621e90a17dcaa372d2ebd626fc87ebc7bfe5ce6, uses an independent rational Cox–de Boor recursion, rather than the truncated-power or Bernstein implementation. It uses independent Rodrigues coefficients for the nonzero time evaluations.

```json
{
  "independent_exact_rational_Cox_de_Boor_comparisons": 918,
  "all_six_spatial_jets": true,
  "point_queries": 8,
  "time_degree": 5,
  "independent_exact_Rodrigues_time_comparisons": 216,
  "point_queries_crossing_rational_knots": 5,
  "maximum_point_interval_width": 1.151102843042725e-35,
  "nonzero_box_radial_cells": 3,
  "scope": "literal nonzero dyadic basis fixture; no parent or surface proof"
}
```

The fixture is a nonzero literal dyadic tensor with time degree five. The 918 exact rational comparisons include all six jets, five queries whose directed q interval crosses a rational knot, three cells in a nonzero radial box, and 216 nonzero-time comparisons. The largest point enclosure width was below 1.152e-35. A separate 402-comparison floating sin/cos check found no disagreement beyond 1e-15; this last numerical comparison is only an implementation check, not the proof of the trigonometric bound.

Reproduce the exact comparisons with `node scripts/3f95_root_complete_correction_interval_exact_check.cjs`. To evaluate an actual field, import its literal coefficients and immutable endpoint/rate, then call `make(field).six([q,qx,qxx],u,h)` with directed input intervals. The caller must bind the source archive and all original identities. Before claiming a whole-surface result, combine these correction jets with independently bounded native parent jets and the one fixed target metric, and pay the remaining metric and geometry inequalities.

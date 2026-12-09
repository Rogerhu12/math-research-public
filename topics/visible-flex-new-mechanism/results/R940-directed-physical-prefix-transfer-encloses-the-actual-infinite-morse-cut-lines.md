# R940 — Directed physical prefix transfer turns the infinite Morse cone into strict cut intervals

## Main conclusion

For the exact tail fixed in [the infinite-cone theorem](R940-the-actual-physical-morse-tail-has-unique-flat-low-mode-lines-with-a-uniform-cone-from-cell-seven.md), including its exact original falling-germ entry bridge, the unique smooth flat lines at the positive cut r_c=0.9978126519505377 satisfy

\[
\boxed{
4.0012617001434356957
 < (p/f)_{j=2}
 <4.0012617001434357110
}
\]

and

\[
\boxed{
9.0075735820221479229
 < (p/f)_{j=3}
 <9.0075735820221483629 .
}
\]

The actual returned interval widths, before these endpoints are rounded outward for display, are below 1.524e-17 and 4.399e-16. These are enclosures of the infinite-tail boundary conditions, not differences between two finite calculations.

The earlier numerical values fall within these intervals. Their previously printed extra digits are not all certified by this enclosure.

## What was enclosed

The actual computation uses cells 3 through 7. Their integers are exact decimal inputs, including d_7=1907346572495099690526, and are checked against directed exp(n²) intervals. The model fundamental functions use positive-term confluent hypergeometric series with an explicit remaining-tail bound. The complete even/odd fundamental Wronskian is exactly one.

The actual physical variables remain r=s_n r_n(X), w=λ_n s_n r_(n,X)(X). Every model/physical state conversion is retained. The original falling-germ primitive is integrated with an explicit endpoint-sliver bound; its interior quadrature is directed. Physical inner germs are expanded by their analytic ODE in normalized join coordinates and enclosed by proved complex-disk Cauchy bounds. The outer germs have a separate exact real comparison with the constant negative-potential square-root germ.

Each join is represented in the balanced physical state (f,g/Q), with g=w(f_r−mf/r), m=j² and Q=sqrt(w_left w_right). The source bounds the analytic coefficient on a full complex disk before accepting a Taylor step. It subdivides a disk when a pole, a branch issue or the coefficient norm bound is unresolved. The 28th-order Taylor remainder uses

\[
(e^{KR}-1)\frac{(h/R)^{29}}{1-h/R},
\qquad R=4h.
\]

A separate Duhamel term includes all real germ approximation and endpoint smooth-step errors. This proves an enclosure of each original smooth join rather than an exact transfer for a modified polynomial join.

The numerical implementation and the complete error accounting are described in [the method note](../notes/2026-12-09-directed-physical-morse-prefix-method.md). Its source is part of the frozen input.

## Finite transfer statistics

The following bounds are rounded upward. They describe the individual join matrices before the exact physical endpoint conversions and model-cell transfers.

| Join | Accepted complex Taylor segments for each j | Integrated matrix norm bound, j=2 / j=3 | Sum of local Taylor remainders, j=2 / j=3 |
|---|---:|---:|---:|
| Original cut to cell 3 | 544 | 1.632e-5 / 8.288e-5 | 3.020e-22 / 1.534e-21 |
| Cell 3 to cell 4 | 601 | 2.401e-10 / 1.161e-9 | 4.442e-27 / 2.149e-26 |
| Cell 4 to cell 5 | 731 | 3.224e-14 / 1.789e-13 | 5.965e-31 / 3.310e-30 |
| Cell 5 to cell 6 | 897 | 3.073e-18 / 1.805e-17 | 5.687e-35 / 3.340e-34 |
| Cell 6 to cell 7 | 1138 | 2.060e-22 / 1.231e-21 | 3.812e-39 / 2.277e-38 |

The largest entry-bridge germ/Duhamel error is below 1.881e-43. The largest final-wide-join germ/Duhamel error is below 7.434e-37. All matrix errors are propagated through the actual state conversions, so the cut interval widths are not inferred directly from the small entries in this table.

The initial number of uniform central panels was 512 per join. Analytic-disk subdivisions account for the larger accepted counts. Both modes use the same true physical profile and joins.

## Why this encloses the whole infinite line

The infinite-cone theorem supplies p_7/f_7=m+xΛA_7 with x in [4/5,9/10]. This calculation propagates both endpoints together. At every cell and join, the two affine denominator intervals have the same strict sign. This excludes a projective pole over the entire interval of terminal-slope parameters, at each specified transfer interface. It does not assert that f has no zeros at intermediate physical radii inside a cell; that stronger statement is neither needed nor claimed.

Each exact transfer has positive determinant, so its projective map is increasing on that pole-free interval. The hull of the two returned endpoint intervals therefore encloses every admissible terminal line, including the unique flat infinite line. A finite Dirichlet or Neumann termination is not used in this argument.

## Actual receipt

Trigger commit: 8d70682a2ea3cde8a0096af3e5fd2c36573d4b0c.

- Run 48333244819, job 148407175942; successful directed computation.
- Source scripts/r940_enclose_the_finite_physical_morse_prefix_with_analytic_germs_and_cauchy_transfer_remainders.py, blob 6cb1d9e3bab786a3d614b7ab0063cf363d54e171.
- Configuration computations/20261209-directed-physical-morse-prefix-and-actual-infinite-cut-lines.json, blob 1773793f40f8ace873387f8d816bbf5f863e0fdf.
- Configuration SHA-256 b084d475ab87c53dcc96d576509064b0e1943684be51e3a8fc12c84fc05d4752.
- Output SHA-256 97e2808dfba7d77b589beefa6483513115f4ff06e48e99ec3654d4fccfc1b356.
- Artifact 16299507393, 2087 bytes, archive SHA-256 baf2fe64954c08ee17b096ce4e56129956bfbb092bc7cf99cb2dbd485619423a.
- Precision 2048 bits; actual runtime 42.807725179 seconds.

The native receipt verifies the source and configuration against their trigger-tree git blobs. The artifact stores the actual returned intervals and receipt. Detailed accepted-join certificates are also in the actual job log and are regenerated by the source.

## What remains

These exact boundary lines can now replace the finite-prefix proxies when matching the regular-polar lid. They do not prove that any of the previously changed lids meets them. The actual latest height-coupled lid still has a modal residual and must be treated separately.

This theorem also does not provide the continuous geometric certificate for the modified entire lid, the all-angular inverse, nonlinear continuation, the fixed common metric of a macroscopic closed family, or the required final meshes.

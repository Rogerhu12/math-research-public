# A complete finite-parameter radial envelope by direct Riccati comparison

**Proved at the same R556 P3/alpha point.** This prices the scalar radial-minus-Airy summand in the two-dimensional cap decomposition. The other physical, angular, nonlinear and matching terms remain in that decomposition. It does not move the bounds to the different R571 two-phase point.

[Q160 source](2026-12-07-e68bc6c3-R557-direct-finite-riccati.mjs) uses the already frozen metric controls, the same moving-root brackets and the same entire eta interval as the [weighted continuation](2026-12-07-e68bc6c3-R557-weighted-langer-continuation.md). No large physical-field producer is replayed.

## Keep the actual far continuation

Write the scalar problem of R525 as
\[
 y''=\lambda^3 k(t)y,\qquad 0\le t\le L=1/16,\qquad D_0=-y'(0)/y(0),
 \quad\lambda=\nu^{2/3}.
\]
The actual k is nonnegative throughout the positive collar. Restrict at a=.003 and keep its true unknown terminal impedance in [0,infinity]. In particular, the terminal condition is not replaced by a fitted Airy line.

The directed metric model encloses k and its normalized derivatives through six. On each of 512 closed coarse cells, take the midpoint Taylor polynomial through degree five and the sixth normalized derivative over the whole cell as its remainder. Split this enclosure into 32 closed subcells, giving 16384 cells. The true k>=0 permits intersecting a lower enclosure with zero. The roots and metric uncertainty are never fixed at their midpoints.

On a cell of length h with constant q>=0, backward impedance transfer is
\[
 F_q(D)=\frac{C D+qS}{S D+C},\quad
 C=\cosh(\sqrt qh),\quad S=\frac{\sinh(\sqrt qh)}{\sqrt q}.
\]
This map is increasing in D and in q; the latter also follows from the positive one-dimensional Dirichlet energy. Use q=lower(lambda)^3 lower(k), D_a=0 for the lower comparison, and q=upper(lambda)^3 upper(k), D_a=infinity for the upper one. Successive backward transfers therefore enclose the actual impedance for **every** lambda in the parameter box and every allowed metric/root.

With z=qh^2<.01, compute C and S/h through z^2. If t is the last retained term, either remaining positive series is bounded by
\[
 0\le\mathrm{tail}\le\frac{tz}{30(1-z/30)}.
\]
The next denominator is 30 for C and 42 for S/h, and all later ratios decrease. All products, quotients and series tails are outward at Q160. The infinity limit is C/S. No floating ODE integration is used as a certificate.

## The exact Airy slope and subtraction

Let C_A,S_A solve u''=xu with initial data (1,0),(0,1). Positive continuation beyond X=10 implies
\[
 C_A'(10)/S_A'(10)\le r_A\le C_A(10)/S_A(10).
\]
All four positive power series are enclosed through order 80; their future ratios and derivative-series ratios are bounded by 1000/(3\cdot80)^2. This certifies r_A without a rounded gamma-function constant.

As in R525, use the actual root coefficients k(t)=kappa_1 t+kappa_2 t^2+... and subtract
\[
 R_0(\lambda)=D_0(\lambda^3)
      -r_A\kappa_1^{1/3}\lambda-\frac{\kappa_2}{5\kappa_1}.
\]
The source records directed intervals for both root quantities and r_A. All 192 consecutive closed boxes [512+8i,520+8i], i=0,...,191, have now been enclosed.

For a bound valid at **every larger** spectral parameter, take the maximum of all boxes meeting [lambda,2048] and the already proved complete weighted-continuation bound at 2048. This constructs a decreasing upper envelope; it does not assert that the true signed or absolute remainder is monotone. At and above 2048 use the old complete weighted continuation directly. Convenient upward enlargements are:

| lower lambda | bound for every larger lambda |
|---:|---:|
|512|76.870012767|
|768|48.279000000|
|1024|27.910000000|
|1280|16.690000000|
|1536|11.450000000|
|1792|9.300000000|
|2048|4.177563101|

The precise Q160 maximum, not these coarser display values, is used by the exported finiteRiccatiTail function. The pre-existing radial bounds may always be intersected with it. Every infinite Sturm cut K>=65536 has lambda_K>2048; hence its scaled-tail monotonicity proof and whole infinite complement are unchanged.

## Receipt and scope

The new box computations were executed once in six live V8 batches, sharing the already retained directed cell enclosures. There is no old field or Gram replay. Parameters and exact point identity are in the source and existing input receipts. JSON(result)+one LF has SHA-256
`2c745da12a634f7d2c45165df3c3dd37a338f83f066ccc802a9f558c2adbb4d2`; the isolated complete box list has SHA-256
`06c9c5a15b9f9b8b04a2dc77289415b7e57683da23ba637167c4a8c213c0ba07`.
Regenerable cell lists and full box outputs are not committed.

The result is a complete radial summand certificate. Whole cap bounds are obtained only after adding every other existing cap term; a full finite angular Schur inverse and the nonlinear zero remain separate obligations.

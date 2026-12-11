# Direct angular controls through the previous swept region and both physical lids

The [previous disk pair](./2026-12-11-the-actual-horizontal-curvature-of-the-swept-oval-and-the-signed-caps.md) has an angular interval of exactly circular horizontal projection with constant height. This experiment releases the entire former interval, including the imposition of an exact surface of revolution there. Use the [script](../scripts/r940_release_the_swept_circular_sector_and_solve_for_the_true_horizontal_and_vertical_spectra_of_the_oval.py) and [parameters](../computations/20261211-release-the-whole-length-of-the-spatial-oval-between-the-mirrored-markers.json) for run 48703680757 and the previous outline-1.npz, SHA-256 7312298929cdb2647b5c3280ec3e0fa6ec823ce52e48b3c926302f5c5242049d. This trial therefore concerns a different physical waist and neither assumes nor verifies the earlier swept-sector image test.

In horizontal normal angle $a$, let $F$ be the old transition from zero to one and let $p_0$ be the old ratio of vertical velocity to horizontal speed. Use
$$
 \rho=r_0+M F(a)\left(1+\sum_{j=1}^3 u_j\cos(2ja)\right),
 \qquad p=p_0+\sum_{j=1}^3 v_j\sin(2ja).
$$
The normalization $M$ enforces the same horizontal axis difference $.8845$. Differentiate through order three in $\rho$ and four in $p$, including the actual rim clock. Rebuild the signed frames, free disk lifts, and radial comparison fields. Keep the two connection residuals from the old problem but remove the entire sector mask and the associated warping constraint. Use the six additional parameters with the nine original parameters in the reduced shape solve.

|stage|north peak|south peak|north focal|south focal|max chord|min ball sample|
|---:|---:|---:|---:|---:|---:|---:|
|0|0.0511982|0.0524013|0.9924028|1.0907757|2.9320795|0.2903081|
|1|0.0523414|0.0485778|1.0215484|1.0220103|2.9308917|0.2993389|

The last three horizontal coefficients are $(.009445664,-.020790060,.024920733)$ and the new vertical coefficients are $(-.002844308,-.000202803,-.000093908)$. The ranges of the three shape coefficients $k,m,l$ at the last 80 of 601 equally spaced **material** angles on the first quarter are $.00069305,.00195254,.00257151$. The old reserved zone therefore really changes. The clock radius is $1.02299052$.

The final sampled ball radius exceeds $.2948$ despite focal violation in both independent lid checks. The north focal peak is close to the pole, at $(.936592,2)$, while the south peak is at $(.202954,1.74121094)$. These samples fail even with the lower bound on the required radius from the actual chord. The stages use different radial metrics. For a common metric physical motion an alternative is to preserve the appropriate moments of $\rho$ throughout a prescribed variation.

Output SHA-256 for unreserved-0.npz and unreserved-1.npz

- b7f1f96bfecf2271282fedce29bfdc6297e91e4d2a0f50bf5b169e2d74d95cc6
- 96d5e1df2131d46ed9931b34ad7a560116640e905168d1bb4491604b60ffecd0

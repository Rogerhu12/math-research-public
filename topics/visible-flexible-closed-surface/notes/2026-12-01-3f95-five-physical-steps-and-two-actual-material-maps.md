# Cartesian and material steps from the 7dd3 cooriented waist

This experiment uses the R395 fixed metric with its original marks on the V8 branch. The canonical Node families R448 and R450 have separate coefficient and position identities.

The analytic 180-position vector was `7dd3bbf3ffe296315337bd8d17b05959303794cd468502fa01277a65388d4557`. Its separately frozen bare position table is `aaa21b989d16db89a25b2304fd54b036b41ffe6f70b7577ec5833666b8e01511`. The former supplies the following 348-variable position experiment. The latter supplies the material-map experiment.

## Five Cartesian steps

We extended the true basis from six to nine angular harmonics and added three pairs of radial pockets, with the second pocket of each pair obtained by reflecting the first at the other cut. Reading in the old coefficients at their matching radial, angular and Cartesian indices and zeroing genuinely new columns gives the original initial position. The cut neighborhoods were observed on both sides of the moving wall. Curvature and density were tested on the actual trial along with the full nonlinear Gram at each line step.

Five position steps were accepted. The final 348-double vector has SHA-256 `b94c70361961d3efd92c541cf9aa3cdef987e238837c919bea422614ef85d183`. On the independent 162-angle, 89-radial configuration the spectral maximum changed from .10167644944704637 to .0995425876392266. The terminal sampled curvature maximum was 2.6039409040948236. The separate 224-angle cut grid gave .09943279164537773 and 2.604250565211188. The changed surface requires its own global metric and geometric estimates.

Use `3f95_short_waist_d2_cooriented_seam_positions.cjs` at `12b5a0c71359d3a7e8ca393a5313aa0d980f986d`, with the actual 7dd3 coefficients and graph parameters `[.024,.54,.55,1.196]`. Form the two grids `G.mk(66,25,.33,.27)` and `G.mk(78,26,.71,.59)`, append `G.cut(160,26,.231)` and `G.cut(192,21,.771)`, and use `G.mk(24,9,.08,.19)` for the regularizer. Call `solve(A,B,reg,seam.nested(reg,old),5)` from `3f95_short_waist_d2_cooriented_priced_exchange.cjs` at `464892fff19c8b70c0d8b50a22d5b638dd6bfc6c`. The independent checks are `G.mk(162,89,.317,.613)` and `G.cut(224,51,.417)`.

## Actual diffeomorphisms of the finite surface

In normalized native radius $x$ and real material angle $u$, use $(x+\xi(x,u),u+\eta(x,u))$, with radial basis $B_{i,11}$ for $3\le i\le8$. A radial correction uses cosine harmonics through seven and the angular correction uses sine harmonics one through seven. The corrections vanish with their first two derivatives at both radial ends. Each chart has 90 coefficients. Apply the 5-step fitter to the original finite graph, resume the two resulting fields with the subdivided Jacobian bound, then apply four signed Rayleigh steps per chart. The independent numerical grid for the last stage has 63 radial intervals and 121 angles. The original inner and outer reference tensors are evaluated at the same material points throughout.

| Lower physical chart | Last-stage starting peak | Last-stage terminal peak | Final map coefficient SHA-256 |
|---|---:|---:|---|
| J3, inner wall | .0967860100587425 | .09245889419566546 | `0da9c337a9de427e878ee1b45b28d910d1d774f1d6fdd0548ad56ee73b07e154` |
| J5, outer wall | .0906341101385667 | .08786311070612593 | `e6b5f30ada827aedd6cbec8e47966be33b7dd804ebf5ac95f895c6f44f402d0d` |

There is also an exact global statement about these two changes of variables. On 16 equal radial subintervals exact binary64-as-rational de Casteljau subdivision gives row-sum upper bounds on $D(\xi,\eta)$, respectively $(.01740751210527,.01489646850550)$ for the inner and $(.08438711438110,.01648191351701)$ for the outer map. In the radial derivative bound each adjacent difference of controls is multiplied by $16\cdot11$. In the angular bound the $k$-th coefficient is multiplied by $k$. Summing over all angular harmonics bounds each point of the continuous circle. The larger row sum is strictly below one in both charts. The maps extend by identity to the unwrapped cylinder in radius and periodically in angle. The contraction of the displacement gives global injectivity and surjectivity of these maps and their inverses. Their joint endpoint two-jets agree with the identity. Applying the matching map on the reflected half and using $u-h$ in the rotating frame gives a closed material diffeomorphism at every phase. The physical image, tube, original marked disks and equatorial material-chord witnesses are preserved for this same finite geometry. The metric errors in the table are observations and require a separate continuous estimate.

The exact index/radial checker is `3f95_short_waist_d2_material_chart_diffeomorphism.cjs` at `255bc1f5746fb9fce0a81c3b25f952cdf7cce54b`. The true material derivative and signed pricer are `3f95_short_waist_d2_finite_material_chart.cjs` and `3f95_short_waist_d2_material_chart_rayleigh.cjs` at `08a2c003221cf7ad2eb9354191a1d5304536a1ae`.

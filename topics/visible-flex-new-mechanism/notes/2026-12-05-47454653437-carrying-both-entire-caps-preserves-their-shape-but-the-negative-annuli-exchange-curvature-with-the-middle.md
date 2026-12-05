# Fixed complete caps on three changing bent spheres

**Status.** Run 47454653437, job 145464934582, attempt 1 completed. Each continuum family carries both entire polar caps by rigid motions. A negative-curvature component invariant rules out an exact common metric for each of these three literal movies under arbitrary smooth registrations. The finite geometric diagnostics below concern complete surfaces. They do not certify the global normal tubes.

## Inputs and recovered output

The [registered parameters](../computations/registered-fixed-entire-polar-caps-and-contracting-signed-spine-corridors-20261205.json) and [physical second derivatives](../scripts/r938_close_the_whole_changing_spine_between_two_complete_fixed_caps_with_nonvanishing_positive_and_negative_corridors.py) are fixed at trigger `7ae41fc560cd8b7622c71f050f1a2978fbf13e51`. The source blob is `266a252184df8939b3336f8fe4c294f095e7f4b0`. The 17-time screen tested 4860 distinct settings. Of these, 2386 passed the tested branch and width conditions. The remaining counts were 1869 invalid initial corridors, 352 excluded center lengths, 252 later dwell or bend failures and one lost area branch.

The selected settings differ in at least two controls. Each held read used 163 meridian and 47 angular stations, additional transition stations, reflection, and 13 times. The first pole chord, last pole chord and enclosing-diameter estimate in this order belong to the same selected family.

| Fixed cap radius scale $b$ | $(\Theta_0,\Theta_1,\text{keep},k,\text{terminal dwell})$ | Initial diameter estimate | Pole chords | Largest sampled principal curvature | Outer registered meridian lengths |
|---|---|---:|---|---:|---|
| .64 | (.75,4.2,.12,1.15,.08) | 5.571961 | 5.483028, 1.853456 | 1.562501 | 7.415433, 11.307028 |
| .70 | (1,4.2,.30,1.43,.08) | 6.566509 | 6.395124, 2.153621 | 1.430001 | 8.870902, 12.796873 |
| .68 | (.75,4,.12,1.43,.32) | 6.387052 | 6.292598, 2.176458 | 1.470589 | 8.263298, 12.254305 |

The largest sampled signed ball deficits across both signs were respectively $-2.77\,10^{-9}$, $-1.09\,10^{-9}$ and $-1.41\,10^{-11}$ at one tenth of the individual initial diameter estimates. Samples near a pole can approach coincidence, so these small negative values give no continuous strict separation margin. Artifact `15904033786` has 6872 bytes and SHA-256 `06c97079e814371215005d0f42bafb1e0a62ace60980810a7ad3898692cc979d`. Its 30558-byte summary has SHA-256 `8709284c7ca2e2a593c8d9756ca6f91e98e7e8c4ca4eac74574bd29bf92b2426`. The timed entry took 17.774037061 seconds.

## An invariant under all smooth registrations

Write $x$ for true outward arclength along a straight-axis corridor and $R(x)$ for its radius. Its metric is $dx^2+R(x)^2du^2$, hence $K\,dA=-R''(x)\,dx\,du$. In this construction $R'=-\sin\alpha$ first moves from $0$ to $-V$, stays at $-V$ on a positive-width dwell, then rises from $-V$ to zero. The interior of the final turn is a connected component of $\{K<0\}$ homeomorphic to an open annulus. Its absolute curvature is exactly

$$
\int_{\rm annulus}(-K)\,dA=2\pi V=\Theta_1-\Theta+\mathrm{keep}.
$$

There is one such component on each side. The rigid complete caps have nonnegative curvature. In the central bent circular tube the negative region is a proper angular interval times the open turning interval, so it is an open disk. Between these components are entire zero-curvature circles. These are all the negative annular components. An intrinsic isometry preserves their topological types and permutes their curvature masses. For the first family the two equal masses change from $3.57$ to $.12$, for the second from $3.50$ to $.30$, and for the third from $3.37$ to $.12$. Thus the full intrinsic metrics differ at the endpoints for every registration, even though total area, the pole distance and the total positive curvature were matched in the design. This exact obstruction supplies no numerical lower bound at one part per million. It requires an actual change in the geometry of a corridor or its connection with the other curved regions to obtain exact isometry.

The earlier 390-ppm [intrinsic-ball exclusion](../results/R938-intrinsic-ball-areas-exclude-every-registration-of-the-balanced-bent-sphere-movie-at-one-part-per-million.md) applies to its original balanced family. These three complete fixed-cap families use a different cap and a different signed-curvature distribution.

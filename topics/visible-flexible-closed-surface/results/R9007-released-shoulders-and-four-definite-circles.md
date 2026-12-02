# R9007. A released 53d position with two nonplanar former shoulders and four definite elliptic circles

The fixed metric is 53d87bcb, on the original six-chart closed torus. Compose the R436/R474 native field and its 44922635 Cartesian overlay with the fixed, increasing four-chart meridian map 53cce18e described in the [registered coordinate/physical note](../notes/2026-12-02-fdae-fixed-marked-registration-and-r475-boundary.md). Before that material composition, add an independently clamped quintic Cartesian Fourier field on the **original, untrimmed** active waist. Its three padded endpoint controls vanish at either end. The position and first two derivatives glue to the existing surface at the original radius 1.02. Finite cosine mode 3 in the vertical height is present on *every* latitude of both old rotational shoulders, including their rims. Thus neither outer rim supplies the rotational Cauchy data excluded by R475. A ring of the old radius 1.02 is retained at the inner join.

The new space uses 256 spans, a triple equatorial knot, and modes through 25 with the usual threefold mirror symmetry. Every equator-supported control is pinned exactly. For Greville points q put t=min(1,min(q,1−q)/(2q_c)) with q_c=(cap−1.02)/L. Seed the third height cosine by 64a t³(1−t)³. An amplitude .00017 gave a sampled maximum absolute principal curvature of 2.96576 and was rejected. Amplitude .00005 reached 2.73522 and was rejected. The accepted amplitude was .000025. The retained ten grids and the spectral residual use the complete symmetric relative Gram including the mixed entry. The perturbation is represented in actual Cartesian coordinates. The new adjoint passed a centered directional difference at relative error 1.106e−7.

| New coefficient prefix | Ten-grid maximum (ppm) | Maximum sampled absolute principal curvature |
|---|---:|---:|
| 4d36f9f3, release seed | 1769.07977189 | 2.68717501 |
| 26a63080 | 1715.22716534 | 2.68719062 |
| c80b2f2a | 1669.45344437 | 2.68739095 |
| 1683bd24 | 1604.09410493 | 2.68741135 |

For the last field, the independent interval consumer encloses q_c by outward true-meridian integration. It transforms the actual dyadic k=3 vertical coefficients into rational Bernstein coefficients on every overlapping span. Each span has all coefficients nonnegative, at least one positive, and positive value at each noninitial span endpoint. Thus its third height harmonic is strictly positive on the full open shoulder up to and including the outer edge. The old underlying rotational shoulder has no height harmonic there. Each latitude is invariant under a 120° rotation, has noncollinear horizontal projection, and has nonconstant height. Any plane containing a noncollinear threefold-invariant curve must itself be invariant and horizontal. This excludes planarity on each of those latitudes at every phase. The four-chart material map is the identity there.

The consumer uses 2560 directed arclength integration panels and the 6144-node full-angle D3 interval transform on the actual position. At the flat circles v=.3 use the old exact rotational profile f=√G, z′=±v²√(P/G) with their next derivatives, then add the new physical spline jet. At the curved circles v=1/40 use the R436 cap/Hermite and trim-corrected Cartesian jets before adding the new untrimmed jet. Bernstein's angular second-derivative bound closes the gaps between nodes for each trigonometric polynomial entry and determinant as in R474. The material marking fixes the two curved circles. A positive radial reparametrization acts by congruence on the second form, preserving definiteness; the entries tabulated below are the physical chart's unnormalized entries before registration.

| Chart and material latitude | Bound on L | Determinant lower |
|---|---:|---:|
| 4, flat v=.3 | > .00032235953 | > .00000032322411 |
| 1, flat v=.3 | > .00032238931 | > .00000032325768 |
| 5, curved v=.025 | < −.95606699 | > .0070012844 |
| 0, curved v=.025 | < −.88590400 | > .0082540727 |

For geometry, compare directly to the originally certified second R436 position. Bound the original trimmed-overlay difference and the new untrimmed contribution separately by exact rational spline control hulls; add their position and angular-derivative upper bounds. Divide their radial derivative bounds respectively by L−2(cap−1.02) and L. R474's short-chord projection argument then applies to their sum. Its position supremum is below .000690725 and the intrinsic operator norm of the differential is below .04512035. This proves immersion and global injectivity. The same clamping gives C² regularity at each join. The equatorial material labels retain the original chord lower bound .185220032082396606602181. Consequently D<3.69455530 and δmat/D>.05013324. The recognizable marked frame remains unchanged and its initial-to-terminal distance test is >.15861855, giving δE>0. The fixed marking is an increasing all-chart diffeomorphism of the material surface and fixes the chord labels. The geometry bounds apply to the registered result at all phases.

The released family has its own full-domain reach and Gram-refinement obligations. The original 5bf100 reach result transfers to its pure 53cc marking; it supplies no new-position reach certificate for 1683. Its D3 restriction also retains the qualifying fixed-meridian symmetry in R476, which excludes certain essential closed asymptotic curves and makes no general isometry nonexistence claim.

## Reproduce

Use the literal inputs and the previous note's 44922635 overlay and frozen 53cce18e warp. In the commands, S is the topic scripts directory and P the original R436 positions directory. Keep the two producer/consumer scripts together with the earlier published flat registration and adjoint modules.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -u "$S/fdae-r475-released-waist.py" --scripts "$S" --native "$P/native.npz" --base-overlay r474-xyz01/step-1.npz --allow-overlay 44922635ba553c5e2fc52674e819bc1e307f1d79f66f8be4e8b62b1ea172bb11 --reference "$P/metric.npz" --warp r474-warp02/step-3.npz --out r475-released02 --spans 256 --degree 25 --amp .00005 --seed-scales 1 .5 .2 .1 --ell .028 --temp-ppm 25 --step-ppm 100 --steps 3 --expected-base-ppm 1769.07977189
python -u "$S/fdae-r475-release-certificate.py" --scripts "$S" --native "$P/native.npz" --reference "$P/metric.npz" --original "$P/field.npz" --overlay r474-xyz01/step-1.npz --release r475-released02/step-3.npz --warp r474-warp02/step-3.npz --out released-four-circles.json --angles 6144 --arc 2560
```

Final added coefficient SHA-256 1683bd246986611e89d127abb338a82f6110e30c33d73550dd2170eec348120e, archive 6640751ec3e60aa945b90fc4935efcc32ec00c7487a7e23297d53c80db27ee8e. Producer 54c92b89f967bc31008314e2b2347b73d20d2305f7be489a88c15a7be6dede8b and consumer 4a9aa2d039832f626e7114bf26bd47bbc2b51e82cb8a3d78ee56292e0a361eb8. Fields and scalar receipts remain regenerable from those inputs.

The geometric statements and the all-angle nonplanarity above are proved for the SHA-identified 1683 field. The ten-grid maxima remain numerical observations. In particular this result pays the change in the original rotational Cauchy traces; it does not assert existence of an exact realization of 53d. The applicable prior embedding argument is [R474](R474-repaired-R436-curved-circles-and-embedded-family.md), while [R475](R475-fixed-53d-rotational-cauchy-data-force-curvature-blowup.md) and [R476](R476-mirror-annulus-excludes-essential-closed-asymptotic-curves.md) have the stated restricted scopes.

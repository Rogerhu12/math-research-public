

# A fixed physical center on spatially enlarged material disks

**Numerical evidence.** This continues the [nineteen-control construction and its new midpoint fields](./R940-the-actual-cartesian-polar-disk-on-the-new-five-frequency-oval-and-its-independent-spectrum.md#thirty-seven-actual-controls-at-a-single-frozen-central-metric). The comparison is kept fixed through these spatial inclusions unless a new source is explicitly specified.

## The same fixed center with nine inserted radial knots and 32,886 Cartesian variables

[script](https://github.com/Rogerhu12/math-research-public/blob/8e2e414ef65a281e303c793d7d6ce2af6ec92ac4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8e2e414ef65a281e303c793d7d6ce2af6ec92ac4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48880689466 starts from the second 37-control field, retaining the 68-step central form. Archive 16573706414 SHA-256 fbc39fba492499f8bc633e49913ee0488f942fdebbf482255698902af13a2aa1. half-0.npz SHA-256 63050f688650220144eefe103dbfd7b946be55a9b70d9390d78fac248f2854b1, half-1.npz SHA-256 df785c2ca8347dd805369d9bdc535fc63919d32936eb0d10131c2c38964468c0. The knot insertion operator acts on the ordinary radial quintics padded by three zeros at each end. The modified acceleration columns use exactly the third and third-from-last clamped quintics with their original support. Neither support is subdivided. Extending the ordinary angular block by seven zero coefficients per coordinate therefore includes every old physical pose, and the fixed center in particular. The solver varies only the 18 off-center controls and extends their exchange images algebraically. There are $18\cdot3\cdot29\cdot21=32886$ variables. The maximum over the five best directional derivative differences is below $5.48\cdot10^{-9}$.

|steps at this resolution|181-time peak relative to the frozen form|free common price on that grid|focal ratio at .299|maximum initial radius|
|---|---:|---:|---:|---:|
|2040|.00576834|.00529462 to .00529465|1.008443|1.491087|
|2810|.00583067|.00537577 to .00537580|.994996|1.491159|

The independent test uses 103 staggered angles in the first quadrant plus both axes, seven radial sites per span and two collar sites. At 2,810 steps the worst metric sample is at $(t,v,\phi)=(0,.158074,.1257552)$. The strongest free comparison pair uses $t=142/180,1$. The focal maximum is at $(35/180,.002936,.110505)$. The cylinder margin is .17947 or larger, the divided height derivative exceeds .08515 and the area factor exceeds .91426. At $179/180$ the sampled half-chord change is .89508765, against .6 times the sampled initial maximum radius of about .8946951. The first waist harmonic there has magnitude 1.25431740 compared with 1.26161075 initially. The last refinement restored finite focal feasibility but raised both sampled metric errors slightly. This is not sustained fixed-data convergence. The actual physical time interpolants need separate checks.

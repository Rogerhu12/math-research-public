# A joint physical cap on the analytic oval with an affine law for the free coefficients

The [script](../scripts/r940_continuous_time_polar_controls_and_two_spectral_hinges_on_the_moving_analytic_oval.py) and [parameters](../computations/20261211-affine-time-controls-and-moving-active-spectral-and-curvature-contacts.json) for run 48705321502 take the two extreme coefficient vectors of [the common polar fit](./2026-12-11-three-actual-moving-analytic-ovals-with-one-polar-tensor-and-two-independent-times.md) only, from input `common-oval-2.npz` with SHA-256 a0287ecbdafd527f058e9b8014a4cbf7064dd35e573c2285a501971dca29b91d. Keep the radial metric coefficients tied, interpolate all the other coefficients affinely, and **rebuild** the physical lift at the actual time. In particular the moving waist, its arclength registration and its derivative data vary even with the free coefficients fixed. Impose principal relative strain excesses of either sign in addition to the direct tensor residual at $0,1/2,1$. Include the curvature and size prices in the same physical step. Test at all sites $j/8$ for $0\le j\le8$ (nine times).

| stage | maximum relative spectral error | $.296$ times absolute principal curvature | $.296\,\mathrm{abs}(N_z)/z$ | initial sampled radius |
|---|---:|---:|---:|---:|
|0|.041087|1.089335|.922971|1.474916|
|1|.033552|1.008409|.933795|1.474651|
|2|.029690|.983693|.943050|1.475536|

Entries rounded up. The final strain peak is near the normalized radial coordinate .312485 and angular coordinate .111328125 (as returned in the script's angle convention). The minimum reported contact radius of the sampled pairs is .3090503. Both this test and the finite principal-curvature tests leave unsampled pairs and times. The measured metric error is still far too large. 

SHA-256 of `peak-oval-j.npz` in order:

- fde015d955d0bc752624f723d24e8dbb975d3f6d08f1d0dd8d26880bbfb7e057
- 59ba93d6df792c94daf84a08350159bf7afd3f267b919f4008ec2e3eb8389f64
- 93cd01aa772133e825a1ddad28f10f584e9fa9cb56096e23aafdd489a7e235e2

# R2487. Physical waist-to-pole primitives of the polar coframe on the full sphere

For R2151 orthonormalize each actual tangent pair by the positive polar map against the same initial metric. The difference $\eta$ from $dP_t$ is a world-valued one-form. Integrate its angular component once around the waist after reflection and Fourier projection. Integrate its radial component from that waist through the shoulder, and independently from a regular pole on the disk. A single vertical translation of the pole removes the constant vertical component of the two primitives' seam mismatch $J(q)$. Retain $J(q)$ itself and multiply it by a quintic disk transition to obtain a single position, with first and second radial derivatives matched under the original seam substitution. Disk first radial derivatives have only polar mode one at the center, second derivatives only modes zero and two. Waist reflections impose the material equatorial conditions. Thus each of the three choices yields a world position with $C^2$ spatial matching. The correction vanishes at the original initial time.

The three transition intervals in disk radius $r/R$ were $[.08,.64],[.27,.88],[.52,.96]$. Spatial levels used 101 or 197 uniform radial sites plus all original knots, with 26 or 46 Fourier modes. In each of three time slabs, fit three actual position coefficients against the exact nonlinear Gram and linearly interpolate their values at additional clocks. Read out on a different material grid. The largest recorded componentwise sum of absolute Fourier coefficients of $J$ was below 2.14254e−10 position units. The table gives held spectral peaks in ppb rounded upward. Duplicate slab boundaries enter both tests. The baseline columns are recalculated from original positions in the same jobs.

| Level | Time slab | Original | Optimized three primitives |
|---|---|---:|---:|
|101|[0,.125]|2.58252|2.58634|
|101|[.125,.55]|1.44574|1.92269|
|101|[.55,1]|1.14920|1.20207|
|197|[0,.125]|2.58253|2.58306|
|197|[.125,.55]|1.44574|1.40083|
|197|[.55,1]|1.14918|1.17235|

There were 19,17,17 clock observations per level, 51 distinct clocks. At the finer level the middle slab improves, while the first slab still peaks at .015225383132953851. The full-sphere worst sampled spectral error does not improve. The numerical columns assess the candidates on each slab as fitted, with no additional boundary coefficient reconciliation or continuous upper bound.

[Immutable program and recovery](https://github.com/Rogerhu12/math-research-public/blob/8c005d0d0628b2180722d19cbc6a854b7881e3dc/.github/workflows/larger-6b811939-closed-sphere-from-waist-and-pole-primitives-of-the-actual-isometric-coframe.yml) · [Six public jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48945165587). The six SHA-256 digests below identify the JSON files for the coefficients and measurements in shard order.

0. `d8ddd927345a40ec46fb93d57f9de7129c3e4b26a8e7a1f122fd073540314035`
1. `3711da40fc5c2d97e7eff03a552d63f7735fef9f78b4d67cd598be5641ce883b`
2. `9573d062ffdd53acc8d25cbdf42d062d689806df4f20a6062373e9649e90070b`
3. `4e23f722542c69da6b972fce3307319ef8b39445f3c09f1aa057099482455dd6`
4. `634d09c815000cbf92c1faccce54ad3799c577afcf4cd4137b25877e864f144a`
5. `41fb9032cd1e09f831f9dcc25af6f0323aa9ebc4da5d1da1b001cc3653d13658`

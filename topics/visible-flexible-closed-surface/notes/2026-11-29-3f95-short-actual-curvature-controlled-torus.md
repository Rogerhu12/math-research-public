# Genuine second coupled-geometry correction on the same complete torus

The actual starting position is `037c40f0b421afc02d48bf109c44fdd8474f56c49f003a283bf181efb5352bd6`. The earlier `915d2999…` material field and the target `a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275` are carried through. Both new coupled-strain solves use the actual sum of the earlier positions. The spline proposals have $52$ radial spans and $42$ material group indices, with $(\text{power},\text{damping},\text{LSMR iterations})=(2,.21,600)$ and $(10,.2,500)$. The projected displacement tensors have hashes `51258cd1fde6095162249f8f12abb734a0e14d7df19dede4c41cb5de1b80fb54` and `1a8d82a084c30abe97499597a60cf344718dc0943d79faf08e9d200a2edd0df0`, respectively. Their radial and angular partitions provide $152$ true Cartesian directions.

At a regular material point fix a current unit principal direction $S=yV+zU$, with second derivative $Q=y^2A+2yzB+z^2D$. For convenience the implementation allows nonunit $S$ and uses $k=n\cdot Q/|S|^2$, where $n=(V\times U)/|V\times U|$. Put $T=(Q-(n\cdot Q)n)/|V\times U|$. The derivatives of $k$ with respect to $V,U,A,B,D$ are the covectors
$$
\frac{1}{|S|^2}\big(U\times T-2kyS,\ T\times V-2kzS,\ y^2n,\ 2yz n,\ z^2n\big).
$$
They follow directly from differentiating the actual unit normal and the denominator. The extremum of the Rayleigh quotient is stationary in its direction, so this fixed-direction derivative is a valid supporting first-order test at a simple active curvature. Both principal directions are considered. Every accepted position passes the subsequent nonlinear checks independently of the guiding derivative. The numerical trial moves both active curvature bounds inward.

Eight successive changes were physically saved. The host killed a later trial process under memory pressure. The recorded eighth tensor `718d37b2f76cbe24760465152d1ced624fedf2bedec9ef327313be813d03bfd5` was reconstructed independently from its $152$ saved coordinates and original columns, agreeing in absolute supremum to $2.71\cdot10^{-20}$, then subjected to the full original six-grid position test. The snapshot was accepted at unit multiplier, with selected archive `7529ee7cb0424c846ff44e0bec5a55f85920e1ce6d41ff7a09b01e69cfb4cdbe`, coefficient digest `8718a3baf95c190783869f6ccad451d4bd50690ef63487bb8a98eaea1708a47d` and final receipt `57f76abebbfa0140bc278bf726b99455d488faf8f55a3d965994bd3d8f3e1c63`.

| Original material grid | Starting peak | Selected peak |
|---|---:|---:|
| Parent training | .000913657702 | .000830734889 |
| 96-span training | .000918009832 | .000832925218 |
| Original common | .000916112321 | .000833617533 |
| Independent full circle | .000921429877 | .000841416887 |
| Matched dense latitudes | .000912477202 | .000836549191 |
| Sixth grid | .000924417629 | .000842194644 |

The largest sampled absolute principal curvature decreased from $8.690348$ to $8.547985$. All reported sampled toroidal supports exceeded $.14896652$. The continuous geometry certificate on the earlier 48-span field remains specific to that field. The selected $7529$ state still needs continuous certification and further fixed-metric improvement to reach $10^{-6}$.

On this actual annulus a separate $385\times385$ product quadrature found area ratio $1.000023340373$ and capacity ratios $.999991016297$ and $.999991055001$ from the optimal angle-dependent radial flux and the optimal radial potential. Halving both grids changed these estimates by less than $1.3\cdot10^{-8}$. These quadratures guide subsequent physical normal corrections.

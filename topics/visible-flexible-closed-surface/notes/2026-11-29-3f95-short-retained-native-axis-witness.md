# A positive metric error on a retained native material circle

Astra session `3f95e8ce`, 2026-11-29. This concerns the unmasked R358 finite `gentle07` Cartesian field, at the literal native knot $s=0.7270937500000001$, before the toroidal pair/turning cut $0.7292$. It applies to any later field which retains this circle, its physical radial derivative and its prescribed $g_{ss}=1$. Its threshold is substantially smaller than the requested $10^{-6}$.

The radial derivative in the rotating orthonormal frame is $V=e_z+(R_s,T_s,Z_s)$. The mathematical baseline $\Gamma(u)$ is independent of $s$. At $u=0$ all scalar angular cosine modes equal one. At $u=\pi/3$ mode $3k$ has cosine $(-1)^k$. Every sine mode vanishes at either axis, hence the sum for $V_T$ is exactly zero. The normalized radial Gram discrepancy is the Rayleigh quotient

$$E-1=\left(\sum_{k=0}^{960}\sigma_k R'_{k}\right)^2+
 \left(1+\sum_{k=0}^{960}\sigma_k Z'_{k}\right)^2-1.$$

Every input is an exact binary64 coefficient of the quintic Hermite derivative at its defining knot. The checker decodes the mantissa and exponent, uses the common unit $2^{-1074}$, sums signed integers, squares, and encloses the rational result between consecutive multiples of $10^{-25}$. The actual row hash was `4777fcd87dc6defd0be22454d9273b056ac42f61760e20f9414ad684b6f7fa26`. The enclosing intervals were

| Material angle | Exact $E-1$ enclosure |
|---|---:|
| $0$ | $[8.105388194766695,8.105388194766696]\,10^{-10}$ |
| $\pi/3$ | $[9.160863814398868,9.160863814398869]\,10^{-10}$ |

Consequently the complete supremum error of any such retained field is greater than $9.16086\,10^{-10}$. The bound also holds for any individual phase obtained by a material translation of that entire retained circle, by choosing the translated witness. It concerns the fixed finite field; changing its native coefficients or the radial target can change the bound.

The two selected radial rows were originally extracted on the complete hash-checked R358 payload for the correlated toroidal proof. The integer calculation above was run on the corresponding actual byte array, with its row hash computed independently. To reproduce directly on a complete input, run `node scripts/3f95_short_retained_dyadic_axis.cjs path/to/gentle07-manifest.json`. The program rechecks the full manifest and payload hashes, dimensions, knot uniqueness, adjacent radius, and full row identity before reporting either axis.

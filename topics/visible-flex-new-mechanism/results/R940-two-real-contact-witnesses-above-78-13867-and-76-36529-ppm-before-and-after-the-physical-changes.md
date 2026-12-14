# Two real contact witnesses before and after the physical changes

**Proved by interval arithmetic.** Keep the physical positions and material labels fixed in each of the following statements.

* On the [forty-span sphere](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) before the additional seven changes, every common comparison metric has maximum relative spectral error **above 78.1386733 ppm**. The [purely radial material change](./R940-the-original-forty-span-images-below-77-25-ppm-by-moving-only-the-radial-material-coordinate.md) on those same images therefore removes more than .88867 ppm from the original optimum.
* For the [seven changes with angular products at 111](https://github.com/Rogerhu12/math-research-public/blob/16831d1202b5b1a07f230f6598497bee5c550c62/topics/visible-flex-new-mechanism/results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md#angular-products-and-a-verified-endpoint-change), every common metric has maximum error **above 76.3652913 ppm**. The preceding upper bound for this particular family is below 76.4 ppm. The new witness uses two times and the same direction at both. It applies to any later change that keeps these two physical differentials at this material point.

These are bounds for prescribed material registrations. Neither is an obstruction to further real position changes or registration.

## Parameters

Use the old coordinates $v,\phi$, mesh $v_i$ and scales $L,C$. For each row below the angular position is $480\phi/\pi=j+(1+z)/2$ and $v=v_{76}+w(v_{77}-v_{76})$. All given decimals in the point specifications are exact. The direction is the line of $X\partial_v/L+Y\partial_\phi/C$. Side 0 uses ordinary time $k/S$. Side 1 uses time $142-k/S$ and the exchange and angle reversal already present in the material motion. In particular the angular column on that side carries a minus sign.

For the original input take $(j,z,w,S)=(110,.12766667,.27550000,200)$.

| Group | Side | $k$ | $X$ | $Y$ |
|---|---:|---:|---:|---:|
| Upper | 1 | 8969 | 9873122833 | $-2461355729$ |
| Upper | 1 | 400 | 7746516274 | $-6974503273$ |
| Lower | 0 | 600 | 9783919425 | $-2864948524$ |
| Lower | 0 | 7714 | 9134697713 | 4135265784 |

For the repaired input take $(j,z,w,S)=(59,.10533333,.65683333,200)$.

| Group | Side | $k$ | $X$ | $Y$ |
|---|---:|---:|---:|---:|
| Upper | 0 | 400 | 2280436442 | 7088563399 |
| Lower | 0 | 7150 | 2280436442 | 7088563399 |

Only the field centered at 55 affects this latter pair. Its parameters in the notation of the [three-region proof](./R940-three-disjoint-physical-patches-lower-the-uniform-price-of-the-entire-142-link-motion.md) are $(55,4,73,76,77,79,.275425)$. Use the same integer coefficients and factor $10^{-10}$ as that proof. The other physical changes are disjoint here.

## Exact comparison

Normalize each row's direction by dividing its coordinate vector by $\sqrt{X^2+Y^2}$. Write $P_i$ for its rank-one coordinate matrix of trace one and $g_i$ for its physical squared length after this normalization. For the four-row test, choose $h,l$ by the equation
$$
                   (1-h)P_1+hP_2=(1-l)P_3+lP_4 .
$$
In coordinates $(P_{11},P_{12})$, Cramer's rule with rational numbers gives the unique solution, with $0<h,l<1$. Numerically $h$ is about .05958662 and $l$ about .02996818. Take $A=(1-h)g_1+h g_2$ and $B=(1-l)g_3+l g_4$. For the two-row test $P_1=P_2$, so use $A=g_1$ and $B=g_2$.

In both tests any common positive comparison tensor has equal weighted prices $H>0$ on the upper and lower groups. Consequently $A\le(1+\epsilon)H$ and $B\ge(1-\epsilon)H$ imply $\epsilon\ge(A-B)/(A+B)$.

The [program](../scripts/r940_rational_material_rays_on_the_original_forty_span_and_the_last_repaired_cell.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/ee010413c3b7bcff8b0ef976d3e7afc90bd9b982/.github/workflows/angular-projection-at-seventeen-spheres.yml) are at ee010413c3b7bcff8b0ef976d3e7afc90bd9b982, [run 49296103942](https://github.com/Rogerhu12/math-research-public/actions/runs/49296103942), job 151675814464. The physical position array has SHA-256 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566. The auxiliary fit only proposes integers. To reproduce just the proof, use the table entries directly as the point and direction data for the functions ray and check. The spatial coordinates use the indicated integers over $10^8$ in the latter function. It checks the intersections by rational arithmetic and evaluates the physical columns by Arb before computing their weighted prices.

More explicitly, the 313 Cartesian derivative arrays are read by the [joint time verifier](./R940-a-free-common-tensor-on-the-entire-79-target-motion-and-two-enclosed-physical-prices.md#joint-verification-on-the-full-motion). In each of the six scalar columns evaluate its angular polynomial enclosure at $z$ and its six meridian controls with the degree-five Bernstein weights at $w$. For $k/S=i+\tau$, use the two consecutive physical controls of an affine link when $i<43$ and all four physical Bernstein controls for $i\ge43$. The stored offset in units of six columns of six entries each is $1+44\,\mathrm{side}+i$ for the former and $89+112\,\mathrm{side}+4(i-43)$ for the latter. Evaluate the linear or cubic physical columns at $\tau$ before forming the squared length. The common positive scale in the position reader cancels from the price ratio.

The strict interval tests give
$$
\begin{aligned}
78.1386733 &< 10^6 (A-B)/(A+B) < 78.1386736 &&\text{on the original input},\\
76.3652913 &< 10^6 (A-B)/(A+B) < 76.3652916 &&\text{after the changes}.
\end{aligned}
$$

| Object | SHA-256 |
|---|---|
| Input archive 16748972983 | c5939517b91f98bd4f964e397ee0ecc815fe1ff3170d524fb833f64658307d4c |
| chosen-55.json | 2fbb990be629658de8da1c0776978cb4d1dd3abf7fb4c504f7d1acc82220176c |
| Output archive 16754234881 | da307b2a5ac39fdb0f49b09efd96c5e7027648e83c456b019274b61d62503c2e |
| true-contacts.json | c7d35c6cff360e140c8f5aed63ab8cd503e3012c8f7e630bdf5edf686c9f2fa2 |
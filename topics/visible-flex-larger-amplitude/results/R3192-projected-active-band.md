# R3192. Reusing the actual normal cones to bound fourteen physical position steps

Keep the original R3116 $P$ and $g_*$ and all fourteen Cartesian arrays of R3144. Each array has both a global size test and a directional price under the first 15-interval calculation. Two changes are possible without solving for the arrays again. First the measured curvature margin on a given root can be retained when adding the next differential and Hessian. Second a large differential mostly normal to $P$ contributes linearly to curvature yet only quadratically to the metric in its exactly normal component. The following proof implements both changes. It applies to convex combinations of the accepted fields on the whole time band $[t_{12},t_{27}]\subset[0,1/16]$.

## The old metric and the actual angular cones

Use $a=F_t^*e$ and the R2253 lower stretch $\sigma$, connection bound $\Gamma$ and curvature cap $k$ on a shoulder root. As in R3116 split the root into two native radial halves and two half-angle sectors. For the R2300 field $C$ keep the two flat bounds $D_C,H_C$ from each strip intersecting the radial half. For $P$ in R3124 (1) take the smaller of $3.02423$ and
$$
 \frac{k+\max(H_C+\Gamma D_C)/\sigma^2+10^{-7}}{1-10^{-8}}+10^{-9}.
$$
This uses R3116 (2) at the full step, now without any variance loss since no blend is involved. The $10^{-7}$ covers the R3104 interpolation Hessian and the rounding reserves. In particular on shoulder roots the covariant remainder is below $(3.465\cdot 4.423\cdot10^{-13}+1000\cdot 3\cdot10^{-13})/.22^2<10^{-8}$ by the same first and second component bounds. Keep $3.022825$ on the disk. For every proposed displacement $U$ the numerator correction and denominator in R3124 (1) still use its full differential and Hessian. This gives a curvature test on the true moving position before using any projected derivative.

For the same shoulder subroot take $n_0,\rho$ of R3116 in time quarter zero of the first slab. Thus $n_F$ is within chord $\rho$ of $n_0$ throughout. The planes of $P$ and $F$ have normal chord below $.000023$ by the $1.084\cdot10^{-5}$ differential bound in R3128 plus the interpolation remainder. Given a derivative control vector $w$, its projection to the tangent plane of $P$ therefore has length at most
$$
 \min\left(|w|,\ |n_0\times w|+(\rho+.000023)|w|\right).
$$
Indeed the projection length equals $|n_P\times w|$. Take the maximum of these bounds over every vector in the support hull for the radial derivative at all meeting cells. Do this separately for the angular derivative. For the actual normal at a given point each derivative is a convex combination with the same weights on all three Cartesian components, so each maximum applies to the actual projected derivative. One must take the minimum for each control before maximizing, or apply two valid separate bounds. It is unnecessary to claim convexity of the minimum.

Combine the two maxima in Euclidean norm and divide by $\sigma$, also clipping by the R3140 full differential bound. This bounds $\|\Pi_P dU\|_a$ by $r$ on the subroot. Let $d$ bound $\|dU\|_a$ there as in R3140. The two bounds may be taken equal on the disk. A physical amplitude $s\ge0$ has Gram price in ppb at most
$$
 2.034544+10^9\big(2.00001\,s\,1.00001\,r
    +(s\,1.00001\,d)^2\big). \tag{1}
$$
The factor $1.00001$ converts initial unit directions to the $a$ normalization and $2.00001$ uses R3116's true metric upper bound. This is the expansion of the actual Gram using $dP\cdot dU=dP\cdot\Pi_PdU$. Both terms are convex in the state. Thus a library certified by this test at its vertices works throughout the convex hull.

Take the original signed Gauss archives and physical position geometry of R3116. The program enforces all radial joins and reuses the normal-box vertex test, half-angle intervals and padding conventions there and in R3140. The derivative control triples are formed before taking component absolute values, using 256-bit Arb on the R3140 control differences. Each signed component conversion has absolute error checked below $10^{-7}$ in nanounits. The two short norm operations and cross products use $1+2\cdot10^{-9}$ relative and $10^{-5}$ absolute reserve in these units. The full derivative estimates keep the separate R3140 reserves.

## Two admissible libraries

Use the same dyadic search with denominator $2^{24}$ for the curvature and position conditions of R3140, now using (1). The first search retains the $999.99$ ppb whole-domain ceiling. A second geometric search uses the looser $20000$ ppb ceiling. The raw R3144 arrays before either attenuation already have $\|dU\|_a<3.429\cdot10^{-6}$ by the fourteen `FULL_CLOSED_CERTIFICATE` outputs in [job 150960255099](https://github.com/Rogerhu12/math-research-public/actions/runs/49076058217/job/150960255099). The possible loss in the cleared curvature test on averaging is at most $3.02429(3.429\cdot10^{-6}/.99999999)^2<10^{-10}$. The resulting normal loss below $.000007$ and position change below $10^{-5}$ fit in the R3116 support test. The outer knots and both endpoints are unchanged.

As in R3144 one minimax path is selected in each library, then a least-sum path at that price. At each knot the nine permitted states scale the accepted vector by $0,1/8,\ldots,1$. The two separate replays use the original grids and actual quadratic position prices.

## Geometry and replay

[Run 49084530540](https://github.com/Rogerhu12/math-research-public/actions/runs/49084530540/job/150986831681) gives identical steps for both searches. All fourteen accepted words, zero and any convex combinations satisfy the geometry test above. For the moving band and its complement together (1) gives **less than 119.656 ppb** for the true Gram error. This follows from all fourteen `PROJECTED_NORMAL_UPGRADE` outputs with the R3116 exterior bound. It applies in particular to the original R3144 path. The corresponding unprojected estimate on the original library had reached $541.9941$ ppb rounded up.

The following are the only changes in the accepted dyadic multipliers relative to R3144.

Knot | Earlier multiplier | New multiplier
---:|---:|---:
22 | .0756446123123169 | .07580167055130005
23 | .07633864879608154 | .07662749290466309
24 | .09185945987701416 | .09201055765151978
25 | .0936809778213501 | .09383529424667358

Every active curvature test has shoulder root $(4,2)$ or $(3,2)$, with radial index first. For all fourteen knots the maximal value in (1) is assigned to $(2,1)$. The active geometric and metric constraints therefore occur at different roots in this calculation.

For each search the optimization uses the same numerators as R3144, namely eight at knots 13 through 25 and six at knot 26. The maximum over the thirteen Bernstein controls on the training grid is $1.436121$ ppb rounded up. On the first and second held grids the corresponding maxima and the actual sampled position prices are both below $1.436121$ and $1.436123$ ppb respectively. These figures agree with R3144 to the stated precision. The increase in the four multipliers does not change the grid maximum, and the sharper whole-surface estimate in (1) still leaves a large gap to the sampled prices.

The source and both selections are in artifact 16668740125. In order they have these SHA-256 values.

* `projected-active-geometry.json` — `e9d7ffac1fea90477e626bdf6f44b88fb02770b8e624945e77ee5754ee4bfb18`
* `projected-active-chosen-0.json` — `acef564d5e45533ea5590b02ea6105d3ca4538beb20d12992a2d94331eefa313`
* `projected-active-chosen-1.json` — `38afd32fcde3fc537b73fed050ba6de566f793a979932a47b92428b445101e21`

# R3516. The displaced physical pair stays below the curvature cap

On arcs 36 and 37 of the 62-interval clock use the third positions of R3438 with the following interiors and high fields. On 36 use the degree-eight `low` and degree-32 `combined` of 16703071250. On 37 use the degree-eight piece 37 of 16615491506 and degree-16 `values[24:41]` of 16688512216. Use R3539's true background and cardinal convention, counting each high field including its ends once. The common high position agrees.

Add the following displacement **before** computing the Gram. Take the 24 clocks and normal arrays of [49199282370](https://github.com/Rogerhu12/math-research-public/actions/runs/49199282370) (`two-arc-choice.npz`) and the moving columns plus `dm` from `anchored-2.npz` of [49200263881](https://github.com/Rogerhu12/math-research-public/actions/runs/49200263881), with binary64 sums. Interpret rows in nanounits using the physical cubic bases of that run. The first three blocks give the Cartesian field, the last gives the scalar height multiplying the corresponding fitted vector. Use the stored angular knots multiplied by $(\pi/2)/q_{\rm last}$. This common dilation preserves all extraction matrices. At $x=0$ the third Cartesian component is odd and the other components and scalar even. At angular boundaries use the corresponding mirror parities. At an odd end impose zero value and second derivative, at an even end zero first derivative. At the outer radial edge the Cartesian and height factors vanish to order three. The fitted vector can end freely there. Extend the increment by zero, and interpolate the resulting positions of the increment affinely in local time between rows.

The resulting spatial $C^2$ movie on the two arcs has principal curvatures of magnitude below $3.0238$. The same holds when multiplying the entire added field by any constant in $[0,1]$. The position and first derivative increments in $(x,q)$ have norm below $3.359\cdot10^{-9},6.502\cdot10^{-7},1.852\cdot10^{-7}$ respectively. Second derivatives in order $xx,xq,qq$ are below $.00043072,.00005699,.00001696$.

For the base use the R3539 two-sign test of [36](https://github.com/Rogerhu12/math-research-public/actions/runs/49178674659) and [37](https://github.com/Rogerhu12/math-research-public/actions/runs/49175312488), degree 48 with the same $6\cdot10^{-6}$ reserve. Keep the shoulder rows of parts 0 and 2. The disk stays unchanged. Write $s$ for a recorded stretch reduced by $10^{-8}$ and $m$ for the signed margin at $k=3.02378$. On a shoulder row of width $w$ with subdivisions $N,M,P$ and three interpolation losses $f_x,f_q,f_t$, bound the Frobenius norms of the old differential and Hessian by
$$
 G=\min(40,\sqrt{50}+\sum_i\sqrt{f_i/k}),\qquad
 B=\min\left(300,2\sqrt{\frac{N^2 f_x}{kw^2}+\frac{4M^2 f_q}{k\pi^2}}\right).
$$
Use $w$ reduced by $10^{-13}$, round both bounds up by a factor $1.000001$ and add $10^{-7}$ to $B$. Indeed the coefficient caps 40 and 300 and sampled squared norm below 50 are checked in `price4`. Each loss includes $2kd_i^2 h_i^2/8$ for a bound $d_i$ on the derivative of the differential in that grid coordinate at step $h_i$. This gives the nearest-node allowance in $G$, and the two spatial bounds after converting back to physical steps give $B$ by quadrature.

For increment derivative bounds $g,H$ in these same norms require
$$
 m+.00002s^2-3.0238g(2G+g)-\frac{gB}{s-g}-H>10^{-8},\qquad g<s.
$$
Indeed along the straight perturbation stretch stays at least $s-g$, and differentiating the normal orthogonality equations bounds normal motion by $g/(s-g)$. The Gram and second form changes then give the test. The arithmetic slack on the right covers the indicated final operations and the negligible base tails on differential bounds.

[49202649316](https://github.com/Rogerhu12/math-research-public/actions/runs/49202649316), case 3. Extract the two cubic factors by rational knot insertion and use the Bernstein product in each rectangle, elevating the Cartesian part to bidegree $(6,6)$. The extraction rows are nonnegative of sum at most one. With absolute input maxima $Z$ for the four blocks and $V$ for the fitted vectors, enlarge each computed control by $2\cdot10^{-12}(1+Z)(1+V)$ per component. This suffices since the at most 16 product terms at a control have nonnegative weights summing to one, each extracted entry uses at most four inputs in each of two passes, and the binomial factors are exact integers. Even 1000 successive binary64 roundings per term fit the allowance. Apply forward differences of total order $j$ with $2^j$ times this allowance, degree factors and inverse mesh widths. The final relative enlargement $10^{-9}$ and additive $10^{-8}$ in nanounits cover the remaining norm arithmetic. Taking maxima over all overlapping rectangles and both end rows of each time cell controls every intermediate time. All 781 affected strips on each arc pass with remaining margins above $.00113778,.00012032$. This concerns local geometry and leaves the all-time metric comparison open.

SHA-256 of the initial column package, added columns, two base shoulder reports and transfer report

    30dca046b6fda0f133603a670b16ba8ef6ce55cc5a553fd79375d59b776d7cf1
    706148034898b8d51d1f3a91ac30494c31d81d5e9cce6f1583b8a829f7d6292a
    80157e5dc4073a2a108fbeeb6425110319d8fba6cfca8960e89f5f6652cecb35
    4acc99a7b606b012aadbafe742dd278013dfaa6d00464aac4e8f351d3a5b94e1
    66c4df2bdb8541a2f050b8cf575c13279c703e86f6bdcc2069843da2a17400c3

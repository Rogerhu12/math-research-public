# R3844. The shared normal belt and both matching fields

Use the pressure sphere and physical knots in R3524, in its material chart. [49233788995](https://github.com/Rogerhu12/math-research-public/actions/runs/49233788995) supplies coupled-state.npz of SHA-256 5c840f0469a30fe6d4b63fadc4fd868f092050df7b167a8d3dc25d7ae2394a2a. Only three fields are needed here. Take the common scalar H from common and the two endpoint triples $(V^i,h^i)$ from the first and last columns of zdelta split after $192\cdot97$ and $192\cdot192$ entries, respectively. Add H to both endpoint heights. Use $10^{-9}$ times all fields. The physical perturbation is $hN-dY^t V$ as in R3840, with $V=0,h=H$ on the common initial sphere.

On the first quadrant use the stored cubic knot vector knots_r and quintic angle vector $j\pi/192,-5\le j\le101$. Extend the $192\times97$ array on the inner coordinate indices $1,\ldots,192$ and $2,\ldots,98$ to $196\times101$. For the second component of $V$ use $3,\ldots,97$ instead. The radial extension reflects across index 1, odd for the first component of $V$, and the angular extension across indices 2 and 98, odd for the second component of $V$. Set odd fixed coefficients and the last three radial coefficients to zero. Reflection is exact through two derivatives by the symmetric knots in each corresponding end span and the B-spline reflection identity. Since the last three radial coefficients vanish, extension by zero beyond the fourth knot from the end is $C^2$.

In [49239855415](https://github.com/Rogerhu12/math-research-public/actions/runs/49239855415) apply the B-spline derivative control rule
$$
 c_i\mapsto d(c_{i+1}-c_i)/(t_{i+d+1}-t_{i+1})
$$
dropping the first and last knots at each differentiation. Use Arb at 192 bits on the exact dyadic inputs and true angular step. For radial span $j$ starting at zero and derivatives $(a,b)$, the relevant rows are $j$ through $j+3-a$ by support. Take the maximum absolute bound over these rows and all columns. Combine as Euclidean and Frobenius norms, counting the mixed derivative twice. Entry exports are checked by balls and the final positive sums and square roots inflated by at least $10^{-9}$ relatively. The three sets of norm bounds for $h,dh,D^2h;V,dV,D^2V$ are (each height includes the common term)
$$
 (8.02333\cdot10^{-10},2.03578\cdot10^{-7},.000098401;0,0,0),
$$
$$
 (8.37004\cdot10^{-10},1.95656\cdot10^{-7},.000094983;1.99246\cdot10^{-11},9.39134\cdot10^{-10},8.58020\cdot10^{-8}),
$$
$$
 (8.26782\cdot10^{-10},1.95518\cdot10^{-7},.000094973;2.10686\cdot10^{-11},7.64203\cdot10^{-10},5.98363\cdot10^{-8}).
$$

On each R3524 strip use its original surplus at $k=3.0238$, or the raw B surplus less $10^{-8}$ outside the old pressure support. Take field bounds on every intersecting span and put
$$
 e=3|dV|+8|V|+|dh|+10|h|.
$$
Then $|dF-dY|\le e$. Deduct from the surplus
$$
 k e(6+e)+|D^2h|+(8/.21)|dh|
$$
including an additional $10^{-8}$ and $10^{-9}$ relative allowance on the subtractions. This gives the R3840 proxy reserve by $|\Gamma|\le8/.21$. The minimum reserves are above $.00013647$ on the initial position with H, $.00113356$ on 36 with each of the three fields, $.00011051$ on 37 with H or the second endpoint field, using 1146 strips each. The bound also holds on each convex segment in the field variables between two checked fields on a given arc, since the deducted cost is convex. For 36 and the initial surface use R4043, whose proof gives stretch above $.2199-7\cdot10^{-7}>.21$. For 37 use R3852. Thus R3840 charges less than $.00000336$ for actual curvature. These tests do not include fast phases.

## One fixed initial metric

Use R3840's difference smoothing with one radius fixed before defining all levels. First take $F_s=X+sHN_X$ on R3524's initial map $X$ for $0\le s\le1$. The preceding geometry also holds down to zero by attenuation. On the unsmoothed segment the change from $g_X$ at the new initial end is below $4.854$ ppb in $g_X$ units by
$$
 10^9(2k|H|+k^2|H|^2+|dH|^2/.21^2).
$$
Indeed the three terms of the Gram difference are $-2H\,\mathrm{II}$, $H^2 dN\,dN^t$ and $dH\,dH^t$. The same bound holds for any two fractions s by using the differences of the linear and quadratic coefficients. Choose the common radius to keep this below $A=4.855$. The additional position and regular tangent costs are below $10^{-9},2.2\cdot10^{-7}$ by the bounds on H and uniform convergence. Thus R2694 still gives the global tests and the initial diameter and endpoint bounds of R3580 persist with another $10^{-8}$ of slack.

Insert the smoothed segment from the new initial position to $X$ in the first half of R3580's insertion interval, compressing its previous contents to the second half. Its last position is exactly $X$. Use the same clock on R3580's first two levels and R3740's final motion. Each old true price $M$ now gives a true price between $(M-A)/(1+10^{-9}A)$ and $(M+A)/(1-10^{-9}A)$ by R3580's comparison. Its first two levels had true prices above 564 and between 319 and 523 respectively by R3442. Thus the two strict whole-motion drops persist, ending below **6.018** ppb by R3740. This gives a comparison on the new initial metric independently of how well the oscillatory fields perform.

SHA-256

    798ead5c3fe2f3d90ac6965d1beef7d012f0d1be658a08f7f827cb1ec8ec5707

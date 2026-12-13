# R3124. Continuous-time use of the compact Cartesian corrections on the original 393 clock

Let $P$ be the full unscaled degree-six motion of R3116. Write $a=F_t^*e$ for the current metric of the original R2151 movie, and $g_*=a(0)$. The correction library considered below is specific to the initial quarter clock. The positions are $P+\sum_j\lambda_j(t)U_j$, where $U_j$ are fixed spatial displacement fields with their chosen scalar included. The functions $\lambda_j$ can be arbitrary continuous nonnegative weights summing to at most one, supported on $[0,.25]$ and vanishing at zero. In particular one can reuse a library entry on a neighboring clock, or interpolate between different entries without rechecking the normal tube.

## Transfer of the actual full-step tube

On a shoulder root take R2253's $\sigma,\Gamma$. Use flat bounds $D,H$ on the differential and Hessian of a correction $U$. Then
$$
 d=D/\sigma,\qquad h=(H+\Gamma D)/\sigma^2
$$
bound the norm of $dU$ and directional norm of $\nabla^2_a U$ on $a$-unit vectors. Write $m=.99999999$. R3116 gives
$$
 |dP v|\ge m,\qquad |n_P\cdot\nabla^2_aP(v,v)|\le 3.02423 |dP v|^2,\qquad
 |\nabla^2_aP(v,v)|\le3.2
$$
for $a$-unit $v$. The last inequality follows before normal projection using the old curvature $3.0228$, the correction Hessian $.001492$, differential $4.247\cdot10^{-6}$ and remainder from R3104, with $\Gamma<1000,\sigma>.22$. The bound $3.02423$ uses the shoulder maximum in R3116. At $d<.001$ the change of oriented unit normal is at most $2d/(m-d)$ by the tangent-plane bound along the segment homotopy. Contract the sum of covariant Hessians with the new normal, and divide by the new squared speed. Both absolute principal curvatures are at most
$$
 \frac{3.02423+(h+6.4d/(m-d))/m^2}{(1-d/m)^2}. \tag{1}
$$
Require this to be below $3.02429-10^{-10}$ at each library entry, with position norm below $10^{-5}$. Also take $\bar d$ to be a uniform upper bound for $d$ of that entry and require
$$
 2.034544+10^9(2.00001z+z^2)<999.99,\qquad z=1.00001\bar d. \tag{2}
$$
The left side bounds the actual whole Gram error in ppb by R2300 and the conversion from $a$ to $g_*$. In particular $\bar d<5\cdot10^{-7}$.

For a convex mixture use the averages of the bounds, including the zero correction with the unused weight. Condition (2) survives by monotonicity. After clearing the denominator in (1), the left numerator is convex in $d,h$. The only averaging loss on the right is at most $3.02429(5\cdot10^{-7}/m)^2$ from the variance. This fits inside the prescribed margin. The new position and normal losses are below $10^{-5}$ and $2\cdot10^{-6}$ in addition to the R3116 support losses. The positive support at $.3308$ persists. The unchanged disk uses R3116 directly. Thus the whole motion is embedded, continuous in spatial $C^2$, with reach $>.330655>D_0/10$, both original $P$ endpoints and the same displacement bounds. The coarse metric budget (2) is for this global transfer. Testing much smaller prices needs the actual fields.

## Spatial words and derivative enclosures

The three tensor cubic levels have $39\cdot2^j$ radial spans up to the shoulder end and $18\cdot2^j$ angular spans on the material quadrant, $0\le j\le2$. The stored radial vector extends by $19\cdot2^j$ spans beyond the shoulder, where the cutoff will already be zero. Use the stored binary64 radial knots exactly. Angular knots divide the quadrant equally. Each endpoint of each complete knot vector has multiplicity four. Extend the three Cartesian components by reflection. Odd parity is used for the third component at the waist, the second at longitude zero and the first at longitude $\pi/2$. Use even parity at the remaining symmetry planes. This gives a globally $C^2$ field by the control constraints below. Multiply by the radial quintic
$$
 1-10u^3+15u^4-6u^5,\qquad u=\min(1,\max(0,(x-2.2)/.8)).
$$
Only the shoulder contributes, and the result vanishes on an entire neighborhood of its join to the disk.

With clamped initial spans of lengths $l_1,l_2$, impose the odd extension by taking controls $c_0=0$, $c_1=l_1c_2/(2l_1+l_2)$. These are exactly zero value and second derivative. For even extension use $c_0=c_1$. Use the corresponding reversed orders at the other endpoint. In each axis differentiate the spline by successive control differences multiplied by the current degree divided by the corresponding knot span, dropping the two outer knots per derivative. The script uses Arb at 256 bits on the stored coefficients and then absolute upper endpoints. On each tensor cell take the maximum over the active derivative controls, separately for each component. Enlarge the first and second bounds by the product rule using $|\chi'|\le2.344$, $|\chi''|\le9.03$ on every cell meeting the taper. The Frobenius bounds count mixed derivatives twice. A native root takes the maxima over all intersecting cells using the full half-angle sector. Test dyadic scales with denominator $2^{24}$ in (1) and (2), with an extra $2\cdot10^{-10}$ in the curvature computation.

## Temporal controls

For a correction linear between consecutive knots write $D_0,D_1$ for the two correction tangents as row matrices in a $g_*$-orthonormal frame. Let $T_j$ be the corresponding degree-eleven Bernstein controls of the degree-six tangent of $P$. At degree twelve the added Gram control at index $j$ in ordinary units is
$$
 S_j+S_j^\top+
 \frac{(12-j)(11-j)D_0D_0^\top+j(j-1)D_1D_1^\top
        +j(12-j)(D_0D_1^\top+D_1D_0^\top)}{132},
$$
$$
 S_j=(1-j/12)T_jD_0^\top+(j/12)T_{j-1}D_1^\top ,
$$
omitting missing indices with coefficient zero. This follows by multiplying Bernstein expansions. Consequently at fixed labels the largest norm among the thirteen new Gram residual controls prices the entire interval in exact arithmetic. The floating point material checks also evaluate the actual positions and their first and second derivatives at interior clocks. They do not enclose the spatial gaps between grid points.


## Certified fields and physical checks

The [input fit](https://github.com/Rogerhu12/math-research-public/actions/runs/49052056100/job/150883196930) gives three coefficient arrays at knot 19. Its `complete-cubic-0.json` has SHA-256 `907afa4829f7f6cf2191b30348cc850f48f536b961b43e960b7834233c96764b`. Apply the cutoff before using a coefficient array. All three resulting fields pass (1) and (2) with **no attenuation**. These are upper bounds on the entire chart and the entire first quarter clock.

Level | Position norm | $d$ | $h$ | Curvature | Coarse Gram price, ppb
---|---:|---:|---:|---:|---:
0 | $1.456\cdot10^{-10}$ | $6.085\cdot10^{-9}$ | $2.815\cdot10^{-7}$ | 3.024231 | 14.204
1 | $6.264\cdot10^{-10}$ | $3.567\cdot10^{-8}$ | $2.969\cdot10^{-6}$ | 3.024234 | 73.368
2 | $1.234\cdot10^{-9}$ | $9.689\cdot10^{-8}$ | $2.036\cdot10^{-5}$ | 3.024252 | 195.802

Consequently the common price $195.802$ ppb works for all mixtures, including the untouched times by R3116. The sharper initial diameter needed for $D_0/10$ is [R2194](R2194-reach-transfer-from-length-distortion-and-a-short-chord-test.md), using the R2118 initial radius below $1.6527$ and the R2151 initial perturbation below $.000575$. Thus $D_0<3.30655$. All these updates keep that initial position.

For a numerical comparison use each field alone with the hat equal to one at knot 19 and zero at 18 and 20. The two tensor grids use the finest knot vectors with two and three shifted points added in each span. The third grid uses independent shoulder, disk and angular samples. Each grid includes the central witness and two other old contacts. Here are the actual central-knot maxima in ppb on these finite grids and the corresponding continuous-clock degree-twelve control prices on the two affected intervals for level 2.

Grid | Before | Level 0 | Level 1 | Level 2 | Level 2 over both intervals
---|---:|---:|---:|---:|---:
Two added | 1.492808 | 1.485603 | 1.598010 | 1.470272 | 1.480228
Three added | 1.492808 | 1.485603 | 1.598304 | 1.474147 | 1.480634
Independent | 1.492808 | 1.485603 | 1.597362 | 1.465892 | 1.473478

The middle level fails even on these grids. The last column illustrates the size of a sampling gap. At knot 18, $t=.012001338359569583$, the exact unchanged map at $(x,q)=(.023134275446070218,.2610577919340639)$ has price greater than $1.48150946718$ ppb by the [320-bit point calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48995238459/job/150698750186). Thus **every** attempt with this single time hat has a whole-time lower bound above every entry in the last column. The transfer theorem allows independent mixtures at both knots, with physical-time interpolation across the three adjacent intervals.

[Source](https://github.com/Rogerhu12/math-research-public/commit/fb3f611a3a7e1e9386b644008325194e9147c0d1) and [run](https://github.com/Rogerhu12/math-research-public/actions/runs/49060851531/job/150911834364), artifact 16656028014. The reports `tapered-hat-393.npz` and `tapered-hat-393.json` have SHA-256 respectively `d4aa203cc62b0b61214eb2d69c2f9c887d9286fac9f4849a602e076937068a1f` and `daf9da3f4906f1970d21412fb6509f0fb7ae13d618e37332b4c6db5311a41f1c`.

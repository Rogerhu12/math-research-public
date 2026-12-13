# R3140. Whole polar Cartesian updates on the full 393 motion

Use the unscaled R3116 movie $P$ and the R3124 position spaces, retaining the actual disk part this time. The following tube test allows independent controls on successive knots of the first quarter. Relative to $F_0^*e$ it includes all material directions and the entire time interval. Finer metric prices at the end use additional sampling.

## The common disk coordinate

Use $s=x$ up to the shoulder end $X=3.2$. Beyond it let $d=s-X$, let $R$ be the physical disk radius and let $a,b$ be the stored first and second derivatives of disk radius with respect to the common collar coordinate, with $a<0$. Put
$$
 k=b/a,\qquad \ell=1/(1+|k|),\qquad
 r(s)=R+a\big(d+\tfrac12 k\ell^2(1-\exp(-d^2/\ell^2))\big).
$$
This has precisely the required outer jet. Since $|k|\ell<1$ and $\max_{u\ge0}ue^{-u^2}=1/\sqrt{2e}$, we have $-r'\ge .569999|a|$ and $|r''|\le|b|$. Thus there is exactly one $E>X$ with $r(E)=0$, and
$$
 |s_r|\le B=1/(.569999|a|),\qquad |s_{rr}|\le C=|b|B^3.
$$
Use the exact root for the final radial knot. The computation encloses it by evaluating the signs at the stored root plus and minus $10^{-9}$, and includes this interval in the spline control arithmetic. All other radial knots are the archived binary64 values including $X$. Angular knots divide the quadrant equally. Compute the same clamped cubic extension as in R3124 on the entire grid of $58\cdot2^j$ radial spans. Keep the three final radial controls zero in every component. The tensor part $U$ therefore has a triple zero at $E$ even after angular differentiation. Its Cartesian disk two-jet is zero at the pole, since the three orders in the regular frame are respectively $O(r^3),O(r^2),O(r)$.

To this tensor add the five saved polar coefficients in Cartesian disk coordinates $u=r\cos q,v=r\sin q$. The term is
$$
 \chi(s)\,(c_1u,c_2v,c_3+c_4u^2+c_5v^2).
$$
Use the R3124 cutoff polynomial at the clipped argument $(E-s)/w$ with $w=.83(E-X)$, interpreting $.83$ as the binary64 input. The term vanishes near the join. At the pole $\chi=1+O(r^3)$ with first two radial derivatives of orders $O(r^2),O(r)$. It supplies a regular two-jet there. The entire field matches through the seam by the collar chain rule. Reflect with the R3124 parities.

## Simultaneous estimates at the pole and on the annuli

On rows in order of increasing $s$, let $[Z]$ denote a componentwise upper bound on $|Z|$ in the current tensor cell. Use the derivative control hull, taking differences in both axes as in R3124. Let $[Z]_+$ be the maximum over this and all subsequent radial rows in that same angular cell. If $l>0$ is a lower radius on the cell, use the following bounds for the two first rows and three second rows of the tensor in the orthonormal polar frame. Omit the alternatives containing $1/l$ when the cell reaches zero.
$$
\begin{aligned}
 |U_r|&\le B[U_s],\\
 |U_q/r|&\le\min([U_q]/l,B[U_{sq}]_+),\\
 |U_{rr}|&\le B^2[U_{ss}]+C[U_s],\\
 |U_{rq}/r-U_q/r^2|&\le\min\big(
 B[U_{sq}]/l+[U_q]/l^2,
 (B^2[U_{ssq}]_++C[U_{sq}]_+)/2\big),\\
 |U_{qq}/r^2+U_r/r|&\le
 \min([U_{qq}]/l^2,B^2[U_{ssqq}]_+/2)
 +\min(B[U_s]/l,B^2[U_{ss}]_+).
\end{aligned}
$$
For the mixed term integrate the identity
$$
 rU_{rq}-U_q=\int_0^r y U_{rrq}(y,q)\,dy .
$$
For the last term use the triple zero, Taylor's bound in the $s$ variable and $E-s\le Br$. These bounds apply up to a closed face by continuity. Use Euclidean stack norms counting mixed derivatives twice in the squared Hessian bound.

Write $z_0,z_1,z_2$ for the position, derivative and directional Hessian bounds of the polar polynomial without $\chi$. With $L=|c_1|+|c_2|$ and $Q=|c_4|+|c_5|$ use $z_0=|c_3|+RL+R^2 Q$, $z_1=L+2RQ$, $z_2=2Q$. Take
$$
 \chi_1=1.876B/w,\qquad \chi_2=5.78 B^2/w^2+1.876 C/w.
$$
The second also bounds $|\chi_r/r|$ by the mean value theorem. Thus the polar addition costs at most $z_0$, $z_1+\chi_1z_0$, $z_2+2\chi_1 z_1+\chi_2 z_0$ respectively.

All control differences and the radial enclosure use 256-bit Arb. In the derivative bounds the script works in $10^{-9}$ units. After conversion it multiplies by $1+10^{-9}$ and adds $10^{-6}$ in these units, covering the nonnegative sums and products, the short norms, divisions and conversion of the positive constants. It rounds the physical annular endpoints outward by $10^{-11}$ and includes every native face meeting them within $10^{-12}$. On each material root apply the R3124 test using $3.02423$ on the shoulder and $3.022825$ on the disk from R3116. The common $3.2$ bound on the old vector Hessian follows on both charts, for example from the $0.004362$ bound on the covariant Hessian of the correction in [run 48985324151](https://github.com/Rogerhu12/math-research-public/actions/runs/48985324151/job/150709973675) plus R3104 and R2245. Use the same dyadic search, safety margins and convexity proof as in R3124. This treats arbitrary continuous nonnegative weights with sum at most one in the first quarter, zero at time zero and outside their support.

## Solving for a complete two-interval position increment

At knot 19 use a linear hat with zero values at 18 and 20. Each degree-twelve Gram coefficient is the old coefficient plus a linear response in the spline weights and an exact quadratic response as in R3124. Fit the 23 distinct variable rows, retaining the two fixed outer rows in the final check. The linear normal matrix sums the three Frobenius products with weights $1,2,1$ for the diagonal, off-diagonal and other diagonal. The iteration clips both eigenvalues, carries the accumulated residual, and separately updates the quadratic response. After a line search it keeps the best maximum plus $.35$ times the central-knot maximum plus $.1$ times the mean control maximum.

[Run 49058788220](https://github.com/Rogerhu12/math-research-public/actions/runs/49058788220/job/150905193683) reports the following central-knot grid values before any geometric attenuation, in ppb.

Shifted grid | Input | Level 0 | Level 1 | Level 2
---|---:|---:|---:|---:
Two added | 1.492808 | 1.915519 | 1.560278 | 1.283488
Three added | 1.492808 | 1.922177 | 1.560080 | 1.278223

The finer grid at three quarters of the last correction gives $1.239513$ at the central knot. In contrast, the two outer knots are unchanged and R3124's $1.48150946718$ lower bound still holds at knot 18. Artifact 16656696309 includes `fullstep-knot.json` of SHA-256 `0a0f841b53030430332eae5a8f88fd319ae25ba105cc657eabb27455e0f8d8de`.

## Global transfer and simultaneous two-knot choice

[Run 49068234558](https://github.com/Rogerhu12/math-research-public/actions/runs/49068234558/job/150935494422) verifies all three polar fields. Include the following multipliers in the definitions of the fields $U_0,U_1,U_2$. Position and coarse Gram columns are upper bounds after multiplying.

Level | Exact binary64 multiplier | Position norm | Coarse price, ppb
---|---:|---:|---:
0 | 1 | $5.716\cdot10^{-9}$ | 339.584
1 | 0.5397376418113708 | $4.657\cdot10^{-9}$ | 730.009
2 | 0.10916012525558472 | $1.522\cdot10^{-9}$ | 488.319

Both principal curvatures in magnitude are below $3.02429$ throughout, including for all the mixtures in the transfer test. The stored curvature price already includes $2\cdot10^{-10}$ for safety, so the pre-margin prices have the required slack. By R3124 the reach exceeds $.330655>D_0/10$, the endpoints and displacements are unchanged, and the common Gram bound is $730.009$ ppb. Using the unattenuated level 2 of the preceding section in this test would give curvature price $3.024780$ rounded upward, outside the chosen budget.

Take independent nonnegative mixtures of the three fields at knots 18 and 19 and zero at knots 17 and 20 and elsewhere, with affine time interpolation on the native intervals. Search for six coefficients by linear programming with the two unit sum bounds and signed directional cuts. The initial selection keeps rows of price above $.97$ ppb. Round the coefficients down with denominator $2^{28}$ and enforce the sum bounds in integers. For the finest search the two rows of numerators are
$$
 (0,69900194,198535261),\qquad (12205321,0,145111067).
$$
For comparison the [same program on the compact R3124 fields](https://github.com/Rogerhu12/math-research-public/actions/runs/49066771075/job/150930835954) gives
$$
 (0,0,45012157),\qquad (0,0,184757819).
$$

Replay every coefficient including the quadratic terms at the held labels. In detail let $A,B$ be the two endpoint increments of the derivative in orthonormal initial coordinates, in nanounits, and $T_i$ the old derivative in physical units elevated to degree eleven. At control $j$ the linear addition to the old residual is $S+S^T$, where
$$
 S=(1-j/12)T_j A^T+(j/12)T_{j-1}B^T.
$$
Omit terms with zero multiplier. In the convention of two derivative rows add
$$
 \frac{(12-j)(11-j)AA^T+j(j-1)BB^T+j(12-j)(AB^T+BA^T)}{132\cdot 10^9}.
$$
This is the degree-twelve elevation of the quadratic addition. Separately reconstruct the physical maps at fractions $0,.17,.333,.5,.702,.876,1$. The two grids are the shifted finest partition grid and the independent $(562,262,.327)$ grid. Both include the R3124 contact at knot 18. Here are maxima on all three intervals in ppb. A column headed by a level allows that and all preceding levels.

Fields and grid | Input | Level 0 | Level 1 | Level 2 | Physical samples at level 2
---|---:|---:|---:|---:|---:
Compact, shifted | 1.492808 | 1.485603 | 1.482631 | 1.473674 | 1.473674
Compact, independent | 1.492808 | 1.485603 | 1.482631 | 1.473674 | 1.473674
Polar, shifted | 1.492808 | 1.478559 | 1.457857 | 1.449662 | 1.449663
Polar, independent | 1.492808 | 1.478559 | 1.453292 | 1.450950 | 1.450951

The last two runs with only knot 19 free at the finest polar level and multipliers $3/4,1$ instead both give $1.481513$ on both grids. The two-knot fields move the former obstructing point. Smaller peak values on the grids do not establish strict descent on the whole sphere or on the rest of the 392 intervals.

The SHA-256 values in artifact 16660455931 are

* `polar-body-geometry.json` — `ee1dadc9252513043093343567949341d13936051dc692b09cf67da423e90565`
* `polar-body-knots.npz` — `09a72a6188911692aed9306e8863820a16aa2bb2cb28f53e5d7469e68ec45d08`
* `polar-body-two-controls.json` — `5632b8ec476b444262755e016b6d73c854f4c6799a02bc8aa7525186c7be4e12`

Artifact 16659836499 contains `genuine-two-control-physical-motion.json` with SHA-256 `e4480f2adb60b25c517e6d4deec17cab986f7f7cfe02a451d30651845fdec2e4`.

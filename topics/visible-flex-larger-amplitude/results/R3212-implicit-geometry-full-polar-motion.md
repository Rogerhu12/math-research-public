# R3212. A whole-surface tube test on the fourteen actual scalar and tangent words

Use the unscaled $P$ from R3116, and the R3188 coefficient file on the exact R3140 meridian. The four fields on each moving knot are the three Cartesian components $W$ and a scalar $h$. The tangent correction is $V=\Pi_X W$, with orthogonal projection onto the tangent plane of $X=F_0$. The fitted functions are exact clamped splines with the parities of R3140, including the exact disk endpoint $E$. The scalar is even in the three reflection planes. For it the polar supplement is $\chi(s)(c_0+c_1u^2+c_2v^2)$ in disk Cartesian labels. Take piecewise affine interpolation of the fields on the material sphere, with both corrections zero at knots 12 and 27 and beyond. The actual image is the averaged implicit graph of R3208. Its metric comparison keeps the full degree-nineteen test on the **original** words, with the extra charges of that paper.

## Transfer to the moving metric

The program bounds five quantities on each root of the original geometry:
$$
 |W|,\quad\|dW\|_{\rm flat},\quad |h|,\quad
 D=\|dh\|_{\rm flat},\quad H=\|D^2_{\rm flat} h\|.
$$
It uses the R3140 difference controls and the same integral estimates of the polar quotients. For the scalar supplement before the cutoff use $|c_0|+R^2 Q,2RQ,2Q$, where $Q=|c_1|+|c_2|$. All bounds are positive upper estimates with the R3140 conversion charges. The coordinate displacement and derivatives are in units of $10^{-9}$ until final comparison. For the label the two needed bounds are $|W|$ and $\|dW\|_{\rm flat}/.22+3.025|W|$. Indeed the derivative of the tangent projection has norm exactly the length of the derivative of the normal in the specified direction.

Take $\sigma,\Gamma$ from R2253 for $a_0=F^*e$ on the root. For $a=P^*e$ use
$$
 d=1.00002D/\sigma,\qquad
 B=1.00004(H+\Gamma D)/\sigma^2+.0046d.                 \tag{1}
$$
To see this, $d(P-F)$ has norm below $1.09\cdot10^{-5}$ in $a_0$ by R3128 and R3104. This gives the conversion factors for one and two derivatives. The change in the two connections applied to a pair $v,v$ is the tangential part of $\nabla^2_{a_0}P(v,v)$ pulled back by $dP$. On $a_0$-unit vectors the full covariant Hessian of $P-F$ is below $.0044$ by the $.004362$ of R3116 and the R3104 remainder. The normal to $F$ has tangential projection onto $P$ at most $1.09\cdot10^{-5}/(1-1.09\cdot10^{-5})$, since $dP-dF$ is small. The old Hessian is normal to $F$ and bounded by $3.025$. Thus even after the two-derivative conversion this connection term costs less than $.0046d$, proving (1). The curvature cap for $P$ uses the upper bound of R3192 on the whole native shoulder root and $3.022825$ on the disk.

## Which roots must interact

It is important to enlarge the neighborhood in R3208 **across** both the seam and angular faces. Use folded coordinates in the fundamental patches and measure radial position by
$$
 b=x\quad\text{on the shoulder},\qquad b=X_{\rm end}+R-r\quad\text{on the disk}.
$$
Here $X_{\rm end}=3.2$ is the shoulder length and $r$ is physical disk radius. These values coincide at the seam. A path of moving intrinsic length at most the R3208 averaging radius divided by $m$ has total flat length less than $10^{-6}$, from the lower stretch $.22(1-1.09\cdot10^{-5})$. Integrate this estimate on the open chart pieces. Equivalently the same bound holds for absolutely continuous chart paths with the indicated flat norms almost everywhere. Tangential derivatives on the seams use either side's lower stretch. The reflection folding does not increase these lengths.

Thus the radial position differs by less than $10^{-6}$. In a center root on the disk with lower physical radius $l$ the angular displacement is at most
$$
 10^{-6}/\min(1,l-10^{-6})
$$
when $l>10^{-6}$, using all longitudes when the bound is infinite or larger than the quadrant. The shoulder uses $10^{-6}$ since a path crossing into the disk stays at radius greater than one on that part. These bounds include paths crossing an axis after folding. The calculation takes every intersected root, with a further $10^{-11}$ angular padding. Use the separate maxima of (1) over these neighbors as $d,B$ in R3208, and use the center root alone for the curvature cap. The Hessian charge therefore incorporates the pole and the seam even for a center strictly inside one chart.

All terms added to the center cap in this version are homogeneous upper bounds on the fields, except that the denominators are fixed at the R3208 worst admissible values. On every fixed root the bounds for linear interpolants are thus no larger than the interpolated two endpoint bounds. The same holds for the separate neighbor maxima, by convexity. It suffices to accept each knot individually. The computation uses a dyadic search of denominator $2^{24}$ and a further $10^{-9}$ curvature reserve. For the original time band all R2253 data use the same first slab.

## The metric budgets

For the standard library apply R3208 directly with $|V|\le2\cdot10^{-8}$. For a separate estimate using the same geometry and smaller multiples let $l,f,g$ bound the derivative of $V$, absolute height and intrinsic height slope, all in nanounits. The R3208 price in ppb is bounded by
$$
 \frac{2.035+2.001l+6.051f+1.001(g^2+l^2)/10^9+.0002}{.99979}. \tag{2}
$$
Use the original whole-time upper bound on $P$ and the area normalization and inverse-label errors of R3208. Formula (2) is convex in the nonnegative budgets, so it applies to the whole interval whenever each endpoint passes. It makes no use of cancellation between the old Gram, the symmetric tangent term and the scalar height response. The physical replay on finite grids retains these cancellations. That replay tests the words and both gradient squares before the extra charges of R3208.


## Using the native background without adjusting a single field

Exactly the same geometry calculation applies to $P_0=F+C_{393}$. The unprojected shoulder estimate used in the local cap then has no body remainder. The global caps $3.02423,3.022825$ apply by R3116. Alternatively transfer from $P$ using the R3104 bound on $\nabla^2_{a_0}(P-P_0)$, below $1.1\cdot10^{-8}$ after removing its factor $11/30$. This perturbation changes the normal by less than $10^{-12}$ by the relative derivative bound. Together with the vector Hessian bound $3.2$ and the small change of squared speed this changes either absolute curvature by less than $2\cdot10^{-8}$, inside the slack from $3.024229,3.022824$. The global metric bound $2.035$ on the input holds for both by R3128.

One can use the **same** polynomial price $p$ from R3208 with a $.00017$ ppb addition before (2) of R3208. Indeed the first Gram difference costs less than $.000166$ ppb by R3104. The two cross products of moving coframes on an initial orthonormal frame differ in norm by less than $2\cdot10^{-13}$, meaning that their vector difference satisfies this bound. When contracting either with a second derivative one can use the $a_0$-covariant vector Hessian, since the subtracted connection term is tangent. The old vector Hessian has norm below $3.2$ on initial unit vectors by R3116 and R3128. Thus the two signed triple products differ by less than $1.2\cdot10^{-8}$, allowing for the conversion of initial unit vectors to $a_0$ and the area bounds. Multiplication by $2H$ costs less than $.0000025$ ppb. All other terms of $p$ are identical at every label. This compares the true continuous-time backgrounds and uses the same nonlinear implicit construction separately on each.


## Accepted fields and actual prices

[Run 49089352545](https://github.com/Rogerhu12/math-research-public/actions/runs/49089352545/job/151002090129) ([source](https://github.com/Rogerhu12/math-research-public/commit/69ea9a6f05eb44cf4809c2ac6c8048e9514491e3)) verifies a positive amplitude at every moving knot in this test. For each knot use its exact dyadic value in `scales` in `actual-average-geometry.json`, in increasing order 13 to 26. The maximum and minimum are respectively $.04334580898284912$ and $.02913665771484375$. In every case the active curvature test in the dyadic search has indices shoulder, native row 3 and angular root 2. The standard search and the extra $999.99$ ppb test give identical vectors of multipliers.

The following uniform bounds hold after applying these multipliers, still in nanounits.
$$
 |W|<1.181,\qquad l<104.32,\qquad f<1.614,\qquad
 g<321.96,\qquad B<78160.
$$
These are the upper envelopes in the fourteen `IMPLICIT_AVERAGED_CERTIFICATE` records, with $B$ in the last position. Formula (2) gives **less than 221 ppb** over the entire sphere and clock. The same result holds if any knot uses an arbitrary smaller nonnegative multiple. In each case the R3208 motion is continuous into spatial $C^2$, has reach above $.330655>D_0/10$ and keeps the R3116 endpoint maps. This statement holds with either background as above.

The two independent gridded calculations, on $(347,163,.213)$ and on the level-two grid with three shifts at phase $.451$, both report the following maxima over all fifteen intervals. The first numerical column keeps each of the twenty Bernstein controls. The second uses the two exact graph differentials at the five time fractions of R3188, before averaging the height and projecting the label. Both columns are rounded up in ppb.

Multiplier on the accepted words | Controls | Physical samples
---:|---:|---:
0 | 1.492808 | —
.25 | 1.484356 | 1.484356
.50 | 1.475906 | 1.475906
.75 | 1.467460 | 1.467460
1 | 1.459017 | 1.459017

These grid figures quantify the effect of attenuation. The smaller prices require a spatial enclosure to give corresponding estimates for the R3208 motion.

Artifact 16668150278 contains `actual-average-geometry.json` with SHA-256 `a1344784446b49934771667d1a9a539f6ba0bdef8b3715b011a5e164811d8176` and `actual-average-replay.json` with SHA-256 `0e0eb6d8ccc2ef2bd7d9ae6344288f7ccad6a7d3daea95c2a153943a9aa8dca0`.

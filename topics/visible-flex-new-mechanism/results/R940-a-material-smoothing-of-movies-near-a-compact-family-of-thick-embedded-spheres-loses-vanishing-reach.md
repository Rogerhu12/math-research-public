# Smoothing a near movie on the fixed material sphere

Let \(\mathcal K\) be compact in \(C^1(S^2,\mathbb R^3)\), consisting of embeddings with reach at least \(R>0\). Assume a common material \(C^{1,1}\) bound and a common positive lower singular value in the fixed round material metric. Let \(Y_j(t)\) be movies continuous into \(C^1\) such that
\[
 \delta_j=\sup_{0\le t\le1}\inf_{X\in\mathcal K}\|Y_j(t)-X\|_{C^1}\longrightarrow0.
\]
There exist single, time-independent smoothing operators \(M_{h_j}\) such that the actual maps \(M_{h_j}Y_j(t)\) are continuous into spatial \(C^\infty\), embedded throughout and have reach at least \(R-o(1)\) uniformly in time. The material first derivatives and the positions change by \(o(1)\). The same operators commute with all prescribed coordinate reflections. No continuous selection from the pointwise infimum is needed.

## Uniform curvature and both orders of the chord test

For example take a nonnegative smooth unit-mass kernel on \(\mathrm{SO}(3)\) supported on rotations of angle at most \(h\), formed in exponential coordinates by a radial mollifier. Put \(M_hX(p)=\int X(Ap)\chi_h(A)\,dA\). Conjugation invariance gives reflection equivariance as well. Choose \(h\downarrow0\) with \(\delta_j/h\to0\). For each time take \(X\in\mathcal K\) with \(C^1\) error at most \(2\delta_j\), using an exact member if \(\delta_j=0\). Uniformly,
\[
 \|M_hY-X\|_{C^1}\le C(\delta_j+h),\qquad
 \|\nabla^2 M_h(Y-X)\|_\infty\le C\delta_j/h.
\]
The second inequality follows by transferring one derivative to the smooth kernel in rotation coordinates; its differentiated \(L^1\) norm is \(O(h^{-1})\). The round connection is preserved by each rotation, so the covariant Hessian of \(M_hX\) is the weighted average of the transported Hessians of \(X\). These Hessians are uniformly bounded. Their components in the true normals of \(X(Ap)\) obey the shape bound \(1/R\) almost everywhere. Indeed the Federer inequality at a twice-differentiable point gives \(|N\cdot\nabla^2 X(v,v)|\le |dX(v)|^2/R\). The normals of \(M_hY(p)\) and \(X(Ap)\) differ by \(O(h+\delta_j)\). The weighted average of \(|dX_{Ap}(Av)|^2\) differs from \(|d(M_hY)_p v|^2\) by \(O(h+\delta_j)|v|^2\). Hence the maximum absolute principal curvature of each smoothed map is at most
\[
 R^{-1}+C(h+\delta_j/h).
\]
All material second derivatives remain uniformly bounded. In particular the smoothed maps are uniformly regular.

For two labels of round distance \(\ell\) sufficiently small, use the material geodesic joining them. The ambient tangent velocity varies by \(O(\ell)\) and the surface normal by \(O(\ell)\). Twice integrating the covariant second derivative, first measured against the normal of its moving point and then against the initial normal, gives
\[
 2|N_p\cdot (Z(q)-Z(p))|
 \le (R^{-1}+C(h+\delta_j/h+\ell))|Z(q)-Z(p)|^2,\quad Z=M_hY .
\]
Here the uniform lower singular value and the second derivative bound give \(|Z(q)-Z(p)|\ge c\ell\) and allow the initial squared tangent speed times \(\ell^2\) to be replaced by the squared chord with relative error \(O(\ell)\). For material distance at least \(\ell_0\), uniform injectivity of the compact \(C^1\) family gives \(|X(q)-X(p)|\ge c\ell_0\) for all small \(\ell_0\). This follows from the same local bound and compactness on pairs separated by a fixed material distance. Compare the Federer inequalities at the old and new feet. Their numerators and squared chords differ by at most \(C(h+\delta_j)\). Taking \(\ell_0\to0\) with \((h+\delta_j)/\ell_0^2\to0\) bounds the additional error on all such pairs by \(o(1)\) after normalization. It also excludes a coincident chord. The compact regular injective maps are embeddings. The two-point criterion proves the stated reach. For example one may use \(h=\sqrt{\delta_j}\) when \(\delta_j>0\), and \(\ell_0=(h+\delta_j)^{1/3}\).

## What connectedness supplies

Suppose each map of \(\mathcal K\) induces the same smooth positive metric \(g\), and \(\mathcal K\) is connected. Given specified \(X_a,X_b\in\mathcal K\) and any \(\delta>0\), a finite chain in \(\mathcal K\) from \(X_a\) to \(X_b\) has successive \(C^1\) distances below \(\delta\). Indeed chain-accessibility classes are open and partition the connected set. Interpolate successive maps on successive time intervals. The interpolated movie satisfies the displayed hypothesis with \(\delta_j\le\delta\). Its smoothed version has relative metric error \(o(1)\) against the **same** \(g\), full reach at least \(R-o(1)\), and positions of its endpoint maps converge uniformly to \(X_a,X_b\). Initial diameter, marked rigid-alignment distance and unmarked rigid-alignment Hausdorff distance are continuous for this convergence. With strict margins for \(R>D_0/10\) and the two endpoint displacements there are therefore continuous spatially smooth movies for every prescribed positive error, with all these geometric inequalities. Mirror actions on the original maps carry through the construction. A chosen smooth endpoint can be kept exactly by admitting an additional short time interpolation to its smoothed version; its curvature and both-order chord bounds follow by the same estimates or by \(C^2\) continuity at that fixed smooth endpoint.

This implication is conditional on an actual compact connected set of isometric embeddings. Isolated embeddings at arbitrarily many distinct times do not supply one. The finite chains can depend on the requested error and may acquire more time intervals. Without additional control in time they do not supply an exact continuous motion or a fixed time parametrization that converges to such a motion. When applying the smoothing to controlled near-minimizers, all their limit snapshots, including those produced by time-dependent combinations of different controls, must belong to the admissible compact family.

## Explicit reach of an entire chord joining two exactly isometric embeddings

Let \(X,Y:(M,g)\to\mathbb R^3\) be \(C^2\) isometric embeddings of the same closed oriented surface, each of reach at least \(R\). After any chosen rigid alignments put
\[
 \delta=\|dX-dY\|_{g\to e,\infty},\quad c=\min(2/\pi,2R/\operatorname{diam}_g M).
\]
Suppose \(\delta<\min(1,2c)\). For \(Z=(1-s)X+sY\), \(a=s(1-s)\) and \(m=\min(s,1-s)\), the actual *whole* map has
\[
 G_Z=g-a(dY-dX)^T(dY-dX),\qquad
 \operatorname{reach}Z(M)\ \ge\
 \frac{R}{1+\displaystyle\frac{a}{(c-m\delta)^2}
                  \left(3\delta^2+\frac4{\sqrt3}\delta^{3/2}\right)} .
\]
The transpose product denotes the quadratic form on \(TM\). No second-derivative difference is required. For a finite fine chain with a common curvature and metric target this gives a quadratic metric cost and a reach cost of order \(\delta^{3/2}\) for every interpolation time, independently of the number of edges.

Take two distinct labels joined by a unit-speed minimizing \(g\)-geodesic of length \(\ell\), and let \(v=\ell\dot\gamma(0)\). For either input, a chord shorter than \(2R\) has intrinsic distance at most \(2R\arcsin(|\Delta X|/(2R))\) by the positive-reach chord-arc inequality. Longer chords are at least \(2R\ell/\operatorname{diam}_g M\). Thus both input chords are at least \(c\ell\), their difference has length at most \(\delta\ell\), and \(|\Delta Z|\ge(c-m\delta)\ell\). These inequalities already give injectivity. Put \(N_X,N_Y,N_Z\) for consistently oriented unit normals at the initial label and write
\[
 B_X=\Delta X-dX(v),\qquad B_Y=\Delta Y-dY(v).
\]
The acceleration of either physical geodesic is normal with norm at most \(1/R\), so \(|B_i|\le\ell^2/(2R)\). Also \(|B_Y-B_X|\le2\delta\ell\). The Gram identity gives immersion and shows that the area Jacobian \(J_Z\) in an orthonormal basis of \(g\) has \(1-a\delta^2\le J_Z\le1\).

To use the two original Federer bounds we need the error \(E=\sum w_i(N_Z-N_i)\cdot B_i\), where the two weights are \(1-s,s\). The initial linear velocities disappear since \(N_Z\cdot dZ(v)=N_i\cdot dX_i(v)=0\). Orthogonal projection to the initial tangent plane of each embedding gives
\[
 |N_Z-N_X|\le\sqrt2\,s\delta,\qquad |N_Z-N_Y|\le\sqrt2(1-s)\delta.
\]
Indeed its sine is at most \(s\delta\) or \((1-s)\delta\), respectively, and the oriented angle remains acute by continuation from the corresponding endpoint. For a point at geodesic parameter \(x\), the true normal differs from its initial value by at most \(x/R\). Therefore
\[
 |(N_Z-N_i)\cdot N_i(x)|\le \tfrac12|N_Z-N_i|^2+|N_Z-N_i|x/R .
\]
Integrating with weight \((\ell-x)/R\) against the normal acceleration gives
\[
 2R|E|/(a\ell^2)\le\delta^2+2\sqrt2\delta\ell/(3R)
\]
for \(0<s<1\).

There is a different bound for long chords. In a \(g\)-orthonormal basis, the cross product of the two tangent vectors of \(Z\) differs from \(\bar N=(1-s)N_X+sN_Y\) by minus \(a\) times the cross product of the two differential differences. This has norm at most \(a\delta^2\). Normalizing it to \(N_Z\) costs at most \(1-J_Z\le a\delta^2\). The covariance identity
\[
 E=(N_Z-\bar N)\cdot\bar B-a(N_Y-N_X)\cdot(B_Y-B_X)
\]
and \(|N_Y-N_X|\le\sqrt2\delta\) give
\[
 2R|E|/(a\ell^2)\le2\delta^2+4\sqrt2\delta^2R/\ell .
\]
Use the first estimate up to \(\ell=R\sqrt{6\delta}\) and the second beyond it. The weighted old squared chords equal the new squared chord plus \(a|\Delta Y-\Delta X|^2\). Its excess is at most \(a\delta^2\ell^2\). Hence the two ordered normal inequalities yield the displayed reach bound. At the endpoint times the original bound applies directly. When \(\delta=0\), the maps differ by a translation on the connected domain and the conclusion is exact.

The identity for the two endpoint Grams extends to arbitrary input maps by replacing \(g\) with their weighted mean. The stated \(\delta^{3/2}\) reach estimate uses the common Levi-Civita connection when expressing \(B_X,B_Y\) as integrated *normal* accelerations. Two measured small metric residuals alone do not verify that premise.

## A quadratic interpolation budget from physical position two-jets

For two arbitrary \(C^2\) embeddings \(X,Y\) of the same closed material surface with fixed smooth metric \(g\), suppose each has reach at least \(R\), and all singular values of their differentials relative to \(g\) belong to \([\alpha,\beta]\). Record
\[
 d=\|dY-dX\|,\quad b=\|\nabla_g^2(Y-X)\|,\quad
 H=\max(\|\nabla_g^2X\|,\|\nabla_g^2Y\|).
\]
Use uniform operator norms. Set \(c=\min(2\alpha/\pi,2R/\operatorname{diam}_g M)\), \(\ell_*=\alpha-d/2\), and \(K_N=\ell_*^{-2}+6\beta^2\ell_*^{-4}\). Assume \(d<\alpha\) and \(c>m d\). With \(a,m,Z\) as above one has
\[
 \frac1{\operatorname{reach} Z(M)}
 \le \frac1R+
 \frac{a}{(c-md)^2}\left(\frac{d^2}R+K_N H d^2+\frac{\sqrt2}{\alpha}db\right).
\]
It is enough to bound the endpoint jets and their differences on space. If both differences are \(O(\Delta t)\), the loss is \(O(\Delta t^2)\) throughout the entire new chord. Its exact Gram matrix is \((1-s)G_X+sG_Y-a(dY-dX)^T(dY-dX)\).

For the proof, take the same \(g\)-geodesic as above. The two remainders \(B_i\) have norm at most \(H\ell^2/2\) and their difference at most \(b\ell^2/2\), by covariant integration of the two actual material jets. The old chord-arc bound and the lower stretch \(\alpha\) give the secant constant \(c\) even though the old induced metrics may differ. The two foot normals differ by at most \(\sqrt2 d/\alpha\), using tangent projection and continuation without rank loss. To compare the averaged unit normals with the unit normal of the averaged tangent map, write \(V(s)\) for the cross product of its columns in a \(g\)-orthonormal frame. The least singular value of that map is at least \(\ell_*\), by comparison with the nearer endpoint. Consequently
\[
 |V|\ge\ell_*^2,\quad |V'|\le2\beta d,\quad |V''|\le2d^2 .
\]
For \(N=V/|V|\) and tangent projection \(\Pi\), \(N''=\Pi V''/|V|-2(N\cdot V')N'/|V|-|N'|^2N\). This gives \(|N''|\le2K_N d^2\) and hence \(|N(s)-\bar N|\le aK_Nd^2\). Insert these bounds into the same covariance identity for \(E\), add the exact old chord variance, and divide by \(|\Delta Z|^2\ge(c-md)^2\ell^2\). This proves the two ordered ball inequalities. The companion bound in the previous section uses exact isometry and requires no \(b\).

## Applying the chord price to two distinct physical movies

The [degree-eighteen T18 motion](R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md) and the [joint-time cubic JT54 motion](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md) were evaluated at the 649 physical clocks used in the latter report. The proposed new motion joins successive positions by straight chords in material Cartesian coordinates. Quarter-turn reversal reduces its 648 time intervals to 324. For each adjacent pair the computation evaluated the first derivatives, round covariant Hessians and both jet differences on the same material sphere, including regular polar limits.

| Actual controls | Spatial rule per radial interval and quadrant | Largest first derivative difference | Largest covariant Hessian difference | Largest one-quarter squared first difference | Smallest radius supplied by the chord price |
|---|---|---:|---:|---:|---:|
| T18 | 4 radial, 120 angular | .01176193 | .551517 | .000034586 | .00732717 |
| T18 | 7 radial, 240 angular | .01176164 | .551820 | .000034585 | .00729026 |
| JT54 | 4 radial, 120 angular | .01175626 | .552386 | .000034553 | .00733443 |
| JT54 | 7 radial, 240 angular | .01175593 | .552713 | .000034551 | .00729756 |

The inherited-radius column evaluates the sufficient inequality above assuming radius .298832 at the endpoints of each chord. It is a finite material evaluation of that inequality. The finer T18 rule finds singular values from .4874604 to 3.384224 and a largest round Hessian norm of 102.7722. These values account for the large discrepancy between the small registered one-quarter Gram decrement and the weak radius estimate. This particular sufficient test does not establish the required .2988-radius geometry for either chord replacement. T18's existing continuous certificate concerns its original degree-eighteen positions. The physical two-jet price used the coefficients and evaluated actual world positions of both movies separately. [Run 48985796558](https://github.com/Rogerhu12/math-research-public/actions/runs/48985796558), job 150668843224, artifact 16623757082, SHA-256 d661daaa8b08919e1288539eccfd272109200d3853b23d4159f4eab57d19f710.

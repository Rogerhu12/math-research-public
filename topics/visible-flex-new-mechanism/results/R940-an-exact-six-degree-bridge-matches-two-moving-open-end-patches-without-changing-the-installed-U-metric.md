# An exact six-degree bridge matches two moving open end patches with no change of the installed U metric

**Proved.** Fix the [actual initial U sphere, its own metric and its all-phase moving pieces](R940-a-closed-thick-initial-U-sphere-carries-exact-moving-exterior-collars-on-all-four-sides-of-both-unchanged-disks.md). Inside one of the regular negative segments of a weighted pulse, one can retain the full incoming side and move an outgoing tongue by **any sufficiently small continuous path of rigid motions** equal to identity at the initial phase. A positive-width exact strip connects the two at the *same installed metric*. The outlet agrees with the requested placements on whole open subsets, including at both corners of its end cross-section. More generally the two ends can be supplied by arbitrary sufficiently close local isometries of the installed metric, continuous in phase in sufficiently many spatial derivatives. There is no phase derivative requirement.

The distinction from [station control](R940-one-common-smooth-metric-exactly-controls-finite-moving-frames-and-curvature-jets-over-the-entire-phase-interval.md) is essential: here even the original material metric is fixed throughout. One gives up the adjacent material along two long sides. We specify what remains on the U sphere at the end of the proof.

## A framed curve with fixed geodesic curvature

Here is the local construction. Let $x$ be unit arclength along an interior material line $y=0$ with oriented unit tangent $T$ and surface conormal $D$; $n=T\times D$. Assume a smooth metric of strictly negative curvature on the rectangle, and a compact continuous family of smooth base isometries, with the normal curvature $h$ of this line bounded away from zero. Coordinate fields transverse to the line need not be orthogonal or of unit speed. The line's geodesic curvature $k$ is fixed by the metric. The center position $C$ and frame satisfy
$$
 C'=T,\qquad T'=kD+hn,\qquad D'=-kT+jn,\qquad n'=-hT-jD ,
$$
where $j$ is the mixed second form on the oriented orthonormal pair. The functions $h,j$ are free curve controls. Keep both equal to the incoming and outgoing values on end intervals. For two perturbed end isometries, interpolate their control *differences from the base* to zero by fixed cutoffs within these intervals. Start with the given incoming position and frame. We need to attain the specified outgoing position and frame, using further changes supported strictly inside a fixed nonempty middle interval.

The endpoint derivative with respect to $(h,j)$ has rank six. Identify an infinitesimal Euclidean motion with $(v,\omega)$ acting by $p\mapsto v+\omega\times p$. Varying either control at $x$ rotates the remaining curve about the line through $C(x)$ with axial vector $a=-D(x)$ or $a=T(x)$, respectively. More precisely the variation is the integral of
$$
 (C(x)\times a,a)
$$
against the control increment. This follows by differentiating the frame ODE: immediately after an infinitesimal rotation the position increment at the rotation center is zero and the subsequent ODE is equivariant under that rigid motion. A constant covector $(f,m)$ annihilating both families of columns throughout the middle interval would satisfy
$$
 m+f\times C(x)=\rho(x)n(x)
$$
since it is orthogonal to $T,D$. Differentiate and take the scalar product with $T$. The left side is zero, the right side $-\rho h$. Thus $\rho=0$, whence $f\times T=0$ on the interval. The tangent is not constant, as $|T'|\ge |h|>0$. It follows that $f=m=0$.

For a common choice valid over the whole compact family let $B(x)$ have these two six-component columns on the base at that phase, and let $\chi$ be a fixed nonnegative smooth bump supported in the middle interval and positive on a subinterval. Use the additive controls
$$
 \binom{\Delta h}{\Delta j}=\chi B^T\left(\int\chi B B^T\,dx\right)^{-1}u,\qquad u\in\mathbb R^6 .
$$
The matrix is positive definite with a uniform positive minimum eigenvalue by the preceding proof and compactness. The derivative in left-acting spatial motion coordinates is identity. Apply the ordinary inverse function theorem, or contract with the identity linear inverse on a common sufficiently small ball. This gives small $u$ continuous in all parameters and zero when the end data are unperturbed. The full curve and frame now agree throughout the terminal interval by backwards ODE uniqueness. The uniform lower bound for $|h|$ persists.

## Expansion to a genuine two-dimensional overlap at both ends

Write $g_{ij}$ for the fixed metric in $(x,y)$ and $b_{ij}$ for the second form. On the centerline the first two data in coordinate components are
$$
 L=b_{xx}=h,\qquad M=b_{xy}=g_{xy}h+\sqrt{\det g}\,j ,
$$
choosing $D$ in the direction of the part of $\partial_y$ perpendicular to $\partial_x$. Set $B_*=K\det g<0$. The Gauss equation determines $N=b_{yy}=(M^2+B_*)/L$. The two Codazzi equations are
$$
 \partial_y\binom{L}{M}
 =
 \begin{pmatrix}
  0&1\\
 -N/L&2M/L
 \end{pmatrix}\partial_x\binom{L}{M}
 +G(x,y,L,M)
$$
with smooth $G$: explicitly its first entry is $\Gamma^p_{yx}b_{px}-\Gamma^p_{xx}b_{yp}$ and its second is $\Gamma^p_{yy}b_{xp}-\Gamma^p_{xy}b_{yp}+\partial_x B_*/L$, summing $p=x,y$. These expressions follow by expanding $\nabla_y b_{xx}=\nabla_x b_{yx}$ and $\nabla_y b_{xy}=\nabla_x b_{yy}$. The eigenvalues $(M\pm\sqrt{-B_*})/L$ are real distinct and uniformly separated.

For completeness, the following local hyperbolic argument only needs finite spatial regularity. Use input end data close through, for instance, eight derivatives of position and a smooth fixed metric. Enlarge the integration interval slightly in the two unmodified end charts. Extend the coefficient fields and line data to periodic auxiliary $x$ coordinates, preserving the bounds: for the smooth functions $B_*<0$ and $L$ of fixed sign interpolate to constants of the same sign beyond the interval, and extend the remaining coefficient functions by cutoffs. One may equivalently extend $G$ as a function of its arguments; no geometric property is used outside the original chart. Freeze the two unknowns at the previous iterate in the principal matrix and source, use the prescribed data at $y=0$ each time, and solve by diagonal scalar transport with lower-order coupling. Start the iteration with the line data constant in $y$.

Here are the estimates giving a common two-sided width. For the linear equation $v_y=A(u)v_x+G(u)$ use the symmetrizer $S=T^T T$ from a smooth matrix of left eigenvectors $T$. On the indicated compact ranges $S$ is uniformly positive and $SA$ symmetric. If the iterate $u$ has bounded $H^4_x$ and $\partial_yu$ bounded in $H^3_x$, the sum of the energies $\int (\partial_x^l v)^TS(\partial_x^l v)$ for $0\le l\le4$ has derivative bounded in absolute value by a constant times one plus the sum itself. Indeed the top derivative integrates by parts against the symmetric matrix, leaving $(SA)_x$; $S_y$ is bounded, and the commutators have terms $\partial_x^i A\,\partial_x^{l+1-i}v$ with $i\ge1$. Through $i=3$ the first factor is bounded by the one-dimensional Sobolev estimate, and for $i=4$ the second is bounded and the first square integrable. The same product bound applies to the source.

Choose a bound larger than the initial energy bound converted to $H^4$ using the uniform ellipticity constants. The equation bounds $\partial_y v$ in $H^3$ in terms of this bound. Short time then keeps the values in the compact ranges and preserves the chosen bounds by the energy inequality. Consecutive differences have zero initial values and additional source of $L^2$ norm at most a constant times the previous $L^2$ difference, since $v_x$ is uniformly bounded. The same estimate of order zero contracts in the supremum in time of the $L^2$ norm on a shorter fixed interval. Interpolation gives convergence in $C_y H^3_x$, and the equation gives convergence of time derivatives in $C_y H^2_x$. This is more than needed for a classical solution. The argument works with $-y$ as time too. It gives continuous dependence in these lower norms by the difference inequality with nonzero initial data and interpolation. For smooth data, differentiated equations and the same energy argument propagate higher regularity on this strip, but that is unnecessary for the $C^2$ assertion.

The order-zero uniqueness argument works on shrinking intervals with boundary speed exceeding the two absolute speeds: the boundary terms are nonpositive by the symmetrizer, since the eigenvalues give the bounds of the flux relative to the energy. Thus on a positive width the solution coincides with the supplied solutions on smaller **open end rectangles**. Width is chosen once for the two ends, the compact phase range and a neighborhood of the data. The arbitrary auxiliary extensions have no effect. Restrict to a simply connected rectangle inside this domain. The Gauss and Codazzi equations give a flat orthonormal frame system: integrate the Gauss–Weingarten equations with the incoming pose, then integrate the tangent vectors, whose mixed derivatives agree by symmetry of Christoffel symbols and second form. Path independence follows from zero curvature (or differentiation of the two successive coordinate integrations). Along the centerline the recovered data solve exactly the prescribed framed curve ODE. The maps therefore agree with both specified end isometries including their rigid placements by uniqueness of frame integration there. Dependence is continuous in $C^2$, and at the original data this recovers the original immersion everywhere.

## Literal placement on the U sphere

In the [weighted transfer](R940-an-exact-weighted-transfer-carries-the-whole-clipped-rim-to-a-flat-material-exit-with-nonparallel-rulings.md) choose a compact regular transverse interval with $ad\ne0$ and a compact interior longitudinal interval around $s=\delta/2$ with $f''<0$. Take $x=s$ along a fixed $w=w_0$ and $y=w-w_0$. Here $g_{ss}=1$, $g_{sw}=0$, $K=\eta p f''/r<0$. With the unit entries of that proof, $N_{\rm unit}$ stays nonzero and $M_{\rm unit}=O(\delta)$. Hence $L=(K+M_{\rm unit}^2)/N_{\rm unit}$ is bounded away from zero for sufficiently small fixed $\delta$, uniformly on the chosen compact middle portion with fixed $\eta$. These are actual open strips outside the old full disk. Use the incoming end unchanged. Prescribe the original outgoing field composed in space with a small rigid motion depending continuously on $\lambda$, identity at $\lambda=1$. Apply the proof above, then carry the entire old field beyond the outgoing overlap on the tongue by that same motion. No part of this construction changes $g$.

More precisely one may keep the complete disk with a thinner full exterior collar ending inside the incoming overlap of the chosen piece, and retain a narrower tongue through the bridge to the old flat outlet. The two longitudinal sides of the tongue beyond the thinner collar are now free. Cut the neighboring collar edge back inside the unchanged region, leaving a positive gap on each side of the tongue beyond the overlap. The compact retained material, with both end overlaps, lies in the old charts. Several pairwise separated tongues can be used simultaneously, prescribing their poses independently. At the initial phase even the removed material still has the original closed immersion and metric. For the moving pieces, choose the original construction with a strict ball margin above $.975$ as allowed there. Small changes in the present regular charts preserve the ordered inequalities at $.975$ by compactness away from the diagonal and the local curvature bound near it; the overlaps give common charts even at the two inner corners. The original cylinder, disks and their witnesses do not move relative to the original prescription. The initial diameter and reach are those of the original closed sphere.

This construction matches whole open sets at a frozen metric for a continuum of phases. It does **not** give independently prescribable motions of two full circles on opposite sides of a negative annulus. In this proof the width is transverse to the curve joining the two ends, and its long sides remain free. Filling those sides and the rest of the complementary material with the same metric is still required.

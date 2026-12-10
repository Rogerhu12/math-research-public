# A winding test rather than just the convex hull of a mouth

In the [joint-field notation](R940-the-six-simultaneous-angular-and-translational-coordinates-of-an-infinitesimal-bending-share-one-boundary-convex-combination.md), take the standard vertical mirrors and angular velocity of the intrinsic rotation. On the actual mouth consider the closed planar curve
$$
 L(\phi)=(\omega_3(\phi),\, t_3(\phi)),\qquad
 t_3=X_{\phi,3}-(\omega\times X)_3 .
$$
Traverse it in increasing material angle. Suppose the positive disk has the two mirror correspondences, pole on the axis with normal north and **positive horizontal support**
$$
 X_1N_1+X_2N_2>0
$$
away from the pole in the interior. For instance this holds for a supported convex cap with the usual mirror action and a single Gauss sheet: reflecting the point across each vertical plane gives $X_iN_i\ge0$, strict for $X_i\ne0$ by strict contact. An interior point on the axis must be the pole by injectivity and half-turn symmetry.

* Every complementary point has **nonnegative** winding. On the full mouth it is even. Off the curve the pole value $(1,0)$ requires winding at least two.
* A stronger test uses just the actual material quarter, closing the arc by a straight segment on the first coordinate axis to its starting point. Its winding at every point off that closed path must be nonnegative. In particular one cannot cancel a negatively oriented lobe by its reflected copy on an adjacent quarter.

## Sign and nonvanishing

Use the orientation of $T=X_\phi/C$ followed by the inward meridian $V$; $T\times V=N$. In particular positive boundary traversal follows $T$. Write $d\omega=D\,dX$ on the tangent plane. By the same symmetric trace-free reduction as in the joint-field proof, $\det D\le0$, with equality only if $D=0$, almost everywhere. Since $dt=X\times d\omega$, the oriented Jacobian of the interior map $F=(\omega_3,t_3)$ relative to positive area on the disk is
$$
 J_F=\det D\, N\cdot[e_3\times(e_3\times X)]
     =-(X_1N_1+X_2N_2)\det D\ge0 .
$$
It vanishes only where $dF=0$ up to a null set. This formula is a pointwise condition, not just one nonnegative total signed area.

For completeness, on any ball disjoint from $F(\partial D)$ test with a nonnegative smooth density $\psi$ compactly supported in that ball and of integral one. Then
$$
 \operatorname{wind}(F|_{\partial D},p)=\int_D \psi(F)J_F\,dA
$$
for any $p$ in the ball. Indeed restrict to a slightly smaller smooth domain: by continuity the omitted collar avoids the support and the two boundary images are homotopic there. Smooth approximation on this compact interior converges uniformly and in $W^{1,2}$, hence in $L^1$ for the determinants. Apply the smooth planar degree formula and pass to the limit. Equivalently integrate the pullback of a smooth primitive of $\psi\,dx\wedge dy$ and use the ordinary winding integral. This argument needs no derivative on the actual rim.

If the pole value avoids the boundary, choose such a ball around it and $\psi$ positive on a smaller open ball. Winding zero would force $dF=0$ almost everywhere in its inverse image. Thus $F$ is constant on the component through the pole. By continuity that component would be closed in the disk, impossible since the rim avoids the ball. The half-turn acts by the same spatial rotation on both fields, so the full rim traces two identical planar loops. The positive winding must therefore be at least two.

On a vertical mirror, $X_\phi$ is perpendicular to the mirror, while $\omega$ and $X$ lie in it. Hence $t_3=0$. The oriented boundary of a quarter maps to the mouth arc followed by a path on the horizontal line in the target. Off this line it can be replaced by the straight closing segment without changing winding. The sign extends to any further points of the line away from the resulting path by local constancy. Apply the same degree argument on the quarter. This supplies a boundary-only test even when the actual meridional images have not yet been solved.

## A second computable quarter, with opposite sign

Let $h$ be the minimum rim height. Suppose the disk is strictly above $h$ in its interior and supports strictly there against the rim. The first property follows for a single Gauss sheet containing north but not south, since the interior north point is a strict local maximum of height. By half-turn symmetry $P=h e_3$ is in the convex hull of the rim. Consider
$$
  G=(t_y-h\omega_x,-t_x-h\omega_y).
$$
Its two derivative test vectors are $e_y\times (X-P)$ and $-e_x\times(X-P)$. Their cross product is $(X_3-h)(X-P)$, with **positive** normal component. Hence $J_G\le0$. Along the positive $x$ mirror the second coordinate vanishes; along the positive $y$ mirror the first vanishes. They meet at zero at the pole. Close the oriented quarter-mouth image by the two straight axis legs through zero. Every winding of this second polygonal closure away from the closed path must be **nonpositive**, by the same argument. These statements apply to the exact traces. For finite traces a point for a sign failure must clear the full interpolation and input uncertainty before yielding a proof.

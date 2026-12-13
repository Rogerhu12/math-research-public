# A circular meridian on an open constant positive block forces unit angular development even in thick limits

**Proved.** Suppose an injective $C^2$ isometric immersion on a full open angular annulus has metric
$$
               g=ds^2+R(s)^2d\theta^2,\qquad
               -R''/R=K>0\ \text{constant},\qquad
               R>0,\quad\theta\bmod 2\pi .
$$
If **one nonempty open piece of one radial line** $\theta=\theta_0$ has image in a Euclidean circle, then
$$
                             R'^2+KR^2=1.                                   \tag{1}
$$
If this happens for radial lines separated by $\pi/2$, the annulus lies on a round sphere. The circular pieces may have different radial intervals.

The same necessary condition holds for limits of $C^2$ embedded closed surfaces of uniformly positive reach. It suffices that the annulus is fixed in material labels, the induced metrics tend to $g$ uniformly on compact subannuli and the specified arc positions tend uniformly on compact subarcs to the circular data in a common rigid frame. In the two-line case the limiting annular immersion is spherical.

In particular this excludes continuing the [two Jacobi mirrors](R940-a-single-positive-jacobi-profile-pays-both-planar-mirrors-the-codazzi-moment-and-the-six-coordinate-hull.md) around the whole angle while keeping even one exact circular segment inside the 22nd constant block. At its midpoint the [enclosed bounds](R940-an-exact-positive-angular-band-at-thirty-three-percent-with-both-axial-rate-pairs-of-the-common-Jacobi-profile.md) give $R'^2+KR^2<.02$, using $\theta=\sigma u$ and $R=J/\sigma$. This persists when modifying other blocks with sufficiently small effect on the midpoint data and retaining a constant positive open neighborhood there. The original local mirror result does not claim such an angular continuation. [Matching arbitrary finite jets](R940-prescribing-both-mirror-jets-to-any-finite-order-in-an-exact-thirty-three-percent-positive-annulus.md) on a sufficiently thin exact annulus is consistent with this obstruction. The limit statement requires a fixed positive width and a nondegenerating circular piece. It gives no numerical tolerance at finite strain.

## 1. Local comparison

Put $\kappa=\sqrt K$ and translate $\theta$ so that the circular radial piece lies at zero. Use local Fermi coordinates $(v,u)$ about this line, with $u$ arclength along it, so
$$
                  g=dv^2+P(v)^2du^2,\qquad P=\cos(\kappa v).
$$
These coordinates also follow from the explicit development below. Orient the normal $N$ so $dN$ is positive definite. Denote its entries in transverse and longitudinal order by $k,m,n$. Along the line the unit tangent has derivative $-nN$, since the curve is geodesic. If the radius is $1/a$, positivity gives $n=a$ and the circle normal gives $m=0$.

The local surface of revolution
$$
     Z(v,u)=(r(v)\cos(au),r(v)\sin(au),z(v)),\qquad
     r=P/a,\quad z'=\sqrt{1-r'^2},\qquad z(0)=0
$$
has precisely these data near the line with its positive choice of $dN$. Indeed its longitudinal rate is $n=z'/r$, and $k=K/n$, $m=0$. In particular
$$
            n^2=K+\frac{a^2-K}{\cos^2(\kappa v)}.                           \tag{2}
$$

The immersion must agree with this comparison after a rigid motion. Here are details of the regularity and uniqueness used in this step. On a small rectangle take the potentials from the [positive circular orbit argument](R940-one-round-orbit-or-a-round-positive-subarc-forces-the-entire-circle-action-to-be-rigid.md),
$$
           \Phi_v=P k,\qquad \Phi_u=P^2m,\qquad
           F(v,\Phi_v,\Phi_u)=P n,\qquad
           F(v,h,j)=\frac{P^2 K+j^2/P^2}{h}.
$$
The first two equations are compatible by weak Codazzi. The potential difference $w$ satisfies
$$
       {\rm div}(A\nabla w)=-(P'/P)w_v,\qquad
       A=\operatorname{average}
           \begin{pmatrix}-F_h&-F_j\\0&P^{-2}\end{pmatrix}
$$
where the average is along the straight segment between the two gradients. Before averaging the symmetric part has determinant $K/h^2$ and positive diagonal. All coefficients are bounded and ellipticity is uniform on compact subrectangles. The potentials agree up to a constant along the open piece, and the normal flux difference is zero there since the longitudinal rates agree. Subtract that constant and extend the difference from one side by zero across the line in a smaller rectangle. The resulting function solves the weak equation since the continuous flux has zero normal trace there, as is also seen by a cutoff shrinking to the line.

By Giovanni Alessandrini, [*Strong unique continuation for general elliptic equations in 2D*](https://arxiv.org/pdf/1004.4527), 2012, Theorem 1.1, this extended solution is zero on the rectangle. In this application the bounded matrix and bounded drift satisfy the hypotheses, including uniform positivity for the inverse matrix by boundedness and ellipticity. Apply the same argument on the other side. Thus $k,m,n$ agree and the frames and positions agree after one alignment by their first-order equations. The same uniqueness on overlapping rectangles continues the agreement along paths where the comparison is a regular immersion with positive $dN$. For continuation from an open set one can take arbitrary small Fermi rectangles with $P>0$ and use the same equation directly.

## 2. Development and angular period

Write $\lambda=\sqrt{R'^2+KR^2}>0$, a constant. On the universal angular cover, for $t=\kappa s+c$ with $0<t<\pi$ we have
$$
          R=(\lambda/\kappa)\sin t,\qquad
          y=(\cos t,\sin t\cos(\lambda\theta),\sin t\sin(\lambda\theta)).
$$
Then $|dy|^2=K g$. At the line $\theta=0$ use
$$
             \kappa v=\arcsin y_3,\qquad
             \kappa u=\arg(y_1+i y_2)
$$
with $u=t/\kappa$ initially. If $a=\kappa$, the comparison is the round developing map $y/\kappa$ up to alignment, regular everywhere even where these Fermi coordinates fail. Agreement continues on the whole cover. Periodicity and injectivity force $\lambda=1$.

If $a<\kappa$, a first point where $|y_3|=a/\kappa$ along a path from the line is impossible. Approaching it, (2) gives $n\to0$ and $k\to+\infty$, contradicting bounded curvature in a compact neighborhood of the point. If $a>\kappa$, a first point with $|y_3|=1$ is likewise impossible by $n\to+\infty$. The continuation in Section 1 applies up to any earlier point by choosing a continuous argument along the path. Consequently the annulus avoids $t=\pi/2$, since at this latitude $|y_3|$ attains one on the angular cover. Now $y_1$ has one strict sign and the argument can be taken on that fixed half-plane throughout.

The comparison height $z(v)$ is strictly increasing. Periodicity of the immersion forces $y_3$ to be $2\pi$-periodic in $\theta$, so $\lambda$ is a positive integer. If $\lambda\ge2$, the angle shift $2\pi/\lambda$ restores $y$ and the chosen single-valued argument, hence $Z$. This contradicts injectivity. We have proved (1) also in this case. At $\theta=\pi/2$, $u$ is now constant and $v$ varies along the radial line. Its spatial curvature equals $K/n(v)$, nonconstant on every open interval by (2). A second perpendicular circular piece therefore forces the round case.

## 3. Why zeroth-order metric convergence suffices with reach

Let the uniform lower reach be $\rho>0$. Restrict first to compact coordinate patches inside the annulus. After fixing a position, uniform convergence of the metrics gives local Lipschitz bounds on the embeddings. Take a locally uniform subsequential limit $X$ by compact exhaustion. For nearby material points the full intrinsic distances $d_i$ converge to the local $g$-distance $d$. Indeed one can use a smaller patch so short paths cannot leave the surrounding coordinate neighborhood by the common metric lower bounds. On the closed surfaces for $d_i<\pi\rho$ we have
$$
    2\rho\sin(d_i/(2\rho))\le |X_i(p)-X_i(q)|\le d_i .
$$
The lower inequality follows by integrating the tangent of a minimizing unit-speed geodesic against its middle tangent, since its curvature is bounded by $1/\rho$ by reach. These inequalities pass to the limit.

The limit is injective. Otherwise join two images approaching the same point by the straight segment between them. For large $i$ this segment lies inside the reach tube and projects continuously to the surface, giving a material path between the labels whose entire image approaches the same point. It must cross a small fixed local $g$-distance circle about the first label. The lower chord bound there is uniformly positive, a contradiction.

On each short unit-speed $g$-geodesic write $X_-,X_0,X_+$ for the values at parameters $-h,0,h$. The upper length bounds on the two halves and lower bound on the full chord give
$$
             |X_-+X_+-2X_0|^2\le
                  4h^2-4\rho^2\sin^2(h/\rho)=O(h^4).
$$
The endpoints differ by $O(h^2)$ in coordinates from their tangent-line approximations. Local Lipschitz bounds give the same second-difference estimate of order $O(h^2)$ in norm on coordinate lines and diagonal lines. Mollification on smaller patches and polarization then bound all weak second derivatives in $L^\infty$. Thus $X$ is locally $C^{1,1}$, and the infinitesimal chord bounds show $dX^{\mathsf T}dX=g$.

For clarity, the positive curvature upgrades this limit to $C^2$. On any small patch the tangent frame and normal are Lipschitz. The Gauss equation holds almost everywhere by commuting weak derivatives of this frame. More explicitly, with the orthogonal frame $U$ and $A_i=U^{\mathsf T}\partial_i U$, one has $\partial_i A_j-\partial_j A_i=[A_j,A_i]$ in distributions by the product rule, or by first mollifying the frame and passing to the limit in the products of its first derivatives. The tangential connection is the smooth metric connection, so its curvature equals the determinant of the normal derivative in the orthonormal plane. Hence a local graph $u$ over a tangent plane has
$$
                        \det D^2u=K(1+|Du|^2)^2
$$
almost everywhere. The graph is $W^{2,\infty}$ with positive locally Lipschitz right-hand side. By Marta Lewicka, L. Mahadevan and Mohammad Reza Pakzad, [*The Monge–Ampère constraint: Matching of isometries, density and regularity, and elastic theories of shallow shells*](https://ems.press/content/serial-article-files/16575?nt=1), 2017, Theorem 7.1, p. 59, it is locally $C^{2,\beta}$ for $0<\beta<1$. In the material coordinates the tangential components of the weak second derivatives of $X$ are given by the Christoffel symbols and $dX$, and the normal components are the graph second form pulled back by the $C^1$ coordinate change. Both are continuous. This yields a $C^2$ isometry in the original coordinates. Its prescribed circular positions are unchanged under the limit, so Sections 1 and 2 apply.

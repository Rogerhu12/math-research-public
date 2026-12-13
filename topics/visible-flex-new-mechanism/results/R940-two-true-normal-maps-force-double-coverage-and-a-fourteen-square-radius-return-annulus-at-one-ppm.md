# Two end-time normal maps force double coverage and more than fourteen square radii of return area at one ppm

Use the [opposite-clock sphere with both complete Airy ramps](R940-the-entire-elliptic-to-hyperbolic-transitions-on-both-sides-of-the-Airy-sphere-fit-the-macroscopic-hairpin.md), including its two marked hard disks and their existing oriented material attachment. The sufficiently small genuine preparations can be chosen so that **any** closed return on this marked sphere whose first and last metrics lie in \((1\pm10^{-6})g\) and whose two poses have reach at least \(R\) must have
\[
                         A_{\rm return}(0)>14 R^2 .
\]
This uses the real normals at the two material times, works with any common positive metric \(g\), and needs neither its derivatives nor any control of the curvature of intermediate poses. A different observation shows that every *exact* common-metric return must satisfy
\[
              \int_{\rm return}|\det(S_1-S_0)|\,dA>9.84 .
\]
Here \(S_i\) are the two shape operators in the same material tangent plane. Both estimates concern the free annulus itself.

## Opposite orientations of the two material clocks

At the limiting flat-disk hairpin the physical surface is a unit-speed plane bend times a straight line. Write \(\alpha(x)\in[-\pi/2,\pi/2]\) for its tangent turn in the longitudinal material coordinate \(x\). It is odd, increases through the middle, and takes its terminal values on the two straight vertical legs. Its turning half-width is \(\pi u/2\), with \(u=1.018\). The radius \(a=2.35\) exceeds \(\sqrt2\,\pi u/2\). Around the positively parameterized material circle \((a\cos\theta,a\sin\theta)\), the end-time longitudinal coordinates are \(a\cos\theta,-a\sin\theta\). Thus
\[
             (\alpha(a\cos\theta),\alpha(-a\sin\theta))
\]
traverses the boundary of \([-\pi/2,\pi/2]^2\) clockwise, with possible constant intervals at the corners. Indeed at least one coordinate has reached its leg, and the four axis stations give the four sides in cyclic order.

Let \(x\) now also denote the fixed unit world vector in the longitudinal horizontal direction. For consistently chosen normals \(N_0,N_1\), use the same two scalar observations on the whole material sphere:
\[
        F(p)=\big(\arcsin(N_0(p)\cdot x),\
                   \arcsin(N_1(p)\cdot x)\big).
\]
Each scalar observation is \(\pi/2\) minus the spherical distance to \(x\). It is 1-Lipschitz even where the arcsine derivative alone is singular. At the lower disk both coordinates agree with the signed tangent turns above up to simultaneous sign. Its induced boundary orientation is **decreasing** \(\theta\), since at its center the exterior normal is downward. The lower oriented boundary therefore has winding \(+1\) in the interior of the square.

On the upper disk the induced boundary angle \(\theta\) increases. The reference rim is the southern ellipsoid circle, with radial normal component \(n_\rho=M\cos(.155)/Q>.98\). The opposite clock rotates the upper reference by \(-\pi/2\) about the vertical. Consequently the upper boundary observation is
\[
   (\arcsin(n_\rho\cos\theta),\,\arcsin(n_\rho\sin\theta)).
\]
It winds positively about the interior \(\sin^2 v+\sin^2 w<n_\rho^2\) in the principal square. Both conclusions persist on compact subdomains of nonzero degree after the small smooth changes to the true hairpin, negative shoulder, and upper exact disk. Material coordinates on the short lower outer shoulder are identified by the radial angle; its boundary radius \(2.355\) also satisfies the strict leg condition. A simultaneous normal flip on the whole sphere negates both scalar observations and leaves the winding sign unchanged.

The oriented return has the negative sum of the two hard boundary windings. In particular pairs of observed normal angles in the inner region require at least two preimages in the annulus at almost every such pair. For an explicit margin, the square \([-1.569,1.569]^2\) has area \(9.847044\) and lies strictly inside the lower winding. In each quadrant of that square write \(s=|v|+|w|,\ b=|v|-|w|\). The following union lies strictly inside the upper winding:
\[
       s\le1.36,\qquad\hbox{or}\qquad
       1.36\le s\le1.50,\quad |b|\le.95 .
\]
On the first piece \(\sin^2v+\sin^2w\le\sin^2(1.36)<.98^2\). On the second, \(\sin^2v+\sin^2w=1-\cos s\cos b\le1-\cos(1.50)\cos(.95)<.98^2\). Their summed area over the four quadrants is \(2(1.36)^2+4(.95)(1.50-1.36)=4.2312\). The upper rim lies a positive distance inside the larger square. Its winding stays nonnegative away from a small neighborhood of that rim after perturbation. More directly, remove such a neighborhood before using the winding bounds on the larger square; its area tends to zero because the reference upper rim is a rectifiable Jordan curve. The area formula and degree now give
\[
                       \int_{\rm return}|dF_1\wedge dF_2|>14.04
\]
for sufficiently small actual preparations. Degrees here use the specified material gluing of the real carrier; independently reversing one abstract boundary attachment would require recomputing their relative sign.

In the true initial metric \(|dF_1|\le1/R\). The two Loewner bounds transfer the last-pose estimate to \(|dF_2|\le\sqrt{(1+e)/(1-e)}/R\). Integration gives the stated initial-area price for \(0\le e\le10^{-6}\). The same price holds using terminal area. A map that is merely Lipschitz suffices for the degree/area inequality, by smooth approximation away from the boundary observation and the Lipschitz area formula.

## The two-dimensional change of the shape operator

In any material completion take \(P(p)\in SO(3)\) to be the relative polar rotation of the tangent differential from time zero to time one, extended by mapping \(N_0\) to \(N_1\). Under exact metric equality this is the oriented isometry between the two complete material frames. Use fixed world axes \(y,z\) and the two scalars
\[
                    \Phi(P)=(\arcsin(y\cdot Pz),\ \arcsin(z\cdot Py)).
\]
Both are 1-Lipschitz in the rotation-angle metric on \(SO(3)\). Their combined two-Jacobian is at most one by the product bound on the norms of the two rows.

On the lower boundary write \(Y,Z\) for rotations about the \(y,z\) axes with consistent right-handed coordinates. Up to the choice of sign of both bend angles, the limiting relative frame is \(P=Y(\alpha_1)Z(\pi/2)Y(-\alpha_0)\). The first observation is \(-\alpha_0\), and the second is \(\alpha_1\). The upper relative frame is simply \(Z(-\pi/2)\), and both its observations vanish. Degree therefore covers almost the entire square on the return annulus alone. For example the square of half-width \(1.569\) has area \(>9.847\); one can omit a central disk of area \(<.005\) containing the true perturbed upper boundary. This yields \(\int_{\rm return} J_2P>9.84\) with the area Jacobian in the rotation-angle metric. This conclusion about physical relative-frame area is independent of a common metric.

For an exact return, differentiating the identity \(P\,dX_0=dX_1\) with the common Levi-Civita connection shows that \(dP(v)P^{-1}\) has angular vector tangent to the last surface. Up to an overall sign it is the quarter-turn of \(dX_1((S_1-S_0)v)\). Thus \(J_2P=|\det(S_1-S_0)|\). In particular the portion where the change has rank two has area \(>2.46R^2\), since each end operator has norm \(\le1/R\). A return assembled entirely from pieces where the difference has rank at most one cannot supply this boundary motion.

There is also an intrinsic curvature budget for a continuous exact \(C^2\) return with reach \(R\) throughout. Put \(k=1/R\). At \(K>0\) the two operators are definite with the same sign, since the sign cannot change over time at a point of fixed positive curvature; their eigenvalue magnitudes lie in \([K/k,k]\). At \(K\le0\), write \(S_i=H_iI+T_i\) with \(T_i\) trace-free of operator norm \(\sqrt{H_i^2-K}\). The bounds are \(|H_i|\le(k+K/k)/2,\ \|T_i\|\le(k-K/k)/2\). Expanding the two-by-two determinant gives in both cases
\[
             |\det(S_1-S_0)|\le (k-K/k)^2.
\]
For the indefinite case use \(\det(S_1-S_0)=2K-2H_0H_1+\operatorname{tr}(T_0T_1)\); its upper bound is \((k+K/k)^2\) and its lower bound is \(-(k-K/k)^2\). The lower hard disk contributes nonpositive Gaussian integral. The retained upper reference contributes \(2\pi(1+L\sin(.155)/Q)<7.47\), either by its oriented Gauss rim or by integrating the rotational metric. The inequality persists under the true preparations. Gauss–Bonnet then gives \(\int_{\rm return}K>5.09\). Since \((1-R^2K)^2\le2(1-R^2K)\), the shape-operator price alone gives \(A_{\rm return}>10R^2\). The larger fourteen-square-radius bound above remains valid in the prescribed finite-error problem.
# The original B reference has exactly eight intrinsic isometries

Let $g_B=B_0^*I$ be the actual frozen R2710 initial metric of the [adjacent B movie](R940-the-adjacent-large-amplitude-B-motion-and-every-labelled-point-on-its-planar-waist.md). Its full group of distance-preserving self-maps is $(\mathbb Z/2)^3$. The three generators are the material reflections represented by the three spatial coordinate mirrors. In particular any exact $g_B$-isometry used to relabel any old clock can be absorbed into its ambient rigid registration. The registered bounds for all pairs of old clocks therefore hold even when an independent exact material isometry is chosen at each clock.

## A singular circle detected by the intrinsic curvature

Away from the two material poles the given position has finitely many analytic radial pieces with analytic angular coefficients. Their position and first two spatial jets agree. The analytic seam change at a cap port can be taken to be its prescribed two-jet. At either pole, polar monomials through degree two form an ordinary Cartesian two-jet. The remaining finite radial expansions start at order three with smooth angular coefficients, so they have bounded third Cartesian derivatives off the center. Consequently the embedding is locally $C^{2,1}$ and $g_B$ is $C^{1,1}$. A metric isometry is a $C^{2,\alpha}$ diffeomorphism for $0<\alpha<1$. On the dense open set where both its source and image lie in smooth pieces it preserves Gaussian curvature by the smooth isometry theorem. Continuity then gives preservation everywhere. The property that the scalar $K$ is $C^1$ in an open neighborhood is intrinsic. [Matveev and Troyanov, Theorem 2.2](https://arxiv.org/pdf/1605.03850)

In a seam chart the one-sided radial derivatives of $K$ differ by an analytic function of the angle. All tangential derivatives agree since the traces agree. If the radial jump is identically zero, $K$ is $C^1$ across that seam. Otherwise its nonzero set is dense on the circle, so the entire circle belongs to the closed set of points without a $C^1$ neighborhood. This set therefore consists of finitely many disjoint latitude circles and possibly isolated poles.

The native latitude with zero-based knot index $74$ on the belt half is one such circle. Write $u=F_x$, $v=F_\theta$, $n=u\times v$ and $B=F_{\theta\theta}$. Of all third jets only $F_{xxx}$ can differ across this knot. Differentiating $K$ on the two sides gives
$$
 [K_x]=\frac{(n\cdot[F_{xxx}])(n\cdot B)}{|n|^4}.
$$
The knot lies strictly inside a polynomial interval of every later spline contribution. At the first vertical mirror, the original Hermite pieces alone give the jump in $F_{xxx}$. The complete position enters $n$ and $B$. The directed enclosure puts $[K_x]$ between $-1.933\,10^{-5}$ and $-1.931\,10^{-5}$. Equatorial reflection supplies a second such circle on the opposite hemisphere.

## An arclength harmonic and the group order

Let $\ell$ be the true length of one quarter of this selected circle and $s$ its true arclength starting at the first vertical mirror. For the actual $K$ on this circle define
$$
 I=\int_0^\ell K(s)\cos(\pi s/\ell)\,ds.
$$
The two vertical mirrors extend the quarter evenly to a circle of length $4\ell$. Thus its second arclength Fourier coefficient is real and is nonzero exactly when $I\ne0$. On 8,192 angular cells the directed bounds give $1.7634<\ell<1.7646$ and $-.258<I<-.242$. A separate 2,048-cell run also excludes zero.

The certificate restores the frozen input, encloses values with 640-bit Arb arithmetic, and obtains the angular derivatives from the finite harmonics and the radial jets from the Hermite, spectral and spline inputs. Each angular cell supplies an enclosure for both $K$ and $ds$. The enclosure in the cosine ranges from the preceding cumulative arclength to the end of the current cell and divides by the enclosed whole-quarter length. This integrates in intrinsic arclength. [Certificate source](../scripts/r940_certify_an_intrinsic_curvature_jump_circle_on_the_original_B_sphere.py) and [native run 49327901924](https://github.com/Rogerhu12/math-research-public/actions/runs/49327901924)

The circular components of the intrinsic singular set are linearly ordered up to reversal. Equivalently their complementary annuli and two end disks form a path in the adjacency graph. An isometry acts on this finite path. The selected northern circle and its southern mirror occupy different places interchanged by a reversal, so its orbit has at most two members, and its stabilizer preserves both sides. Restriction of this stabilizer to the circle is faithful. Indeed an element fixing every point of the circle has identity differential there, since it fixes its tangent and preserves the normal side. Lipschitz Christoffel symbols give uniqueness of the initial-value geodesics. A sufficiently small neighborhood is covered by minimizing geodesics from the fixed point, so the map fixes that neighborhood. The fixed identity-one-jet set is now both closed and open, hence is the whole sphere.

A rotation of the circle preserving $K(s)$ has angle $\beta$ satisfying $e^{2i\beta}=1$ in the normalized arclength angle. There are at most two rotations and at most two orientation-reversing elements. The full group thus has order at most $2\cdot4=8$. The eight ambient coordinate sign changes induce eight distinct material isometries at the initial position and realize those same material actions throughout the given path.

This determines the exact symmetry group of the literal initial metric. Quantitative almost-isometries, new physical realizations of $g_B$, and changes to the initial metric are separate open possibilities.
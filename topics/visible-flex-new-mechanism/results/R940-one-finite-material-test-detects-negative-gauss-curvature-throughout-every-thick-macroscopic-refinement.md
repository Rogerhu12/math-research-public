# One finite material test detects negative Gauss curvature throughout every thick macroscopic refinement

Fix a reach-to-initial-diameter ratio \(\rho>0\) and marked displacement fraction \(m>0\). There are \(n<\infty\), \(\eta>0\) and \(\epsilon_*>0\), depending only on these two numbers, with the following property. Normalize \(D_0=1\) and translate one initial foot to the origin. Consider any family of connected closed embedded \(C^2\) surfaces \(X_t\), of any genus, with reach at least \(\rho\), and a material metric \(g\) such that \((1-\epsilon)g\le G_t\le(1+\epsilon)g\) at every time. Suppose one pose moves the marked material by at least \(m\) modulo all Euclidean isometries. If \(\epsilon<\epsilon_*\), there is a real polynomial \(P\) in three variables, of degree at most \(n\) and coefficient vector of Euclidean norm one, such that
\[
       \int_M P(X_0(p))^2\,K_t(p)\,dA_t(p)\ \le-\eta
       \quad\text{for every }t.                                      \tag{1}
\]
The same \(P(X_0)\) follows the **same material** through the family. The chosen test may differ across families. The static target, labels, surfaces and time of the macroscopic displacement may all vary across a refining sequence. In particular, fine alternating Gaussian curvature whose signed distribution becomes nonnegative at every fixed scale cannot support such a refinement, even if its total absolute curvature stays large.

The threshold in (1) is a compactness threshold. Its size relative to one ppm is undetermined. The following separate estimate is explicit at one ppm and applies to any proposed smooth test on a given pair of closed surfaces.

## A directly computable two-pose estimate

Measure lengths in units of a common lower reach bound. Write \(L^{-2}G_0\le G_1\le L^2G_0\), so \(L=\sqrt{(1+\epsilon)/(1-\epsilon)}\) suffices. Fix \(0<h\) with \(Lh\le1\). Let \(F,G,H\) bound the absolute value of a real material function \(f\), its first derivative and its Hessian operator norm, all measured on pose zero. Set
\[
 C=1+(Lh)^2/5,\qquad
 E=Fh^2/25+4Gh^3/175+Hh^2(1+h^2/5)/10.
\]
Then
\[
\frac{\left|\int_M f(K_1\,dA_1-K_0\,dA_0)\right|}{A_0}
\le (1+L^2)E+L^2FC(L^4-L^{-4})
 +\frac{12FL^2C(L^4-1)}{h^2}+\frac65F(L^2-1).                    \tag{2}
\]
For \(F,G,H\le1\), \(\epsilon=10^{-6}\), and \(h=.115\), the right side is less than \(.007430\). The units here have reach one. For a fixed family of tests with bounded \(F,G,H\), choosing \(h=\epsilon^{1/4}\) gives an \(O(\sqrt{\epsilon})\) estimate on the signed integrals. Gauss–Bonnet also permits subtraction of any real constant from a test before pricing (2).

To see (2), write \(d_i\) for true intrinsic distance, \(k_h(s)=(h-s)_+^2\), \(\kappa=\pi h^4/6\), and
\[
 T_i f(q)=\kappa^{-1}\int k_h(d_i(p,q)) f(p)\,dA_i(p).
\]
The reach gives \(|K_i|\le1\) and injectivity radius at least \(\pi\). For a smooth closed surface the latter follows from the conjugate-radius bound and the shortest closed geodesic alternative together with Fenchel's theorem. The polar-coordinate Jacobi equation, integrated twice and then in radius, gives the exact identity
\[
 \frac{12}{\pi h^4}\int f(p)[\pi h^2-A_i(B_i(p,h))]\,dA_i(p)
          =\int (T_i f)K_i\,dA_i.                                  \tag{3}
\]
This is the signed, material-weighted version of the [finite-radius ball-area identity](R940-a-positive-part-integral-of-geodesic-ball-areas-compares-closed-surface-metrics-at-a-finite-intrinsic-scale.md). The elementary bounds from \(\sin s,\sinh s\) put the polar area density between \(s(1-s^2/5)\) and \(s(1+s^2/5)\) for \(s\le1\). Radial Taylor expansion of \(f\) at the center and cancellation of its linear term against the flat polar density give \(\|T_0f-f\|_\infty\le E\). The three errors integrate respectively \(k_hs^3/5,\ k_hs^4/5,\ k_hs^3(1+h^2/5)/2\) before their common angular normalization.

The perturbed measure and distance satisfy the pointwise kernel comparison
\[
 k_{h/L}(d_0)\ \le\ k_h(d_1)\frac{dA_1}{dA_0}\ \le\ k_{Lh}(d_0).
\]
Integration of the difference of the two bounding kernels against the upper polar density gives \(\|T_1f-T_0f\|_\infty\le FC(L^4-L^{-4})\). In particular \(f\) needs no Hessian bound in the second metric. The same ball inclusions give
\[
 |A_1(B_1(p,h))-A_0(B_0(p,h))|\le\pi h^2 C(L^4-1),
 \qquad |\pi h^2-A_0(B_0(p,h))|\le\pi h^4/10 .
\]
For the first bound use \(L^2 A_0(B_0(p,Lh))\) and \(L^{-2}A_0(B_0(p,h/L))\), bounding the annuli as well as the density change. Comparing the two left sides of (3), then replacing \(T_i f\) by \(f\) on the right using \(|K_i|\le1\), proves (2).

One may first prove these formulas on smooth closed surfaces. A closed \(C^2\) embedding has global \(C^2\) smooth approximants, with principal curvature bound and two-sided reach tending from below to the stated lower bound. Locally use graph convergence and a slightly smaller tube radius, then use compactness for separated pairs. Metrics, areas and curvatures converge; the polar shell bound makes disk areas continuous at the selected radii. Approximate the initial test in \(C^2\) and pass to the limit. An ambient polynomial has an initial intrinsic Hessian bounded by its ambient Hessian and its ambient gradient times the bound on the second fundamental form.

## Compactness and the single test for all poses

If (1) failed, choose a sequence with \(\epsilon_j\to0\), and with every coefficient-normalized polynomial of degree at most \(j\) failing the all-time bound \(-1/j\). Fix one polynomial \(P\) and pad its coefficient vector by zeros. The initial images lie in the unit ball; the derivatives of \(P^2(X_0)\), measured in the common reach units, are uniformly bounded. Initial areas are uniformly bounded by the volume of the normal tube of width \(\rho/2\) in a fixed ball, using its lower normal Jacobian. All other areas are comparable. Apply (2) from the initial pose to a violating time for this particular \(P\). The initial signed integral has nonnegative lower limit. This holds for every fixed polynomial, even though the violating times can depend on the test. Applying (2) a second time also gives the same limiting signed integrals at the macroscopic pose.

For detail on the geometric compactness step, center the initial images and the macroscopic images separately. Their intrinsic diameters are bounded. A fixed small intrinsic ball has a uniform area lower bound by the local graph or Jacobi estimate; disjoint balls along a minimizing geodesic then bound its length by the total area. A common positive reach gives uniformly sized tangent graph charts and a uniform Lipschitz constant for the graph gradients. Extract subsequences of both images converging in local \(C^1\) graph charts to compact embedded \(C^{1,1}\) surfaces. A second sheet in one of these charts would violate the common tube bound. Equivalently use compactness of the sets and normals in a fixed ball followed by the tangent graph representation. The nearest projections on the nearby limiting surfaces identify the sheets with uniformly vanishing metric distortion. The material correspondences and their inverses have intrinsic Lipschitz constants tending to one, so a further subsequence converges uniformly to a surjective marked intrinsic isometry \(\Phi\) between the two limits.

The signed physical Gauss measures converge weakly in these graph charts. In a graph \(z=u(x)\) the density is \(\det D^2u/(1+|\nabla u|^2)^{3/2}\). The determinant converges in distributions by the divergence identity for the two-dimensional Hessian determinant, strong convergence of the gradients and the uniform Hessian bound. The measures have bounded total variation and the denominator converges uniformly. A spatial partition of unity gives the global assertion. The initial limiting signed measure is nonnegative, since it integrates every polynomial square to a nonnegative number. Indeed on the compact initial surface any nonnegative continuous weight is a uniform limit of polynomial squares, by approximating its square root. At the macroscopic endpoint the material weights converge uniformly to \(P^2\circ\Phi^{-1}\), with the argument of \(P\) the initial spatial point. Formula (2) and total-variation boundedness give the same nonnegativity conclusion there.

Both limiting surfaces are convex. Here the applicable classical theorem is Pogorelov's convexity theorem for complete surfaces of bounded extrinsic curvature and nonnegative, nonzero curvature. The normal of a \(C^{1,1}\) graph is Lipschitz, giving bounded extrinsic curvature by the area formula. Its second-differentiability exceptional set and the zero-Jacobian set have spherical image of area zero. At points where \(K>0\), the graph has a definite quadratic contact with its tangent plane and the Gauss map derivative is invertible; these are elliptic regular points for the spherical-image definition. A nonnegative signed graph measure excludes \(K<0\) almost everywhere. The positive curvature is nonzero: a support foot exists in every direction on a closed bounded embedded surface, and the exceptional spherical images have area zero. Thus no regularity of an arbitrarily chosen limiting target metric is needed. The intrinsic isometry of two closed convex surfaces extends to an ambient Euclidean isometry by Pogorelov's closed-surface rigidity theorem. This contradicts the marked separation \(m\), since the physical images and the specified correspondence converge uniformly. This proves (1). [Pogorelov, *Extrinsic Geometry of Convex Surfaces*, especially Theorem 2, p. 615](https://doi.org/10.1090/mmono/035) · [Pakzad, discussion of the bounded-extrinsic-curvature formulation](https://arxiv.org/abs/2206.09224)

For computations form the symmetric matrix
\[
 M_t(\alpha,\beta)=\int_M X_0^{\alpha+\beta}K_t\,dA_t,\qquad
 |\alpha|,|\beta|\le n .
\]
The assertion is a **single** unit vector \(v\) with \(v^\top M_t v\le-\eta\) at every pose. Separate eigenvectors chosen afresh at every time give a weaker test. On the normalized unit ball total curvature is uniformly bounded over these families, so a sufficiently fine finite rational net of coefficient directions retains half the margin. Equation (2) prices each individual direction once its degree and coefficients have actually been chosen.

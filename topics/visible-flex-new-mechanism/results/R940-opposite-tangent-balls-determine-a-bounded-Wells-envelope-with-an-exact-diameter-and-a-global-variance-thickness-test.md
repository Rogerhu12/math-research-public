# A bounded completion of oriented surface jets and its diameter and thickness

Let a compact set of actual hard surface points carry a continuous prescribed outward unit normal \(N_p\), and fix \(R>0\). Form the inside centers \(A=\{p-RN_p\}\) and outside centers \(B=\{p+RN_p\}\). The hypothesis in this note is the **entire** signed separation \(|a-b|\ge2R\), including pairs from different hard components. One may add other points to \(A\) satisfying the same separation. The upper surface and receiving disk can have independent poses at each material time.

## The interpolant and the bounded body

Put \(h(x)=(d(x,A)^2-R^2)/(2R)\) and
\[
 F(x)=\operatorname{conv}\left(h(x)+|x|^2/(2R)\right)-|x|^2/(2R).
\]
This is the extremal first-jet extension of Wells type. The convex-envelope formula is classical. The mixed Voronoi–Delaunay description below specializes Edelsbrunner's skin surface to equal weights and shrink factor \(1/2\). [Azagra, Le Gruyer and Mudarra, JFA 274 (2018), Theorem 3.4](https://arxiv.org/abs/1706.02235) · [Edelsbrunner, DCG 21 (1999), Sections 6–7](https://research-explorer.ista.ac.at/record/4014).

For each hard \(p\), the upper quadratic is the signed squared distance to the sphere centered at \(p-RN_p\), divided by \(2R\). The lower quadratic is \((R^2-|x-p-RN_p|^2)/(2R)\). Every lower support is below every upper support because \(\min_x(|x-a|^2+|x-b|^2)=|a-b|^2/2\). After adding \(|x|^2/(2R)\) each lower support is affine, so it survives convexification. Both touch at \(p\), giving \(F(p)=0\) and \(\nabla F(p)=N_p\). The function being convexified is \(2/R\)-semiconcave, since subtracting \(|x|^2/R\) leaves an infimum of affine functions. Translating any almost-minimizing convex combination by \(\pm v\) proves that the same second-difference bound holds for its convex envelope. Consequently \(F\in C^{1,1}\) and \(\operatorname{Lip}\nabla F\le1/R\).

For probability measures on \(A\), write \(m=\int a\,d\mu\) and \(V=\int|a-m|^2\,d\mu\). Minimizing over barycentric representations in the preceding formula gives
\[
 2R F(x)=\min_\mu\bigl(|x-m|^2+V/2-R^2\bigr).
\]
For fixed centers and weights in a representation of \(x\), the optimizing auxiliary positions in the convex envelope are \(x+(a-m)/2\), which proves the identity directly. A minimizing measure exists by compactness. Every active measure has the same \(m\), by strict convexity in the barycenter and linearity of the other moment. Thus \(R\nabla F=x-m\).

The body \(K=\{F\le0\}\) contains \(A+\overline B_R\) and is contained in \(\operatorname{conv}(A)+\overline B_R\). In particular,
\[
                 \operatorname{diam} K=\operatorname{diam} A+2R.
\]
Filling with admissible further centers in \(\operatorname{conv}(A)\) preserves this diameter. If \(A\) is path connected, so is \(K\). Connect \(x\in K\) to the barycenter of an active measure. Choose an \(a\) in its support with \(|a-m|^2\le V\). Mixing the measure with \(\delta_a\) gives variance \((1-t)(V+t|a-m|^2)\le V\), so the barycenters give a path inside \(K\) from \(m\) to \(a\). For disconnected added centers their connecting balls or paths must also be checked. Connectedness of the body alone does not identify all boundary components.

On the zero set \(R|\nabla F|=\sqrt{R^2-V/2}\). If the right side is at least \(r>0\) everywhere, the level is regular and compact. Taylor's inequality at any two zeroes bounds the norm of the normal chord component by \(|p-q|^2/(2r)\). The tangent-space characterization of reach gives \(\operatorname{reach}(\partial K)\ge r\).

## The entire finite calculation

For an active measure its support consists of nearest centers to \(y=2x-m\). This follows by varying one probability weight. Conversely this nearest-center condition and \(m\) in their convex hull suffice, since the minimized energy is convex as a function of the weights. On a finite Delaunay simplex \(\sigma\), let \(c\) be its affine circumcenter and \(\rho\) its circumradius. Write \(m=c+w\) in \(\sigma\) and \(y=c+v\) in its dual Voronoi face. The affine direction spaces are orthogonal and \(x=(m+y)/2\). With \(\alpha=d(y,A)^2\), one has \(\alpha=\rho^2+|v|^2\) and \(V=\rho^2-|w|^2\). Thus at level zero
\[
                            \alpha+V=4R^2.
\]
The possible variances on the primal simplex range from zero to its minimum enclosing ball radius squared \(M_\sigma\) (variance minimax, or projection of the affine circumcenter onto the simplex). The dual \(\alpha\) ranges independently over \([\alpha_-,\alpha_+]\), allowing \(+\infty\). Hence the complete zero-level variance interval on this cell is
\[
 [\,\max(0,4R^2-\alpha_+),\ \min(M_\sigma,4R^2-\alpha_-)\,].
\]
Empty intervals are discarded. All intervals include their finite endpoints. The lower dual radius is the empty affine circumsphere radius when this sphere is empty, and otherwise the minimum over incident cofaces. The upper one is the largest incident tetrahedral radius or infinity on an unbounded dual. The maximum of these finite-cell variance upper endpoints determines the entire finite-level gradient margin.

For a regular finite skin this gradient bound gives its exact reach. In the interior of each full mixed cell, \(D^2(RF)=I-2\Pi_{\operatorname{dir}\sigma}\). In ambient dimension three at least one of the two signs has eigenspace dimension two or larger. This space meets the tangent plane, so one principal curvature has absolute value \(1/(R|\nabla F|)\). Regular points in mixed-cell interiors are dense in the regular level: the restriction of a nondegenerate quadratic of signature \((3,0),(2,1),(1,2)\) or \((0,3)\) cannot vanish identically on an open subset of a two-plane. The focal upper bound and the preceding all-chord lower bound agree. The elementary gradient lower bound also applies to continuous generating sets, where this sharpness argument using finitely many quadratic patches need not apply.

For finite generic data the body has the homotopy type of the alpha complex of unshrunk balls of radius \(\sqrt2 R\) (Edelsbrunner, Theorem 18). Thus the number of body components and cavities can be read from the primal alpha-complex connectivity and the dual connectivity of its complement, and regular boundary components number \(b_0+b_2\). The global geometry test uses every boundary component. No genus restriction on the project problem is required.

## Transfer from true sampled sites to continuous source centers

Replace each true center \(a\) by a probability distribution on neighboring **true sampled** centers. Suppose its barycenter differs from \(a\) by at most \(e\) and its conditional variance is at most \(v\). Write \(H=2RF+R^2\) and \(H_f\) for the finite-site analogue. Combining the barycenter error and centered error orthogonally in \(L^2\) gives, at every continuous zero,
\[
 R^2\le H_f\le R^2+E,\qquad E=2Re+e^2+v/2.
\]
The lower inequality uses that the sampled sites belong to the continuous set. The upper inequality follows by transporting an optimal true measure through the local interpolation kernels and applying the law of total variance. On probability measures the objective has a squared barycenter term with coefficient \(1/2\). Relative to a minimizer its excess is at least half the squared barycenter difference, obtained by testing an arbitrarily small convex mixture. Therefore the distance between a true minimizing barycenter and the finite one is at most \(e+\sqrt{2E}\). One must enumerate the **whole finite band** \(R^2\le H_f\le R^2+E\), which replaces the upper \(4R^2\) in the variance bound by \(4(R^2+E)\). If its variance bound is \(V_f\), then
\[
 R|\nabla F|\ \ge\ \sqrt{R^2-V_f/2}-e-\sqrt{2E}.
\]
This step requires true point and interpolation enclosures. A finite perturbed Delaunay experiment alone does not pay it. At a boundary with strictly positive thickness margin one still needs a hard-relative \(C^2\) smoothing, a continuous material registration, and the common-metric argument for the complete motion.

## A second choice of the free surface

Let \(U_A,U_B\) be the same extremal potentials built from the two center sets of the same radius \(R\). For arbitrary measures on \(A,B\) the sum of their two minimized objectives before subtracting \(R^2\) is at least \(\mathbb E|a-b|^2/2\). Consequently \(-U_B\le U_A\) everywhere. The balanced extension \(F_b=(U_A-U_B)/2\) retains the same prescribed jets and gradient Lipschitz bound. At a zero its gradient satisfies
\[
 R\nabla F_b=(m_B-m_A)/2,\qquad
 |m_B-m_A|^2\ge4R^2-V_A-V_B.
\]
The two active barycenters can also be compared directly. A complete directed lower bound \(2r\) on their separation yields the same reach guarantee.

To retain the diameter, augment \(B\) by a compact guard. For each unit \(e\) reflect every point of \(A\) in the plane \(e\cdot x=h_{\operatorname{conv}A}(e)+R\). These added outer centers are at least \(2R\) from all of \(A\). If \(x\) lies outside \(\operatorname{conv}(A)+\overline B_R\), some such plane strictly separates \(x\) from the body. Reflect an active measure of \(A\) across this plane. Its variance is unchanged, and its barycenter is strictly closer to \(x\). Hence \(U_B(x)<U_A(x)\). The bounded balanced body still contains \(A+\overline B_R\) and has diameter exactly \(\operatorname{diam}A+2R\). Its regularity and connected boundary require their own checks.

For a fixed regular simplex branch the motion of a site also has an inexpensive derivative. With a general shrink coefficient \(c\in(0,1)\), let \(H=\min_\mu(|x-m|^2+cV)\), \(y=m+(x-m)/c\). At fixed \(x\) the envelope derivative with respect to smooth site motions is \(-2c\sum\mu_i(y-a_i)\cdot\dot a_i\). This formula concerns a single differentiable branch. Active-set changes and common material registration need independent treatment.

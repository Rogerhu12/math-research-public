# Closed spectral comparison from affine triangles and the two physical metrics

Let a closed triangulated piecewise Euclidean surface \(P\) project homeomorphically to the physical surface \(\Sigma\), and let each complete triangle have upper bound \(K_T\ge1\) for the distortion (ratio of the two singular values of the projection) and lower/upper area Jacobian bounds \(0<a_T\le J\le b_T\). The projection need only have these bounds almost everywhere. No marked circle or angular identification is part of the conclusion.

Use conforming vertex elements on \(P\). Multiply the elemental Euclidean stiffness by \(K_T\) and its mass by \(a_T\). If \(\lambda_j^{\rm P1}\) are their generalized eigenvalues including the single constant zero, transporting these continuous trials to \(\Sigma\) and applying the variational principle gives \(\lambda_j(\Sigma)\le\lambda_j^{\rm P1}\).

For the other side let the three local affine degrees of freedom be the **edge means**. One value on each shared edge defines the Crouzeix--Raviart space. Multiply the broken Euclidean elemental stiffness by \(w_T=K_T^{-1}\) and the elemental mass by \(b_T\). Write \(\lambda_j^{\rm CR}\) for this second generalized spectrum and \(h_T\) for the largest edge length. Then
\[
 \frac{\lambda_j^{\rm CR}}{1+c^2\lambda_j^{\rm CR}}\le\lambda_j(\Sigma),
 \qquad c^2=\frac{49}{48}\max_T h_T^2 b_T/w_T .
\tag{1}
\]

Here is a proof with an explicit constant valid on thin triangles. Map an arbitrary \(H^1(\Sigma)\) function back to \(P\), and let \(Iu\) be the piecewise affine interpolant preserving its three edge means. By the divergence theorem its constant gradient on each \(T\) is the area mean of \(\nabla u\). Thus the \(w_T\)-weighted broken energies of \(Iu\) and \(u-Iu\) add up to the weighted energy of \(u\). For \(e=u-Iu\), all three edge means are zero. On \(T\) let \(x_0\) be the centroid. Integrating \(\mathrm{div}[(x-x_0)e]\) gives \(2|T|\bar e=-\int_T(x-x_0)\cdot\nabla e\); the boundary contribution vanishes since \((x-x_0)\cdot n\) is constant on each side. The mean of \(|x-x_0|^2\) on a triangle is the sum of squared edge lengths divided by 36. Hence \(|T|\,|\bar e|^2\le h_T^2\|\nabla e\|^2/48\).

The variance \(\|e-\bar e\|^2\) equals \((2|T|)^{-1}\int_{T^2}|e(x)-e(y)|^2 dx\,dy\). Bound each square by \(h_T^2\int_0^1|\nabla e((1-t)x+ty)|^2dt\). For \(0\le t\le1/2\), integration in \(x\) costs at most \((1-t)^{-2}\), and for \(1/2\le t\le1\) interchange \(x,y\). Since \(2\int_0^{1/2}(1-t)^{-2}dt=2\), this gives \(\|e-\bar e\|^2\le h_T^2\|\nabla e\|^2\). Approximation gives the same inequality for \(H^1\). Summing proves \(\|u-Iu\|_b\le c\sqrt{E_w(u)-E_w(Iu)}\).

From the first \(j\) physical eigenfunctions choose a nonzero linear combination for which \(Iu\) is \(b\)-orthogonal to the first \(j-1\) discrete CR eigenfunctions (counting the constant first). For a positive \(j\)th eigenvalue,
\[
 \|u\|_b\le\sqrt{E_w(Iu)/\lambda_j^{\rm CR}}+
       c\sqrt{E_w(u)-E_w(Iu)}
 \le\sqrt{((\lambda_j^{\rm CR})^{-1}+c^2)\,E_w(u)} .
\]
The physical mass is at most the \(b\)-weighted mass and its physical energy at least \(E_w\). Its actual Rayleigh quotient is at most \(\lambda_j(\Sigma)\), proving (1). The zero eigenvalue has both bounds zero.

In the basis attached to edges opposite the three vertices the affine functions are \(1-2\lambda_i\). Their local mass is \(|T|I_3/3\) and their stiffness is four times the usual local vertex stiffness. This makes the lower problem sparse with diagonal mass. A numerical eigenvalue and a small residual alone do not certify its index. A strict physical lower/upper bound requires directed geometry and a certified finite spectral bound, for instance inertia counts at the proposed two thresholds.

If two true metrics each lie between \((1-\epsilon)g\) and \((1+\epsilon)g\), set \(C=(1+\epsilon)/(1-\epsilon)\). Their two-dimensional Dirichlet energies compare by at most \(C\), and their masses by at most \(C\), so every nonzero closed spectral ratio in either order is at most \(C^2\). Two verified intervals from (1) and the vertex trials whose ratio exceeds this threshold rule out that pair regardless of their material correspondence. Under a reach hypothesis one can take projection bounds from the nearest-point transfer lemma with \(a_T=\cos\theta_T\,[r/(r+\eta_T)]^2\) and \(b_T=[r/(r-\eta_T)]^2\), after verifying orientation, degree and the complete local bounds on the closed mesh.

Carstensen and Gedicke prove the planar Dirichlet counterpart of the lower bound using the nonconforming interpolation energy decomposition (Theorems 2.1 and 3.2). The triangle argument above uses the same elementwise orthogonality. It tracks the two projection coefficients separately and includes the closed constant mode. Substituting the convex-domain Poincaré variance bound \(h_T^2/\pi^2\) improves \(49/48\) in (1) to \(\pi^{-2}+1/48\); the edge-mean term is unchanged. See [C. Carstensen and J. Gedicke, Math. Comp. 83 (2014), 2605–2629](https://www.math.hu-berlin.de/~cc/cc_homepage/download/2014-CC_JG-Guaranteed_lower_bounds_for_eigenvalues.pdf) and [L. E. Payne and H. F. Weinberger, Arch. Rational Mech. Anal. 5 (1960), 286–292](https://doi.org/10.1007/BF00252910).

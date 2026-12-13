# True great-circle lengths recover the whole three-mirror sphere metric

A closed sphere with three labeled orthogonal mirror symmetries has a normalized round conformal chart \(Z\). The complete function of normalized great-circle lengths in that chart determines the entire metric. There are explicit errors for a finite set of directions, angular quadrature, spatial regularity, and the computation of the chart itself. On a true convex cylindrical waist one can vary any prescribed finite set of oblique lengths independently by genuine changes of the physical surface. The estimates give a test and a local design criterion. Existence of an entire thick one-ppm motion with fixed-input refinement remains open.

## A fixed round chart and the true integral data

Use the [three marked mirror chart](./three-mirrors-select-the-only-conformal-waist-circle-and-preserve-four-true-material-marks.md), fixing the positive axes by their material labels. The three reflections become the coordinate sign changes of the round sphere. Their product gives the antipodal map. In this chart write \(G=\lambda^2 g_{\rm rd}\), with \(\lambda>0\) even. The round great circle \(n^\perp\) has physical length \(2\pi{\cal F}\lambda(n)\), where \({\cal F}\) is the great-circle average. By rotational equivariance or the Funk–Hecke formula its multiplier on degree \(l\) is \(P_l(0)\). On even degrees \(P_{2k}(0)=(-1)^k {2k\choose k}/4^k\ne0\). Thus two charts with the same length for each labeled direction have identical pulled-back metrics. See [Quellmalz, formula (3.19)](https://page.math.tu-berlin.de/~quellm/paper/Dissertation_Quellmalz_Michael.pdf).

For two time slices set \(f=\lambda_t-\lambda_s\). A uniform estimate \(\|f\|_\infty\le d\), together with \(\lambda\ge b>0\) for all times, bounds the ratio of maximal to minimal conformal factors at each material point by \(1+d/b\). Taking the midpoint of the two extreme **squared** factors gives a static positive tensor with relative error at most
\[
 \frac{(1+d/b)^2-1}{(1+d/b)^2+1}.
\]
Strict slack allows uniform smooth approximation of this continuous midpoint. A nonzero uniform gap from one ppm can therefore be checked on the original fixed input by independent refinement of the spatial chart, directional integrals and time enclosure. Time interpolation also needs a verified uniform modulus or an interval treatment of the actual movie.

## A positive polynomial kernel with explicit second-order error

Write \(d\mu=d\sigma/(4\pi)\). For integer \(m\ge2\), set
\[
 v_j=\sqrt{\frac2{m+1}}\sin\frac{(j+1)\pi}{m+1},\qquad
 J_m(t)=\left(\sum_{j=0}^{m-1}v_j\sqrt{2j+1}\,P_j(t)\right)^2.
\]
Then \(\int J_m\,d\mu=1\). In the orthonormal Legendre basis the entries directly above and below the diagonal of multiplication by \(t\) are \((j+1)/\sqrt{(2j+1)(2j+3)}>1/2\). The \(v_j\) are positive and form the first sine vector of the matrix with both adjacent diagonals equal to \(1/2\). It follows that \(\int tJ_m(t)\,d\mu\ge\cos(\pi/(m+1))\).

If \(\|\Delta f\|_\infty\le H\), integrating the spherical mean equation twice bounds the difference between \(f(x)\) and its latitude mean at angular distance \(\theta\) by \(-H\log[(1+\cos\theta)/2]\). Evenness permits replacing \(\cos\theta\) by its absolute value. Since \(-\log[(1+|t|)/2]\le1-|t|\le1-t\),
\[
 \|J_m*f-f\|_\infty\le H[1-\cos(\pi/(m+1))]
 <\frac{\pi^2H}{2(m+1)^2}.
\]
Expand the even part of \(J_m\) in Legendre polynomials. Divide its coefficient at each even degree by \(P_l(0)\), obtaining the explicit degree-\((2m-2)\) kernel \(H_m\). Then \(J_m*f=H_m*{\cal F}f\). Let \(D_i\) cover the direction sphere disjointly up to edges, with diameter at most \(\delta\), representative \(n_i\), and each measured average accurate within \(\eta\). Use the actual weights \(\int_{D_i}H_m(x\cdot n)d\mu(n)\). If \(L\) bounds \({\rm Lip}(f)\), rotating an integration circle shows \({\rm Lip}({\cal F}f)\le L\). Thus the additional uniform error is at most \(\|H_m\|_{L^1(d\mu)}(\eta+L\delta)\). The kernel norm is an ordinary one-dimensional polynomial integral. The even part suffices throughout. If the data are differences of two measured circles, use their combined error for \(\eta\).

## The two physical harmonic functions and their finite error

Take the physical lune bounded by the two vertical reflecting planes, containing the positive \(x,y\) quadrant and both hemispheres. Its boundary goes through north pole, positive \(x\)-waist point, south pole and positive \(y\)-waist point, in that order. The round model has sector coordinate \(\zeta=(x+iy)/(1+z)\). Its square coordinate is
\[
 w(\zeta)=L_0^{-1}\int_0^\zeta\frac{ds}{\sqrt{1-s^4}},
 \qquad L_0=\int_0^1(1-s^4)^{-1/2}ds<\pi/2 .
\]
The branch equals one at zero. The four vertices map to \(0,1,1+i,i\). The Schwarz–Christoffel formula, or reflection across the four sides, identifies the whole sector with this square. The inverse from the closed square to the round lune is Lipschitz for spherical distance with constant \(2L_0<\pi\), since its spherical length derivative is \(2L_0|1-\zeta^4|^{1/2}/(1+|\zeta|^2)\). The bound extends to the two smooth-side corner marks and to infinity.

The true square coordinates \(U,V\) are the harmonic potentials on the physical lune, with zero and one boundary values on their respective opposing sides and homogeneous Neumann data on the complementary sides. Each has Dirichlet energy **one**, using \(\int |du|^2\). For conforming trial coordinates \(\widetilde U,\widetilde V\) taking the same fixed boundary traces, clamp to the unit interval. By the minimizing equations the sum \(\eta_D=E(\widetilde U)+E(\widetilde V)-2\) is precisely the sum of the two squared energy errors. A useful computable Poincaré bound is \(C_P^2=L_*^3/\ell_*\) when \(\ell_*^2g_{\rm rd,material}\le G\le L_*^2g_{\rm rd,material}\) in a fixed smooth mirror-respecting round **material** chart. In each physical hemisphere the error of each potential vanishes at an endpoint of every material latitude arc. On the angular interval of width \(\pi/2\), the best one-fixed-end Poincaré squared constant is one. The cosine weight in the material round area, at most one, and the conductivity comparison then give \(\|w\|_{L^2(G)}^2\le C_P^2E_G(w)\). These material-chart constants can be priced from the original jets without knowing the conformal registration. Compact immersions with a compact time interval admit uniform bounds in regular charts.

Extend the inverse-square trial directions by the mirror reflections. For a round angular tolerance \(\gamma>0\), the area of all physical points whose estimated directions err by more than \(\gamma\) is at most
\[
 B_\gamma=4\pi^2 C_P^2\eta_D/\gamma^2 .
\]
The factor four covers the four complete lunes. For every actual spherical cap of radius \(h\), bracket the area of its physical preimage by the measured trial cap areas at \(h-\gamma,h+\gamma\), subtracting and adding \(B_\gamma\). In particular this controls areas on the true sphere even for maps whose pointwise angular derivatives have not been certified. The numeric potentials must use physical energies integrated against the actual metric for this certificate. The energies of flat triangles in a finite triangulation are diagnostic until quadrature and geometric discrepancies are enclosed.

One uniform cap-area bound supplies the density and derivative constants for the preceding estimates. If \(K\le k=R^{-2}\), and every spherical cap of some fixed radius \(0<h<\pi\) has physical area at most \(A_h<4\pi/k\), put \(\rho=\tan(h/2)\). In a stereographic disk about an arbitrary center write \(a(s)\) for the area inside coordinate radius \(s\). The Bol disk inequality and Cauchy–Schwarz on its boundary give
\[
 2\pi s a'(s)\ge4\pi a(s)-k a(s)^2 .
\]
Hence \(a(s)/[s^2(4\pi-ka(s))]\) is nondecreasing. At the center the round line density in these coordinates is 2, so its limit is \(\lambda^2\). This proves the explicit bound \(B^2=A_h/[\rho^2(4\pi-kA_h)]\) for \(\lambda^2\) everywhere. Liouville's equation is \(\Delta\log\lambda=1-K\lambda^2\). If also \(|K|\le k\), the \(L^1\) norm of the gradient of the zero-mean round Green kernel is \(\pi/2\). Consequently \(D=(\pi/2)(1+kB^2)\) bounds \(|\nabla\log\lambda|\), \(BD\) bounds \({\rm Lip}(\lambda)\), and \(B(1+kB^2+D^2)\) bounds \(|\Delta\lambda|\). For example \(\lambda_{\min}\ge\sqrt{A/(4\pi)}e^{-\pi D}\), by the measured total area and the round diameter. More localized certified bounds may be used.

For a small cap, the square root of the mean physical area density over its round area differs from \(\lambda\) at its center by at most \(BDh\). Thus the trial area brackets also bound the true sampled lengths. With \(q\) equispaced stations on a great circle the mean quadrature error of a Lipschitz integrand is at most \(BD\pi/(2q)\). Choosing directions densely, refining the two harmonic trial fields and their physical energy integrals, and then shrinking the cap radii yields arbitrarily small certified spatial errors for each fixed smooth input. Fix the positive cap size for the derivative constants first. For a time interval all these estimates use uniform bounds and valid temporal enclosures.

## Independent physical changes of each of finitely many oblique lengths

Suppose the actual world has a true open two-sided product waist with \(g=ds^2+dv^2\), signed second form \(II=\kappa(s)ds^2\), and \(\kappa\ne0\) about the crossing points. Choose distinct mirror-orbits of finitely many unoriented normals \(n_i\) satisfying \(0<|n_{i,z}|<1\). Each great circle crosses the equator with a nonvertical tangent. On the physical product choose a small open subarc on the positive side, away from the waist and from every other measured great circle and its mirror copies. This is possible even for circles that share a point on the waist. At a chosen interior station, a smooth defining function \(b\) for the physical material arc may be chosen with \(b_v\ne0\). The patch may be chosen away from any protected waist core, provided the usable collar contains such a station.

For compactly supported \(f=\chi b^2/2\) there, use the [actual cylindrical variation](./finite-global-area-moments-in-the-three-mirror-chart-are-physically-controllable-and-detect-all-latitudes.md) with normal speed \(h=(f_{ss}+f_{vv})/\kappa\) and tangential speed \(f_s\partial_s-f_v\partial_v\), with the sign of the cited convention. It gives \(\dot g=-2f_{vv}g\), so the normalized conformal chart has zero first variation. On the selected arc \(f_{vv}=\chi b_v^2\), and its physical length has strictly negative derivative if \(\chi\ge0\) is positive on a subarc. Every other selected length has zero derivative. Reflect the velocity over the finite group. Its copies preserve the sign for coincident measurements and retain the zero entries off the chosen orbit. The total area derivative vanishes by integration of \(f_{vv}\) against \(ds\,dv\). The total mean-curvature derivative vanishes since \(K=0\) on the support.

These genuine physical directions give a diagonal invertible Jacobian. If there are already two physical directions of full rank for total area and total mean curvature, the combined Jacobian is block triangular. The finite-dimensional implicit-function theorem reaches a neighborhood of the current length and moment values. For a compact smooth film with a common strictly convex product waist, continuously transported supports in separated arcs give a uniform neighborhood for each **fixed finite** list, as long as the assumed extra moment rank stays uniform. Here the actual derivative, its modulus on the parameter ball, and the own strict tube, diameter and displacement margins govern the size. Adding directional equations may shrink this neighborhood. The result does not establish that the measured errors of a specific T18 film fit inside it.

## Physical input

The [T18 source for the two physical mixed problems](../scripts/r940_recover_the_canonical_round_directions_of_the_true_eighteenth_degree_spheres_by_two_harmonic_functions.py) uses the published nineteen positions and true Cartesian pole heights, a separate round reference square, and an independent cotangent solve for each world shape. The first request uses 24 directions and seven physical positions. Trial diagonal world changes require solving the square again. It preserves the initial and final shapes and restricts each logarithmic scale to \(3\cdot10^{-5}\). The [complete two-module configuration](https://github.com/Rogerhu12/math-research-public/commit/aa75292bcb9eb7baf5256b5b0218c525f9e54a90) runs this separately from the all-time vertical mirror integral. [Run 49012505638](https://github.com/Rogerhu12/math-research-public/actions/runs/49012505638) evaluated the 24 directions at seven T18 clocks on two independent grids. At radial by angular sizes \(48\times32\) with 2048 circle samples and \(96\times64\) with 4096 samples, the RMS circle comparison before and after the bounded physical change was respectively .00239131835 to .00235233569 and .00068991405 to .00064781461. Both evaluations re-solved the two harmonic problems for each changed physical surface. On the finer grid, the initial three coordinate-direction lengths were 9.16557576, 9.16701353 and 6.29070086. The largest seven-clock range among all directions was .00158257. The physical square energies at the initial time decreased from about 1.01442 to 1.00723 with refinement; the corresponding round calibration decreased from 1.01332 to 1.00670. The substantial grid dependence still requires a verified chart and line quadrature error for a geometric conclusion. Artifact 16638363044 has SHA-256 `9f5cb227b5c4eb0a0f5851cae1005585e1e6e16876bb07263ff129608d184a8d`.

## The same static elliptic inverse works for every physical time

The T18 and JT54 proofs already provide one fixed \(W\) with \((1-e)W\le G_t\le(1+e)W\) over the entire continuous movie, for \(e=.000610\) and \(.000457\), respectively. For each of the two mixed boundary conditions, use the Dirichlet inner product of \(W\) on its zero-trace test space. The conductivity of \(G_t\) in a \(W\)-orthonormal frame has reciprocal eigenvalues in \([\kappa^{-1},\kappa]\), \(\kappa=\sqrt{(1+e)/(1-e)}\). Let \(u_0,v_0\) be the true square coordinates of \(W\). In their common unit square the summed physical energy density is precisely the conductivity trace. Consequently the initial summed squared energy error in the true \(G_t\) norm obeys
\[
  \eta_0=E_{G_t}(u_0)+E_{G_t}(v_0)-2
       \le \kappa+\kappa^{-1}-2 .
\]
This has order \(e^2\) uniformly, including at both types of square corner.

Starting with either potential \(w_j\), solve only the fixed mixed zero-trace problem
\[
 a_W(c_j,\psi)=a_{G_t}(w_j,\psi),\qquad
 w_{j+1}=w_j-\sqrt{1-e^2}\ c_j .
\]
The operator \(T\) on the zero-trace space defined by \(a_W(Tz,\psi)=a_{G_t}(z,\psi)\) has spectrum in \([\kappa^{-1},\kappa]\). It is self-adjoint in both energy inner products. The spectral radius and energy operator norm of \(I-\sqrt{1-e^2}\,T\) are at most \(e\), since \(\sqrt{1-e^2}\,\kappa=1+e\) and \(\sqrt{1-e^2}/\kappa=1-e\). Thus the two combined \(G_t\) error energies after \(j\) fixed-inverse steps are at most \(e^{2j}\eta_0\). For T18 this is below \(5.2\cdot10^{-20}\) after two and \(2.0\cdot10^{-26}\) after three. For JT54 the corresponding bounds are \(9.2\cdot10^{-21}\) and \(2.0\cdot10^{-27}\). These are rigorous **continuum iteration** bounds. An approximate static potential or each inexact static solve needs its own residual. An error \(\epsilon_j\) in the combined physical energy norm contributes at most \(\sum_{j=1}^k e^{k-j}\epsilon_j\) to the final norm, plus \(e^k\) times the initial norm error. Instead of estimating each correction separately, one may validate the single final pair by the physical excess energy above. Clamping is needed only for the final cap lookup.

Every iterate can also be implemented with finitely many fixed elliptic loads for all continuous times. In \(W\)-orthonormal coordinates write \(I+H=G_t\). The relative conductivity is
\[
 (I+\operatorname{cof}H)\,[1+s]^{-1/2},\qquad
 s=\det(I+H)-1,\quad |s|\le 2e+e^2=:\eta .
\]
Truncating the binomial series after degree \(b\) in \(s\) has conductivity operator error at most \((1+e)\eta^{b+1}/(1-\eta)\). On T18 \(b=4\) gives less than \(2.72\cdot10^{-15}\). Replacing the physical bilinear form in a load by this polynomial costs at most that operator error times the trial potential energy norm in the \(W\) frame, followed by the equivalence factor between energy norms and the stated relaxation factor. In T18 the position degree is 18, so the Gram degree is at most 36, the determinant degree at most 72, and the polynomial conductivity degree at most \(36+72b\). A fixed spatial elliptic inverse acts on its time coefficients one at a time. The same reasoning on each true JT54 cubic interval gives degree at most \(6+12b\). This construction supplies actual time-uniform error control without replacing intermediate times by untested frames or identifying the original material directions with conformal angles.

## Direct verification against one frozen density

The inexpensive positive kernel also turns the real physical area moments into a uniform pointwise certificate. Fix one prescribed positive reference density \(\rho_*\) in the canonical round chart, for example the true initial density, once for the whole refinement. Write \(\rho=\lambda^2\). Then
\[
 (J_m*\rho)(x)=\frac1{4\pi}\int_{\rm physical}J_m(x\cdot Z(p))\,dA(p).
\]
The right side is a polynomial in \(x\) of degree at most \(2m-2\). Its finitely many coefficients are true whole-surface loads. If the trial directions \(\widetilde Z\) come from the two mixed potentials, Cauchy–Schwarz bounds the absolute error of the load **uniformly in \(x\)** by
\[
 \frac{{\rm Lip}_{S^2}(J_m)\sqrt A}{4\pi}
       \|\widetilde Z-Z\|_{L^2(dA)}
 \le (m-1)m^2\sqrt A\,C_P\sqrt{\eta_D}.
\]
Here the four-lune \(L^2\) error is at most \(2\pi C_P\sqrt{\eta_D}\). Also \(\|J_m\|_\infty\le m^2\) by Cauchy–Schwarz in its Legendre expansion and \(|P_l|\le1\). Bernstein's trigonometric inequality along great circles gives \({\rm Lip}_{S^2}(J_m)\le(2m-2)m^2\).

For the spatial tail take \(\|\Delta\rho\|_\infty\le2B^2(1+kB^2+2D^2)\), which follows by differentiating \(e^{2\log\lambda}\) with the bounds above. For a difference of densities one may bound the Laplacian of the difference directly. Enclose the supremum of the difference of the finite load polynomials on the round sphere, add the two chart errors and the tail, and divide by a positive lower bound for \(\rho_*\). This bounds the true relative metric error after genuine conformal registration at every material point. It uses neither differentiation of a noisy material map nor division by the small high-degree Funk multipliers. Whole-time claims still need continuous time enclosures of the loads. The direct loads serve verification, while the oblique lengths have the independent physical controls proved above.

On fixed data, first choose the kernel degree for a desired spatial tail, then improve the two potentials and certified quadrature to the corresponding error, keeping \(\rho_*\) unchanged. The static-inverse estimate above is uniform throughout either complete certified movie. For a family with continuous parameter dependence, fixed finite meshes and uniform space-time quadrature can be used whenever their physical residual bounds are provided. The estimates certify convergence of the evaluator on fixed input. They do not assert that refining the evaluator will remove a positive physical mismatch.

## Physical derivatives of area loads and a full-time geometric budget

In the actual lune let \(\Psi(U,V)\) be a smooth test and \(F_\Psi=\int\Psi(U,V)\,dA\). Multiplicity factors for reflection can be placed in \(\Psi\). With \(w_1=U,w_2=V\), solve two mixed zero-trace adjoint problems
\[
 a_G(p_j,h)=\int(\partial_j\Psi)(U,V)\,h\,dA .
\]
On a smooth physical deformation with metric velocity \(H\), differentiation of the minimizing equation for \(w_j\) gives
\[
 \dot F_\Psi =
 \tfrac12\int\Psi\,\operatorname{tr}_G H\,dA
 -\sum_{j=1}^2\int
 \left[\tfrac12\operatorname{tr}_G H\,\langle dw_j,dp_j\rangle_G
       - H(\nabla w_j,\nabla p_j)\right]dA .
\]
The fixed material boundary parts and their Dirichlet values remain fixed. The formula is valid for the energy solutions including the corners, by differentiating the coercive weak problems. A weighted sum of any number of loads combines into just one \(\Psi\), so its gradient with respect to every world-position parameter uses the same two adjoints. At a finite triangulation the same computation differentiates the actual discrete load if the same quadrature is used in its value and derivative.

The [T18 physical calculation](../scripts/r940_change_nine_physical_fields_on_the_degree_eighteen_sphere_by_the_mixed_harmonic_area_moment_jacobian.py) fits the 21 square modes \(\tfrac12[\cos(n\pi U)\cos(m\pi V)+(-1)^{n+m}\cos(m\pi U)\cos(n\pi V)]\), \(0\le m\le n\le5\). These are invariant under the horizontal mirror of the physical lune. It changes each Cartesian world coordinate by the genuine odd scalar function
\[
 x_i\longmapsto x_i+\sum_{k=1}^{3}c_{ik}(t)\sin(k x_i).
\]
It uses the original T18 initial loads on the same spatial grid as reference, checks the derivative against independently recomputed two-sided shape differences at one time, and tests coarse-grid controls directly on a separate fine mesh. The [actual controls request](https://github.com/Rogerhu12/math-research-public/commit/8334b9c340529c32bfc8cb3458a63e8a81c78bfd) distinguishes a newly fitted fine-grid change from this independent transfer of the coarse physical controls.

There is a continuum geometric guarantee for every accepted choice of these controls, including continuous interpolation. Set \(a=\max_i\sum_k k|c_{ik}|\), \(b=\max_i\sum_k k^2|c_{ik}|\) and enforce \(\max(a,.29902b)\le10^{-4}\). The ambient map is a diffeomorphism, its first singular values lie between \(1-a\) and \(1+a\), and its differential is \(b\)-Lipschitz. For two old feet the transformed normal chord bound follows by Taylor expansion at the first foot: its normal component from the old linear term is at most \((1+a)\lvert q-p\rvert^2/(2R)\), since the new normal annihilates the transformed old tangent plane. The remainder is at most \(b\lvert q-p\rvert^2/2\). Comparing with the squared new chord gives new reach at least \((1-a)^2/((1+a)/R+b)\). For the T18 source \(R=.29902\), this exceeds .29890. The original initial image gives \(D_0<2.98824\), hence the entire perturbed movie meets the one-tenth tube rule. Relative to the same original \(W\) the full-space, full-time error is below .000811 by multiplying \(1\pm.000610\) by \((1\pm a)^2\). Take the coefficients zero at both endpoints and in a late neighborhood of one, interpolating linearly between the selected interior samples and zero before that neighborhood. The budgets are convex, and the original simultaneous marked and unmarked displacements on the unchanged late neighborhood apply. The generic guarantee does not assert an improvement in the complete metric error or give any sampled load values before the actual return.

## Uniform density estimates for the whole thick three-mirror class

There is also a bound that uses only true area \(A\), reach \(R\) and antipodal symmetry in the canonical chart. For a physical cap of round angular radius at most \(\pi/2\), let \(a\) be its physical area and \(P\) the physical length of its boundary. The antipodal map is an isometry and interchanges complementary hemispheres. Hence \(a\le A/2\) and every full hemisphere has area \(A/2\). Put
\[
 I(a)=\max\left\{2R\min\!\left(\pi,\operatorname{arcosh}\left(1+\frac{a}{2\pi R^2}\right)\right),
               \sqrt{\max(0,a(4\pi-a/R^2))}\right\}.
\]
Then \(P\ge I(a)\). The second term is the Bol disk inequality. For the first, the intrinsic injectivity radius of a smooth closed embedded surface of reach \(R\) is at least \(\pi R\). Indeed the conjugate-radius bound follows from \(K\le1/R^2\), and any closed intrinsic geodesic has length at least \(2\pi R\) by its space curvature bound and Fenchel. Apply the injectivity-radius lemma. If \(P\) is below the proposed first term, the entire boundary is contained in an intrinsic ball of radius slightly greater than \(P/2\) centered at one boundary point. That radius may be chosen below \(\pi R\) so that the ball is a disk. The curvature lower bound gives its area at most \(2\pi R^2(\cosh(\operatorname{radius}/R)-1)<a\). Its exterior is connected and has area larger than \(A/2\). It must be on the opposite side of the cap boundary. This puts the whole capped region in the disk, contradicting its area.

For the physical area \(a(s)\) inside a stereographic disk of radius \(s\le1\) we therefore have \(2\pi s a'(s)\ge I(a(s))^2\), with \(a(1)=A/2\). Integrate from \(s\) to one, subtract the logarithmic singularity and use \(a(s)/(4\pi s^2)\to\lambda(n)^2\). This gives
\[
 \lambda(n)^2\le\frac{A}{8\pi}
 \exp\!\int_0^{A/2}\left(\frac{4\pi}{I(a)^2}-\frac1a\right)\,da .
\]
The integral is finite at zero by the Bol term. It applies to smooth physical metrics or smooth approximations for which the injectivity and curvature estimates have been established. Actual cap-area data give considerably tighter constants.

For an exactly equal-area family let \(\mu_t=(Z_t)_*dA_t\) be the area measure, of total mass \(A\), in the labeled round coordinates. For the unnormalized \(W_1\) transportation cost \(\tau=W_1(\mu_t,\mu_0)\), one feasible transport plan gives an upper bound. Taking \(f=\rho_t-\rho_0\) and \(H\ge\|\Delta f\|_\infty\), the positive kernel estimate now reads
\[
 \|f\|_\infty\le\frac{\pi^2 H}{2(m+1)^2}+
                       \frac{(m-1)m^2}{2\pi}\tau.
\]
This uses the Lipschitz bound of \(J_m\) and the physical probability normalization \(d\mu_{\rm rd}=d\sigma/(4\pi)\) in its convolution. The physical measures in \(\tau\) have mass \(A\). Optimizing in the integer \(m\) gives an explicit \(O_H(\tau^{2/5})\) modulus as \(\tau\downarrow0\). The trial chart contributes at most \(\sqrt A\|\widetilde Z-Z\|_{L^2(dA)}\) per measure to the transport cost. Replacing each trial direction by a cell representative moves an additional mass times cell diameter. A finite feasible nonnegative shipment between the two cell histograms then certifies the remaining term. Dividing the final density error by a positive lower bound on the frozen initial \(\rho_0\) gives the whole metric bound. These are sufficient tests for the equal-area T18 modification on a fixed input. A successful tiny transportation cost on that motion has not yet been certified.

There is a converse for an equal-area film already registered on common mirror material. Suppose \(q^{-1}G_0\le G_t\le qG_0\), with \(q=(1+e)/(1-e)\), as holds if both are within \(e\) of any one fixed material tensor. In the true square of \(G_0\), the summed energy excess of its own potentials measured by \(G_t\) is at most \(q+1/q-2\). In the canonical round chart of \(G_0\) let \(\lambda_0\le B_0\). Comparison of the physical masses and of the two energy norms gives \(C_{P,t}^2\le q^2 B_0^2\). Applying the square-coordinate estimate, then coupling the common mass of \(dA_t,dA_0\) via the identical material points, gives
\[
 W_1(\mu_t,\mu_0)\le
 2\pi q B_0\sqrt A(\sqrt q-1/\sqrt q)+\pi A e .
\]
For the last term use equal total area and the density ratio in \([1/q,q]\), which give total-variation mass at most \(A(q-1)/(q+1)=Ae\), and the unit round diameter \(\pi\). Thus for thick equal-area films on the same labeled mirror action, a vanishing common tensor error and a vanishing canonically registered area transport cost imply one another, with the global density regularity bound used in the reverse direction. This does not identify the time-dependent action of an arbitrary unmarked registration. The six canonical mirror-intersection marks retain their physical positions when the chart itself is used to re-register.


## Exact area throughout the nine-field physical film

The physical controls above can be followed by an exact correction at every time. Retain the published initial sphere and keep all controls zero on a neighborhood of the terminal time before this correction. Use the exact initial area \(A_0\), let \(A'_t\) be the area of the nine-field image \(Y_t\), and set \(Z_t=d_tY_t\), \(d_t=\sqrt{A_0/A'_t}\). Both endpoint factors are one because the original terminal image is a rotation of the initial image. If decimal controls are imported, impose the exact norm budget at the knots by multiplying the three-by-three array by \(\min(1,10^{-4}/\max(a,Rb))\), with multiplier one at the zero array. Linear interpolation of the resulting controls retains the bound.

The [directed area estimates for the actual T18](https://github.com/Rogerhu12/math-research-public/commit/0870fe64c3132e4eec8e4826c549b8739ad83381) give \(A_0>23.548645811\) and \(-.000156829<A_t-A_0<.000634128\). The two ambient singular-value bounds imply
\[
 (1-a)^2A_t\le A'_t\le (1+a)^2A_t .
\]
Taking \(a\le 10^{-4}\) yields \(.9998865474<d_t<1.0001033403\). The pre-scaling reach bound exceeds .29890041890. Hence all scaled images have reach greater than .29886650, above one tenth of their unchanged initial diameter bound 2.98824. Relative to the same fixed \(W\), the two factors bounding the metric are \(d_t^2(1-a)^2(1-.000610)\) and \(d_t^2(1+a)^2(1+.000610)\). Their deviations below and above one are less than .00103658 and .00101700, respectively. These estimates hold at every material point and time, for any control array within budget.

The terminal marked witness exceeds .89711524107 and therefore .30021525 times the initial diameter. It persists strictly on a late time interval. There the raw controls vanish. The ratio of the positive first and second axis intercepts is unchanged by \(d_t\). For the actual T18 it is a nonconstant rational function of \(t\), since the nineteen positions interpolate as a polynomial in \(1-2t\) and the endpoints exchange unequal intercepts. The three mirror actions and injectivity identify these intercepts with fixed material marks. The [finite list of three-mirror placements](R940-three-material-reflections-give-the-exact-marked-optimum-and-allow-a-sign-changing-waist.md#finitely-many-placements-within-an-unmarked-congruence-class) consequently allows congruence to the initial image at only finitely many late times. At another time in the same interval both marked inequalities and positive unmarked distance hold. This argument uses the ratio because the new area scale can vary on that interval.

The corrected film has exactly one total area. Positive spatial scaling preserves the two true mixed harmonic potentials and multiplies each area load, including the constant load, by \(d_t^2\). Thus the dimensionless loads \(F_\Psi/F_1\) of the rescaled film are precisely the ratios for the original control output. The physical approximation of those ratios and the residual over the full continuum of directions still require their own evaluation. The same equalities hold for consistently scaled piecewise flat meshes, where each face area scales by \(d_t^2\) and each face stiffness is invariant.

Finally, if canonical registration is used to represent a physical movie on one fixed smooth material sphere, a family of positive \(C^1\) registration maps continuous in \(C^1\) can be approximated uniformly in \(C^1\) by smooth registrations continuous in time. On the smooth sphere smooth the coordinate representation in a fixed equivariant embedding, average using the reflection actions, and project back to the sphere in a common tubular neighborhood. Positive Jacobian and degree one persist. The isolated two-axis fixed marks stay fixed by equivariance and uniform closeness. Composing the original \(C^2\) physical embeddings with these maps keeps the same images and costs arbitrarily little in a strict Gram window. It supplies admissible finite-accuracy \(C^2\) material maps even when only \(C^1\) control of the computed registration has been established. Regularity of an exact limiting map requires a separate argument.


## The square loads give exactly the spherical negative Sobolev norm

Use the true normalized three-mirror charts of two equal-area spheres, \(A\) their common physical area, and \(d\nu_i=\rho_i\,dA_{\rm rd}/A\) on the unit round sphere. Write \(Q=[0,1]^2\) for the canonical square. Its inverse round map \(Z\) has scale \(q=|dZ|\). The probability on one complete lune has square density \(\sigma_i=4q^2(\rho_i\circ Z)/A\). Set
\[
 R_{nm,i}=\int_Q\cos(n\pi U)\cos(m\pi V)\sigma_i\,dU\,dV,\qquad
 \gamma_0=1,\quad\gamma_j=\sqrt2\ (j>0).
\]
Use round area, with no division by \(4\pi\), in the Dirichlet seminorm of a test function. The full norm dual to that seminorm on zero-mass measures satisfies the identity
\[
 \|\nu_1-\nu_0\|_{\dot H^{-1}(S^2)}^2
 =
 \frac14\sum_{n,m\ge0,\ (n,m)\ne(0,0)}
 \frac{\gamma_n^2\gamma_m^2(R_{nm,1}-R_{nm,0})^2}{\pi^2(n^2+m^2)} .
\]

Indeed the measures are invariant under both vertical mirrors. Averaging a test by these two reflections preserves its integral difference and contracts its Dirichlet norm. For an invariant test the norm squared on the sphere is four times its flat Dirichlet energy on the square, by two-dimensional conformal invariance. Conversely a square test extends evenly across both sides of the physical lune to a spherical energy test. Conformal changes of chart at the four marked points preserve finite energy and isolated points have zero capacity. One may first take bounded smooth square tests and use density after extension. Thus the spherical dual norm is one half the square dual norm. The Neumann cosine basis gives the identity. The additional horizontal mirror sends \((U,V)\) to \((1-V,1-U)\), hence \(R_{mn}=(-1)^{m+n}R_{nm}\). The actual 21 symmetric modes through \(0\le m\le n\le5\) contain the entire rectangular truncation, including its constant. Off-diagonal terms occur twice in its squared norm. This gives fixed positive weights for fitting the twenty nonconstant physical loads.

Here is a uniform tail for any given \(D\). If \(\|\Delta(\sigma_1-\sigma_0)\|_{L^2(Q)}\le M\) in the domain of the Neumann Laplacian, the part of the *spherical* norm above \(D\) is at most
\[
       \frac{M}{2\pi^3(D+1)^3}.
\]
Square the bound and add it to the observed squared norm through \(D\). The estimate follows from Parseval since every omitted Neumann eigenvalue is at least \(\pi^2(D+1)^2\). Reflection gives the required weak Neumann trace: the area density extends evenly to the reflected squares. At the branch corners the round inverse is analytic in an ordinary stereographic chart and its squared speed has a quadratic zero. Thus the estimate does not impose a positive lower bound on that speed.

For explicit inputs put \(H=\|\Delta_{\rm rd}(\rho_1-\rho_0)\|_\infty\), \(G=\|\nabla_{\rm rd}(\rho_1-\rho_0)\|_\infty\), \(B_2=\|\rho_1-\rho_0\|_\infty\), or substitute the sums of the corresponding individual bounds from the physical cap estimates above. One may use
\[
 M=\frac{4L_0^4}{A}(16H+96G+144B_2).
\]
To verify this, choose the stereographic coordinate \(\xi=\zeta\) or its reciprocal so that \(|\xi|\le1\). The inverse square map obeys \(|(\xi')^2|=L_0^2|1-\xi^4|\) and \(|\xi''|=2L_0^2|\xi|^3\). Hence \(q=2|\xi'|/(1+|\xi|^2)\le2L_0\) and \(|\nabla q|\le6L_0^2\) off the finitely many zeros. It follows that \(|\nabla(q^2)|\le24L_0^3\). On the regular locus, \(\Delta(q^2)=4|\nabla q|^2-2q^4\) from unit round curvature, so \(|\Delta(q^2)|\le144L_0^4\), also at the branch points by the smooth expression for \(q^2\). The product rule for \(4q^2[(\rho_1-\rho_0)\circ Z]/A\), together with conformal invariance of the scalar Laplacian, gives the displayed \(M\). Bounded weak Laplacians suffice by approximation or the weak product rule on reflected squares.

The same norm directly bounds the density and thus the complete metric. For the positive round kernel above put \(n=2d-2\) and \(K_x(y)=J_d(x\cdot y)/(4\pi)\), using its even symmetrization if desired. Every harmonic multiplier has absolute value at most one by positivity and normalized mass. The addition formula yields
\[
 \|\nabla K_x\|_2^2\le
 \frac{1}{4\pi}\sum_{j=0}^n(2j+1)j(j+1)
 =\frac{n(n+1)^2(n+2)}{8\pi}.
\]
Consequently, with \(\tau=\|\nu_1-\nu_0\|_{\dot H^{-1}(S^2)}\),
\[
 \|\rho_1-\rho_0\|_\infty
 \le\frac{\pi^2H}{2(d+1)^2}
     +A\sqrt{\frac{n(n+1)^2(n+2)}{8\pi}}\,\tau .
\]
Optimizing the integer \(d\) gives order \(\sqrt{AH\tau}\) at small \(\tau\) for fixed positive \(A,H\). A lower bound for the initial \(\rho_0\) converts this to relative error on one fixed initial metric. A certified finite load test requires temporal and spatial enclosures of the observed moments as well as the tail. Twenty sampled moments alone give only the lower part of the negative Sobolev norm.

The area loads can be evaluated without approximating the world by flat triangles. The [Cartesian-jet evaluator](../scripts/r940_price_the_equal_area_t18_harmonic_loads_from_its_actual_cartesian_first_derivatives.py) integrates the true Gram tensor and area density on a common rectangular material grid, merges the coincident polar nodes, and solves both conforming bilinear mixed problems. It fits directly to the weights in the identity above after dividing by the physical area before taking its derivative. It checks the two-coordinate energy excess against the quadrature of the nonnegative squared Cauchy–Riemann defect. For arbitrary admissible trial coordinates the continuum identity follows from \(\int_Q dU\wedge dV=1\) with positive square orientation. Mixed boundary traces force the oriented boundary integral to one even for a folded trial map. An enclosure of the squared defect on the **true** world therefore bounds the energy error without cancellation between two quantities near two. Floating-point quadrature of that defect is an internal check until enclosed.


## All-time control of the nonlinear loads of the actual time polynomial

The T18 physical positions are degree eighteen in \(1-2t=\cos\theta\). Although its mixed harmonic coordinates involve inverting an elliptic operator and are not finite trigonometric polynomials, their normalized area loads have an explicit exponential time tail. This section concerns the original T18 positions and their positive area rescalings. The nine added sine fields alter this time dependence and require a new strip estimate.

Use the static true square of the initial sphere. In its orthonormal frame the tensor \(I+H_\theta\) of the physical time \(\theta\), relative to \(G_0\), satisfies \(\|H_\theta\|\le e_0=2e/(1-e)\) with \(e=.000610\). Each matrix entry has time degree at most 36 on the whole real circle. For \(|\operatorname{Im}\theta|\le\eta\) the complex operator norm is therefore at most \(u=e_0\exp(36\eta)\) for \(H_\theta\). Apply the maximum principle to each scalar polynomial obtained by fixing two unit complex test vectors and multiplying the corresponding Laurent polynomial by the appropriate monomial. This works in every material frame with a common bound.

Put \(v=2u+u^2\) and take \(v<1\). The determinant is in the complex disk of radius \(v\) about one. Take the square root positive on the real locus. The complex conductivity relative to the initial square obeys
\[
 C=\frac{I+\operatorname{cof}H}{\sqrt{\det(I+H)}},\qquad
 \|C-I\|\le \delta=\frac{1+u}{\sqrt{1-v}}-1 .
\]
For \(\delta<1\), the mixed zero-trace Dirichlet forms are invertible by a single Neumann series in the initial energy space. Both complex square potentials are holomorphic in that space, and \(\|\nabla(U_\theta-U_0)\|_2,\|\nabla(V_\theta-V_0)\|_2\le s=\delta/(1-\delta)\). The initial potentials are the ordinary real square coordinates. Neither their Dirichlet data nor the space of zero-trace tests varies with time.

For completeness, a square function \(h\) vanishing on its two Dirichlet sides satisfies \(\|h\|_p\le2\sqrt p\,\|\nabla h\|_2/\pi\) for \(p\ge2\). Extend it oddly through these sides and evenly through the other sides to the flat torus of side two and normalized area. The extension has mean zero. Hausdorff–Young and Cauchy–Schwarz with the gradient weights give the factor \(\big(\sum_{k\ne0}|k|^{-2p/(p-2)}\big)^{1/2-1/p}/\pi\); the \(p=2\) case uses Poincaré. The lattice square shells contain \(8j\) points of radius at least \(j\), giving a sum bounded by \(2p+4\). Applying the bound to each potential difference and expanding the hyperbolic cosine yields
\[
 \int_Q \exp\{\pi[n|U_\theta-U_0|+m|V_\theta-V_0|]\}
 \le2\exp\{8(n+m)^2s^2\}.
\]
Indeed \((2j)!\ge j!\,j^j\). This absolute integrability also justifies holomorphic dependence of each cosine product integral by its locally uniformly convergent expansion in the energy-space functions. The initial area density in the square is at most \(4L_0^2 B_0^2\), where \(\lambda_0\le B_0\) is the initial true round density factor. The complex relative area multiplier has modulus at most \(\sqrt{1+v}\) and its real part is at least \(\sqrt{1-v}\), so the normalized total area denominator has no zero. Consequently each normalized load on the strip has modulus bounded by
\[
 M_{nm}=\frac{32L_0^2 B_0^2}{A_0}
          \sqrt{\frac{1+v}{1-v}}\,\exp\{8(n+m)^2s^2\}.
\]

Here all constants can be priced without an accurate prior computation of the initial chart. The physical cap bound above gives \(B_0^2<\exp(68)\) for \(R=.29902,\ A_0<23.548647\). To check, put \(x=a/(2\pi R^2)\) in that bound. From 0 to 1 the Bol expression gives an integral at most \(\log 2\). The upper integration limit is less than 21. On the five ranges with endpoints \(1,2,4,7,11,21\), bound \(\min(\pi,\operatorname{arcosh}(1+x))\) below by \(1.30,1.75,2.28,2.75,\pi\) and drop the negative integrand term. The remaining integral is less than \(67.10-\log2\). The initial prefactor \(A_0/(8\pi)<1\). For \(\eta=.0838\), these bounds give \(u<.02494,\delta<.05184,s<.05468\) and \(M_{nm}<\exp(72)\) for all \(0\le m\le n\le5\).

A bounded holomorphic strip function has Fourier coefficients bounded by \(M_{nm}e^{-|j|\eta}\). The exact T18 exchange of the two vertical axes sends the square coordinates to \((V,U)\) up to the natural three mirrors. Hence \(R_{nm}(\pi-\theta)=R_{mn}(\theta)=(-1)^{n+m}R_{nm}(\theta)\); \(R_{nm}(-\theta)=R_{nm}(\theta)\) follows from the physical time polynomial. Exactly 649 equally spaced values on \([0,\pi/2]\) therefore fill a 2,592-point circle including the shared endpoints. Use the kernel
\[
 V=\frac{1395F_{1395}-1190F_{1190}}{1395-1190}
\]
where \(F_j\) is the normalized Fejér kernel with multipliers \((1-|k|/j)_+\). The discrete convolution has norm at most \(2585/205<12.61\) at every real angle, since both nonnegative Fejér kernels have discrete mass one at any shift. It reproduces every Fourier mode through 1190 since \(1190+1395<2592\). If each measured load at the 649 physical times has absolute error at most \(b\), the reconstructed continuous trace has uniform error at most
\[
 12.61\, b+
 (1+2585/205)\frac{2\exp(72-1191\cdot.0838)}{1-\exp(-.0838)}
 < 12.61\,b+2.9\cdot10^{-10}.
\]
This is a sampling theorem for the *true normalized harmonic loads*. It does not use the previously sampled areas or mirror perimeters as harmonic data. An independently bounded \(B_0\) can substantially reduce the required number of harmonic solves. For the JT54 raw cubic movie the same strip argument applies separately to every physical cubic span after writing its local parameter as \((1-\cos\theta)/2\). The relative Gram degree is then six, and the corresponding \(e=.000457\) and its own initial chart must be used.


### Seven physical clocks with the actual Cartesian material derivatives

Two computations compared the same 21 normalized cosine area tests through degree five at clocks \(j=0,6,\ldots,36\), with physical \(t=(1-\cos(\pi j/36))/2\). The constant coefficient vanishes after normalization. Both kept the two endpoint worlds fixed, capped the nine-field ambient derivative budget at \(10^{-4}\), and measured the negative Sobolev norm defined above. The changes at interior clocks use their own recomputed positions, areas and harmonic coordinates.

The triangle cotangent calculation on \(96\times64\) material sites gave a maximum over these seven clocks of \(0.000081251552821\) before and \(0.000080583852181\) after applying the fitted physical fields. This maximum occurred at clock 30. Transferring the coarser grid's controls to the fine grid there gave \(0.000081094312785\). On \(48\times32\) sites the original maximum was \(0.00032324296557\). The two directional centered-difference checks of the moment derivatives gave discrepancies \(1.51\,10^{-9}\) and \(2.58\,10^{-9}\). [Physical run 49013897335](https://github.com/Rogerhu12/math-research-public/actions/runs/49013897335)

A separate computation assembled the finite-element energy from actual Cartesian spatial derivatives of the T18 film. It used radial Gauss integration, the actual angular derivatives on each panel, and independent harmonic-coordinate solves on each changed geometry. On its \(40\times28\) grid with four radial nodes per cell, clock 6 changed from \(0.0000078577748645\) to \(0.0000078275770049\). The \(24\times16\) control reevaluated there gave \(0.0000078294640894\). At clock 12 the corresponding values were \(0.0000089464357066\), \(0.0000089443752222\) and \(0.0000089444744404\). The fine-grid directional derivative discrepancy was \(9.44\,10^{-10}\). On this seven-clock test the largest value was at the frozen terminal world, \(0.000011920195277\), so the physical changes reduced several interior residuals while the maximum stayed fixed. The coarser independent assembly gave \(0.000012392469716\) there. The finite-element and integration errors still require directed bounds to infer a continuum value. The Cartesian moment subtask returned both complete grids before a separate JT54 area integration in the same job stopped at its conductivity subdivision limit. [Physical run 49016968093](https://github.com/Rogerhu12/math-research-public/actions/runs/49016968093)


### Direct Neumann reconstruction from physical Gaussian curvature

Use the actual normalized harmonic square \(Q=[0,1]^2\) of the lune cut out by the first two material mirrors. Write its physical metric as \(e^{2u_t}(dx^2+dy^2)\) and \(k_t=K_t e^{2u_t}\). The factors at certain corners can vanish or be singular in these square coordinates. All surfaces use the same inverse square-to-round conformal map. The difference \(v=u_t-u_s\) is the pullback of the difference of their regular round log factors. The two fixed straight edges at each corner have identical angle data at the two times. Reflection across their geodesic edges gives homogeneous Neumann data for \(v\), and no corner mass remains in the difference. Equivalently, subtract the two curvature equations on the round sphere before conformally mapping to the square. In weak form
\[
                -\Delta_Q v=k_t-k_s,\qquad \partial_\nu v=0 .
\]
The square covers one quarter of the sphere. For \(\phi_{nm}(x,y)=\cos(\pi n x)\cos(\pi m y)\), extend the test across the two bounding material mirrors. For \(n+m>0\),
\[
 \int_Q v\phi_{nm}
 =\frac{\int_{M_t}K_t\phi_{nm,t}\,dA_t-\int_{M_s}K_s\phi_{nm,s}\,dA_s}
        {4\pi^2(n^2+m^2)} .
\]
The tests are evaluated in **each physical sphere's own harmonic chart**. Orientation at the reflected lower half must be included when obtaining square area directly from the determinant of the two harmonic gradients. The third mirror relates different coefficients. No third factor of two belongs in the formula. The integrals of \(k_t\) over the square are all \(\pi\).

Let \(v_0=v-\int_Q v\) for this paragraph. With \(d\mu_s\) the physical area probability of the reference lune,
\[
 v=v_0+\tfrac12\log(A_t/A_s)-\tfrac12\log\int_Q e^{2v_0}\,d\mu_s .
\]
After positive similarity to equal total areas the middle term vanishes. This reconstructs the full relative conformal metric from curvature measurements and one area value.

A finite estimate follows directly from the positive Neumann heat semigroup. Let \(B=\|k_t-k_s\|_\infty\), \(M=\|k_t-k_s\|_1\), \(\lambda_{nm}=\pi^2(n^2+m^2)\), and \(\gamma_{nm}=(1+\mathbf1_{n>0})(1+\mathbf1_{m>0})\). From the measured scalar products of \(k_t-k_s\) form
\[
 P_{\tau,D}=\sum_{0<\max(n,m)\le D}
     \frac{\gamma_{nm} e^{-\tau\lambda_{nm}}}{\lambda_{nm}}\,
           \langle k_t-k_s,\phi_{nm}\rangle\,\phi_{nm}.
\]
For \(D\ge1,\tau>0\),
\[
 \|v_0-P_{\tau,D}\|_\infty
 \le \tau B+
       \frac{6M e^{-\pi^2\tau D^2}}{\pi^4\tau D^2}.
\]
Indeed the heat smoothing error is at most \(\tau B\) by integrating its time derivative. The square shell of index \(j\ge1\) has \(2j+1\le3j\) elements. Use \(\gamma_{nm}\le4\), then
\(\sum_{j>D}e^{-a j^2}/j\le\int_D^\infty e^{-a x^2}dx/x\le e^{-aD^2}/(2aD^2)\).
Directed errors in individual curvature coefficients add with their displayed absolute weights. The log normalizing integral is Lipschitz with constant one for perturbations of \(v_0\) in the uniform norm after its factor \(1/2\). Thus an error \(b\) on the centered log factor costs at most \(2b\) on \(v\), or \(4b\) on the full log area ratio. For T18, \(B\) is finite since the squared derivative of the fixed inverse square map is bounded and the true round density is bounded. A practical high-frequency enclosure still requires a numerical bound on \(B\) in the actual charts, globally or by smaller patches.

### One common conformal metric and physical similarities

The logarithm to use for optimization is \(f_t=2(u_t-u_0)\), continuous even at the marked square corners. Suppose first that every positive physical similarity and every positive common conformal comparator in this fixed chart are allowed. Put \(d_{ts}=\max_x[f_t(x)-f_s(x)]\). For an error \(0\le e<1\), a continuous scale at every time and a continuous comparator achieve the non-strict two-sided metric bound if and only if every finite cycle of times satisfies
\[
 \sum_{i=1}^{m}d_{t_{i+1}t_i}\ \le\
        m\log\frac{1+e}{1-e},\qquad t_{m+1}=t_1 .
\]
The supremum of the mean cycle weights is consequently \(D_*\), with optimal error \(\tanh(D_*/2)\). To prove it, write \(D=\log[(1+e)/(1-e)]\) and take the physical similarity \(e^{-a_t/2}\). At each material point the interval of legal log-metrics is nonempty exactly when \(a_t\ge a_s+d_{ts}-D\) for all \(t,s\). These inequalities imply the cycle conditions. Conversely take \(a_t\) to be the supremum of the weights of all finite paths ending at \(t\), allowing the empty path of weight zero and using edge weights \(d_{ts}-D\). Closing each path by one edge bounds these suprema uniformly. Extending any path proves all of the inequalities. Uniform continuity in \(t\) follows by changing only the last endpoint of a positive-length path, with a time modulus uniform in its penultimate endpoint, then taking the maximum with zero. Subtract \(a_0\) to preserve initial scale. The common log-metric can be taken midway between the continuous upper and lower endpoints of its interval. At a strictly larger tolerance it can be uniformly smoothed.

A prescribed closed interval \(l_t\le a_t\le h_t\) of allowed scales also fits this test. Add a vertex of fixed value zero, an edge from it to \(t\) of weight \(l_t\), and an edge back of weight \(-h_t\). Check the ordinary nonpositive cycle condition for these weights and \(d_{ts}-D\). Normalizing the value at the new vertex yields the requisite potentials. For continuous \(l,h\) the same last-edge argument gives continuity, including a prescribed initial scale by a singleton interval. The scale intervals may incorporate an independently required lower reach, initial diameter or marked-motion estimate when these truly follow from those bounds. If area alone has already fixed each scale, directly evaluate the range of \(f_t-a_t\) at every point. A cycle-price bound by itself does not certify the geometry of a chosen scale.

On finitely many sampled times the maximum mean cycle can be computed from their pairwise directional maxima and checked by substituting the resulting potentials back into the original range inequalities. The [Cartesian implementation](../scripts/r940_price_the_equal_area_t18_harmonic_loads_from_its_actual_cartesian_first_derivatives.py) computes \(K\,dA\) from the two true physical derivatives and the second form of the original or changed world, and compares the Neumann inversion with independently assembled coefficients of the direct log density from \(\det D(U,V)\). It records any quadrature area of reversed harmonic-coordinate triangles. A sampled cycle price still needs material quadrature, time interpolation and a directed high-mode bound to establish a continuum error.

### Uniform log-potential recovery from a trial chart, allowing folds

Let $F$ be a true normalized harmonic map of one square sector, let $H$ be a trial map into the same unit square, and let $\nu=K\,dA$ be its signed physical curvature. Write $T=|\nu|(\mathrm{sector})$. Assume the true square push-forward $F_*|\nu|$ has density at most $B$ and put $D=4\int|F-H|^2\,d|\nu|$. The scalar $D$ is bounded by the two Dirichlet energy errors and the curvature, metric and Poincaré constants established above. A trial that leaves the square can be clipped componentwise. Four mirror copies place the measures on the flat torus of side two. The density bound remains $B$, the mass becomes $4T$, and the squared transport cost is at most $D$.

Write $a=1/2$, $r$ for torus distance from a query point, and $G$ for the mean-zero periodic inverse of $-\Delta$. For $0<\alpha\le a$, define the explicit bounded kernel
$$
 G_\alpha=G-(2\pi)^{-1}\log^+(\alpha/r).
$$
A constant in this kernel can be fixed by using the same torus convention throughout; additive constants disappear from the centered shape. Uniformly in the query point, the error between the true signed potential $G*F_*\nu$ and the computable trial potential $G_\alpha*H_*\nu$, both taken after reflection, is at most
$$
 4\sqrt{TD}+\frac{\sqrt D}{2\pi}
 \left[\sqrt{\pi B L}+\sqrt{4\pi B L+D\alpha^{-4}}\right]
 +\frac{B\alpha^2}{4},\qquad L=1+2\log(a/\alpha).
$$
When $B,D>0$, the choice $\alpha=\min(a,(D/B)^{1/4})$ makes the error $O(\sqrt{D\log(1/D)})$ on a fixed bounded input as $D\downarrow0$. This estimate needs only the true density bound. The trial map may fold or concentrate mass on a point.

For the smooth part write $G=H_0+(2\pi)^{-1}\log^+(a/r)$. One has $\operatorname{Lip}H_0<2$. Indeed the periodic heat kernel split at time one gives for each lattice image in the short-time contribution a radial absolute derivative $e^{-r^2/4}/(2\pi r)$. After subtracting the displayed log, the central image derivative is at most $1/\pi$. On the centered fundamental square the other images contribute at most
$$
 (2\pi)^{-1}\sum_{n\ge1}8n\,e^{-(2n-1)^2/4}/(2n-1).
$$
The first three exponential factors are below $.8,.11,.002$, and the remaining terms are bounded by $(32/7)e^{-49/4}/(1-e^{-8})$ before the factor $1/(2\pi)$. The long-time Fourier derivatives sum to at most $(4\pi)^{-1}\sum_{n\ge1}8e^{-9n^2}$. These elementary bounds give a sum below $1.5$. The continuous torus remainder obeys the same Lipschitz bound across the boundaries of the fundamental square. Cauchy–Schwarz now gives the first term of the error.

For the log part consider the two positive push-forwards of $|\nu|$. At radius $r\le a$, the trial mass in a ball is at most the true mass in the concentric $2r$-ball plus $D/r^2$, hence at most $4\pi Br^2+D/r^2$. The squared endpoint gradient majorant $\mathbf1_{r\le a}/(r\vee\alpha)^2$ integrates to at most $\pi B L$ on the true side and $4\pi B L+D\alpha^{-4}$ on the trial side. The latter estimate follows by writing the integral as $\mu(B_a)/a^2+\int_\alpha^a2\mu(B_r)\,dr/r^3$. The difference of truncated logs is bounded by the endpoint distance times the sum of the two corresponding one-sided gradient majorants before squaring. Cauchy–Schwarz gives the second term. The true omitted log integrates in absolute value to at most $B\int_0^\alpha r\log(\alpha/r)\,dr=B\alpha^2/4$. Apply the result separately to each physical time and the reference time, then use the same area normalization as in the previous section.

On the actual T18 movie a new endpoint option also retains all six axis labels while allowing the physical terminal shape to move. For each Cartesian wave component $e_i\sin(k_i x_i)\prod_{j\ne i}\cos(k_jx_j)$ impose zero sum of its coefficients at each fixed pair $(i,k_i)$. This makes the displacement identically zero on all three axes. With initial world fixed, endpoint derivative budget $10^{-4}$ and original equal endpoint areas, the terminal positive area-normalizing scale lies in $[(1+10^{-4})^{-1},(1-10^{-4})^{-1}]$. Each centered endpoint axis radius is below $1.495$ by the published diameter and its quarter-turn equivalence. Its change is below $.000150$, less than the original marked margin $.897115241073-.3(2.98824)>.000643$. The unchanged axis ratio through time and the finite choices for matching the initial mirror axes give a noncongruent time arbitrarily near the endpoint. The existing $10^{-3}$ interior derivative budget still pays its own global tube and coarse fixed-metric price. A bound on the continuum curvature density and directed chart-energy and integration errors are still required to turn a numerical log price into a continuum certificate.

A single chart-scale mass estimate gives the true density bound used in this calculation. Let $A_y(h)$ be the integral of physical area on a Euclidean $h$-disk in the period-two reflected chart, with $0<h<1$, and let $k=R^{-2}$. If $A_y(h)\le A_*<4\pi/k$ for all centers, then
$$
 \|F_*|\nu|\|_\infty \ \le\
 k\frac{A_*}{\pi h^2(1-kA_*/(4\pi))}.
$$
Indeed the squared boundary length is at most $2\pi v A_y'(v)$ by Cauchy–Schwarz and at least $4\pi A_y(v)-kA_y(v)^2$ by the disk isoperimetric inequality. Integration from $v=0$ gives the claimed upper bound on the central area density, with value zero at a branch point. At each smooth-side vertex of the original lune, the reflected square pulls back the physical metric by a holomorphic quadratic branch. The conformal area density $m$ has a zero, and the resulting curvature atom is nonpositive. Equivalently apply Bol's inequality to positive $m+\epsilon$: away from the isolated zero, the identity for $\Delta\log(m+\epsilon)$ gives $-\Delta\log(m+\epsilon)\le2k(m+\epsilon)$. It holds weakly across the zero since $m$ vanishes quadratically and its local factor is positive with bounded first derivatives. Let $\epsilon$ decrease to zero in the length and area integrals. [Bartolucci and Castorina, *On a singular Liouville-type equation and the Alexandrov isoperimetric inequality*](https://arxiv.org/abs/1609.01512)

For a conforming trial chart let $D_A=4C_P^2\eta_D$ bound its squared reflected transport cost for **physical area**. Then $A_y(h)\le A_{H,y}(h+s)+D_A/s^2$ for any $s>0$. The trial areas need only be integrated on the original physical mesh. In a regular query grid of spacing $d$, a positive bilinear transfer moves each sample at most $\sqrt2d$ and replacing the center by a nearest grid node costs at most another $\sqrt2d$. Thus disk sums at grid nodes with the radius increased by $2\sqrt2d$ enclose the maximum disk mass of the sampled positive cloud. Directed physical quadrature and an upper bound for $\eta_D$ complete the continuum calculation. The finite computation measures five such cap radii on each of two grids along with the signed potential; these numbers alone do not pay the physical quadrature or chart energy errors.

## Actual Neumann-mode observations on the original and changed T18 images

Seven actual T18 clocks were evaluated on three spatial grids. For each physical image the computation measured the cosine coefficients of its signed Gaussian curvature measure in the trial mixed-harmonic square. It independently measured the coefficients of the direct logarithmic area density in that same square. Subtracting the initial coefficients and dividing the nonconstant curvature modes by \(\pi^2(n^2+m^2)\) gives the Neumann prediction. The calculation smooths with heat time \(1/(2d^2)\) at truncation \(d\), restores the additive constant from total area, and also evaluates the finite cycle optimum if every time receives its own similarity. The cycle price includes a check against the shifts that attain it on the sampled square grid.

| Original movie, seven clocks | Degree-6 equal-area price | Degree-20 equal-area price | Degree-20 free-similarity price | Largest direct-vs-Neumann difference at degree 20 |
|---|---:|---:|---:|---:|
| 24 by 18 cells | .00282847 | .00317984 | .00317951 | .00291434 |
| 38 by 28 cells | .000663108 | .000801644 | .000669277 | .000615455 |
| 52 by 38 cells | .000189189 | .000488411 | .000403673 | .000390517 |

The separately realized world-wave controls hold both endpoint worlds in this comparison. At the interior clock \(j=12\), the finest evaluation lowered the selected area-moment error from \(9.2963\,10^{-6}\) to \(6.7742\,10^{-6}\). The independent finite-difference errors there were \(2.56\,10^{-9}\) for a true normal parallel and \(3.07\,10^{-9}\) for the tested world variation. On the same finest mesh, however, the changed degree-20 Neumann equal-area price increased to .000511992 and its free-similarity price increased to .000421385. A correction optimized for the original area moments need not reduce the reconstructed full field. The direct-vs-Neumann difference on the changed world was .000365226. No inverted square area was measured on any of these grids; finite quadrature and trial-chart errors are still larger than one ppm. These prices concern the measured smoothed functions and do not bound the exact registered metric.

Run **49030260278**, job **150812311426**, artifact **16643128489**. [World controls, raw and changed curvature coefficients](https://github.com/Rogerhu12/math-research-public/actions/runs/49030260278)

## Direct logarithmic Green response with all six terminal intercepts fixed

The finite world search released the terminal normal field while fixing the six actual axial intercepts. On each trial the world position derivatives, the two harmonic coordinates and the physical curvature measure were recalculated. On a \(288^2\) periodic square grid, use the logarithmic kernel cut off at distance .025 together with the smooth periodic Green correction. The physical \(44\times34\) material mesh gives the following separate prices.

| Metric price on the seven frozen physical times | Original | Changed |
|---|---:|---:|
| Equal total area, direct logarithmic field | .00070495570 | .00073104236 |
| Independent positive similarities, direct logarithmic field | .00064727497 | .00065473846 |

On the \(30\times22\) physical mesh the equal-area price goes from .00374374383 to .00375825230 and the similarity price from .00336556970 to .00336637645. Both meshes detect an increase in the direct price. The finer mesh gives no inverted sampled cells. Its terminal trial bound for the area assigned to a square-chart cap of radius .035 is .20043464 originally and .20043245 after deformation. The two mesh values quantify the effect of refining the material chart. These finite computations do not yet enclose the exact Green potential or the high spatial modes of a common metric.

Run **49032611723**, job **150819934226**, artifact **16643786249**. [Physical world, two chart resolutions and direct Green prices](https://github.com/Rogerhu12/math-research-public/actions/runs/49032611723)

## Twelve physical directions fitted to the recomputed Green fields

At seven physical clocks of the T18 sphere, keep the initial surface fixed and fit twelve mirror-symmetric Cartesian directions to the oscillation of the actual sampled Green fields on a \(144^2\) grid with cutoff .035. The six axial intercept controls cancel on each modified surface. Each trial recomputes the world jet, harmonic chart, and signed Gaussian curvature load. The maximum world derivative budget was \(10^{-4}\). On the finer material mesh, the transferred coarse field prices at .00061712547 and the field fitted directly to that mesh at .00061681966. The table reports each price before and after applying the field selected on that material mesh.

| Material mesh and Green test | Original | Selected change |
|---|---:|---:|
| \(30\times22\), .035 cutoff, equal area | .00358624409 | .00358197968 |
| \(44\times34\), .035 cutoff, equal area | .00062021892 | .00061681966 |
| \(44\times34\), \(160^2\), cutoff \(1/24\), equal area | .00057547999 | .00057208246 |
| Same grid and cutoff, free positive similarities | .00054246662 | .00054168395 |
| \(44\times34\), \(288^2\), cutoff .025, equal area | .00070495570 | .00070860234 |
| Same grid and cutoff, free positive similarities | .00064727497 | .00064644540 |

The smallest cutoff detects an increase in the equal-area price, alongside a decrease in the free-similarity price on that same grid. The two source meshes also give different absolute values. The maximum measured inverted chart area was zero. These data resolve the sign of the computed trial changes only at the listed resolutions and times. The all-time registered metric still requires error bounds for the physical quadrature, the harmonic chart and the Green reconstruction.

Run **49039104965**, job **150840967840**, artifact **16646549164**, SHA-256 `09ccc2d5fd323edc4bc7b808d1a545ce96480f02f6c196dd69a3427223920030`. [Recomputed fields and world coefficients](https://github.com/Rogerhu12/math-research-public/actions/runs/49039104965)

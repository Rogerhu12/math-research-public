# Round patches control any finite set of canonical area loads and all five global integrals on the actual thick motion

**Proved for a small physical change of the complete T18 film.** Fix a finite cosine degree \(D\). There exists a three-mirror film of embedded closed spheres with initial diameter below 2.98825 and reach at least .29890 at every time. At a common near-terminal time both marked displacements exceed \(.3D_0\) and the unmarked distance is positive. Its error against the original static T18 metric is below .000612 everywhere. Along this same film, all the nonconstant normalized mirror-invariant harmonic square area moments through degree \(D\), total area, integrated mean curvature, and the three mirror perimeters can be prescribed independently throughout a uniform open neighborhood of their actual time traces. The response uses ordinary physical changes at fixed material labels. The size of that neighborhood requires a separate price before any proposed constant trace can be used.

## Place five round patches on the closed movie

Start with the [complete degree-eighteen sphere motion](R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md) and its [stronger actual full-time tube](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md). It has reach at least \(R_0=.29902\) and initial diameter below 2.98824. Fix \(R_1=.29890\). Choose two distinct ordinary material orbits off the mirror grid and one point orbit on each of the three mirrors, off the other two. Choose the orbits away from the six axis marks. The true mirror actions hold at every time. Compactness gives disjoint material and spatial neighborhoods for different orbit representatives. A mirror point and its stabilizer share the same neighborhood.

At each center use orthogonal projection to the tangent plane, the outward normal, and a continuously chosen tangent frame on the time interval. In this plane the original height \(p_t\) and the tangent sphere height \(q_t\) have the same value and first derivative at the origin. Choose the prescribed sphere with outward shape operator \(\kappa I\), where \(0<\kappa<1/R_1\). Use distinct values \(\kappa_1,\kappa_2\) at the two ordinary patches. A mirror stabilizing a patch fixes this tangent sphere. For \(h^2<|y|<h\) make the new graph \(\chi p_t+(1-\chi)q_t\), with \(\chi(y)=\eta(\log(|y|/h^2)/|\log h|)\), where the smooth increasing cutoff is zero before 0 and one after 1. Its first and second derivatives times \(|y|\) and \(|y|^2\) are \(O(1/|\log h|)\). On the inner disk take exactly \(q_t\); outside the outer disk keep \(p_t\). Copy the construction by the group action, composing with the original material projection at each point.

The graph Hessian is \(\chi D^2p_t+(1-\chi)D^2q_t+O(1/|\log h|)\), uniformly in time on the annulus. The first two jets imply the positions and first derivatives change by \(O(h^2)\) and \(O(h)\). At the center the old principal rates have absolute value at most \(1/R_0\); normal variation, slope, and the modulus of continuity of the old second derivatives are uniform in these finitely many charts. Thus for all sufficiently small \(h\) the actual new principal rates have absolute value strictly below \(1/R_1\) by a fixed margin. For completeness, take a small fixed material separation so near feet lie on one graph of uniformly small slope over the tangent plane at the first foot. The Hessian on that graph is bounded by the principal-rate bound times \((1+\|\nabla p\|_\infty^2)^{3/2}\), still below \(1/R_1\) on a suitably small disk. Taylor's formula then gives both ordered normal chord inequalities for these pairs. The original strictly larger radius and compactness give strict surplus for the remaining separated pairs, which persists under the arbitrarily small \(C^1\) change. The same argument gives injectivity, or one may use openness of compact embeddings in \(C^1\). The two ordered chord inequalities give the full tube.

Take \(h\) small enough also to have initial diameter below 2.98825 and fixed-metric error below .000612 with strict surplus. The six axis marks retain their positions. The original marked witness exceeds .89711524107, more than \(.3(2.98825)\). The actual axis intercept ratio is the original nonconstant rational function of physical time. The [finite list of possible three-mirror placements](R940-three-material-reflections-give-the-exact-marked-optimum-and-allow-a-sign-changing-waist.md#finitely-many-placements-within-an-unmarked-congruence-class) shows that all but finitely many near-terminal times also have positive unmarked distance. Further sufficiently small perturbations supported on the same patches retain these conclusions.

## The joint physical derivative

Let \(U,V\) be the normalized harmonic square coordinates on one complete lune and take the symmetric cosine modes \(\psi_j\) from the [square norm identity](R940-true-great-circle-lengths-recover-the-whole-three-mirror-sphere-metric-with-a-second-order-tail-and-harmonic-chart-error.md#the-square-loads-give-exactly-the-spherical-negative-sobolev-norm). Keep one row for each \(0\le m\le n\le D\) except the constant. Extend the tests to the whole sphere by mirror symmetry. Their normalized physical integrals are \(R_j=A^{-1}\int\psi_j(U,V)\,dA\).

For a smooth normal velocity \(fN\) supported inside round patches, the physical metric derivative is \(2\kappa f g\) on the support and zero outside. Thus the whole two-dimensional conductivity has zero first derivative. Differentiating either coercive mixed problem shows that the first derivatives of \(U,V\) vanish everywhere. With outward-positive curvature the other derivatives on such a patch are
\[
 \dot A=2\kappa\int f\,dA,\qquad
 \dot M=\kappa^2\int f\,dA,\qquad
 \dot R_j=\frac{2\kappa}{A}\int f(\psi_j-R_j)\,dA .
\]
Here \(M\) is the integral of half the curvature trace. A mirror length intersecting this patch has derivative \(\kappa\int_{\rm mirror} f\,ds\); an untouched mirror has zero derivative.

On the first ordinary patch choose a smooth nonnegative cutoff \(\chi\) strictly positive on a smaller open disk. For each mode take \(f_j=\chi(\psi_j-\overline\psi_j)\), where the bar is its local average with weight \(\chi\,dA\). Extend this scalar velocity over its complete mirror orbit. The modes on the square are already symmetrized under the horizontal mirror. The copied integrals consequently have the same sign and value. Every column has zero area and mean-curvature derivative. The moment matrix is the positive factor \(2\kappa_1/A\) times the weighted covariance matrix on the orbit. It is positive definite: a null coefficient combination would make the corresponding square polynomial constant on the image of an open disk. The true square map is open and a finite cosine polynomial equal to a constant on an open subset is that constant everywhere. Orthogonality and the omission of the constant row then force all coefficients to vanish.

A nonzero-mean bump on each of the two different ordinary round patches gives two independent columns on \((A,M)\): after dividing out its integral the column is \((2\kappa_i,\kappa_i^2)\). Neither one touches a mirror. A stabilizer-invariant bump positive along the arc on each of the remaining three patches changes its corresponding perimeter with nonzero derivative and has zero derivative on the other two perimeters. Ordering the rows and columns in these three groups gives an invertible block triangular Jacobian. All five scalar functions and all the square moments therefore have full joint rank.

Within each round patch the mixed solutions are ordinary smooth harmonic functions in a regular conformal chart. On supports strictly inside its disk their spatial derivatives depend continuously on time by the uniform energy problem and interior estimates. Equivalently one may choose finitely many smooth trial bumps near each time, use the open rank condition and a partition in time to combine local right inverses. One obtains \(C^2\) physical variations continuous in time; the existing tube, initial diameter, metric upper bound and axis separation all have strict margins at this stage. In finite control coordinates the physical observable map is twice differentiable with a uniform second derivative bound on a sufficiently small control ball. If the inverse Jacobian norm is at most \(K_*\), the derivative is \(L_*\)-Lipschitz there and the available control radius \(b\) satisfies \(K_*L_*b\le1/2\), every continuous wanted trace within \(b/(2K_*)\) of the base trace has a continuous control. Apply contraction to the equation with its derivative at zero frozen at each time. Such a trace may in particular prescribe the five global integrals and the selected canonical moments simultaneously.

## Conditioning of the finite square-moment block

Normalize the independent nonconstant square modes to unit \(L^2(Q)\) norm, with \(Q=[0,1]^2\). Suppose the square image of an active patch contains a rectangle in \(x=\cos(\pi U), y=\cos(\pi V)\) with widths \(d_1,d_2>0\), and physical weighted area there dominates \(c_0\,dU\,dV\). For every coefficient polynomial \(p\) of bidegree at most \(D\) in these two variables and every real constant \(c\),
\[
 \int\chi|p-c|^2\,dA\ \ge\
 \frac{c_0d_1d_2}{\pi^2(D+1)^4}
 \left(\frac{d_1d_2}{64}\right)^{2D}
 \|p-c\|_{L^2(Q)}^2 .
\]
Indeed on each interval the Chebyshev extremal inequality bounds extension of a degree-\(D\) polynomial to \([-1,1]\) by \((8/d_i)^D\) times its inner supremum. The endpoint norm of the Legendre evaluation vector is \((D+1)/\sqrt{d_i}\) in Lebesgue measure. Apply both bounds in each variable and use \(dU\,dV\ge dx\,dy/\pi^2\). Minimizing over \(c\) gives a quantitative covariance bound in these normalized modes.

A more favorable bound can be used if several disjoint round patches have the same \(\kappa\). Suppose their effective supports see a combined set \(\Omega\) occupying fraction at least \(\eta>0\) in every square cell of side \(h_s\), with a common lower bound for weighted area there. Subtract one common mean over these supports. For a polynomial \(p-c\), on each cell compare with its cell average and use \(|a+b|^2\ge a^2/2-b^2\). The cell Neumann Poincaré constant squared is \(h_s^2/\pi^2\) and \(\int_Q|\nabla p|^2\le2\pi^2D^2\int_Q|p-c|^2\). Summing gives
\[
 \int_\Omega|p-c|^2
 \ge \left[\frac{\eta}{2}-(2+\eta)(Dh_s)^2\right]\int_Q|p-c|^2 .
\]
For \(h_s\le\sqrt\eta/(4D)\) this is at least \(\eta/4\) times the full squared norm. The statement is conditional on the measured physical patch coverage. It does not assert that a single fixed collection realizes that coverage at arbitrarily fine scales. The physical control radius, the finite Gram matrix and the nonlinear second derivative are still needed to decide whether the actual T18 discrepancy fits at the requested degree. Increasing the number of tested modes on different base shapes is distinct from refinement at a fixed common tensor.


## A distributed physical construction with a polynomial frequency cost

For every integer \(n\ge1\) there is a **new** symmetric physical film arbitrarily close to T18 in position and first derivatives with the following simultaneous property. Normalize its conformal material sphere to the unit round sphere by the three mirrors and three fixed axis marks. Use spherical probability area to normalize a real orthonormal basis of all nonconstant mirror-invariant spherical harmonics of degrees at most \(n\). The normalized physical area integrals of these functions have a right inverse for their first physical variation whose \(L^2\) norm is bounded independently of \(n\). For the same choice of fields its spatial \(C^2\) cost is at most \(C n^3\). The physical surface has reach at least .29890, initial diameter less than 2.98825, the original strict simultaneous macro witnesses at a late time, and whole-film error less than .000612 against the original fixed T18 tensor. Constants below are uniform over the reference movie. They are existence bounds; their sizes on the physical control arrays have not been certified.

Start with a symmetric, shape-regular triangulation of the fixed smooth material sphere of side \(h\), aligned with the mirror chambers. Take a point a fixed fraction of \(h\) away from the sides in each open chamber triangle. On a material disk of radius \(c_1h\) around that point perform the logarithmic graph replacement in the first section, matching a spherical patch of fixed positive curvature \(\kappa_1<1/R_0\). All disks and their mirror copies can be made disjoint. Fix the logarithmic ratio of outer to inner radius large enough that the curvature error lies within a fixed fraction of the slack between \(1/R_0\) and \(1/.29890\). On radius \(\rho h\) the result is the exact spherical patch; \(\rho>0\) is small but independent of \(h,n,t\). To obtain this fixed ratio, interpolate the osculating graph change, which is \(O(h^2)\), has first derivative \(O(h)\), and has bounded second derivative. Its cutoff has \(|r\,d\chi/dr|+|r^2d^2\chi/dr^2|=O(1/|\log\rho|)\). The remainder from freezing the old second jet tends uniformly to zero because the reference is compact in spatial \(C^2\). The main second jet is a convex combination of the spherical and parent jets. The \(C^1\) size of all replacements is \(O(h)\), since their interiors are disjoint. The same uniform short-chord and separated-foot arguments as above preserve the stated reach and the remaining strict inequalities for every sufficiently small \(h\).

The common material atlas has metrics uniformly Lipschitz, converging in \(C^0\) to the original metrics uniformly over time. The Beltrami coefficients of the comparison in the original normalized round coordinates therefore converge to zero in \(C^{0,\alpha}\) for some \(0<\alpha<1\). Here the fixed reference is \(C^2\); in its isothermal coordinates one may first use uniform \(C^{1,\alpha_0}\) bounds for the coordinate change and take \(\alpha<\alpha_0\). The three-point-normalized maps converge in \(C^1\) to the old round registration. For example, write the equation for a sphere map near the identity in \(C^{1,\alpha}\). Its linearization is \(\bar\partial\) on round tangent vector fields, an isomorphism after imposing zero values at the three points: the holomorphic vector fields have complex dimension three and the cokernel is zero. The inverse function theorem and the compact reference family give the uniform estimate. In particular the **actual** canonical maps and their inverses are uniformly bi-Lipschitz. Physical area divided by total area has a positive uniform density lower bound and a uniform upper bound in these round coordinates. This choice avoids singular planar coordinates at any square-map corner.

Place a nonnegative cutoff \(\chi\) on the spherical cores, equal to one on concentric smaller disks and zero outside disks strictly interior to the cores. On the images of the material triangles in the actual round sphere, these smaller disks occupy a fraction at least \(\eta>0\) independent of \(h,n,t\). The images have uniformly bounded cell Poincaré constants \(C h^2\) for squared norms by the bi-Lipschitz estimates and shape regularity. For a spherical polynomial \(p\) of degree at most \(n\) and **one common constant** \(c\), apply the cell mean estimate of the preceding section to \(p-c\), then sum. It yields
\[
 \int_{\mathbb S^2}|p-c|^2\,d\sigma
 \le C_1\!\int \chi |p-c|^2\,\frac{dA}{A}
       +C_2 h^2\!\int_{\mathbb S^2}|\nabla p|^2\,d\sigma .
\]
The constants include the fixed physical area bounds and \(\eta\). For a polynomial of zero round mean the last integral is at most \(n(n+1)\int|p-c|^2\,d\sigma\). Take \(h\) comparable to \(c_2/n\) with \(c_2\) fixed small enough to absorb the term and to retain all strict physical margins. The covariance of the entire retained mode space on the union of spherical cores now has a uniform positive lower eigenvalue. The mean to be removed on the supports is common to all cores.

For a prescribed vector \(z\) of incremental normalized loads, solve this covariance system and use its polynomial \(p_z\) with exactly this common weighted mean subtracted. The physical normal velocity is \(f_z=\chi(p_z-c)/(2\kappa_1)\), using the actual round position to evaluate \(p_z\). The linearized conductivity vanishes everywhere, both first area and first integrated-mean changes vanish, and the entire required load vector is realized. The \(L^2\) control cost is at most \(C|z|_2\). For spherical polynomials of degree \(n\), evaluation and its first two derivatives have operator norms \(O(n),O(n^2),O(n^3)\) on \(L^2\). These bounds follow from the addition formula and the rotational derivatives on each degree. The spatial cutoff derivatives cost \(O(h^{-1})\) and \(O(h^{-2})\). On the interior support of each round patch, the canonical coordinate map is conformal between round metrics. Its first derivative is uniformly bounded; the local holomorphic derivative estimate on disks of radius comparable to \(h\) bounds its second derivative by \(C/h\), in uniformly regular local gauges. The resulting physical field has \(C^2\) norm bounded by \(Cn^3|z|_2\). Constants do not depend on the number of disjoint disks.

There is also a polynomial estimate for the genuinely nonlinear load response. On every supporting sphere the graph \(Y=X+f_zN\) has the exact metric
\[
                   G_Y=(1+\kappa_1 f_z)^2G_X+df_z\otimes df_z .
\]
Outside the cores nothing changes. Thus for \(|z|_2\) small enough that \(Cn^2|z|_2\) is small, the change in its Beltrami coefficient in the old round chart is \(O(n^4|z|_2^2)\) in supremum norm and the derivative in the control vector costs \(O(n^4|z|_2)\). In fixed \(W^{1,p}\) for \(p>2\), the small \(L^\infty\) coefficient multiplies the first derivative as a bounded operator to \(L^p\). The normalized inverse of \(\bar\partial\) and Sobolev embedding consequently give the same orders for the \(C^0\) round-map displacement and its control derivative (the three point evaluations are continuous in this space). Area has its usual \(2\kappa_1 f_z\) linear density with quadratic remainder \(O(n^4|z|_2^2)\). Pairing with a unit \(L^2\) test polynomial costs \(O(n)\) for evaluation and \(O(n^2)\) for displacement of its argument. After normalizing area this bounds the nonlinear error in the output vector by \(Cn^6|z|_2^2\); on \(|z|_2\le c n^{-6}\) the derivative differs from the identity by at most \(Cn^6|z|_2\). A contraction with the derivative frozen at zero supplies a continuous physical correction for every continuous time trace of size at most \(c' n^{-6}\) about the actual base trace, uniformly in time. By reducing \(c'\) once, the \(C^2\) field cost remains inside the available physical margin. Exact nonlinear preservation of all five other observables is independent of this bound; their linearized changes under these interior zero-mean loads vanish.

This produces a family of genuine physical inputs for which the condition number of the finite area-observation block stays bounded in its \(L^2\) normalization as the degree increases. The new patches and their locations are part of the construction for that degree. Neither a uniform lower bound on the reachable size of the full infinite trace nor convergence on the same original position data follows. The result still requires a physical bound putting the desired constant traces inside the stated radii.


## Signed spherical patches and the price of a complete density variation

Fix \(R_0=.29902,\ R_1=.29890,\ c=1/.29896\). Write \(S=dN\) for the outward shape operator of the original T18, \(H=\operatorname{tr}S/2,\ K=\det S,\ d\mu=dA/A\). All assertions below hold at every time. Normalize the conformal sphere by the same axis marks and mirrors as above. Perturbing the physical film gives smooth positive and negative spherical patches of radii \(1/c\). Their physical probability areas, tested against continuous functions of the **actual normalized conformal position**, can approximate the following two measures as closely as desired, uniformly in time:
\[
 p_+\,d\mu,\quad p_-\,d\mu,\qquad
 p_\pm={\det(cI\pm S)\over4c^2},\quad
 P=p_++p_-={1+K/c^2\over2},\quad Q=p_+-p_-={H\over c}.
\]
The approximation is simultaneous for every prescribed compact family of continuous tests. The new films converge in spatial \(C^1\) to T18, retain full reach \(R_1\), their six physical axis marks, both same-time strict marked witnesses and a positive unmarked witness, and have static-tensor error below .000612. The original and modified films have different physical normal derivatives.

Here is a construction of the two patch measures. Use the spatially disjoint material cells, smooth time-dependent frames, and two normal graph waves from the [two-curvature construction](R940-both-principal-curvatures-can-saturate-almost-everywhere-in-limits-near-any-strictly-thick-smooth-closed-surface.md). Freeze the first two jets at each center. With \(\lambda_1,\lambda_2\) the two frozen rates, the \(i\)-th one-dimensional periodic second derivative has target final rate \(+c\) on a fraction \((1+\lambda_i/c)/2\), target \(-c\) on its complement, and a smooth changeover of arbitrarily small relative measure. Its graph increment has mean-zero second derivative; subtracting a constant from its primitive derivative gives a periodic graph. In orthogonal phase coordinates the two duties multiply. Thus the like-sign plateaus have the stated fractions. The strict gap \(c-1/R_0>0\) bounds both one-dimensional duties away from zero uniformly. An arbitrarily small frozen trace-free perturbation at each cell center avoids eigenvalue collisions throughout the one-dimensional analytic time curve, with negligible off-diagonal error when the perturbation is removed. The frame may then be rotated continuously in time. Reflect the choices into the other chambers.

On the interiors of the like-sign rectangles the true graph has shape within an arbitrarily small tolerance of \(\pm c I\). Replace its center value and tangent germ by the sphere with this signed curvature. On a square of side \(\ell\) contained in the plateau, the two graph heights differ by \(O(e\ell^2),O(e\ell),O(e)\) respectively in orders zero, one and two, by integrating the second jet difference. Here \(e\) can be made arbitrarily small by the original cell size and wave errors. A cutoff in a collar of fixed relative width \(\tau\ell\) costs at most \(C_\tau e\) in second derivatives. Alternatively work directly on each plateau rectangle; the constant then also depends on the positive lower duty and the chosen ratio of the two wavelengths. Choose \(\tau\) first and then the jet errors. The core in each rectangle occupies a fraction tending to one as \(\tau\) decreases. No logarithmic cutoff ratio depending exponentially on the focal slack is required. A time-dependent rectangle can be treated using its own phase coordinates. Keep a finite lattice large enough for all its rotations, and turn its change on by a smooth scalar cutoff in its cell-center coordinates, equal to one when the whole rectangle lies in the cell interior where both waves have full amplitude, zero before any part reaches the wave transition. The intermediate scalar multiples still cost \(C_\tau e\). The discarded outer cell layers, partial periods and smoothed phase transitions together have arbitrarily small area, uniformly in time, by choosing the wave periods sufficiently short relative to the fixed cell sizes. One can first work with a smooth baseline approximation in spatial \(C^2\) preserving the mirror marks and all strict geometric margins. These choices and the near-foot and far-foot estimates in the first section give actual embedded \(C^2\) films with the claimed tube. Uniform convergence of the actual normalized conformal maps and area follows from the compact \(C^1\) construction and the Beltrami argument above. The weighted Riemann sums therefore give both asserted weak patch measures.

The two measures give a global limiting response problem with an explicit minimizer. For physical normal velocities \(f_\pm\) supported on the two types of spherical patch write \(g_\pm=\pm2c f_\pm\). Their first conductivity variation vanishes pointwise. Leave the three mirror curves untouched. For a prescribed density derivative \(h\,d\mu\), with \(\int h\,d\mu=0\), preserving total area and integrated mean curvature requires
\[
 p_+g_++p_-g_-=h,\qquad
 \int(p_+g_+-p_-g_-)\,d\mu=0.
\]
The first identity specifies all continuous area loads simultaneously. Set
\[
 r=Q/P,\qquad J=\int P(1-r^2)\,d\mu,\qquad I_h=\int hr\,d\mu .
\]
Then the exact least squared physical speed in this two-sign response is
\[
 4c^2\inf\int (p_+f_+^2+p_-f_-^2)\,d\mu
     =\int{h^2\over P}\,d\mu+{I_h^2\over J},
 \qquad
 g_\sigma={h\over P}-(\sigma-r){I_h\over J}
 \quad(\sigma=\pm1).
\]
Indeed the two functions \(1,\sigma-r\) on each signed fiber are orthogonal for masses \(p_\pm\). The first weighted component is forced by \(h\); the sole remaining scalar integral is realized with least norm by a constant multiplier of \(\sigma-r\). The same computation in dual form gives, for a test \(v\),
\[
  \min_{a,b}\int\sum_{\sigma=\pm1}p_\sigma(v-a-\sigma b)^2\,d\mu
   =\operatorname{Var}_{P}(v)
      -{\operatorname{Cov}_{P}(v,r)^2\over J+\operatorname{Var}_{P}(r)}.
\]
These variances and covariances are the integrals against \(P\,d\mu\) after removing its normalized mean. There are two constants for the entire sphere, one for each signed population. For any **fixed finite independent set** of nonconstant tests modulo constants the finite physical least-squares Gram converges to the displayed covariance. To see this, use cutoffs equal to one on the slightly smaller exact cores and smooth zero extensions beyond them, with arbitrarily small fraction lost. Integrals of these cutoffs and of their squares have the same limits. Subtract the two actual physical signed means and invert the resulting finite matrix. This yields exact first variations on a single smooth perturbed film at every time, with RMS cost arbitrarily close to the computed finite-dimensional limiting cost. Compactness in time makes the inverse continuous. Smooth approximations to square-integrable controls give the same upper bound for each finite list of pairings of a prescribed \(h\). This argument does not create infinitely many distributed spherical patches on one fixed smooth physical input.

There is already an all-time numerical bound using the original certified tube and [directed original area and integrated mean curvature](R940-two-positive-mirror-widths-and-a-degree-45-schlafli-primitive-price-both-moments-on-the-whole-degree-eighteen-sphere.md#both-physical-moments-are-exactly-constant-throughout-the-entire-closed-motion). Set \(s=(cR_0)^{-1}\). Then \(P\ge(1-s^2)/2>.00020063\). For \(x=\kappa_1/c,\ y=\kappa_2/c\) the integrand of \(J\) is
\[
 F(x,y)={(1-x^2)(1-y^2)\over2(1+xy)}.
\]
It is separately concave: \(P-Q^2/P\) is concave in the affine pair \((P,Q)\) when either \(x\) or \(y\) is fixed. Apply the chord lower estimate twice on \([-s,s]\). The combined weight of its two same-sign corners after area integration is \(\theta=(1+4\pi R_0^2/A)/2\) by Gauss–Bonnet. Therefore
\[
 J\ge\theta{(1-s^2)^2\over 2(1+s^2)}
           +(1-\theta){1-s^2\over2}>.00009555 .
\]
For the last inequality use \(A>23.54\). The denominator in the dual relative variance estimate is
\[
  J+\operatorname{Var}_{P}(r)=\bar P-\bar Q^2/\bar P,\qquad
  \bar P=(1+4\pi/(Ac^2))/2,\quad \bar Q=M/(Ac).
\]
Using \(23.54<A<23.56,\ 18.10<M<18.12\) gives \(\bar P-\bar Q^2/\bar P<.4232\). All these strict decimal comparisons follow already with \(3.14159<\pi<3.14160\). Cauchy–Schwarz now gives a dual response at least \(.000225\,\operatorname{Var}_{P}(v)\), and hence more than \(4.5\,10^{-8}\operatorname{Var}_{\mu}(v)\) for nonconstant tests. In physical length units the full-density RMS normal speed satisfies
\[
                    \|f\|_{\mathrm{RMS}} < 18.59\,\|h\|_{L^2(\mu)}
\]
for nonzero \(h\), uniformly over original T18 time. These constants use no sampled curvature or conformal chart estimates. An independent upper enclosure for \(\int H^2dA\) could strengthen the same computation via \(J\ge\bar P-\sqrt{\int H^2dA/(Ac^2)}\).

This also gives a static-target pricing problem for data in the actual common round chart. If \(\rho_t\,d\sigma=d\mu_t\) and \(\rho_*\,d\sigma\) is any chosen probability target, substitute \(h=(\rho_*-\rho_t)/\rho_t\) in the squared price. Apart from \(4c^2\) it is
\[
  \int{(\rho_*-\rho_t)^2\over\rho_t P_t}\,d\sigma
  +{1\over J_t}\left(\int(\rho_*-\rho_t)r_t\,d\sigma\right)^2.
\]
The supremum over times is convex in the single target density \(\rho_*\). All weights are evaluated on their own actual time's conformal sphere. This formula prices the entire normalized density difference in one quadratic integral and one scalar moment. The RMS first variation allows very fine supported controls. The quantitative second-derivative cost of those controls on each actual smooth film, the nonlinear size of the requested constant trace, and fixed-input refinement remain separate requirements.



With the [subsequently certified whole radius .30075 on that identical T18](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md#a-stronger-signed-tube-and-an-entire-sphere-with-exactly-constant-area-and-waist-length), the same \(c=1/.29896\) and the same signed populations have substantially stronger guaranteed constants. Substituting \(R_0=.30075\) in the two-corner estimate gives \(P_{\min}>.00593407,\ J>.00284233\). The dual factor now exceeds .006716, or \(3.98\,10^{-5}\operatorname{Var}_{\mu}(v)\) in the unweighted physical variance. The full limiting RMS normal speed is **less than \(3.411\|h\|_{L^2(\mu)}\)** for every nonzero zero-mean target density derivative throughout the movie. The signed-population formula itself uses the actual \(S\) and the unchanged \(c\); this improvement does not move any physical input, change the true conformal chart, or alter the measured loads.

### Finite local area measurements give two-sided full-density prices

Take a fixed original smooth input and a prescribed positive continuous probability target in the normalized chart. Put \(\lambda=P\,d\mu,\ T=\int d\lambda,\ l=(\rho_*-\rho)/(\rho P)\), and keep \(r=Q/P\). These are intrinsic round-chart scalars. In the canonical square the Jacobian of the fixed inverse map cancels in the density ratio, even at the branch corners by continuity. For a finite continuous nonnegative partition of unity \(\chi_i\), let \(t_i=\int\chi_i\,d\lambda\) and let \(\langle\cdot\rangle_i\) denote its conditional mean. Drop indices of zero measure. Define
\[
 C_h=\max_a\left\{\sum_i t_i(\langle l\rangle_i+a\langle r\rangle_i)^2-Ta^2\right\}.
\]
This uses just three masses at each site: \(t_i\), \(t_i\langle r\rangle_i=\int\chi_i Q\,d\mu\), and \(t_i\langle l\rangle_i=\int\chi_i(\rho_*-\rho)\,d\sigma\). The scalar coefficient in the denominator of its maximum is \(J_h=T-\sum t_i\langle r\rangle_i^2\ge J>0\). If each support in the actual round sphere has diameter at most \(d\), the squared full price \(C=4c^2\|f\|_{\rm RMS}^2\) above satisfies
\[
 0\le C-C_h\le T\left[\omega_l(d)+
         {\|\rho_*-\rho\|_{L^1(d\sigma)}\over J}\,\omega_r(d)\right]^2 .
\]
Indeed the full expression is the maximum over \(a\) of \(\int(l+ar)^2d\lambda-Ta^2\). At a fixed multiplier its difference from the discrete expression is exactly \(\sum_i t_i\operatorname{Var}_i(l+ar)\). Apply this identity at the full maximizer \(a_*=\int lr\,d\lambda/J\). Nonnegative hat functions on a square grid of side \(h\) give \(d\le2\sqrt2\pi h\) by the inverse-square chart bound proved in the [great-circle result](R940-true-great-circle-lengths-recover-the-whole-three-mirror-sphere-metric-with-a-second-order-tail-and-harmonic-chart-error.md#the-two-physical-harmonic-functions-and-their-finite-error). For a compact family of continuous data with bounded denominators the gap tends uniformly to zero. This test sees the unknown density variation at every degree while using only local area integrals and ordinary spatial moduli.

One may bound the effect of errors in the three sets of masses with no division by an uncertain small cell mass. The discrete price is the maximum of
\[
     2\sum_i b_i d_i-\sum_i t_i b_i^2
                  +2a\sum_i q_i b_i-Ta^2 ,
 \qquad d_i=t_i\langle l\rangle_i,\quad q_i=t_i\langle r\rangle_i .
\]
The exact optimizer lies in \(|a|\le\|\rho_*-\rho\|_1/J,\ |b_i|\le\|l\|_\infty+|a|\). On any common bounding box \((A_b,B_b)\) for these multipliers, the two maxima obtained with exact and approximate masses (both maximized **on this box**) differ by at most \(2B_b\|\Delta d\|_1+B_b^2\|\Delta t\|_1+2A_bB_b\|\Delta q\|_1+A_b^2|\Delta T|\). Taking any feasible trial multipliers supplies a one-sided lower price. This distinguishes a directed finite measurement from a quadrature on the same nodes. For tensor hats, \(\sum_i|\chi_i(u)-\chi_i(v)|\le 2(|u_1-v_1|+|u_2-v_2|)/h\); consequently an \(L^2\) bound for the harmonic chart controls the summed chart contribution to these three mass errors.

There is a separate obstruction to interpreting this distributional derivative as an unrestricted strong metric response. In the frozen principal frame of the particular two-wave preparation let \(S=\operatorname{diag}(s_1(x),s_2(y))=S_0+D^2u\) on the flat periodic microscopic cell, with \(S_0=\operatorname{diag}(\lambda_1,\lambda_2)\). If a constant strain \(E\) is achieved up to operator error \(\eta\) by \(\operatorname{sym}Dw+fS\) with periodic material velocity \(w\), then
\[
 |E_{12}|\le\eta,\qquad
 |E_{11}\lambda_2-E_{22}\lambda_1|
 \le\eta\langle |s_1|+|s_2|\rangle.
\]
The first inequality follows by integration. For the second, the periodic tensor \(\operatorname{diag}(s_2(y),-s_1(x))\) has zero divergence and is pointwise orthogonal to \(S\). Pair and integrate by parts. At zero error and \(S_0\ne0\) the complete set of achievable constant strains is precisely \(\mathbb R S_0\); for \(E=a S_0\) take \(f=a,\ w=-a\nabla u\). In particular at a nonumbilic point a nonzero constant conformal strain cannot be supplied by this separable cell. The result concerns this frozen cell with periodic correctors. It does not preclude changing the macroscopic material velocity, the true extrinsic film, or the underlying cell design. Related membrane and bending compatibility for periodic shells is studied by Nassar and Weber in [Effective isometries of periodic shells](https://arxiv.org/abs/2310.08531).


### Optimizing one target over an interval of physical times

In the preceding price, let the time-dependent data be continuous in the common normalized round chart, with positive uniform minima for \(\rho_t,P_t,J_t\). Allow every probability density \(v\) in \(L^2(d\sigma)\) as a possible common target. Then \(\min_v\max_t C_t(v)\) has a unique minimizer. Indeed its objective is uniformly strongly convex and coercive; the nonnegative unit-mass constraint is weakly closed. There is a probability measure \(\alpha\) on the compact time interval, supported on the maximizers at the optimum, for which \(v\) also minimizes \(\int C_t(v)d\alpha(t)\). One proof applies convex minimax to this continuous linear functional of the compact convex set of time probabilities and the convex density constraint. Weighted infima are upper semicontinuous in the time probability, so its maximum is attained. Equality of the two optimal values and evaluation at the primal minimizer force support on the worst times and weighted optimality.

Put
\[
 w=\int {d\alpha(t)\over \rho_tP_t},\qquad b=\int {d\alpha(t)\over P_t},
 \qquad s_t={\int r_t(v-\rho_t)d\sigma\over J_t}.
\]
The constrained optimum has a continuous representative
\[
             v(x)=\frac{[\,b(x)-\int s_t r_t(x)d\alpha(t)-\lambda\,]_+}{w(x)}
\]
for a scalar \(\lambda\) making its integral one. At the optimum the variational inequality gives that \(v\) also minimizes the same scalar quadratic with the rank-one gradients frozen at their actual values. Its unit-mass nonnegative solution has the stated form. The functions \(r_t\) and the scalars \(s_t\) are continuous on the compact parameter set, so uniform continuity in \(x\) follows. A positive lower bound on the chosen physical comparison density is an additional check when converting the correction to a Riemannian comparator.

For two or more actual times one gets a target-independent lower bound without optimizing functions on a spatial lattice. Choose any weights \(\alpha_i>0\) summing to one and minimize this weighted price even over **signed** densities of integral one. Set \(r_0=1,\ a_0=1,\ a_i=\int r_i\rho_i\,d\sigma\), and \(D_{00}=0,\ D_{ii}=J_i/\alpha_i\) for \(i>0\), with all off-diagonals zero. Solve the positive definite system
\[
 \sum_j\left[D_{ij}+\int{r_i r_j\over w}d\sigma\right]\theta_j
      =\int{r_i b\over w}d\sigma-a_i .
\]
Then the unconstrained minimizing density is \((b-\sum_j\theta_jr_j)/w\); its weighted cost is a lower bound for the worst-time cost of **every** common positive target. The only zero direction of the diagonal penalty is the constant-coordinate direction, which the weighted Gram term strictly detects, proving invertibility. Equality on the weighted nonnegative problem holds if this minimizing density is nonnegative. Independently, a mixture of the actual time densities with fixed nonnegative scalar coefficients is a positive common target with a directly evaluable upper price. The integrals can be bounded by the preceding local mass test. This construction concerns the squared physical normal-speed price for normalized canonical area and the first integrated-mean constraint; it does not equate that price with a finite-amplitude metric error.


### A fixed negative-curvature disk limits the simultaneous high-frequency response

Fix one mirror-normalized physical sphere and its true round conformal coordinates. Suppose its second form \(b\) is smooth on an open disk of strictly negative Gaussian curvature away from the mirror edges. The original T18 sphere at its initial time has such a disk. Its smooth negative-curvature waist has nearby interior points on a smooth spatial cell, and one may take a smaller disk whose distinct mirror images are disjoint. Use \(H=\operatorname{tr}_g b/2\), \(b^\circ=b-Hg\), \(d\mu=dA/A_{\rm total}\), and the convention that outward normal speed \(f\) changes the induced metric by \(2fb\). Write \(K_g V=(\operatorname{sym}\nabla V)^\circ\).

In the fixed normalized conformal chart the first derivative of log probability density is
\[
 {\cal T}f=2Hf+\operatorname{div}_g V_f-\int 2Hf\,d\mu,
 \qquad K_gV_f=-f b^\circ .
\]
Material tangential velocities disappear on passing to the canonical chart. On the three-mirror equivariant subspace the conformal Killing operator has trivial kernel. On the round sphere the three coordinate reflections fix no common nonzero rotation or infinitesimal Möbius translation. The conformal Killing equation is conformally invariant. Its elliptic estimate and compactness therefore give \(\|V_f\|_{H^1(g)}\le C_g\|f\|_{L^2(\mu)}\). Only the wave disk needs smoothness of all orders. The global first-order estimate also holds for a uniformly regular \(C^1\) metric on the compact smooth sphere. These facts bound \({\cal T}:L^2(\mu)\to L^2(\mu)\).

On a smaller disk choose a smooth real submersion \(\phi\) whose level curves are integral curves of one of the two asymptotic line fields. Put \(e=\nabla\phi/|d\phi|_g\), \(A_e=2e^\flat\otimes e^\flat-g\), and take a smooth nonzero compactly supported amplitude \(\chi\). For an integer \(n\) put \(v_n=\chi\cos(n\phi)\) and \(S_n=A_e v_n\), then extend both to the disjoint mirror images. The stress \(S_n\) is trace-free. Since \(A_e(d\phi)=d\phi\), the full derivative at frequency \(n\) cancels in
\[
 \operatorname{div}S_n-dv_n
 =\cos(n\phi)\,[\,\chi\operatorname{div}A_e+(A_e-I)d\chi\,].
\]
Integration by parts along \(Z=\nabla\phi/|d\phi|_g^2\), for which \(Z\phi=1\), bounds the \(H^{-1}\) norm of this residual by \(C_{\chi,\phi,g}/n\). The same integration shows \(|\int v_n\,d\mu|=O(n^{-1})\) and \(\|v_n-\int v_n\,d\mu\|_2\to\|\chi\|_2/\sqrt2\), using the extended amplitude.

In the normalized load pairing integrate \(S_n:K_gV_f\) by parts. Its leading coefficient is
\[
 2H-A_e:b^\circ=2b(e^\perp,e^\perp)=0 .
\]
Consequently \(|\int v_n{\cal T}f\,d\mu|\le C\|f\|_2/n\) for every normal speed, including speeds constrained to preserve other global integrals. A prescribed unit density derivative in the direction of the centered \(v_n\) costs at least \(c_0 n\) in RMS speed, whenever it is attainable at all. This holds on the same physical input for every \(n\). For an approximate phase with \(\sup_{\operatorname{supp}\chi}|b(e^\perp,e^\perp)|\le d\), the pairing has the explicit additional error \(2d\|\chi\|_2\|f\|_2\). A measured residual paired with this test can thus price a proposed physical correction even if its asymptotic lines are only approximately known.

There is also a statement for actual finite lists of round harmonics. On the compact support in the true round chart, \(\|v_n\|_{H^k(S^2)}\le C_k n^k\) for each fixed positive integer \(k\). Orthogonal harmonic projection through degree \(D=\lceil n^{1+1/k}\rceil\) has tail at most \(C_k/n\) in round \(L^2\), hence also in \(L^2(\mu)\) by boundedness of the density. The projection preserves the mirror symmetries. After subtracting its physical mean this polynomial retains a nonvanishing \(L^2(\mu)\) norm and its pairing with \({\cal T}\) still has norm \(O(1/n)\). Thus the cost of covering the unit ball of prescribed density pairings through degree \(D\) on this fixed sphere is at least \(c_k D^{k/(k+1)}\) along these cutoffs. In particular it diverges. The finite-degree signed spherical-core construction above obtains a uniform RMS cost by preparing the physical sphere for the selected cutoff. Any proposed passage to all degrees on one fixed smooth input must control how its actual prescribed residual projects onto these asymptotic tests. The lower bound for an arbitrary unit direction alone gives no lower bound on the present movie's particular residual.


### A finite response matrix on the fixed physical film

The same integration identity gives a positive test as well as the obstruction. On the actual normalized conformal chart, let \(\psi_j\) be any finite set of smooth mirror-invariant tests, \(v_j=\psi_j-\int\psi_j\,d\mu\). Solve the elliptic adjoint equation \(\operatorname{div}_g S_j=dv_j\) for a mirror-invariant symmetric trace-free tensor. Its compatibility conditions are the conformal Killing fields. Averaging over the three mirrors annihilates all of these fields, and on the sphere the homogeneous trace-free divergence equation has no nonzero solution. Weak integration by parts yields
\[
 R_j=2H v_j-b^\circ:S_j,\qquad
 \frac{d}{d\tau}\int\psi_j\,d\mu_\tau=\int R_j f\,d\mu .
\]
All terms use one fixed true physical sphere. Orthogonally project the \(R_j\) off the span of \(2H,K\) in \(L^2(\mu)\), obtaining \(r_j\). Define \(G_{ij}=\int r_i r_j\,d\mu\) and \(V_{ij}=\int v_i v_j\,d\mu\). For a requested vector of load derivatives \(y\), the minimum squared normal RMS subject to zero first variations of total area and integrated mean curvature is \(y^T G^\dagger y\) if \(y\) belongs to the range of \(G\), and infinite otherwise. Here the dagger is the Moore–Penrose inverse. For an independent list the smallest generalized eigenvalue of \((G,V)\) is the square of the least adjoint response to tests of unit \(L^2(\mu)\) norm.

The same number is the infimum over smooth normal speeds supported away from the three mirror circles, so that the first variation of each mirror length vanishes. To see this, include the finitely many area and curvature rows in the load map, approximate on the union of smooth cell interiors by compactly supported functions, and average under the finite mirror group. These functions are dense in mirror-invariant \(L^2\). Their response vectors comprise a linear subspace dense in the range of a finite-dimensional map, hence the entire range. Choose compactly supported preimages of a basis of that range. Adding combinations of these fixed preimages corrects the residuals of any approximating sequence with RMS cost tending to zero. This equality of infima imposes no uniform \(C^2\) budget on the approximants.

The [physical evaluation](../scripts/r940_price_the_equal_area_t18_harmonic_loads_from_its_actual_cartesian_first_derivatives.py) also uses a finite class with an explicit uniform geometry budget. Its ambient velocity components have the form
\[
 e_i\sin(k_i X_i)\prod_{\ell\ne i}\cos(k_\ell X_\ell).
\]
A coefficient \(a\) contributes at most \(|a||k|\) to the derivative norm and \(|a||k|^2\) to the Hessian norm, by the signed exponential expansion. For any time-continuous combination with \(\sum |a|\max(|k|,.30075 |k|^2)\le .001\), keep the initial physical coefficients zero and set them to zero throughout a terminal neighborhood. Put \(Y_t=X_t+W_t(X_t)\) and rescale by \(d_t=\sqrt{A_0/A(Y_t)}\). This gives an actual closed equal-area movie for every such coefficient path. From the signed-tube certificate for the original T18 one may use \(R=.30075\) on both sides. The ambient reach estimate before scaling is \(R(1-.001)^2/(1+.002)\). Indeed expansion of the ambient map at the first foot bounds its new normal projection of the chord by \(((1+.001)/R+.001/R)|X_q-X_p|^2/2\), while the new chord is at least \((1-.001)|X_q-X_p|\). The old area bounds give
\[
 .99898754<d_t<1.00100434,\qquad
 \operatorname{reach}(d_tY_t)>.2992464>D_0/10 .
\]
The unchanged initial diameter is \(D_0<2.98824\). The single original static metric has error below .004628 everywhere on this full geometric budget. Near terminal time the physical intercept ratio is still the original nonconstant ratio, and the terminal two marked displacements retain their strict margin. The finite-placement argument gives one time with both marked witnesses and positive unmarked discrepancy. Positive similarity leaves the normalized canonical loads invariant. The purpose of the finite ambient class is to place a derivative-based candidate on a real thick motion and reevaluate its actual nonlinear loads. The continuous first-order matrix above also permits speeds outside this finite class.

### Measured prices of the signed-cap preparation at thirteen actual times

The run used the original T18 position, first derivatives and second derivatives at 13 clocks, starting with its unaltered initial shape. At each quadrature node the two corner weights were $p_\pm=(1+K/c^2\pm2H/c)/4$. The physical $H,K,dA$ and the trial harmonic-square modes therefore come from the actual world. For each sign the program removed its own weighted mean from all nonconstant mode values; their combined weighted Gram gives the optimal first variation in the **signed-cap preparation**. The requested right side at each time was the initial measured canonical-load vector minus the current one.

| Radial and angular cells | Smallest Gram eigenvalue through degree 12, minimum across clocks | Largest RMS normal speed for the degree-12 load | Largest sampled absolute speed |
|---|---:|---:|---:|
| 26 by 20 | .00201417 | .0000735624 | .0004869993 |
| 40 by 30 | .00176012 | .0000759759 | .0005323467 |
| 54 by 42 | .00139723 | .0000767915 | .0006020094 |

On the finest grid the largest RMS speeds through degrees 3, 5 and 8 were respectively $.0000366534$, $.0000479849$ and $.0000650840$. Through degree 12 the largest input Euclidean norm was $.0001321095$ and the maximum component error after applying the finite linear response was below $2.85\,10^{-19}$. Both scalar mean constraints were below $1.05\,10^{-19}$. The decrease of the minimum Gram eigenvalue with refinement matters for full-field recovery. The two conforming mixed-harmonic trial energies on that mesh reach about $1.0103943$ compared with the exact energy one. This result prices a first variation for a prepared microgeometry; it neither realizes a nonlinear deformation with these loads nor bounds the full true chart error at one ppm.

Run **49024714237**, job **150794414473**, artifact **16641252228**. [Native report and archive](https://github.com/Rogerhu12/math-research-public/actions/runs/49024714237)

### Prices for a common physical area density on successively finer harmonic squares

At thirteen clocks \(t_j=(1-\cos(\pi j/36))/2,\ j=0,3,\ldots,36\), integrate the three actual normalized physical measures \(dA/A,\ P\,dA/A,\ Q\,dA/A\), where \(P=(1+K/c^2)/2,\ Q=H/c,\ c=1/.29896\). On each trial harmonic square distribute each measure to the four neighboring vertices with bilinear nonnegative weights that sum to one. Within a fixed square mesh, allow the shared target node masses to be a single convex combination of the thirteen measured area distributions. Each row below is the largest normal RMS price across the thirteen clocks, evaluated on the finest physical quadrature (88 radial by 64 angular cells with order 4). The transferred column uses the weights selected on the independent 64-by-48 physical mesh.

| Square subdivisions per side | Initial density as target | Time-uniform average | Transferred choice | Choice on fine mesh |
|---:|---:|---:|---:|---:|
| 4 | .0000245341 | .0000133525 | .0000133307 | .0000131744 |
| 8 | .0000412255 | .0000267639 | .0000225585 | .0000223542 |
| 16 | .0000652514 | .0000415087 | .0000352590 | .0000352171 |
| 24 | .0000750760 | .0000482319 | .0000414043 | .0000413190 |
| 32 | .0000806197 | .0000521499 | .0000451031 | .0000450343 |

All entries round upward. At the finest square resolution the minimum mixing denominator across clocks was .27760568. The initial target uses zero speed at the initial clock. A convex mixture can charge that clock and lower the worst price across all clocks. On this extracted finite problem the transferred choice lowers the peak by more than 44 percent. These are first-order prices of the prepared signed patches on the computed square charts. The table leaves open the error in the true harmonic registration, the continuum between clocks and the passage from the local linear cost to a closed modified movie.

The same run independently enclosed both physical vertical mirror perimeters at all 55 requested T18 angle nodes. The rounded printed balls at those nodes lie in \((9.1668404,9.1680576)\); this is a discrete check on the original movie. Run **49026211594**, job **150799205806**, artifact **16641019248**. [Full output and meshes](https://github.com/Rogerhu12/math-research-public/actions/runs/49026211594)

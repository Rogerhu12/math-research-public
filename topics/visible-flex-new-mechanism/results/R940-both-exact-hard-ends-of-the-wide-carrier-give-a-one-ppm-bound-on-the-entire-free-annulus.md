# Exact elimination of both hard ends and a finite-distortion test on the whole free annulus

Use a reflected smooth sphere whose upper waist is the true registered planar curve \(\Gamma(s)\) times height \(y\in[0,h]\), with arclength period \(P\). Its genuine positive-width polar end is an embedded disk in an explicit conformal chart \(\zeta\), on which \(g=\lambda(|\zeta|)^2|d\zeta|^2\). In the [strong Enneper carrier](R940-a-strong-exact-Enneper-pole-and-a-genuine-periodic-negative-shoulder-share-a-complete-macroscopic-sphere-with-radius-094.md) one can take \(h=1.081\), \(r_*=.07\), and \(\lambda=1+.12^2|\zeta|^2\). The remaining physical annulus \(A\) includes the actual negative-curvature shoulder and all the unknown development. The three-point normalization holds the poles and the true waist registration fixed. Below, both angular coordinates have period \(2\pi\). They need not coincide through the annulus.

Take the hemisphere Green function with Dirichlet value zero on the equatorial waist and pole mass \(2\pi\). Write \(p\) for its trace on \(|\zeta|=r_*\) and \(q\) for its trace at \(y=h\). On the entire hard disk the exact solution is
\[
  -\log(|\zeta|/r_*)+\operatorname{Poisson}[p](\zeta/r_*).
\]
The hard waist strip has exact conformal width \(H=2\pi h/P\); if a radial shoulder is included up to a genuine \(v\)-latitude, replace \(h\) by \(h+\int dv/J(v)\). Its harmonic extension vanishes at the equator. The outward Dirichlet-to-Neumann energy operator at its other boundary has Fourier eigenvalues \(d_0=1/H,\ d_n=|n|\coth(|n|H)\) for nonzero \(n\). Denote this operator by \(D_H\) and the disk operator by \(|D|\). The whole remaining unknown \(u\in H^1(A)\) solves
\[
 b(u,v)=a(u,v)+\langle p,|D|v_p\rangle+\langle q,D_Hv_q\rangle
        =\int v_p\,d\theta ,
 \qquad a(u,v)=\int_A\langle du,dv\rangle_g\,dA_g .
\]
Brackets are ordinary integrals on the true material angle circle. Integration by parts on the two ends gives this formula, including the coefficient and sign of the source. The form is coercive; its kernel would be a constant on the free annulus and the positive zero mode of \(D_H\) annihilates that kernel. Testing by \(v=1\) yields \(\bar q=H\). Testing by \(u\) gives
\[
 a(u,u)+T=2\pi(\bar p-H),\qquad
 T=\langle p,|D|p\rangle+\langle q-\bar q,D_H(q-\bar q)\rangle .
\]
The quantity \(T\) measures precisely the nonconstant hard trace energies at both ends. The pole's divergent logarithmic energy never enters this equation.

### The finite distortion bound

Assume there is an intrinsically rotational comparison metric \(g_0\), with the marked pole, waist and both full junction circles identified, such that its two hard ends have the displayed Dirichlet energies and the circle action uses those angles. This allows compatible conformal rescalings of the hard metrics and arbitrary registered relabelings in the free annulus. Suppose further \((1-\epsilon)g_0\le g\le(1+\epsilon)g_0\) on that annulus. Its comparison solution \(u_0\) has constant polar trace and waist trace \(H\) by rotational symmetry and uniqueness. Write \(a_0,b_0\) for its free and total energy forms.

In two dimensions the relative eigenvalues of energy matrices lie in \([1/K,K]\), where \(K=\sqrt{(1+\epsilon)/(1-\epsilon)}\). Pointwise diagonalization and Cauchy–Schwarz give
\[
 |(a_0-a)(u,v)|\le \sqrt{\delta}\,a(u,u)^{1/2}a_0(v,v)^{1/2},\qquad
 \delta=K+K^{-1}-2.
\]
Indeed \(\max_{1/K\le l\le K}(1-l)^2/l=\delta\). Since \(b_0(u-u_0,v)=(a_0-a)(u,v)\), testing by \(u-u_0\) gives
\[
 T\le b_0(u-u_0,u-u_0)\le \delta a(u,u),\qquad
 \boxed{\quad {T\over 2\pi(\bar p-H)}\le{\delta\over1+\delta} .\quad}
\]
For the one-part-per-million metric window, \(\delta=2/\sqrt{1-10^{-12}}-2\), approximately \(10^{-12}\). A lower bound violating this inequality excludes the **specified registered initial metric and both marked hard ends** from that distortion window. General closed immersions and other comparison data are outside this assertion. Zero traces alone do not force the full area density in the free annulus to be rotational.

### When the end registrations follow from the geometry

If the comparison metric agrees *as a metric* with the actual two hard ends, the circle registration in the preceding implication follows intrinsically. Let \(X\) generate a nontrivial intrinsic circle group. On the punctured exact Enneper disk the Gauss curvature is a strictly monotone function of radius. Since \(X(K)=0\), write \(X=c(r,\theta)\partial_\theta\). The angular and mixed Killing equations imply \(c_\theta=c_r=0\). Consequently each of the true trace circles is a full orbit, and the true pole is fixed. If \(c=0\), an isometry fixing an open set is the identity on the connected surface, contrary to a nontrivial action.

A periodic flat arclength-height cylinder has Killing field \(a\partial_s+b\partial_y\) with constants \(a,b\); the rotational term of a Euclidean Killing field cannot be periodic in \(s\). The waist separates the sphere. The divergence of a Killing field is zero, so its flux through that waist as the edge of the upper half is \(\pm bP=0\). Hence \(b=0\) and every true waist latitude is an orbit. This also proves invariance of the hemisphere under the connected action. Independent constant phases or reversals at the two ends preserve both boundary energy forms. When even the two hard-end metrics may vary only within a finite distortion window, the differential curvature and Killing argument does not automatically identify their registrations.

### A continuum-error certificate using two global fields

Let \(w\) be any admissible trial potential and let a divergence-free flux density \(j\) in the annulus and two trial traces \(s_p,s_q\) satisfy, for all \(v\),
\[
 \int_A j\cdot dv+\langle s_p,|D|v_p\rangle+\langle s_q,D_Hv_q\rangle
 =\int v_p.
\]
Equivalently prescribe the corresponding outward normal fluxes at each edge. The scalar stream function can have one additive period around the annulus; its increments give the required mean flux. Here \(A_g=\sqrt{\det g}\,g^{-1}\) in oriented material coordinates. Completing the square gives
\[
 E=\int_A (j-A_g dw)^T A_g^{-1}(j-A_g dw)
   +\langle s_p-w_p,|D|(s_p-w_p)\rangle
   +\langle s_q-w_q,D_H(s_q-w_q)\rangle
 \ \ge\ b(u-w,u-w).
\]
Consequently \(\sqrt{T(u)}\ge(\sqrt{T(w)}-\sqrt E)_+\). Duality also gives
\(2\pi\bar p=b(u,u)\le\int_A j^T A_g^{-1}j
+\langle s_p,|D|s_p\rangle+\langle s_q,D_Hs_q\rangle\).
Together these yield a rigorous *lower* bound on the boxed ratio once all complete physical annulus integrals are enclosed. The formulas retain the true disk and waist responses exactly. Chordal triangles or two grids with similar values do not certify these continuum bounds.

### The finite trial

For equally spaced \(N\) angular stations the periodic P1 interpolant has true coefficients \(\widehat t_{\ell}\,\operatorname{sinc}^2(\pi k/N)\) at \(k\equiv\ell\bmod N\), with Fourier phase moved by the first station when appropriate. Thus, in the nodal Euclidean matrix, the disk eigenvalue for \(\ell\ne0\) is \(2\pi/N\) times
\[
 {N\sin^4(\pi \ell/N)\over\pi^4}
 \left[\zeta(3,\ell/N)+\zeta(3,1-\ell/N)\right].
\]
The waist multiplier adds the positive rapidly decaying aliases
\(\sum_{k\equiv\ell} |k|(\coth(|k|H)-1)\operatorname{sinc}^4(\pi k/N)\), with the stated exact constant mode. The outer P1 trial is connected to the *actual* physical trace \(F(r_*e^{i\theta})\) at all angular stations and to \((\Gamma(s),h)\) at the other edge. Its complete energy includes both dense real Fourier blocks. The exact weak adjoint for \(T/2\) has right-hand trace loads \(|D|p\) and \(D_H(q-\bar q)\); on free facets the world force is minus the physical derivative of \(a(u,\mathrm{adjoint})\). A finite world difference tests the derivative and both resolutions search the same true admissible annular deformation. A first-order P1 exterior, finite alias truncation and floating arithmetic remain in the experiment. Its cost is one new global form; it does not recompute the previously stored pole-delta Green solves. [Physical solver](../scripts/r940_eliminate_the_whole_exact_hard_Enneper_disk_and_solve_the_complete_physical_annulus_with_its_nonlocal_polar_trace.py).


### Realizable shape descent for the two hard traces on any free open patch

Write \(J=T/2\), and let \(v\) solve the same full coercive problem with the adjoint loads \(|D|p\) and \(D_H(q-\bar q)\). If external physical variations are supported away from the two hard circles, their actual weak metric derivative \(h\) gives
\[
 DJ[h]=-\delta a(u,v)
 =\int_A\left[\langle h,du\mathbin{\odot}dv\rangle_g
        -\tfrac12\operatorname{tr}_g(h)\langle du,dv\rangle_g\right]dA_g .
\]
This stress has zero trace; at each point its two eigenvalues are exactly \(\pm |du|\,|dv|/2\). In particular its dependence on \(\nabla v\) is injective wherever \(du\ne0\).

Suppose the admissible physical shape class allows both signs of all sufficiently small smooth ambient variations in an arbitrary **nonempty open** subset of the connected free annulus, with symmetry copies where required. The relevant complete reach and diameter constraints must have slack for those perturbations. Apply the [two-sided high-frequency real embedding tests](R940-an-entire-free-uniformizing-latitude-survives-the-strong-hard-pole-and-detects-a-real-extrinsic-descent.md) there. The exact coefficients on both fixed ends do not vary. On the middle annulus \(g\mapsto b^{-1}\) has bounded first and second operator derivatives in a small supremum ball of coefficients by coercivity and the inverse identity. Thus the first metric increments of size \(O(1/n)\) contribute \(O(1/n^2)\) to the double-first-variation term; the actual second metric increment converges weakly to a positive rank-one test. In the displayed derivative integration against products of the two fixed \(L^2\) gradients suffices for that limit. A physical local minimum therefore forces the stress to be positive semidefinite on the free open set. Trace zero gives stress zero. The forward harmonic function \(u\) cannot be constant on the annulus, since a polar trace test of nonzero mean would then violate the source equation. In isothermal coordinates its critical points are isolated. Hence \(dv=0\) throughout the open patch; unique continuation makes \(v\) constant on the connected annulus. Testing the adjoint by \(1\) fixes its waist mean to zero and hence \(v=0\). The two independent boundary traces in its weak equation now force \(|D|p=0\) and \(D_H(q-\bar q)=0\), which gives \(T=0\). This intermediate statement does not require the free patch to contain an entire latitude. It neither supplies an interior minimum nor controls nonradial area density in the annulus when \(T=0\).

The implementation picks a real coarse facet inside the upper annulus, disjoint from both true mirror planes and both hard ends, maximizing \(|du|\,|dv|/2\) in this search. With \(n_0\) its actual unit normal and \(k\) its smaller stress eigendirection, test an actual ambient displacement
\[
 t\,n_0(1-|X-X_0|^2/.24^2)_+^4\sin(22\,k\cdot(X-X_0))
\]
and its disjoint whole reflection orbit. The maximum field, first derivative and second derivative norms are at most \(1,31,990\). Each separate sign \(|t|\le1.28\,10^{-6}\) preserves a global rolling radius greater than .933 for a baseline of reach \(>.93456\), by the all-pairs ambient transformation inequality. This finite test has its own actual field evaluation and does not rely on high-frequency asymptotics for the acceptance of a sign. Its direction and centers are fixed across the two resolutions.

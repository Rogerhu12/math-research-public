# Local physical shape control of arbitrarily many registered Green traces

On the [strong-polar closed carrier](R940-a-strong-exact-Enneper-pole-and-a-genuine-periodic-negative-shoulder-share-a-complete-macroscopic-sphere-with-radius-094.md), every independent finite collection of nonconstant Fourier coefficients on its two marked end circles can be varied independently to first order by actual normal deformations on one free patch. The statement applies at an explicit nearby thick physical carrier. The inverse function theorem there gives exact control of sufficiently small finite target changes. The admissible size depends on the chosen coefficients, the starting surface and the geometry margin.

Let \(A\) be the connected intermediate annulus in the [two-end problem](R940-both-exact-hard-ends-of-the-wide-carrier-give-a-one-ppm-bound-on-the-entire-free-annulus.md), with pole trace \(p\), waist trace \(q\), complete harmonic potential \(u\) and coercive form \(b\). Fix a real continuous linear functional \(\ell(p,q)\) of the two mean-free traces. Solve \(b(v,\cdot)=\ell(\cdot_p,\cdot_q)\); both \(u,v\) are harmonic in \(A\). A world displacement \(fN\) compactly supported in a smooth interior patch \(U\subset A\) gives
\[
 \delta\ell=-2\int_U f\,\langle II^\circ,S\rangle\,dA,\qquad
 S=du\mathbin{\odot}dv-\tfrac12\langle du,dv\rangle g .
\]
The overall sign depends on the convention for \(II\). The tensor \(S\) has zero trace and divergence; in isothermal coordinates it is a fixed multiple of the real part of \(u_zv_z\,dz^2\). The normalization of the Green source and both exact end operators stays fixed. If the physical pressure vanishes on \(U\), then \(S:II^\circ=0\) there.

Take an oriented, orthonormal principal frame \(e_1,e_2\) centered on a nonumbilic patch, let \(\omega(X)=\langle\nabla_Xe_1,e_2\rangle\), and denote the dual coframe by \(\theta_1,\theta_2\). The algebraic condition forces
\(S=a(\theta_1\otimes\theta_2+\theta_2\otimes\theta_1)\).
Writing out its two divergence equations gives
\[
 e_1a=-2a\,\omega(e_2),\qquad e_2a=2a\,\omega(e_1).
\]
Where \(a\ne0\) this requires \(d\log|a|=2*\omega\) and consequently \(d(*\omega)=0\). Thus it suffices to have a single point with \(d(*\omega)\ne0\), since this persists on a smaller open set. On that set \(S=0\). Harmonicity gives \(u_zv_z=0\). The forward field cannot be constant, by its nonconstant potential and its prescribed pole-side input of nonzero mean. Unique continuation now gives \(v\) constant on the connected annulus. Testing the adjoint by the constant 1 gives \(\bar v_q=0\); thus \(v=0\). The boundary traces of arbitrary tests in \(H^1(A)\) can be specified independently in \(H^{1/2}\), so \(\ell=0\). The pointwise obstruction is the same isothermic phenomenon that arises for holomorphic quadratic differentials in the variation of conformal structure. The particular Green adjoint and the two independent hard-boundary trace spaces enter explicitly here. [Bohle, Peters and Pinkall, Propositions 17 and 19](https://arxiv.org/abs/math/0411479).

For finitely many independent \(\ell_1,\ldots,\ell_m\), the preceding result says the linearized output map has full row rank. One can choose \(m\) smooth compactly supported normal variations giving a nonsingular matrix and apply the ordinary finite-dimensional inverse function theorem. Normals on the constructed patch are smooth and the perturbations extend to smooth ambient fields. The inverse function theorem applies to the true elliptic variational problem by the bounded inverse identity for \(b\) at nearby metrics. If mirrors are to be retained, test only independent functionals on the invariant trace space and use mirror copies of each localized field. The invariant normal pressures add on each symmetry orbit. On the full two-circle mean-free \(H^{1/2}\) trace space, vanishing of all annihilators gives density of the first-order image, with the same symmetry qualification. This gives neither a bounded right inverse for infinitely many coefficients nor an estimate of the distance to zero for a finite collection.

## A concrete shape with this control

The horizontal disk of radius .38 is contained in the unrounded top domain. The exterior physical cap is exactly planar beyond horizontal radius .35 as long as the point stays in this disk. The preceding genuine polar transition step acts only up to horizontal radius .31. Choose a point of radius .365 at angle \(\pi/4\) and a horizontal radius \(w=.006\); its disk lies entirely in the exact plane and misses the meridians. All mirror images are disjoint. Introduce Cartesian coordinates \(X,Y\) in this plane centered at that point, \(a=X/w,\ b=Y/w\), \(u=a^2+b^2\), and on the upper patch add the graph
\[
 h=\epsilon w^2(1-u)_+^6
      \left[\tfrac12(a^2-b^2)+ab(a^2+b^2)\right],\qquad
 \epsilon=5\,10^{-6}.
\]
Use the reflected graphs on the other three patches and on the opposite hemisphere. Multiplying by the same smooth or \(C^2\) ambient height factor \(\operatorname{sgn}(y)S(|y|-2.1)\) as in the strong-pole construction leaves the formula literal on these top and bottom planes and vanishes on the seat and shoulders. On its support the absolute polynomial, gradient and Hessian in \(a,b\) have bounds \(1.5,3,13\). The cutoff's gradient and Hessian are bounded by 12 and 132. Therefore for the complete ambient displacement \(\|B\|\le1.5\epsilon w^2,\ \|DB\|<22\epsilon w,\ \|D^2B\|<300\epsilon\). The supports have disjoint horizontal footprints; the disjoint upper/lower changes form one vertical field. The all-pairs reach transformation estimate applied to the preceding reach \(>.93456\) gives reach
\[
 > (1-22\epsilon w)^2/\bigl[(1+22\epsilon w)/.93456+300\epsilon\bigr]>.933.
\]
The diameter increases by at most \(3\epsilon w^2\), so its initial upper bound stays below 9.314. Both exact hard metrics, all moving-panel frames and the two mirror-meridian lengths are retained. There is a genuine two-sided geometry margin for the subsequent sufficiently small supported variations.

At the center the first derivatives of \(h\) vanish and the principal curvatures are \(\epsilon,-\epsilon\) up to the global normal sign. In the graph's oriented orthonormal frame obtained from the coordinate vectors the rotation angle \(\beta\) of the principal frame has first derivatives zero. To compute \(d(*\omega)\) compare first with the graph obtained after removing the term \(ab(a^2+b^2)\). Its two reflection planes give \(\operatorname{div}\omega=0\) at their fixed point: an orientation-reversing reflection preserves the unoriented principal lines and changes the principal connection to its negative. Restoring the quartic changes no graph jet of order at most three. It leaves the metric through order two and the frame connection through order one unchanged at the center. The off-diagonal shape entry changes to second order by
\(\partial_{XY}[\epsilon(X^3Y+XY^3)/w^2]\).
The simple-eigenvector derivative divides this by the eigenvalue gap \(2\epsilon\). Hence the change in \(\Delta\beta\) is \(12\epsilon/(2\epsilon w^2)=6/w^2\). The principal connection adds \(d\beta\) to the chosen frame connection. In particular \(|*d(*\omega)|=6/w^2>0\) at the actual center, giving the required open patch. The small amplitude preserves thickness; it supplies no favorable conditioning estimate by itself.

The full-domain consequence proved here is first-order control and exact nearby local control of finite boundary data. One must still reach the desired trace values with quantitative margins, recover uniform control of all modes and the two-dimensional area density, and produce an exact \(C^2\) common metric. The following [two-boundary physical measurement on the precursor](R940-the-two-complete-hard-Green-traces-locate-the-largest-measured-mismatch-at-the-waist-of-the-strong-polar-carrier.md) records the size of the required change in its largest mode.

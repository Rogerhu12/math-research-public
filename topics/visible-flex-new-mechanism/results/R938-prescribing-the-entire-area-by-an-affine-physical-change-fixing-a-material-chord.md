# Prescribing the entire area by a physical affine change that fixes a material chord

Let \(F_t\) be a compact embedded surface family, \(C^2\) in time with values in material \(C^2\). Select two distinct material labels \(p,q\) at which an endpoint amplitude is witnessed. Write \(c_t=F_t(p)\) and take the oriented unit vector \(e_t\) along \(F_t(q)-F_t(p)\). The chord stays nonzero on the compact time interval. A smooth transverse frame along this interval is available by parallel transport. In the resulting coordinates write \(x-c_t=(z,v)\), \(v\in{\mathbb R}^2\).

For a freely chosen shear \(d_t\in{\mathbb R}^2\), a positive matrix \(K_t\in SL(2,{\mathbb R})\) of determinant one (positive here means orientation preserving), and \(\lambda>0\), consider the affine spatial map
\[
 (z,v)\longmapsto (z+d_t\cdot v,\ \lambda K_t v).
\]
It fixes the full chord line pointwise. For a unit normal \((n_\parallel,n_\perp)\), its two-dimensional area factor is the norm of the cofactor on this normal, namely
\[
 J(\lambda)=\lambda\sqrt{\lambda^2n_\parallel^2+
                 |K_t^{-T}(n_\perp-d_t n_\parallel)|^2}.
\]
The two squared terms cannot vanish simultaneously. Consequently \(J'(\lambda)>0\) for every material point. At \(\lambda\downarrow0\), its integral tends to zero. At \(\lambda\uparrow\infty\), its integral tends to infinity, since the integrand increases to infinity pointwise. Every positive prescribed total area has one and only one scale \(\lambda(t)\). Smooth positive target data and \(C^2\) choices of \(d_t,K_t\) give a \(C^2\) scale by differentiation under the integral and the implicit function theorem. Taking \(K_0=I,d_0=0\) and the true initial area as the common target gives exactly \(\lambda(0)=1\). For \(K=I,d=0\) and ratio \(R=A^*/A\) to the original area, the root lies between \(R\) and \(\sqrt R\), in either order. This follows from the two pointwise bounds by \(\lambda,\lambda^2\).

Any labelled amplitude lower bound from that one true chord is preserved. The entire initial configuration stays fixed with the indicated initial choices. The two-ended unlabelled image comparison may change. At each time the transformed two jets, signed curvatures, ordered partners and whole-image amplitudes are the ones of the actual new affine image. In particular the reach lower bound \(\sigma_{\min}(A)^2r/\sigma_{\max}(A)\) follows from the old ordered-point tangent-plane inequality if the old image has reach \(r\). There is no claim of automatic endpoint reach. Fixing three-dimensional configurations of more marked points uses a different construction; the compactly supported physical area correction on the complement of the marks applies to a sufficiently small discrepancy.

For the same target area, \(d_t\) and the unit-determinant transverse matrix are still free physical directions. Along any differentiable scalar choice \(b\) of these controls,
\[
 \frac{d\lambda}{db}
   =-\frac{\int \partial_b J\,dA}{\int\partial_\lambda J\,dA}.
\]
The denominator is strictly positive. A marked area-prescribing material diffeomorphism may subsequently match the area density of the fixed metric. Exact determinant matching still leaves the largest relative stretch to control.

All these assertions about the scalar root also hold for any specified positive area cubature, using the true normal and tangent area at each of its points. Different cubatures can give different roots. In a cubic time family one can apply the affine change to the terminal control and transmit its physical displacement to adjacent controls; this preserves the original polynomial time class but enforces the scalar root only at the terminal time and on the selected rule. The separate discrete and whole-surface scopes are essential in comparing the helical endpoint areas.

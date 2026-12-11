# Odd Gauss supports move a closed sphere on its exact area and total mean-curvature level

Let \(X:S^2\to\mathbb R^3\) be a smooth embedded oriented sphere with outer normal \(N\). Write \(S=dN\) in the physical tangent plane and \(M=\tfrac12\int\operatorname{tr}S\,dA\). The outward unit sphere has \(S=I\). For a smooth function \(h\) on the round unit sphere, set
\[
 Q_h=\nabla^2h+hI,\qquad
 Y=X+h(N)N+\nabla h(N).
\]
In the statements about the enclosed body, assume \(Y\) is an embedding with the indicated normal outward. For the integral identities it suffices that its differential has positive determinant in the common oriented tangent planes. The explicit reciprocal-radius spheres in the accompanying calculation are smooth wherever their normal offsets are regular.

The differential of the degree-one homogeneous extension's gradient at \(N\), restricted to \(N^\perp\), is \(Q_h\). Thus
\[
 dY=dX+Q_h\,dN,\qquad dN\text{ is unchanged}.
\]
The signed area multiplier is \(\det(I+Q_hS)\). The curvature measure \(K\,dA\), including its sign, is preserved under this change at each material point. With the fixed normal field, \(\det(I+(Q_h+sI)S)\) gives the area multiplier of each further normal offset. If it stays positive for \(|s|<r\) and \(X\cdot N+h(N)+s>0\) throughout, radial projection of each offset is a positive local diffeomorphism of degree one. Its radius increases strictly in \(s\) at fixed radial direction. This proves the global normal tube on that candidate.

Every continuous function \(f\) has \(\int f(N)K\,dA=\int_{S^2}f\,d\sigma\), by the signed degree one of the Gauss map. Expand the determinant along \(\lambda h\). Its linear coefficient integrated over the surface equals \(\int h(N)\operatorname{tr}S\,dA\), by the first variation of area with normal speed \(h(N)\) on a closed surface. Its quadratic coefficient is \(\int_{S^2}\det Q_h\,d\sigma\). On the unit sphere integration by parts and the integrated Bochner identity give \(\int\det(\nabla^2 h)=\tfrac12\int|\nabla h|^2\), hence
\[
 A(Y)-A(X)=\int h(N)\operatorname{tr}S\,dA+
             \int_{S^2}\left(h^2-\tfrac12|\nabla h|^2\right)d\sigma.
\]
Apply this identity to \(h+s\) and differentiate in the constant \(s\). The resulting linear coefficient in \(s\) gives \(M(Y)-M(X)=\int_{S^2}h\,d\sigma\).

Choose finitely many real round-sphere harmonics \(e_j\) orthonormal in ordinary spherical area, with degrees \(\ell_j\ge2\). For \(h=\sum h_j e_j\), define
\[
 q_j=\ell_j(\ell_j+1)/2-1,\quad b_j=\int e_j(N)\operatorname{tr}S\,dA,\quad
 c_j=b_j/(2\sqrt{q_j}),\quad z_j=\sqrt{q_j}\,h_j .
\]
The total mean curvature is unchanged, and the exact area difference is \(2c\cdot z-|z|^2\). All solutions of the area equation are \(z=(I-O)c\) with \(O\) orthogonal. For every unrestricted real vector \(v\), the following smooth choice at every time includes the case \(c=0\):
\[
 d=\frac{v}{1+|c|^2},\quad J=d c^T-c d^T,\quad e=|c|^2|d|^2-(c\cdot d)^2,\qquad
 z=\frac{2(e c-Jc)}{1+e}.
\]
Indeed \(J^2c=-ec\), and \(z=(I-(I-J)^{-1}(I+J))c\). At \(v=0\), \(c\ne0\), its derivative has range all of \(c^\perp\), the tangent to the exact area level. If \(c=0\), the level in these strictly higher harmonics consists only of \(h=0\).

When every harmonic is odd, all directional widths are unchanged. For each direction \(w\), the support maximum of either embedded body is attained at a point with outer normal \(w\). The two surfaces have exactly the same material fibers of \(N\). At every point of the fiber \(N=w\), \(w\cdot(Y-X)=h(w)\). Taking the two maxima gives an exact support shift \(h(w)\), even when a fiber includes several maximizers. The support shifts at \(w,-w\) cancel. In particular the full Euclidean diameter of that time section is preserved. Marked material displacements must still be recomputed. The pointwise preservation of the signed Gauss map also explains why changes of the underlying reciprocal surface are permitted in the same physical update.

For a reciprocal sphere \(X_0=n/u(n)\) followed by the existing exact scale \(a>0\) and constant parallel \(d_0\), put \(s=u^2+|\nabla u|^2\), \(B=\nabla^2u+uI\) and \(T=\operatorname{tr}B-\nabla u^TB\nabla u/s\). The same harmonic moments are
\[
 b_j=a\int_{S^2}e_j(N)\frac{T}{u^2}\,d\sigma,
 \qquad N=(un+\nabla u)/\sqrt{s}.
\]
The parallel contributes \(2d_0\int e_j(N)K\,dA=0\). This expression fixes the mathematical \(c(t)\) by exact integration whenever the underlying physical world is specified. Numerical quadrature and sampled focal tests have their own errors. The companion computation varies the underlying reciprocal profiles together with these exact-level degrees of freedom on the [six-step spherical family](R940-a-smooth-positive-comparison-tensor-approximates-the-optimal-log-strain-on-every-material-fiber-with-a-relative-bound.md#further-physical-changes-with-all-fifth--and-sixth-degree-material-harmonics).

For arbitrary smooth zero-mean support basis functions \(f_i\), replace the diagonal \(q_j\) by the quadratic form
\[
 C_{ij}=\int_{S^2}\left(\tfrac12\nabla f_i\cdot\nabla f_j-f_i f_j\right)d\sigma .
\]
It is positive definite on any such finite span containing no nonzero restriction of a linear ambient function. This follows from the round spherical spectrum: only degree one has zero cost on the mean-zero subspace. Changing basis to whiten \(C\) gives exactly the area sphere above. For a physical seam whose normals lie on the equator, a zero-mean span of \(f_i(n)=n_z^4 g_i(n)\) has its support vectors \(f_iN+\nabla f_i\) and their first two spherical derivatives zero there. Every material position and both spatial derivatives along that seam therefore agree with the original ones. Mirror symmetries can be imposed on the basis. For a centrally symmetric original world the odd coefficients \(b_j\) vanish, so the mean-zero odd area level contains only zero. A mirror-invariant even subspace can have nonzero \(b\); the full width identity above requires oddness.

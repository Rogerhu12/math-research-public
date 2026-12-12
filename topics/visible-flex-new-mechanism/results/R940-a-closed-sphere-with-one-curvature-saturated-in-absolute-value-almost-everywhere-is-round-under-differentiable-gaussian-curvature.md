# A closed sphere with a saturated principal curvature is round when its Gaussian curvature is differentiable

Let \(X:S^2\to{\mathbb R}^3\) be a \(C^2\) embedding. Choose its outward unit normal \(N\), take the shape operator \(S=dN\) in tangent coordinates, and let \(R>0\). Assume \(\|S\|\le R^{-1}\), that \(\|S\|=R^{-1}\) almost everywhere, and that the intrinsic Gaussian curvature \(K\) is \(C^1\). Then \(X(S^2)\) is a round sphere of radius \(R\). A two-sided normal tube of radius \(R\) supplies the required upper curvature bound. The sign of the saturated principal curvature may initially depend on the material point.

A smooth complete surface with *one fixed signed* nonzero principal curvature is already covered by the classical sphere-or-tube classification of Shiohama and Takagi. Here the input is a bound in absolute value with pointwise choice of active sign. We require only two derivatives of the embedding plus one derivative of its intrinsic Gaussian curvature. [Shiohama and Takagi, *A characterization of a standard torus in \(E^3\)*, 1970](https://doi.org/10.4310/jdg/1214429643)

### The curvature interval between a tube and a sphere

The largest absolute principal curvature is continuous. Its full-measure equality holds everywhere. On the open set \(-1<R^2K<1\), exactly one eigenvalue is active and it has a locally constant sign \(\sigma\). The other eigenvalue differs from it and has absolute value strictly less than \(1/R\). The \(C^1\) map
\[
 c=X-\sigma RN
\]
has constant rank one on this set. Its image in a constant-rank chart is a regular \(C^1\) curve. Every surface normal above a fixed center is orthogonal to the tangent of this curve, since the image of \(dc\) lies in the tangent plane of the corresponding surface foot. Along each fiber \(X=c+\sigma RN\). Its regular images are therefore open arcs of the circle of radius \(R\) perpendicular to the center tangent.

The unit tangent of the center curve is \(C^1\). To see this, take two sufficiently close sections in the local constant-rank product whose normals at one center are distinct and not opposite. Their normals along the sections are \(C^1\), and their normalized cross product, with its sign fixed locally, equals the unit tangent of the center curve. Reparameterized by arclength, that curve is \(C^2\). Local descriptions centered at different points of the same fiber agree where the rank charts overlap, including the germ of the center curve and its arclength curvature vector.

Use a parallel orthonormal frame in the plane normal to the center curve, and set \(n=e_1\cos\theta+e_2\sin\theta\). Write \(b\) for its arclength curvature vector. The corresponding surface is \(c+\sigma Rn\). At fixed angle its arclength-parameter derivative in the longitudinal direction is \((1-\sigma R\,b\cdot n)c'\), and the derivative of the normal is \(-(b\cdot n)c'\). Consequently along the circle centered at \(c\)
\[
 F=\frac{1}{1-R^2K}=1-\sigma R\,b\cdot n=1+A\cos\theta+B\sin\theta.
\]
This direct local calculation uses no derivative of the shape operator.

Suppose \(1/3<R^2K<1\) at one point. There \(F>3/2\), so the amplitude of this sinusoid is strictly greater than \(1/2\). Choose a direction on the circle leading to its first descending crossing of \(F=1/2\). Before the crossing, \(F\) has a finite upper bound and is strictly above \(1/2\), keeping \(K\) in the open constant-rank set. The fiber continues to the crossing. Indeed, any finite angular limit before it yields a point of the compact embedded surface. At this point the continuous value of \(F\) is still finite and greater than \(1/2\). The rank chart at this point continues the same circle and, by overlap, the same coefficients. At the crossing the smooth ambient circle has a nonzero tangent and the intrinsic \(K\) reaches its global minimum \(-R^{-2}\). The material curve has a regular one-sided tangent there by a local inverse coordinate projection of the \(C^2\) embedding. A differentiable function that attains its minimum has zero derivative in that direction. But the sinusoid crosses \(1/2\) with nonzero derivative and \(dK=dF/(R^2F^2)\). This contradiction excludes the whole open interval \((1/(3R^2),1/R^2)\).

A \(C^2\) immersed sphere has an umbilic. In its absence either simple principal eigenline would be a continuous real line bundle on \(S^2\), hence orientable, giving a nowhere-zero tangent vector field. At an umbilic the saturation hypothesis gives \(K=1/R^2\). The continuous curvature on a connected surface cannot leave this value without entering the forbidden interval. Thus the whole sphere is umbilical with principal curvature of constant sign and modulus \(1/R\). The derivative of \(X-\sigma RN\) vanishes everywhere. This proves the assertion.

### What a positive intrinsic cap can test with less regularity elsewhere

Suppose only that a positive-curvature region of the image is \(C^2\) with continuous second fundamental form and saturation almost everywhere there. Let \(p\) be a point with \(0<K(p)<1/R^2\). Orient its curvature circle so \(F'\le0\) at \(p\). For unit intrinsic length \(s\) along this circle while \(K>0\),
\[
 F(s)-1\le (F(p)-1)\cos(s/R),\qquad 0\le s\le \pi R/2 .
\]
The curvature circle is an intrinsic geodesic because its ambient curvature vector is normal to the surface. It cannot reach an umbilic in this interval, since \(F\) stays bounded. Consequently a positive-curvature region extending through the closed intrinsic ball of radius \(\pi R/2\) about such a point is incompatible with saturation. More quantitatively, if the intrinsic ball of radius \(L<\pi R/2\) about \(p\) has \(K\ge k>0\), then
\[
 \frac{k}{1-R^2 k}\ \le\ \frac{K(p)}{1-R^2K(p)}\cos(L/R).
\]
This version can be used when regularity has been proved only on that positive-curvature cap. Every enclosing ball and curvature estimate still pertains to the fixed target under test.

### A positive-curvature patch in a rough isometry of the fixed metric

The precise local upgrade needed by the preceding test is Corollary 4 of Conti, De Lellis and Székelyhidi Jr. For a \(C^{2,\beta}\) metric of positive Gaussian curvature on an open material coordinate set, the image of a \(C^{1,\alpha}\) isometric immersion with \(\alpha>2/3\) is locally a \(C^{2,\beta}\) strictly convex graph. The theorem and its appendix address open sets. In particular it applies to a \(C^{1,1}\) isometry on a positive-curvature part of the *actual fixed metric*. [Conti, De Lellis and Székelyhidi Jr., Corollary 4 and its proof](https://www.math.ias.edu/delellis/sites/math.ias.edu.delellis/files/iso60.pdf)

For a closed actual \(C^{2,\beta}\) metric on \(S^2\), assume a separate variational conclusion rules out every \(C^2\) open image patch except a spherical patch of radius \(R\). Then on every point with \(K>0\) the local upgrade gives \(K=R^{-2}\). Gauss–Bonnet guarantees such a point. By continuity and connectedness this forces \(K=R^{-2}\) everywhere. The same local upgrade and the rigidity of the round metric give the round sphere. A bound on the uniform logarithmic error from a smooth comparison metric does not confer its local coefficient regularity on the induced metric of a particular maximizing map.

### Integral consequences that allow a rough second fundamental form

For a \(C^{1,1}\) embedded sphere of positive reach, assume the a.e. Gauss equation and a.e. saturation at the same \(R\). With \(H=\tfrac12\operatorname{tr} S\), the unordered principal curvatures give \(|2H|=R^{-1}+RK\). Hence
\[
 \int |H|\,dA=\frac{A}{2R}+2\pi R,\qquad
 4\int H^2\,dA=\frac A{R^2}+8\pi+R^2\int K^2\,dA .
\]
If the active sign is the outward positive sign almost everywhere and the two-sided reach is at least \(R\), one also has \(A-2R\int H\,dA+4\pi R^2=0\). By the area formula the inner parallel image \(X-RN\) has zero two-dimensional measure. Every point on the boundary of the bounded domain eroded by radius \(R\) has a nearest foot and belongs to this image. A bounded set containing a ball has positive two-dimensional measure on its boundary, by radial projection from the ball center. Thus the eroded set has empty interior and lies in that zero-area parallel image. Integrating the inner tube Jacobian up to \(R\) gives \(V=RA/2-2\pi R^3/3\).

The full roundness proof uses continuity of the principal curvatures. An a.e. saturation conclusion for a \(C^{1,1}\) compactness limit, and separate \(C^2\) attainment for a different choice of variational weight, do not by themselves meet the hypotheses for one embedding. The theorem supplies no finite-error exclusion for a film with a nonzero metric tolerance.

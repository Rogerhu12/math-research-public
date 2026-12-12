# Three equal-area material forms give the exact static metric error for all times

Consider the induced forms \(A_t=F_t^*e\) on one material tangent plane. Assume that their determinants agree in the same frame at all times. This condition concerns the *pointwise material area densities*. A common total area is enough to begin constructing a registration realizing the hypothesis; the shear of that registration has to be included in the forms.

For a triple of times define the three nonnegative scalars
\[
  x_{ij}=-\frac{\det(A_i-A_j)}{2\det A_i}.
\]
Write the three values as \(x,y,z\), with \(z\) a largest value. The smallest relative error over all static positive definite forms for this triple is given by
\[
 E(x,y,z)^2=
 \begin{cases}
 z/(2+z),&x+y\le z,\\[2mm]
 \displaystyle\frac{2xyz}{\,4xy-(x+y-z)^2+2xyz\,},&x+y>z .
 \end{cases}
\]
For any compact family, **the smallest error is the maximum of this expression's square root over all triples**. For a prescribed strict tolerance \(e<1\), the first case is just \(z(1-e^2)<2e^2\). The second is a polynomial test \(2(1-e^2)xyz<e^2[4xy-(x+y-z)^2]\). If only two distinct times are available, repeat a time. These formulas use the direct determinants of the small differences between measured forms.

To prove the result, first divide the forms by their shared square root determinant. A determinant-one matrix \(\left(\begin{smallmatrix}a&b\\b&c\end{smallmatrix}\right)\) corresponds to the future unit Lorentz vector \(X=((a+c)/2,(a-c)/2,b)\). With signs \(+--\), two such vectors satisfy
\[
  \langle X_i,X_j\rangle=\tfrac12\operatorname{tr}(A_i^{-1}A_j)
                 =1+x_{ij}=\cosh d(X_i,X_j).
\]
At a determinant-one shape center \(B\), the eigenvalues relative to \(B\) at distance \(d\) are \(e^d,e^{-d}\). If \(R\) is the greatest of these distances, optimizing the scale of the static tensor gives relative error \(\tanh R\), by multiplying \(B\) by \(\cosh R\) and restoring the shared determinant scale.

In the hyperbolic plane a compact set has a smallest enclosing disk. Its center lies in the convex hull of its active tangent directions. Otherwise moving the center slightly in a separating direction decreases its largest distance, by compactness and first variation. The tangent plane has dimension two, so two opposite or three surrounding directions already determine its radius. The assertion also holds for a single point with radius zero. In the two-point case, choose the endpoints of the longest side of a triple. Their midpoint vector is \((X_i+X_j)/\sqrt{2+2\cosh d_{ij}}\); its disk covers the third point precisely when \(x+y\le z\). This includes collinear and repeated points.

In the remaining case all three directions act and the radius is positive. Put \(C_{ij}=\langle X_i,X_j\rangle\). The future circumcenter is proportional to \(\sum_i(C^{-1}\mathbf1)_i X_i\), so \(\cosh^2 R=1/(\mathbf1^{T}C^{-1}\mathbf1)\). Direct expansion gives
\[
 K=4xy-(x+y-z)^2,\qquad \det C=K+2xyz,\qquad
 \mathbf1^T\operatorname{adj}(C)\mathbf1=K .
\]
Here \(K>0\). The formulas follow. On a compact material surface the supremum over the plane and triple gives the infimum over smooth static metrics. In fact any strict slack allows one to extend a local center to its neighborhood and glue finitely many such tensors using a smooth partition of unity, since the two Loewner inequalities are convex in the tensor. The proof makes no geometric change to the embeddings or their normal tubes.

## A sharp pairwise sufficient tolerance

Let \(p\) be the largest individually optimized two-time relative error at this material point, and \(D=2\operatorname{atanh}p\) the hyperbolic diameter. In a three-active-point disk of radius \(R\), some pair subtends an angle at least \(120^\circ\). Hence the hyperbolic cosine law gives \(\sinh(D/2)\ge(\sqrt{3}/2)\sinh R\). This also bounds the two-active-point case. Consequently
\[
       e_{\rm opt}\le \frac{2p}{\sqrt{3+p^2}}.
\]
An equilateral hyperbolic triple attains equality at every side length. To guarantee a prescribed whole-time \(e\), it suffices that \(p\le\sqrt{3}\,e/\sqrt{4-e^2}\). The threshold at one ppm exceeds .866025403784 ppm. Strict slack permits the smooth global choice just described. This specializes the [four-form test for general time-dependent determinants](R940-exact-whole-tensor-pricing-by-a-single-quadratic-for-each-four-physical-forms.md).

For general area densities the same computation bounds the contribution from shape separately. Set \(s_t=\log(\sqrt{\det A_t}/\rho_*)\), where \(\rho_*>0\) is any fixed density in this frame. Apply the triple test to \(e^{-s_t}A_t\) to find its radius \(R\). The original forms admit common error at most \(\tanh(R+\tfrac12\operatorname{osc}_t s_t)\). Indeed the extreme log eigenvalues about the determinant-normalized center belong to \([\min s_t-R,\max s_t+R]\); optimally centering the two bounds gives this claim.

## A registration fixing six mirror-axis marks

For the [actual three-mirror closed motions after exact total-area normalization](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md), fix one octant. Let \(u\in[0,1]\) increase from the pole to the waist and \(\theta\in[0,\pi/2]\) run between vertical mirror planes. Write \(\rho_t(u,\theta)\,du\,d\theta\) for the true area element. Assume the radial coordinate and reflections are regular at the waist. By symmetry every octant has the same constant total area. Put
\[
 m_t(u)=\int_0^{\pi/2}\rho_t(u,\theta)\,d\theta,\qquad
 P_t(u)=\int_0^u m_t(v)\,dv,\qquad
 Q_t(u,\theta)=\frac1{m_t(u)}\int_0^\theta\rho_t(u,a)\,da .
\]
The triangular map from the initial material octant to time \(t\) is given by
\[
 U=P_t^{-1}(P_0(u)),\qquad Q_t(U,\Psi)=Q_0(u,\theta).
\]
In the open octant both inverses are strictly increasing, and
\[
 U'=\frac{m_0}{m_t(U)},\quad
 \Psi_\theta=\frac{\partial_\theta Q_0}{\partial_\Psi Q_t(U,\Psi)},\quad
 \Psi_u=\frac{\partial_u Q_0-\partial_U Q_t(U,\Psi)U'}{\partial_\Psi Q_t(U,\Psi)}.
\]
These derivatives give \(\rho_t(U,\Psi)U'\Psi_\theta=\rho_0(u,\theta)\) exactly. Reflect across each mirror. The map fixes each pairwise mirror intersection as the corresponding physical material mark. With smooth symmetric data the reflection at the waist is regular: in the signed distance parameter the radial change is odd about the waist and the angular change even; the angular changes across the vertical mirrors are their reflected extensions. At the pole it suffices that \(\rho_t=u(c_t+O(u^2))\) with \(c_t>0\), uniformly with the differentiated bounds through order two (each radial derivative reduces the power by one). This holds for a smooth positive density in a Cartesian polar chart invariant under the half turn. One obtains \(U=c u+O(u^3)\), \(\Psi=\theta+O(u^2)\) with the corresponding derivative bounds. In Cartesian coordinates the map thus has a linear isotropic first jet and a remainder of order three with second derivatives of order one; it extends as a \(C^2\) diffeomorphism. When a physical input has weaker polar regularity, one can instead choose smooth physical approximations preserving the specified strict inequalities before normalizing the area, or use a separate local regular volume registration at the two poles.

The motion of each physical image and its reach are preserved by this material registration. The new full metric for the triple test is the pullback by \((U,\Psi)\). In particular the term \(\Psi_u\) in its mixed and radial components must be evaluated on the actual family. This construction alone does not make the three-time bound small.


## Exact area on the sphere and the full metric on all twelve mirror arcs

Suppose the three mirrors generate the standard coordinate reflection group on a material sphere, with the usual six double-mirror vertices and twelve intervening arcs. Suppose the metrics and area forms are spatially smooth and depend continuously in the smooth topology on the physical time. Assume that the total area and the three full mirror lengths are constant. These are four of the five functionals in the [normal support construction](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md#three-mirror-perimeters-area-and-total-mean-curvature-with-all-six-axis-marks-fixed). Then **one time-continuous material registration fixes the six vertices, makes the area form everywhere equal to its initial value, and makes the full metric tensor on all twelve arcs equal to the initial tensor.**

First match the area forms equivariantly. One smooth construction is Moser's argument on the whole closed sphere: with an invariant reference area, solve the scalar mean-zero Poisson equation for the difference of the densities. Its gradient gives the flux for the interpolation of the two positive area forms. The flux divided by the interpolated density yields a mirror-equivariant vector field. Integrate over the interpolation parameter separately for each physical time; all operations depend continuously on that time. This gives the common fixed area form \(\mu\) with the initial map the identity.

The other two mirrors permute the four quarters of each mirror circle, so the corresponding individual arcs now have equal length in their initial and current metrics. On each arc the increasing arclength match defines the boundary map required for the registration. This map has the natural odd reflection extension at a vertex. In local mirror coordinates \(x,y\), the two desired arc derivatives \(\lambda_x,\lambda_y\) at that vertex satisfy \(\lambda_x\lambda_y=1\). Indeed both metrics are diagonal in the two reflection directions and have the same determinant there.

Use the convention \(\iota_{X_H}\mu=dH\). If \(\mu=\rho(x,y)\,dx\wedge dy\), the local Hamiltonian \(H=\rho(0,0)\log(\lambda_x)xy\) times a mirror-even cutoff has linearized unit-time flow \(\operatorname{diag}(\lambda_x,\lambda_x^{-1})\). Use disjoint vertex neighborhoods and the group translates with orientation character. After these maps each remaining arc adjustment has derivative one at both endpoints. Interpolate each remaining increasing arc diffeomorphism with the identity in a fixed increasing coordinate chosen odd about the endpoints. Its velocity \(T\) and first derivative vanish at endpoints, and its reflected extension is odd there.

In a single-edge chart the Hamiltonian \(H=y\rho(x,0)T(x)\) times a transverse cutoff generates exactly the required boundary velocity. At a double vertex with the second arc velocity \(V\), use
\[
             H=y\rho(x,0)T(x)-x\rho(0,y)V(y).
\]
The unwanted derivative on either axis is zero because the other velocity vanishes to first order at zero. Each local Hamiltonian vanishes on the boundary graph. A smooth invariant partition of unity therefore glues its boundary derivatives without any additional boundary velocities. Taking the orientation-character extension makes its Hamiltonian vector field commute with every reflection, including orientation-reversing ones. Its time-dependent flow on the compact surface realizes all residual boundary adjustments while exactly preserving \(\mu\).

On a single mirror the reflection splits the tangent plane into two lines orthogonal for both metrics. The arclength condition equates the tangential entries of the two pullbacks. Equality of their area densities then equates the transverse entries as well. The same conclusion holds by continuity at the six vertices. This proves exactness along the full graph. Compactness of the time interval and the graph gives a uniform positive-width neighborhood with relative spectral error below any prescribed positive tolerance. Its width and the shear in the remaining parts of the eight faces require separate estimates.

The smoothness assumption here allows a spatially smooth Moser and Hamiltonian registration, including at the corners; each is constructed on the closed sphere. For less regular images the earlier \(C^2\) image-registration lemma controls the metric error of an image-preserving approximation. That lemma alone does not make the approximated registration exactly area preserving. Regularity with a prescribed Jacobian needs its own argument. [Dacorogna and Moser, 1990](https://ems.press/journals/aihpc/articles/4077068)

### Exact registrations at the regularity of a piecewise smooth polar sphere

Assume the material sphere and the three reflections are smooth. Suppose the positions are continuous in time in \(C^2\), with a uniform spatial \(C^{2,\alpha}\) bound for some \(0<\alpha<1\). The five integrals in the preceding construction are precisely constant. Each material density is then positive and uniformly \(C^{1,\alpha}\), with a uniform positive lower bound. The construction above admits registrations continuous in time into \(C^2\) that give the exact same area form on the whole sphere and exactly the same metric on the entire mirror graph. The initial registration can be the identity. The proof is quantitative in the regularity assumptions apart from the final choice of a positive width for the specified spectral tolerance.

Fix a round area form of the common total mass with all three reflections isometric, and write each density as \(\rho\,d\omega\). Fix \(0<\gamma<\beta<\alpha\). Smooth \(\rho\) with the round heat kernel for one small positive time to obtain \(\widetilde\rho\). The family of differences tends uniformly to zero in \(C^{1,\beta}\). The round heat operator preserves the integrals and symmetries. Put \(\rho_s=(1-s)\widetilde\rho+s\). The time-one flow \(F\) of \(\nabla\Delta^{-1}(\widetilde\rho-1)/\rho_s\) sends \(\widetilde\rho\,d\omega\) to \(d\omega\). The vector fields, the maps, and their inverses have uniform \(C^{1,\alpha}\) bounds independent of the smoothing time. This follows from the positive lower bound for \(\rho_s\), the round Schauder estimate, and the differentiated flow equation. Consequently \(h=(\rho/\widetilde\rho)\circ F^{-1}\) tends uniformly to one in \(C^{1,\beta}\), and its round mean equals one. For fixed positive smoothing time, \(F\) is spatially smooth and varies continuously in the required norms.

The map from small mean-zero \(u\in C^{3,\beta}\) to the round Jacobian of \(x\mapsto\exp_x\nabla u\) minus one has values in mean-zero \(C^{1,\beta}\). It is smooth there, and its derivative at zero is the round Laplacian. The Banach inverse function theorem therefore supplies a unique small \(u\) with Jacobian \(h\). Equivariance follows from uniqueness. Writing \(\Psi(x)=\exp_x\nabla u(x)\), the composition \(\Psi\circ F\) sends the *original* density exactly to \(d\omega\). The maps and inverses have uniform \(C^{2,\beta}\) bounds after fixing the smoothing time. Compactness and uniqueness, or continuity of composition and inversion in the lower exponent \(\gamma\), give continuous dependence into \(C^2\). Conjugating the registrations by their value at initial time restores the original initial material map and its fixed area form.

For the edge corrections one can work in the common round-area coordinates before this last conjugation. The smooth Hamiltonians near vertices still match the two reciprocal derivatives there. The remaining monotone arclength maps of the arcs are \(C^{2,\beta}\), or \(C^{2,\gamma}\) after a harmless reduction in exponent. Their linear isotopy induces a tangential velocity \(T\) of this regularity. In signed local edge coordinates the remaining map commutes with the reflection about the vertex, so \(T\) is odd, and its derivative there is already zero. Thus \(T,T',T''\) all vanish at the vertex. At an edge \(y=0\) write the smooth common area form as \(\sigma(x,y)dx\,dy\). Prescribe a Whitney jet of order three for the Hamiltonian by setting
\[
 H=0,\quad H_y=\sigma(x,0)T,\quad
 H_{xy}=(\sigma T)',\quad H_{xxy}=(\sigma T)''
\]
and setting its other components to zero. Use the orientation-corrected transverse prescription on the other axis. All prescribed jets at a vertex are zero. Taylor's inequality on one axis and the comparability of the distance of two points on distinct transverse axes to the larger distance from the vertex verify the Whitney conditions through order three, with Hölder remainders. The bounded linear Whitney extension in fixed charts gives \(C^{3,\gamma}\) Hamiltonians. A partition of unity combines the local Hamiltonians without changing the boundary velocity because their value is zero on the graph. Averaging with the orientation character preserves that boundary velocity and gives the mirror symmetries. The flows are \(C^{2,\gamma}\), preserve the common area, and realize the prescribed edge maps. Using a smaller exponent once again gives continuity in time in \(C^2\). Equality of the transverse metric along each arc follows from its equal density and orthogonality as before.

For a concrete piecewise smooth polar sphere this proof applies when the physical Cartesian first two jets agree on the finite joins and its piecewise third derivatives are bounded, including in regular Cartesian coordinates near the poles. These checks give a uniform Lipschitz second jet. A support displacement followed by the image-preserving registration also has this regularity when the old normal and the registered tangent projections have uniformly Lipschitz first derivatives and uniformly invertible local projections. The theorem does not supply values of the five integrals or a bound on strain inside the eight faces.

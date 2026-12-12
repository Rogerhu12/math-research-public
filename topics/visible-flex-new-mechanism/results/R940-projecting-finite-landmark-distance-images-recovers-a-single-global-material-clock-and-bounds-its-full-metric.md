# A finite distance-coordinate image determines a smooth registration and controls its complete metric

Let \(S_0,S_t\) be smooth closed Riemannian two-spheres. A physical realization may have arbitrary changes of sign of Gauss curvature. For each of finitely many actual marks \(a_{tj}\) define
\[
 \Psi_t(x)_j=\chi(d_t(x,a_{tj})).
\]
Use the same nonnegative smooth cutoff for corresponding marks. Make it a positive multiple of \(s^2\) near zero, strictly increasing until a plateau, and constant strictly before the normal injectivity radius of every selected mark. On a closed subannulus of the strictly increasing region take \(\chi'=1\). This gives smooth *global* coordinates even at the source and the cut locus. Different marks may have different cutoffs fixed over time.

Assume that \(\Psi_t\) embeds each sphere in Euclidean coordinate space. Write \(\Sigma_t=\Psi_t(S_t)\), \(\tau_t=\operatorname{reach}(\Sigma_t)>0\), and \(\delta=d_H(\Sigma_0,\Sigma_t)<\tau_t\). These reaches concern the distance-coordinate images; the reaches of the physical spheres are separate quantities. For \(x\in\Sigma_0\), let \(y\) be its closest point on \(\Sigma_t\), and set \(s=\sup\|P_{N_y\Sigma_t}|_{T_x\Sigma_0}\|\). When \(s<1\) one material map covers the whole surface:
\[
                     F_t=\Psi_t^{-1}\pi_{\Sigma_t}\Psi_0 .
\]
Indeed nearest projection has differential \((I-S_{x-y})^{-1}P_{T_y\Sigma_t}\), where \(\|S_{x-y}\|\le\delta/\tau_t\). The restricted differential has rank two. The map is a covering by compactness, and a connected covering of \(S^2\) is one sheet. For smooth input families with uniform strict bounds this gives \(F_0=\mathrm{id}\) and a family continuous in \(C^2\). It suffices that the coordinate embeddings depend continuously in \(C^3\) on time. One may obtain the tangent-angle bound directly, or use the signature-space estimate
\[
 s\ \le\ \inf_{\ell>0}
 \left[\frac{\ell}{2\tau_0}+\frac{(\ell+2\delta)^2/(2\tau_t)+2\delta}{\ell}\right].
\]
For the latter, take the unit-speed geodesic of \(\Sigma_0\) leaving \(x\) in any unit tangent direction \(v\). Its endpoint differs from \(x+\ell v\) by at most \(\ell^2/(2\tau_0)\). Its projection \(z\) on \(\Sigma_t\) satisfies \(|z-y|\le\ell+2\delta\) and \(\|P_{N_y}(z-y)\|\le |z-y|^2/(2\tau_t)\). Division by \(\ell\) gives the estimate in every normal direction.

At each material point \(p\), choose three coordinates on which \(\chi'=1\) at both corresponding sites. A strict interior margin in coordinate value greater than \(\delta\) on the source annulus suffices. In a \(g_0\)-orthonormal cotangent frame let \(u_j=d\Psi_{0,j}\) and \(v_j=d(\Psi_{t,j}\circ F_t)\) for these three indices. Thus \(|u_j|=1\), and, for \(B=(F_t^*g_t)^{-1}\), one has \(v_j^\top Bv_j=1\) by the distance eikonal equation. The actual differences satisfy
\[
 |v_j-u_j|\le e,\qquad
 e=\sup\|d\Psi_0\|_{g_0}\,[s+\delta/(\tau_t-\delta)] .
\]
This follows from the projection differential and \(\|P_{T_y}-I\|_{T_x}\le s\). A certified direct derivative estimate can replace \(e\). Form the three-row matrix with row \((v_{j1}^2,\sqrt2\,v_{j1}v_{j2},v_{j2}^2)\), and let \(a>0\) be a uniform lower bound on its smallest singular value over the chosen triples. The right hand side of the resulting linear system for \(B-I\) has entries \(1-|v_j|^2\) of magnitude at most \(2e+e^2\). With \(D=\sqrt3(2e+e^2)/a<1\),
\[
 \|B-I\|_{\rm op}\le\|B-I\|_F\le D,\qquad
 \|(F_t^*g_t)-I\|_{\rm op}\le D/(1-D).
\]
All matrices in the last inequality are written in the reference unit frame. This supplies a uniform relative spectral bound on one fixed material sphere and an explicit map realizing it. A three-row bound can be checked using just the reference coordinates: if their smallest singular value is \(a_0\), the perturbed row matrices differ in Frobenius norm by at most \(\sqrt3(2e+e^2)\), so \(a\ge a_0-\sqrt3(2e+e^2)\). Both signs of \(K\), the time interval and all overlap regions are included.

At \(\delta=0\) the nearest projection is the identity on the common coordinate image. Three distinct distance-gradient lines give \(a_0>0\) locally because their symmetric squares span all symmetric two-tensors in dimension two. Thus equality of the complete coordinate images gives an exact material isometry. Such finite coordinates are available on any one compact smooth sphere. At each point choose three sources a common small normal distance away in directions separated by \(120^\circ\), ensure the unit-slope annuli contain the point, and retain a finite cover of the resulting regular neighborhoods. Two of the three functions already supply local injective coordinates. A Lebesgue number supplies a uniform separation scale for this local claim. Add a sufficiently fine finite spatial net of further source functions, positive off their source and constant past a radius smaller than that separation scale. These functions distinguish all remaining widely separated pairs. Compactness then gives a global embedding. To apply the quantitative result to a prescribed family, the same corresponding marks must serve all its positions and the image bounds must actually be verified.

At positive \(\delta\), the terminal image of material mark \(a_{0j}\) is within true intrinsic distance \(\chi^{-1}(\delta)\) of its prescribed terminal position when \(\delta\) is below the plateau. This follows by evaluating its own coordinate, zero at the initial mark. Euclidean displacement is bounded by the same quantity on an isometrically immersed sphere. Thus an already paid strict marked-motion margin may pay this error, with no pointwise modification of the clock. The reparametrization preserves the physical image, its tube, and separation modulo rigid motions. A finite shortest-path cloud using a few marks provides a numerical test of part of the coordinate image. Certification of the cutoffs, the complete images and tangent bounds is needed for the stated uniform conclusion.


## Smooth numerical potentials suffice when their actual first derivatives are checked

The projection uses the coordinate fields and their derivatives. They may instead be arbitrary smooth potentials on the actual surfaces. Keep the embedding and projection checks. At every material point, suppose three selected potentials have squared intrinsic gradient norms in \([1-k,1+k]\) at both sites. With the same derivative error \(e\), the three right hand sides now equal \(|d\psi_{tj}|_{g_t}^2-|v_j|^2\). Each has magnitude at most
\[
                   2k+2\sqrt{1+k}\,e+e^2 .
\]
Replacing \(2e+e^2\) by this quantity in the three-row estimate proves the uniform metric bound. More accurately, the three actual squared speeds on the target may be used separately, with no unit-speed assumption on any potential. Thus a smooth fit to finite distances can be tested using the true derivatives on the surfaces without a claim that the fitted values solve an eikonal boundary problem. Adding a small fixed multiple of the three raw material-sphere coordinates makes a smooth coordinate embedding injective and immersive; the added coordinates enter the nearest-projection bounds.

For an actual local computation of \(F_t\), in target chart coordinates solve
\[
  D\Psi_t(y)^\top(\Psi_t(y)-\Psi_0(x))=0,\quad
  A_{ab}=\partial_a\Psi_t\cdot\partial_b\Psi_t+
                   (\Psi_t-\Psi_0)\cdot\partial_{ab}\Psi_t .
\]
When the nearest branch and \(A>0\) are verified, implicit differentiation gives
\(DF_t=A^{-1}D\Psi_t(y)^\top D\Psi_0(x)\). A single smooth section satisfying these equations throughout the sphere, continued from the initial identity with everywhere nonsingular derivative, also gives a diffeomorphism by compact covering, even without a nearest-branch selection theorem. Its physical Gram follows directly from this derivative. This gives a second way to price the map on true surfaces before invoking a whole-image Hausdorff bound.


## Transport in continuous time uses only an immersion of the coordinate fields

Suppose now that \(t\mapsto\Psi_t\) is smooth and each coordinate map is an immersion. The maps may have coincident image points on different local sheets. At a point of the original parameter sphere put
\[
 W_t=-(D\Psi_t^\top D\Psi_t)^{-1}D\Psi_t^\top\partial_t\Psi_t,\qquad
 \nu_t=\partial_t\Psi_t+D\Psi_tW_t .
\]
The first expression is intrinsic: it describes the unique tangent vector whose image is the negative tangential projection of \(\partial_t\Psi_t\). Thus \(W_t\) is a global smooth time-dependent vector field and its flow \(\phi_t\) starting at the identity is a diffeomorphism for every \(t\) by compactness. The coordinate family in the new registration \(Y_t=\Psi_t\circ\phi_t\) satisfies \(\partial_tY_t=\nu_t\circ\phi_t\). If
\[
                |d\nu_t(v)|\le h(t)|d\Psi_t(v)|
\]
for every tangent vector, differentiating along the initial material sphere and applying Gronwall gives
\[
 \|dY_t-d\Psi_0\|_{g_0}
 \le\|d\Psi_0\|_{g_0}\left(\exp\int_0^t h(s)\,ds-1\right).
\]
Here the norms can be taken at each fixed initial site. Indeed the integral for the derivative difference is bounded by \(\int h(s)\|dY_s\|\,ds\). The corresponding value difference is at most \(\int_0^t\sup|\nu_s|\,ds\). These quantities take the places of \(e\) and \(\delta\) in the three-row metric estimate and the marked-displacement allowance. If the coordinate normal velocity vanishes everywhere, this construction keeps all fields exactly fixed along material trajectories. The conclusion again requires three independently oriented regular distance gradients, or the stated true squared-speed check for general fields, to recover the physical metric. This pathwise procedure avoids estimating the reach of the higher-dimensional coordinate images and has no nearest-point branch to choose.

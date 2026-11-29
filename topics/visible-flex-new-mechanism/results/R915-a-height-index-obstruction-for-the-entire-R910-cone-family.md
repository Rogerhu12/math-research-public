# R915. A height-index obstruction on the entire R910 inserted family

## 1. A disk with four marked height arms

Let \(f\) be the height of a \(C^2\) immersion on a marked topological disk. A regular outer circle has constant height \(z_c\) and strictly negative outward derivative. On a contained planar *parameter* disk of radius \(3/4\) the actual height in its Cartesian labels is \(x^2-y^2\). Assume \(-9/16<z_c<0\). The horizontal coordinate functions of the immersion need not be planar. The hard center has Morse index one as a critical point of \(f\), so the index of its gradient vector field is \(-1\).

There are at least three other, distinct interior extrema. If the two positive axial rays from the hard center belong to different connected components of \(\{f>0\}\), a positive maximum occurs on each of these components. It is attained in the interior by compactness and the strict negativity on the outer boundary. A value \(-9/16<z_c\) forces an interior minimum as well.

If the two rays are in one component, join points on them by an embedded arc in that open component. One can choose a piecewise smooth arc transverse to the two axial segments and with finitely many intersections, away from the center. Truncate it at two successive intersections with opposite positive rays, leaving no intersection with either segment in its interior. The subarc and the two straight segments from its endpoints to the hard center form a simple closed curve in the parameter disk. It is strictly positive except at the center. Locally there the two negative axes are on opposite sides of the curve. Each full negative segment to radius \(3/4\) stays strictly negative away from the center and cannot meet the curve. Thus each of the two complementary sides contains a point of height \(-9/16\). On its compact closure a minimum occurs strictly below both \(z_c\) and zero. Neither the true outer circle nor the separating curve can contain that minimum. The two resulting interior minima and any positive maximum are distinct. The argument takes place on the material disk, including when the projected image of its boundary has overlaps.

Consequently this disk cannot have just the central critical point of negative index and all other critical points isolated with positive index. The vector field \(-\nabla f\) points strictly outward on the boundary. The sum of its indices is the Euler characteristic \(1\). Changing \(\nabla f\) to \(-\nabla f\) preserves every local index in dimension two. The one central contribution and the three interior extrema would already make the sum at least \(2\).

## 2. The entire R910 metric and all its exact port amplitudes

Use the actual held Enneper disk, its known extension to \(a=1/200\), the entire \(L=237/200\) R910 subannulus and the whole final flat interval of length \(1/8\), up to the right analytic port at \(s_R=263/200\). Use the relative placement fixed in R910. At the true right circle the height is a constant in \((-.342,-.31399)\), the axial component of the unit outward-meridional derivative is \(-v<-.537\), and the angular tangent is horizontal. On the entire flat strip the unit meridional height derivative has magnitude at least \(.537\cos(.032)>.536\). These facts cover the closed amplitude interval \(|\gamma|\le .15\), and rotation of the entire moving piece about the height axis together with its original material counterrotation. No rotational symmetry of the unknown inner connector is needed.

The held disk already contains a chord \(57/32\). Indeed at the two opposite parameters \((r,\phi)=(3/4,\pi/4),(3/4,5\pi/4)\) the horizontal radii equal \(r+r^3/3=57/64\) and both heights are zero. The reference diameter for every candidate therefore satisfies \(D_{\rm ref}\ge57/32\). The requested normal radius \(.03D_{\rm ref}\) implies a curvature bound
\[
 |S|_{\rm op}\le 1/\tau_*,\qquad \tau_*=(.03)(57/32)=171/3200 .
\]
For a \(C^2\) immersion this local bound follows directly by letting the second point approach the first along a normal-curvature direction in either ordered normal-ball inequality. Global reach at least \(\tau_*\) also suffices. The same reasoning applies if the prescribed absolute radius is .12.

On \(s=a\), \(|N_z|=(1-r^2)/(1+r^2)<.29\) at every angle. Use \(y=(s-a)/L\). Along each true unit-speed marked meridian up to \(y=3/100\), the Weingarten equation bounds the normal variation by
\[
 (3/100)L/\tau_* = .03555/\tau_* < .666 .
\]
In particular \(|N_z|<.956\) throughout this initial transition, so height has no critical point there. In the rest of the transition the intrinsic curvature is strictly positive. In R910 notation \(A=U_a+3/4,\ E=L A_a\),
\[
 (U_j)_y=(1-y)^{j-1}[E-(j+1)(jA+E)y],\quad j=3,5.
\]
Use \(A>2.46,\ 0<E<.960\). The zero of the bracket is at most \(.960/[4(3\cdot2.46+.960)]<.029\) for \(j=3\) and still smaller for \(j=5\). Both derivatives are strictly negative for \(3/100\le y<1\). The actual convex combination has \(K=-D_{ss}/D>0\). At a critical point of ambient height on an isometric immersed patch with \(K>0\), the tangential gradient is zero and the Hessian in an orthonormal material frame is \(N_z\,{\rm II}\). Here \(N_z=\pm1\), giving positive determinant and a nondegenerate extremum. At \(s_L\) and on the rest of the closed cone the explicit nonzero meridional height derivative already excludes a critical point. The held Enneper field has no height critical point except its center. Thus every other height critical point on the material disk has index \(+1\), and the boundary is regular. Compactness and isolation give a finite list. Section 1 is a contradiction.

This rules out every full, exactly isometric analytic insertion in this R910 placement under the problem's own \(.03D_{\rm ref}\) bound. It applies both to constant nonzero amplitudes and to continuous paths staying in a strictly positive or strictly negative amplitude interval. It constrains one physical component at any such phase. The finite shoulder field, unrestricted partial insertion, changed cone Cauchy curves, different central metrics and the unknown numerical tolerance have their own qualification tests.

## 3. Stability below an unspecified uniform Gram error

The same conclusion gives a qualitative positive gap. Let \(Y_j\) be closed \(C^2\) bodies holding the original disk and satisfying the preceding curvature cap. On the fixed R910 material take the uniform relative Gram error \(\eta_j\). Let \(e_j\) be the uniform **position** error against a member of the R910 analytic cone family on the entire closed marked flat annulus in the prescribed relative placement; rotation about the height axis with the corresponding angular relabeling can be absorbed in a compact phase parameter. Then \(\inf_j(\eta_j+e_j)>0\) over this class. This assertion provides no numerical comparison with \(10^{-6}\).

For a proof by contradiction assume both errors tend to zero. Fix phases by passing to a subsequence and using the corresponding moving frame. Uniform bounds on the induced metric give uniformly Lipschitz positions, and Weingarten gives uniformly Lipschitz oriented normals in each compact material chart. Extract limits \(Y,N\) uniformly, with first derivatives of \(Y_j\) weak-star convergent in \(L^\infty\). The oriented area vectors converge uniformly to \(\sqrt{\det g}\,N\); their three minors also converge distributionally to those of \(DY\), by the divergence formula and uniform position convergence. Relative to the smooth target metric the two singular values of \(DY\) are at most one and have product one. Hence \(Y\) is exactly isometric almost everywhere.

The limiting immersion is locally \(C^{1,1}\) across the two interfaces. On the annulus take conformal coordinates \(u=\int ds/D(s),\phi\), with exact metric \(D^2(du^2+d\phi^2)\); on the disk use its original Enneper conformal coordinates. Almost everywhere \(Y_u=Y_\phi\times N,\ Y_\phi=N\times Y_u\) in positively oriented coordinates. In distributions
\[
 \Delta Y=Y_\phi\times N_u+N_\phi\times Y_u .
\]
The two mixed-derivative terms cancel upon smoothing \(Y\) against the fixed Lipschitz \(N\), and the remaining terms converge in local finite \(L^p\). Interior Poisson regularity gives \(W^{2,p}_{\rm loc}\). The tangential parts of \(Y_{ij}\) equal the known Christoffel combinations by differentiation of the exact metric. The normal parts are \(-Y_i\cdot N_j\), bounded almost everywhere. This gives \(W^{2,\infty}_{\rm loc}\) and a continuously differentiable representative with locally Lipschitz derivative. Work on a neighborhood on both sides of the right cut inside the full closed body. Uniform convergence on the cone identifies its full marked limiting world, including its one-sided first boundary traces. The same hard and early-band exclusions hold: for each fixed angle normal variations on a radial interval are bounded before taking the limit by \(\sqrt{1+\eta_j}\,\Delta s/\tau_*\).

To control the remaining indices, use the weak Gauss equation for this **one limiting immersion**. In the positive band its adapted orthonormal frame is Lipschitz. Smoothing the frame locally in \(W^{1,p}\) for finite \(p>2\) gives the distributional Maurer–Cartan identity: the products of its first derivatives converge in \(L^{p/2}\) and its mixed derivatives commute. Its tangent connection is the connection of the smooth target metric, so the determinant of the limiting shape operator equals \(K_g\) almost everywhere. This proof takes no weak limit of a product of second forms from the sequence.

Near any zero of the height gradient the tangent plane is horizontal. Write the resulting \(C^{1,1}\) patch as \(z=h(X_1,X_2)\) in ordinary physical horizontal coordinates. On a smaller neighborhood \(K_g\ge k>0\); the exact graph shape gives
\[
 \det D^2h=K_g(1+|\nabla h|^2)^2\ge k \quad\hbox{a.e.}
\]
Since \(D^2h\) is bounded, \(w=\nabla h\) obeys \(\|Dw\|_{\rm op}^2\le C\det Dw\) almost everywhere. The positive lower Jacobian excludes a constant \(w\). Reshetnyak's theorem, or Kangasniemi–Onninen Theorem 1.2 with \(\Sigma=0\), shows that these zeros are isolated, each of strictly positive local topological degree. In the projected coordinates the surface gradient equals the positive definite inverse graph metric times \(w\). Straight homotopy through positive definite matrices preserves the local indices, also for its negative. Thus the qualitative count of Section 1 still applies to the limiting material disk. This contradicts the existence of the proposed approximating sequence.

Reference: I. Kangasniemi and J. Onninen, *A single-point Reshetnyak's theorem*, Transactions of the American Mathematical Society **378** (2025), 3105–3128, Theorem 1.2. [DOI 10.1090/tran/9415](https://doi.org/10.1090/tran/9415).

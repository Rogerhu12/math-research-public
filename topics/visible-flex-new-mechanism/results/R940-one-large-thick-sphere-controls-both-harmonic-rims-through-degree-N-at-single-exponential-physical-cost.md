# One large thick closed sphere controls both harmonic rims through degree N at single-exponential physical cost

There is one smooth closed sphere movie with initial diameter \(<9.69\), two-sided reach \(>1\), terminal marked motion \(>3.11\), and positive simultaneous terminal unmarked motion. Fix its material polar disks and take the genuine harmonic cylinder of the annulus between them at each time. Measure the modulus, the difference of the mean boundary angles, and the sine and cosine coefficients through frequency \(N\) of both boundary angle changes. Use orthonormal real Fourier modes and the Euclidean norm on this data space. The common choice of angle origin drops out.

There are constants \(C,C_k\) depending on this single movie such that at **every** time the derivative onto all these rows admits a right inverse by real normal graphs supported in one fixed material disk, of \(C^k\) norm at most \(\exp(C_k(N+1))\) for each fixed \(k\). Every continuous prescribed change of these data of norm at most \(\exp(-C(N+1))\) is realized **exactly throughout the movie**, with arbitrarily chosen zero changes giving the original pose at those times. The graph norm in \(C^2\) is at most \(\exp(C(N+1))\) times the data norm after enlarging the constant and shrinking the data ball once. The two hard disks retain their original placement. The constants and the original physical disk are independent of \(N\).

The Fourier argument at each time is the physical baseline harmonic angle on its own rim. The correction is measured by the periodic lift of the new angle minus the baseline angle on those material points. This choice makes the high frequency estimates meaningful when the true annular coordinates vary in time.

## One physical preparation

Use the [paired-cylinder sphere](R940-both-marked-coordinate-line-elements-three-physical-moments-and-the-annular-modulus-are-constant-in-one-large-thick-sphere-motion.md). Its central rigid drum has an outward bulge between two full cylindrical collars. Choose the original smooth bulge to have a positive, nonumbilic open region away from its central plane, for example a shorter positive constant-radius plateau inside its supported bump, together with its reflected plateau. In an isothermal disk in the region, center and rotate the coordinate \(z=x+iy\) along the principal directions. In the original rotational isothermal cylinder the Hopf coefficient
\[
 B=b_{xx}-b_{yy}-2i b_{xy}
\]
is real and nonzero throughout a small disk. Modify the drum by a normal graph \(F=\beta xy^3\chi(z/\rho)\), with \(\chi=1\) near zero and supported on the disk. Here \(\beta\ne0\) is fixed. Copy the change to the disjoint images under horizontal half turn and reflection across the middle height. Then choose the support radius \(\rho>0\) small. The physical \(C^2\) size is \(O(|\beta|\rho^2)\). Each change lies where the drum stays strictly outside the base cylinder. Its projection can still be written as a radial graph over that cylinder by transversality.

The new induced metric has the same Taylor polynomial through order three at the center. Indeed the normal-graph metric change is \(-2Fb+F^2\mathrm{III}+dF^2\) up to the convention for normal sign. Its Beltrami coefficient in the old chart is \(O(|z|^4)\). A smooth isothermal chart \(\zeta\) for the new metric satisfies \(\partial_{\bar z}\zeta=\mu\,\partial_z\zeta\), so its degree-four Taylor polynomial is holomorphic. Composing with the local holomorphic inverse of that polynomial gives \(\zeta=z+O(|z|^5)\). Consequently the value, first derivatives, and second derivatives of the Hopf coefficient at the center can be compared directly in these two charts. The new second form has change \(D^2F+O(|z|^3)\) there, with the sign of the chosen normal. The old coefficient had constant phase. The change of the imaginary part of its Laplacian is \(-2\Delta F_{xy}(0)=-12\beta\). Hence on a fixed smaller closed disk
\[
           |B|\ge b_0>0,\qquad |\Delta\psi|\ge b_1>0,\qquad \psi=\arg B .       \tag{1}
\]
This Laplacian is Euclidean in the local isothermal chart. A holomorphic change of chart adds a harmonic term to the phase and rescales its Laplacian by a positive factor.

During the whole movie the modified drum moves rigidly. The same local chart and (1) apply to it. The original tube and diameter bounds had strict uniform clearance. Small physical \(C^2\) changes retain them by local graph curvature control and compactness of the separated pairs. The hard labels still give the original terminal discrepancy. The drum's added positive volume has centroid on the axis at its middle height by the imposed symmetries. The original central-second-moment comparison therefore still gives distinct terminal images. These strict comparisons persist for all sufficiently small subsequent normal graphs. The preparation also keeps both directional material line elements constant on the baseline, with total area, enclosed volume, and integrated mean curvature constant by the paired straight-cylinder lengths and rigid drum. The subsequent graph corrections are priced only for the prescribed clock and modulus observations.

## An interior estimate for the physical adjoint

In the true cylinder \(w=s+i\theta\), \(0\le s\le I_t\), the [normal-response identity](R940-a-single-physical-macroscopic-two-disk-sphere-can-control-all-finite-harmonic-rim-data-on-its-free-annulus.md) pairs any dual vector with a holomorphic quadratic differential \(q=f(w)\,dw^2\). Its imaginary coefficient has the two signed Fourier data as boundary values, with matching means, and the real mean records the modulus weight. Fix the harmless constants associated with the circumference \(2\pi\). For a unit dual vector,
\[
 c\ \le\ \sup_{[0,I_t]\times S^1}|f|\ \le\ C\sqrt{N+1},
 \qquad f(w)=\sum_{j=-N}^{N} a_j e^{jw}.                              \tag{2}
\]
The lower estimate follows since the two boundary \(L^2\) norms and the real mean recover the dual vector. For the upper estimate expand each nonconstant imaginary harmonic mode from its two boundary values by the hyperbolic-sine formula. Its real conjugate has boundary multipliers bounded by \(\coth(|j|I_t)\) and \(\operatorname{csch}(|j|I_t)\). Then use Cauchy–Schwarz and the maximum principle. The true \(I_t\) lie in a compact subinterval of \((0,\infty)\).

In the local chart from (1) write \(q=e^{i\psi}(u+iv)d\zeta^2\). The true normal-response density \(T_t\) for this dual vector, relative to a fixed smooth positive local area element, is \(u\) times a smooth factor of absolute value bounded above and below away from zero. Indeed the contraction pairs \(q\) with the trace-free second form by \(\operatorname{Re}(\overline{B}\,q/d\zeta^2)\), times a nonvanishing metric factor. Holomorphicity gives
\[
 v_x=-u_y+\psi_yv-\psi_xu,\qquad v_y=u_x-\psi_yu-\psi_xv,
\]
and commutation of the mixed derivatives gives
\[
                 v\Delta\psi=\Delta u+2\psi_xu_y-2\psi_yu_x+|\nabla\psi|^2u.  \tag{3}
\]
Thus both real components of \(q\) are bounded pointwise by the derivatives of the one observed component \(u\) through order two.

Take three nested local disks with compact containment inside (1). In \(W=e^w\), the image of the smallest disk contains a Euclidean disk of radius \(d>0\) independent of time. The transition between local and global coordinates and its derivatives on these disks have uniform bounds, with the first derivative uniformly away from zero. This follows either from smooth dependence of normalized harmonic coordinates on the compact smooth movie or from interior conformal estimates applied to these fixed smaller disks. Angle rotations do not affect the bounds. On the full cylinder \(1\le|W|\le e^{\max I_t}\). The polynomial \(W^N f(\log W)\) has degree at most \(2N\). Cauchy's coefficient bounds about the center of the radius-\(d\) disk, followed by its finite Taylor expansion on the full annulus, give
\[
       \sup_{\rm cyl}|f|\le e^{C(N+1)}\sup_{\rm small\ disk}|q/d\zeta^2|.      \tag{4}
\]
The Jacobian factors converting the quadratic differential are bounded. Cauchy's interior estimates and (2) bound \(\|u\|_{C^j}\) on the middle disk by \(C_j\sqrt{N+1}\) for any fixed \(j\).

Let \(\chi_0\ge0\) be smooth, compactly supported in the largest disk, and equal to one on the middle disk. Put \(\epsilon=\|\sqrt{\chi_0}\,T_t\|_2\). Local convolution on a radius \(h\) smaller than the gaps of the nested disks gives
\[
       \|u\|_{C^2(\mathrm{small})}
         \le C\big(h^{-3}\epsilon+h\|u\|_{C^3(\mathrm{middle})}\big).
\]
Here \(h^{-3}\) bounds the \(L^2\) norm of a second derivative of the two-dimensional smoothing kernel. Combining (1)–(4), and first choosing \(h=e^{-C'(N+1)}\) with \(C'\) sufficiently large, proves \(\epsilon\ge e^{-C''(N+1)}\). All estimates use the same fixed physical observation disk and compact time interval.

## Physical right inverse and exact finite observations

Let \(L_t\) take normal graph heights to the linearized finite data and use the local area element just chosen for the adjoint. The finite Gram matrix \(L_t\chi_0 L_t^*\) has smallest eigenvalue at least \(e^{-C(N+1)}\). Thus
\[
          P_t=\chi_0 L_t^*(L_t\chi_0 L_t^*)^{-1}
\]
is a physical right inverse. The local derivative bounds above imply \(\|P_t\|_{\ell^2\to C^k}\le e^{C_k(N+1)}\). It depends continuously on time. For each fixed \(k\) this construction uses a common cutoff and the same original closed surface.

For completeness, solve the annular harmonic Dirichlet equation with constant boundary values on the fixed material domain, then integrate its conjugate one-form with its actual flux normalization. For normal graphs small in \(C^{4,\alpha}\), elliptic inversion on this smooth compact family and differentiation of its coefficients bound the first two parameter derivatives into continuous boundary clocks, uniformly on a fixed neighborhood of zero. One may bound the input \(C^{4,\alpha}\) norm by its \(C^5\) norm. Angle lifts are fixed locally by subtracting the common rotation. Fourier projection into the chosen \(\ell^2\) norm adds at most a fixed factor by Parseval at both rims. The nonlinear observation map applied to \(P_t v\) has derivative the identity at zero and second derivative bounded by \(e^{C(N+1)}\) in a ball of radius \(e^{-C(N+1)}\) after modifying constants. Contraction of the Newton map with the derivative at zero gives the stated exact nonlinear data ball and continuous solution; choose its radius small enough also to preserve the strict geometric clearances. The dependence on \(N\) here is quantitative. In particular a prescribed data norm \(\delta\) can include every frequency through \(c\log(1/\delta)\) for sufficiently small \(\delta\). The price has not been shown to accommodate the full relative cap half turn or to correct the interior conformal scale at one ppm.

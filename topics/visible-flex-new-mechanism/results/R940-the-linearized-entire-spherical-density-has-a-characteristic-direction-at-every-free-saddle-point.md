# A global density inverse must account for asymptotic directions on the free saddle

Fix a smooth physical sphere in its normalized conformal chart, \(g=\rho\,g_{S^2}\). At a negative-curvature point lying inside the free annulus, the linear response of the entire spherical density to physical shape has a vanishing leading symbol in an actual nonzonal direction. Consequently this linear map has no uniformly bounded \(L^2\)-to-\(L^2\) right inverse onto all nonzonal density functions, even after releasing a finite set of Möbius or other smooth design parameters. A finite list of moments can still have full row rank, as in the [explicit two-patch result](R940-one-genuine-umbilic-patch-and-one-nonisothermic-patch-control-hard-Green-traces-and-interior-spherical-area-moments-together.md).

Write the reparametrized physical variation as \(fN+T\) where \(T\) is tangent and \(II_{ij}=N\cdot F_{ij}\). Let \(D T=(\mathrm{sym}\,\nabla T)^\circ\). Preservation of a conformal chart and taking the trace of the actual first metric variation give
\[
      DT=fII^\circ,\qquad
      Lf:=\delta\log\rho=\mathrm{div}\,T-2H f .
\]
The half trace of the second fundamental form is \(H\), and \(T\) is fixed up to the six conformal Killing vector fields. One may choose the round \(L^2\) gauge to analyze high frequencies and add the six smooth homogeneous fields separately. Point normalization can also be handled through the finite-dimensional conformal Killing freedom; an arbitrary unbounded point-evaluation functional on \(L^2\) is not being used here. Purely tangential changes of the material parametrization of the initial physical surface contribute only a change of representation after re-uniformization.

The round operator \(D\) is first-order elliptic with trivial cokernel on the sphere: its would-be multipliers are holomorphic quadratic differentials, which vanish there. Its normalized inverse has order \(-1\). Indeed \(D_gT=\rho D_{g_{S^2}}T\) as covariant trace-free tensors so the fixed round inverse suffices. In oriented orthonormal coordinates take a covector \(\xi=|\xi|e_1^*\), and write \(e_2\) for its perpendicular. The leading diagonal and mixed entries of \(DT=fII^\circ\) give
\[
 i|\xi|T_1/2=f(II_{11}-H),\qquad i|\xi|T_2/2=fII_{12}.
\]
The principal multiplier of \(L\), using \(\mathrm{div}\,T=i|\xi|T_1\), is therefore
\[
                     -2II(e_2,e_2).
\]
This is an elliptic scalar response on a strictly elliptic physical patch with both normal curvatures uniformly bounded from zero. The formula alone is local there and supplies no boundary solution. At a saddle the two asymptotic lines give two characteristic covectors. At least one has nonzero angular component in spherical coordinates away from the poles. The co-rotating clock and the choice of a free radial reference density do not remove this characteristic direction.

For the claimed global bound, choose an interior free saddle point with that covector. Take a normalized smooth coherent state of oscillation \(N\xi\) supported about the point on scale \(N^{-1/2}\). The adjoint of an order-zero operator has the conjugate principal symbol. Localization at a zero of this symbol makes the \(L^2\) norm of the adjoint image tend to zero. This follows also by freezing its smooth coefficients on the shrinking support, applying the constant Fourier multiplier there, and using that the spectral support has angular width \(O(N^{-1/2})\) relative to its center; lower-order terms tend to zero. Removing the rotational mean changes the state by \(o(1)\) since the phase is nonstationary in longitude. Disjoint mirror copies yield the same conclusion in the invariant subspace when the underlying geometry and normalization have these symmetries. Subtraction of components along a fixed finite list of smooth output directions also changes these weakly vanishing states by \(o(1)\). Thus one obtains unit nonzonal adjoint tests with response tending to zero, contradicting the adjoint bound that would follow from a bounded right inverse. The argument is stated for smooth reference fields so that these standard elliptic localization steps apply without any endpoint regularity assumption.

A right inverse with derivative loss, propagation to the edges of a hyperbolic region, and an inverse on a specially restricted family of residuals remain possible. Target norms that heavily discount high modes require a separate analysis. No nonexistence of an exact nonlinear radial metric or of the original flexible sphere follows from the \(L^2\) linear obstruction. The result identifies a specific missing estimate in proposals to pass from arbitrarily many invertible finite controls to a common bounded inverse.

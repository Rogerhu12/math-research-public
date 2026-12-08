# The focal test at radius 0.948 holds at every point of both endpoint tori

For the analytic motion defined by the [geometry repair](../notes/2026-12-08-a-geometry-only-repair-on-the-actual-sixteenth-torus-opens-both-rolling-margins-before-the-next-metric-update.md), every principal curvature at the initial time and at the terminal time has absolute value strictly less than (1/0.948). The [full initial diameter and marked and unmarked bounds](R940-the-geometry-repair-of-the-deformed-torus-has-a-directed-initial-diameter-below-9-478-and-two-strict-terminal-displacements.md) require a radius below 0.947723. Thus each endpoint passes the local curvature test at a radius that exceeds the required one. The reach also depends on pairs of distinct points. This result leaves that test and the intermediate times open.

Write the material image as `λΦ` of the unit normal tube. Its world deformation has derivative `M=I+C`. On the original surface take the orthonormal directions `T₁,T₂` parallel to the spine tangent and the meridian tangent, and let `N` be the outward unit normal. In these directions the original second fundamental form has diagonal entries `κ·N/(1−κ·N), −1`, where `κ` is the curvature vector of the spine. The sign convention is immaterial because the test includes both signs. Put `W=cof(M)N, σ=|W|, Δ=det M` and `Gᵢⱼ=(M Tᵢ)·(M Tⱼ)`. The two symmetric matrices to be tested are

$$
\lambda\sigma G \;\pm\; 0.948\left[\Delta\, II_0 + \big(W\cdot D^2\Phi[T_i,T_j]\big)_{ij}\right].
$$

Their positive definiteness is equivalent to the asserted bound. The formula follows from the second derivative chain rule and `MᵀW=ΔN`. A narrow interval for the diagonal terms uses the identity

$$
\sigma-\Delta=-\frac{2W\cdot C^TW+|C^TW|^2}{\sigma+\Delta}.
$$

The true nonlinear first and second derivatives of all ten Gaussian terms enter the matrix. Each spatial symmetry is applied to the undeformed tube before evaluating those terms in their actual world positions. The material map is a diffeomorphism, so testing every original tube point tests the full material image.

The interval program integrated the turning clocks and spine bounds over 8,192 cells per fundamental octant, then subdivided the two surface variables. At the initial endpoint 11,456 rectangles remained at the last subdivision, and at the terminal endpoint 6,044 remained. Every rectangle at that level passed both diagonal and determinant tests for both signs. The exact accounted material fraction is one at each endpoint.

The [actual matrix program](../scripts/r940_enclose_the_complete_focal_matrices_of_the_repaired_torus_in_the_original_spine_and_normal_angle.py) is source commit `41c70b08`, blob `a2affbb76ad235d18b0d40ab044f76283deaa613`. Its original host `27da6d89` returned before the first scientific test because an import was missing. The corrected host `3f360b0f8686873e9ae4fd7c55600ef73d4c6896` completed both cases in run `47984219078`. Initial job `147200575233`, artifact `16134405430`, 409 bytes, SHA-256 `1855dfa563fa1558e47a85485eb8b3545ab4e0c8c615aecee19e09e3f835f179`. Terminal job `147200575707`, artifact `16133808709`, 406 bytes, SHA-256 `dae32130ad55deb1653c6ecdf375ff3e6ddea63ba2d50780d427d9144e432a58`.

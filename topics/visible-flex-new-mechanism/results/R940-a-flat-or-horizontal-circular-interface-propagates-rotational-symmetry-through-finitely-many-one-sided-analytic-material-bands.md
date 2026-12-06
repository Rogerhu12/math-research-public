# A whole characteristic latitude at a horizontal tangent

Let X be a regular C² annulus whose first fundamental form is invariant under the full material action u↦u+β. Assume the domain is a finite union of connected bands with circular material seams. In common regular coordinates smooth on each side, the coordinates of X and the coefficients of g extend as real analytic functions from each band across each of its boundary circles. On a nonempty open terminal band suppose X is equivariant under rotations about a fixed spatial axis, with the same angular parameter u. Then X is equivariant about this same axis on the entire connected chain. In particular two flat circular attachment collars of such an exact annulus cannot have genuinely different axes or horizontal centers. This conclusion allows infinite angular Fourier support.

The restriction to a finite, one-sided analytic subdivision matters. An analytic function for r>r₀ which is flat to every order as r↓r₀ need not extend analytically through r₀. The nonradial existence construction in Hu uses accumulating curvature changes at the two ends. Its Appendix A proves a distinct result for arbitrary C² squared heights with finite angular spectrum on a noncritical circumference interval. [Hu, §3.2, Theorem 10.3 and Appendix A](https://hexagonmath.org/pdf/2611.00534v1)

**Across a seam.** Compare X(s,u) with its material rotation X(s,u+β) followed by the inverse spatial rotation. The two maps agree through order two at a seam reached by equivariance on the preceding open band. Where the azimuthal second fundamental coefficient is nonzero, the usual analytic noncharacteristic Gauss–Codazzi continuation gives equality on the next side. Indeed the Gauss equation eliminates the meridional coefficient via b_ss=(K det g+b_su²)/b_uu. The two Codazzi equations then determine the transverse derivatives of b_su and b_uu from the values and tangential derivatives on the seam. All analytic jets agree. Integrating the frame equations using the common initial position and tangent frame gives equality of the actual immersions. The proof below treats the remaining possibility that the entire seam is characteristic.

Use orthogonal meridional length s and azimuth u, so g=ds²+p(s)²du². A radial shear in u and a change of s achieve this for a general invariant positive metric and commute with every angular shift. At a characteristic seam of a surface of revolution the meridional tangent is horizontal, since b_uu is, up to the orientation sign, p times the vertical component of that unit tangent. Hence p_s=±1, r=p is a local regular coordinate, and g=E(r)dr²+r²du² with E(r₀)=1. Let z be height along the existing rotation axis. Its seam value is a constant and its two first partial derivatives vanish there. The coordinates and g in this argument are taken from the outgoing analytic side. Fix the height origin at the seam.

For completeness, Darboux's equation in unnormalized covariant components reads

\[
 AC-B^2=E r^2 K\left(1-z_r^2/E-z_u^2/r^2\right),\qquad
 A=z_{rr}-E'z_r/(2E),\quad B=z_{ru}-z_u/r,\quad C=z_{uu}+r z_r/E .
\]

It follows from Hess_g z=(e_z·N)II, the Gauss equation, and (e_z·N)²=1−|dz|²_g. The Gaussian curvature K depends on r only.

Put x=r−r₀. If z is not identically zero near the seam, its first nonzero coefficient is c_k(u)x^k for k≥2. Analytic extension and compactness of the circle justify a common two-dimensional collar. The coefficient of x^{2k−3} in AC−B² is

\[
 (r_0/E_0) k^2(k-1)c_k(u)^2 .
\]

The mixed square begins one order later. The right side has radial leading coefficient, and comparison at any angle where c_k≠0 shows that K has precisely order 2k−3. Hence c_k² is constant. Continuity on the entire circle forces c_k to be a nonzero constant.

If l>k is the first nonradial index, subtract the equations at two angles. The first angle-dependent term on the left has order k+l−3 and coefficient

\[
 (r_0/E_0) k l(k+l-2)c_k \big(c_l(u_1)-c_l(u_2)\big).
\]

Each angular second derivative in C, the connection term in A, and the mixed square gives higher order. The angular difference on the right is O(K x^{k+l−2}). Consequently c_l must be constant. Thus z is radial throughout an open collar by analyticity. If all coefficients vanish initially, the same conclusion holds with z=0.

The actual horizontal projection on this collar has metric h=(E−z_r²)dr²+r²du² and is regular near the seam. Since h is flat, (E−z_r²)′ vanishes. Its seam value is one, so h is the standard planar polar metric. The projection is a planar local Euclidean isometry composed with the standard polar map. The source circle and its true derivative fix that rigid planar motion, including its center and orientation. Together with the radial height this propagates the same spatial axis and the same material action to an open collar. For each β the analytic ambient identity X(s,u+β)=U_β X(s,u) continues throughout the connected band, even if r or the horizontal projection later ceases to be a coordinate. Induction across the finite seams proves the assertion.

**Scope for the current tilted templates.** The finite Cartesian splines fit through fixed radial material seams. In the true-latitude extension the angular coordinate is the inverse of the normalized arclength of the regular physical curve; these integrals, and their inverses, are jointly one-sided analytic on each open analytic piece up to a regular radial seam. If any one such template were exactly isometric to an invariant metric, the induced metric itself would supply the analytic coefficients within each piece, and the theorem excludes its different inner axis. This applies to the regular templates in the [three direct-angle trials](../notes/2026-12-06-47589307524-three-real-closed-tilted-insert-phase-families-preserve-their-two-flat-openings-but-miss-the-metric-and-tube-budgets.md) and [five true-latitude trials](../notes/2026-12-06-47590650475-offsetting-the-true-tilted-openings-and-measuring-the-exact-arclength-of-every-latitude-leaves-a-real-transverse-bend.md). A finite sample of a 1ppm bound is a separate question. Refining the same fixed finite ansatz cannot turn an actual relative tilt into an exact solution. Increasing function spaces with a nonanalytic or accumulating limiting boundary profile is a different route; so is giving up the invariant metric in the bridge. The theorem gives no upper bound on the tilt of a general C² or smooth annulus.

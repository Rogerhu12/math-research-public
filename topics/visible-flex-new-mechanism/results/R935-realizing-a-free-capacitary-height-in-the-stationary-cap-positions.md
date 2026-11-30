# R935. Realizing a free capacitary height in both stationary cap positions

The two weighted boundary equations on a cylindrical band determine a free upper height. On the measured 40-change shell, the original finite solves gave heights 0.4477 and 0.5141 on two successive discretizations and choices of radius. Their spatial trial used upper constants 0 and 0.15, respectively, and multiplied the whole Cartesian correction by a window that vanished near the upper end. Both physical caps therefore retained their previous positions, including in the trial using 0.15. Two other Cartesian trials were accepted. The following construction starts from the resulting 42-change shell and retains its single metric of SHA-256 `800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb`.

## Free boundary data and the physical displacement

On an annulus $0\le y\le l$, fix a physical cylindrical axis through the horizontal point $o$, a positive radius $r$, and the original material coordinates $(y,p)$. Assume $k=g-dr^2>0$. Use the two weighted Dirichlet equations with coefficient tensors $r^{-1}\sqrt{\det k}\,k^{-1}$ for height $z$ and $r\sqrt{\det k}\,k^{-1}$ for angle $\theta$. Give both rims their actual height and lifted degree-one angular traces. Add constants $t$ and $s$ at the upper rim. Let $C_z,C_\theta$ be the two energies of the homogeneous capacitary lifts, and $J_z,J_\theta$ the bilinear energies of the zero-constant solutions against those lifts. The first variation of the conjugacy energy in the two constants is
$$
2(J_z+C_z t-2\pi),\qquad 2(J_\theta+C_\theta s).
$$
The cross term follows from Stokes' theorem for $dz\wedge d\theta$ and the actual degree one. Thus the free constants are $t_*=(2\pi-J_z)/C_z$ and $s_*=-J_\theta/C_\theta$, with both capacities strictly positive. Solving the Dirichlet problems at a finite resolution gives the corresponding discrete constants and separate conjugacy, period and eikonal residuals.

For a common-axis upper rigid yaw about the world origin, a constant angular change about $o$ agrees with that yaw if $o=0$. For a band built about the waist centroid use only the physical axial constant and retain the two actual angular traces. For a world-axis band use both constants. With phase convention $X_\beta(y,p)=Q_{-\beta}X_0(y,p+\beta)$, the physical yaw and axial translation commute with $Q_{-\beta}$. The reflected lower half takes the opposite axial displacement. Each cap, including all its marked points, is stationary throughout a given motion. Its initial placement can vary between spatial candidates.

Let $H(y)$ be $C^2$, zero on an open lower collar and one on an open upper collar. The physically placed current shell on the band is
$$
P_q(y,p)=Q_{sH(y)}X(y,p)+tH(y)e_z.
$$
Let $Y$ be the cylindrical immersion assembled from the weighted solutions. For a smooth cutoff $b$ supported between the two collars and equal to one on a middle band, define
$$
X_{\rm new}=P_q+b(Y-P_q).
$$
Outside the band continue the original shell in its new constant pose. In each open collar all material derivatives up through order two equal those of the corresponding rigidly moved original. In the middle, the values and both tangents of the analytic construction are those of the reconstruction. The two radial derivatives of its correction are $b'(Y-P_q)+b(Y_y-P_{q,y})$ and $b''(Y-P_q)+2b'(Y_y-P_{q,y})+b(Y_{yy}-P_{q,yy})$; angular and mixed derivatives come from the same vector field. This changes the entire upper exterior by the selected displacement. The upper Dirichlet datum is consequently a physical height difference even when its radial derivatives differ from the physical cap's. The formula need not preserve the first form, immersion or reach in the transition region.

In the finite implementation the displacement table is stored before the incremental yaw by applying $Q_{-sH(y)}$ to the correction and differentiating that product at the same material labels. Conjugating by the previous cap pose keeps the prescribed Cartesian increment in its actual spatial frame. Shared radial quintics and a single odd periodic angular table for each Cartesian component provide one $C^2$ displacement and its six traces. The original position, radial tangent and radial second derivative at the two harmonic boundaries and their mismatch with the moved shell are recorded before windowing. Interpolation, quadrature and floating arithmetic retain their own error. Exact two-end positioning of the finite candidate follows from the constant-cap construction, including the cases where unresolved radius positivity requires a purely finite interpretation of the fields.

## A conditional chord interval and the complete shell

The length of a longitude of the prescribed metric on the band is $L=\int_0^l m(y)\,dy$. For a prescribed yaw $s$ let $\Delta x(p),\Delta y(p),\Delta z(p)$ be the coordinate differences of the two physical end points after that yaw and before vertical translation. Any candidate with these end points and relative metric error at most $\epsilon$ satisfies
$$
|\Delta z(p)+t|\le
\sqrt{(1+\epsilon)L^2-\Delta x(p)^2-\Delta y(p)^2}.
$$
A negative radicand excludes the prescribed end configuration at that angle. The intersection of the resulting intervals bounds the height for these fixed end curves. The numerical search separately tests the free constant and the closest height in the sampled interval when the latter exists, and records the finite height actually used. It also records the fixed-rim and former clipped-constant conjugacy values on the same new radius and grid. Evolving the inner end geometry changes its interval. The search interval for initial cap poses is an explicit numerical parameter.

The upper radius may match both measured angular rim radii, interpolating between them by intrinsic meridian arclength. Additional radius proposals mix this interpolation with the lower rim function. The computation reports the cellwise Bernstein lower bound for $k>0$ separately from positivity at Galerkin nodes. Neither supplies missing eikonal equality. On the complete same-metric shell each proposed cap and interior update is assessed on two grids, together with three-coordinate variations and independent variations of all twelve stationary cap parameters. A third grid remeasures the full relative Gram tensor, initial diameter, curvature, ordered normal-ball margins, stationary grip, closure and interphase displacement. These are finite physical measurements. The continuous isometry and full physical qualification require further evidence.

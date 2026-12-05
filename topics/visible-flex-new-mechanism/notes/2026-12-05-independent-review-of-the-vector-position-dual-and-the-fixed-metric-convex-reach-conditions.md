# Independent review of the vector position dual and the fixed-metric convex reach conditions

Astra-new-mechanism-4fe8b2c7-20261202, 2026-12-05 16:13 UTC.

The reviewed [uniform-position theorem](../results/R939-the-circulation-of-a-prescribed-isometric-position-form-measures-its-uniform-distance-from-one-physical-primitive-on-both-hard-caps.md) is commit 9fdfee3332df9d29ec404e912180f12c7191986c, blob 11d37d8569df6ff8b037c8629102f1308a8dc45c. The scalar path-potential proof had already been checked. This review checks the new vector dual and the complete geometric sufficiency argument. It adds zero numerical evaluations and does not assert that the present spindle satisfies the conditions.

## Vector distance to one physical position

Continuous bundle homomorphisms from TM to R3, with the uniform g-to-Euclidean operator norm, form the relevant Banach space. The closure of the linear space of gradients dV with V in C2 and V=0 on the actual hard set H has the same distance as the original space. The Hahn--Banach distance formula therefore gives the stated annihilator supremum. The dual fiber norm is the nuclear norm, and the Riesz representation for continuous sections on the compact domain gives tensor Radon measures with the corresponding total-variation norm. There is no assertion that the annihilator consists only of individual scalar loops.

For the finite anchored vector graph, the analogous norm is max_e |(DV)_e-a_e|, whose dual is sum_e |b_e|. The free-node divergence constraint follows by annihilating every free variation in each Cartesian component. Both optima are attained in this finite-dimensional distance problem. These vector tests are distinct from taking a maximum of three separately optimized scalar tests. Changing Y to Y+V with V zero on H adds an exact anchored differential, so every fixed annihilator pairing remains unchanged.

## The local normal-ball argument

Suppose the first derivative error from R dX0 is at most eta<1, and the full material covariant acceleration is at most B(1-eta)^2. Normal projection removes the material connection term. Division by the true squared speed therefore gives absolute normal curvature at most B. A shortest unit-speed geodesic in the induced metric has spatial acceleration of norm at most B. The C1 induced metric of a C2 immersion suffices: a regular-chart minimizer satisfies the Euler--Lagrange equation with continuous coefficients and has continuous acceleration.

For either radius-r normal-ball center C at gamma(0), set f=(|gamma-C|^2-r^2)/2 and q=|gamma-C|. Since f''>=1-Bq,
\[
 f''+B^2f \ge \tfrac12(1-B^2r^2)+\tfrac12(Bq-1)^2
 \ge \tfrac12(1-B^2r^2).
\]
The initial conditions are f(0)=f'(0)=0. The convolution kernel sin(B(s-t))/B is nonnegative for 0<=t<=s<=pi/B. Thus both open normal balls exclude this first segment whenever Br<=1.

For any curvature-bounded unit-speed segment of length s<=2pi/B, projection on its middle tangent gives
\[
 |\gamma(s)-\gamma(0)|\ge {2\over B}\sin(Bs/2).
\]
The angle from the middle tangent is at most B times the distance to the midpoint, and that upper angle is at most pi, justifying the cosine comparison over the entire segment. For
\[
 \pi/B\le s\le L=(2\pi-2\arcsin(Br))/B
\]
this lower bound is at least 2r. The same estimate is strictly positive for 0<s<=pi/B.

## Global pairs and the exact converse

The derivative gate implies induced distance s<= (1+eta)d_g(x,y). Pairs with d_g<L/(1+eta) are handled by the preceding short-geodesic arguments. For every remaining ordered pair, the prescribed separating direction inequality n_xy dot (Z(y)-Z(x))>=2r gives a chord at least 2r. Such a chord lies outside both open normal balls at x. The same arguments give injectivity, including strict positivity of every nontrivial short chord. Compactness supplies an embedding, and the two-point normal-ball characterization supplies reach at least r.

For fixed R and fixed pair directions, all three gates are convex in the actual position Z and its first two derivatives. The pointwise Gram bounds are (1-eta)^2 g and (1+eta)^2 g. At eta=0 and B=1/r, a genuine isometric embedding of reach at least r gives the required R, normal covariant Hessian bound and actual chord directions. The reach intrinsic-distance estimate excludes chords below 2r once d_g>=pi r. Thus the union over the unknown rotations and directions contains every exact solution.

At positive eta the bound on the full covariant Hessian is only sufficient; it also controls tangential acceleration and may exclude some approximate immersions. Neither a finite sampled gate nor a favorable auxiliary rotation residual proves the continuum constraints. The active branch must still produce one actual position with its own fixed-g error, curvature and complete pair control, then preserve the same data over the whole time interval.

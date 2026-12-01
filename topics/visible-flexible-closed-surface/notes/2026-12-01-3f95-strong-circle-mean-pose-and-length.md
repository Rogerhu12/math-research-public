# Circle means, material phase and the available length of the waist center

Inside each unmarked returning wall the fixed b11c tensor has meridian arclength form ds²+f(s)²du². This calculation applies on either wall separately. Let X be a periodic C² spatial position with a regular transverse coordinate, let brackets denote the uniform integral in the full material angle divided by 2π, and put m=〈X〉. Define M=〈|X_u|²〉, c=f/√M and B=c(X−m). Consider new spatial positions of the form

    Y(s,u)=p(s)+B(s,u+φ(s)).

A circle average is unchanged by its phase. Both B and its s derivative have mean zero. Consequently

    〈G_Y〉 = f²,
    〈F_Y〉 = 〈B_s·B_u〉+φ′f²,
    〈E_Y〉 = |p′|² + 〈|B_s+φ′B_u|²〉.

The last two target means therefore fix the material angular velocity and the squared speed of the spatial center:

    φ′ = −〈B_s·B_u〉/f²,
    Δ = |p′|² = 1 − 〈|B_s|²〉 + 〈B_s·B_u〉²/f².

On an interval where Δ>0 any continuously differentiable choice of a unit direction for p′ integrates to an actual C² position. At a zero one must check the differentiable choice of the square root. A negative value rules out this particular circle-shape construction for the fixed input. The available center path length from one edge to the other is exactly the integral of √Δ. Joining two prescribed physical centers requires their chord to fit within that length. Joining their phase parametrizations additionally requires the displayed angular velocity to integrate to the specified relative angle modulo 2π (or a proved genuine symmetry). Spatial tangent and second-derivative boundary matching are separate constraints. In particular, the endpoint length test alone does not certify a closed solution.

These quantities need only two spatial derivatives per point. With periodic angular integration by parts,

    M′ = 2〈X_u·X_su〉,
    M″ = 2〈|X_su|²−X_uu·X_ss〉.

For C² input the second equality follows by periodic smoothing and passage to the uniform limit on each closed subinterval. Here f″=−K_g f. Writing q=φ′ gives

    q′=−〈B_ss·B_u+B_s·B_su〉/f²−2(f′/f)q,
    T = B_s+qB_u,    A = B_ss+q′B_u+2qB_su+q²B_uu,
    Δ′ = −2〈T·A〉.

The angular transport term in the last average integrates to zero. For an axial signed choice p′=z′e_z, the velocity is z′=±√Δ and the acceleration is −〈T·A〉/z′. These identities reconstruct mixed and longitudinal derivatives of one spatial position. They also leave the angular oscillations of E,F,G to be measured.

In the original uncorrected inner revolution, M=f² and Δ is exactly its squared axial meridian speed. Throughout .82≤v≤1, |dr/dv|≤.45·2(1−.82²)<.295; |dz/dv|=1.25(2v−.045)≥1.99375. Hence |f′|<.148 and Δ=1−f′²>.978. The inequality uses the original rotational position only. A changed Cauchy field on this band needs its own calculation.

The numerical consumer is 3f95_strong_waist_circle_mean_pose_budget.py, source commit 7879c2fae645b9de5309674f2cb8e8763cec204c. It evaluates the six-jet expressions on the physical field, prints negative rows and endpoints for each unmarked wall and measures the remaining angular Gram error only on feasible regular rows. Numerical circle quadrature and sampled radial integration in its receipt are diagnostic. The simpler complete continuous-in-time center-translation position at source e06d8b4483d7f729eccfc6f311db0216bc3ec12d uses the actual phase's six jets and Hermite-integrated finite velocities with clamped endpoints.

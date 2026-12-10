# Prescribing the finite radial curvature data at a chiral parabolic rim

This result uses the positive disk and the incoming physical frame of [the spherical-domain construction](R940-the-parabolic-chiral-normal-loop-determines-the-entire-spherical-domain-of-any-positive-complementary-cap.md). The fixed material label is on the physical rim before geodesic development. Each variation below changes the spatial support of the positive cap while retaining its boundary position and second fundamental form.

## Prescribing the next radial curvature traces by changing the physical support

Use spherical arclength a on the normal loop and inward spherical normal distance t=w². The spherical metric is dt²+B(a,t)²da² with B(a,0)=1. Write the shape-radius matrix of X=h n+∇h in the orthonormal normal and tangential frame as (Rνν,Rντ,Rττ). For the rank-one contact constructed above Rνν=A/w+O(1), Rντ=b+O(w), Rττ=r+O(w), A=3c₃/4>0, r>0. For the actual unit-speed entering geodesic with velocity V put U=rVν−bVτ>0 and v=U/(2rA). Then w=v s+O(s²) where s is physical arclength from the rim.

For any integer k≥4, add a smooth function C_k(a)w^k to the support near the boundary. At fixed normal arguments Rνν changes by k(k−2)C_k w^(k−4)/4+O(w^(k−2)) and the other two entries change by O(w^(k−2)). Thus the change of K=1/det R at fixed w is −k(k−2)C_k w^(k−2)/(4rA²)+O(w^(k−1)). To keep the physical point label correct, use the genuine geodesic equations with w as independent variable. With U(w)=Rττ Vν−Rντ Vτ they read

    ds/dw = 2w det(R)/U(w)
    da/dw = 2w (Rνν Vτ−Rντ Vν)/(B U(w))
    dV/dw = −(V·dn/dw)n.

The three right-hand sides are regular up to w=0. On a finite common boundary neighborhood their difference is O(w^(k−3)), hence the two solutions for a,V differ by O(w^(k−2)). Their contribution to s_w starts at that higher order. Integration gives Δs at fixed w equal to k C_k w^(k−2)/(2(U/r))+O(w^(k−1)). At fixed s, Δw=−k C_k w^(k−2)/(4A)+O(w^(k−1)). The shift in a affects K by one further power because K_a=O(w). Combining both changes gives

    ΔK(s,a₀) = −k(k−1) v^(k−2) C_k(a₀) s^(k−2)/(4 r A²) + O(s^(k−1)).

This is a finite-change coefficient. For k=4, even the square of the change in the leading inverse-radius expansion first appears at order w³. Higher k increase that separation. The coefficient never vanishes on a regular incident ring, so prescribed angularly constant curvature coefficients can be enforced successively to any fixed order for smooth data. Surface Jacobi then fixes the corresponding circumferential metric jets two orders higher once boundary speed and its normal derivative are fixed. A formal jet argument alone supplies neither an open exact collar nor a whole disk.

For an actual positive support disk the intrinsic scalar A_K=|R^{-1}∇_S K|² gives a separate whole-shape test. It is constant along each connected regular curvature latitude of a rotational metric. Conversely, on a disk foliated from the rim to a single regular pole by connected levels with strictly monotone K, suppose A_K is a positive function solely of K off the pole. Then s=∫dK/√A_K has unit intrinsic gradient and its gradient curves are geodesics. Their length coefficient J solves J_ss+K(s)J=0. Marked rim speed and normal speed derivative independent of angle give identical Jacobi initial data on every ray, and therefore the entire intrinsic metric is ds²+J(s)²du². More general level sets or critical rings require their own continuation arguments. A numerical variation of A_K involves derivatives beyond the C⁰ Gram norm and by itself gives no finite-ppm bound.

## Computing the coefficient of s² directly from an actual rim

Let k be the normal curvature in the marked tangent direction, q the mixed curvature divided by k, and M=1+q². For the rank-one contact, r=1/(kM), b=−qr, Vν=1/√M and Vτ=q/√M. Write κ for the signed geodesic curvature of the spherical normal loop, so the spherical length coefficient is B=cos t−κ sin t. Write d for the finite constant term of Rνν=A/w+d+O(w). Expanding the spherical Hessian gives Rττ=r+r₁w+O(w²), Rντ=b+b₁w+O(w²), with r₁=−2Aκ and b₁=2A_a. Define

    D₀=rd+r₁A−b²,  H=1/(rA),  p=2A Vτ/U,
    T₁=2[D₀+p(rA)_a]/U−2rA[r₁Vν−b₁Vτ+p(r_aVν−b_aVτ)]/U².

In the general rotating frame the last bracket has an additional term −pκ(rVτ+bVν), which vanishes for these incident data. The coefficient of s² is

    K₂=v²[p H_a−D₀ H²]−H v³ T₁/2.

Indeed a=a₀+pw+O(w²), s_w=1/v+T₁w+O(w²), and K=wH−D₀H²w²+O(w³) at fixed a. A term c₄t² changes d by 2c₄ and K₂ by −3v²c₄/(rA²). In the latitude implementation y=latitude−boundary_latitude, the spherical gradient length S=|∇y| gives y=S t+O(t²), so the coefficient multiplying y² is c₄/S².

## What the complete material experiment currently realizes

Run 48449330735, job 148821156717, resumed the saved coarse normal grid from 48447205585. It evaluated the position-dependent contact point maximizing (X(u)−.30N(u))·n, a C⁴ cutoff to a smooth convex average, and a periodic ninth-degree boundary interpolant. For a unique nondegenerate maximum of Y·n the regular support has radius matrix .30 I+Y′ᵀY′/(−Y″·n) on the tangent plane (the second term is the outer product of the two tangent components). Two complete normal grids gave minimum radii .28327643 and .28331704, centered diameters below 2.818792, and weighted inner support above .00469370. On the fine grid the least stationary denominator was .02795454 and the least advantage over a separate sampled maximum was .0000037376. These are numerical checks. A switch between exact competing maxima remains a regularity condition.

The ordered material chart had a positive sampled Jacobian on both grids. On the fine grid, its maximal relative metric error against the full angular mean on each ring was 335.60. An interior meridional arclength redistribution gave 161.28. Piecewise-linear harmonic coordinates gave 390 reversed triangles among 66,389. The normal-coordinate meridian quadrature changed substantially under refinement. These chart prices do not establish the least intrinsic registration error. For the upper disk one can choose O=mean Y. Every convex log-average of the additive supports satisfies h−O·n≥.30 by Jensen and so does their true maximum. Their convex blend and the nonnegative added contact term share this property. Spatial rays ω=(X−O)/|X−O| then have no radial tangency, and their metric derivatives require only X and n through d|X−O|=−|X−O|(n·dω)/(n·ω). A globally single ray chart also needs the marked rim winding and image coverage. The 385-field exterior is a different physical object.

Run source ff3e24d60a92d34b9e84bec74f099489e489d2ab, artifact 16355217898, ZIP SHA256 f0bf185c85da9dbceca78ce824e9513aae95a6a42714059a46dc3d20502a7b38.


## Spatial rays on the same cap, followed by actual curvature-profile changes

Run 48450695624 fixed O equal to the sampled rolling-center mean, with height .384831600284. The projected material rim has spatial latitude between −.15930 and −.05716 radians. The sampled derivatives of boundary azimuth and incident transversal latitude exceeded .57111 and .73313, respectively. Recovering the marked polar coordinates from the actual world ray gave a maximum inverse-coordinate residual of 4.21e−10. Across the two grids the centered support exceeded .368539. All 43,507 independent points were priced with the original position and normal. Against a full two by two comparison profile fitted on the first grid, the independent spectrum was [.2458367,5.1891958]. The interpolated meridian lengths over the sampled interior radial range were 1.02816 to 1.68554. The complete comparison extrapolated its first fitted ring at material depth .01976 back to the rim, and the largest error occurred near depth .0000331. No optimality of this particular comparison profile is claimed. Source f2c11cde265e3b7266bd891d2f7a024349d74720, job 148825843955, artifact 16356387943, ZIP SHA256 a8687659d617696468ee5368590a5555fa919dd9ffb5f5b5add603a723233bda.

Run 48450963334 then evaluated the displayed K₂ formula at the 3,072 real rim nodes. K_s=0.49 to 1e−15. The sampled range of K₂ was [−111.065,117.836], and the normal curve's signed spherical geodesic curvature ranged from −121.98 to 414.70. A physical arclength-weighted common K₂ was −.566802. A separate, shifted angular grid detected a discrepancy of 249.19 before fitting. The source tried 80 spatial supports, varying the coefficient fraction, its physical cutoff width and the meridional slope at which the leading contact term saturates. Every nonzero trial missed a geometric acceptance gate. Even the 3% update on the old saturation profile produced a negative support radius. The sampled angular interpolation corrected the independent discrepancy to only 214.10 at full coefficient. The exact pointwise trace formula survives this finite representation failure. The unmodified cap remains the incumbent. Source 04755b6dc51be0fe8566d9795ca987e3178c1665, job 148826756600, artifact 16355873919, ZIP SHA256 ee265de0261811faab59aaf724c1ef1865a8dd8269959e5a9c2191b679100797.

## The first fourteen physical radial-graph and material corrections

For the rolling center O write the physical position as X=O+ω/U, with U>0 on the spherical direction disk. In an orthonormal sphere frame its first and outward second forms are

$$G=U^{-2}\sigma+U^{-4}\,dU\otimes dU,\qquad B=(\nabla^2 U+U\sigma)/(U\sqrt{U^2+|\nabla U|^2}).$$

The original cap supplies both forms through its actual position and normal graph. Contracting the directly differentiated Cartesian second derivatives of the changed X with its unit normal reproduced B within 1.1e−14 on the sampled frames. The changes include 63 spatial radius directions, two 42-coefficient material fields and 21 coefficients of a radial two by two comparison. Initial, working, guard and independent prices are numerical.

The first two accepted steps used the original spatial material coordinates. The guard maximum absolute log eigenvalue fell from 4.309815 to 4.303006, with scaled principal curvature .997331 and centered diameter bound 2.818780 on that grid. Trigger 92f17da44e658c70eed494b70af661c632c0a871, run 48452846940, job 148833206117, artifact 16357237423, ZIP SHA256 ef8de44142ec63aba99ebe052471935c4d3839d14ed1158603e31430ad7b2c67. The next run verified the attained coefficient member 9108ee78376767a6dd07da08e8406565e5a999fcc9398ba63af35b952655b73d.

The next chart integrates a positive latitude speed. At the rim write the previously prescribed speed and its derivative as A and B. The speed starts with a constant v plus the compact corrections (A−v+Bs)χ(s/d), where χ(t)=(1+5t)(1−t)⁵ for 0≤t≤1 and zero afterwards. Its zeroth and first moments on the unit interval are 2/7 and 3/56. On the disjoint interval from d to .92L an integrated quintic smoothstep corrects the remaining latitude distance to the pole. The base clock thereby has exactly the prescribed two latitude derivatives at the rim, takes the pole value π/2 and has constant final speed. The spline-control bounds evaluated for the selected width d=.005106003652 gave latitude speed above .7219935 and angular derivative above .4568702. Composing with the separate material corrections preserves the open boundary data.

Twelve further joint steps lowered the guard log error from 2.197929 to 2.174735. On 26,606 untouched stations, the two eigenvalues ranged from .1441693 to 9.4032153. The scaled maximum absolute principal curvature was .998704, the centered diameter proxy was 2.818831 and the minimum positive-flow support was .0047070. The smallest principal curvature was −.005406 on this independent grid. The resulting physical cap has lost sampled local convexity even though its absolute focal price remained below one. The analytic bump-control estimate for the final material correction gave a minimum Jacobian factor above .78133. The relative Gram error, continuous tube and fixed-metric refinement still require improvement. Trigger d26ebe8e1ccb6c15033759a9706c37a82b4788cb, run 48453534674, job 148835519877, artifact 16357193090, ZIP SHA256 4f37ccf92f9af77ddaaf91253f4dcf44febf0140c046464feadf1ac92659bf57. The attained member is 2704f025fe9c857dc2157d28373ae087463627846f0f8930e3d276a6f1a8fae4.

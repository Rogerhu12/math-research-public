# A complete thick torus with exact intrinsic meridian distances and a periodic binormal continuation

For the new closed initial material torus, D₀<9.903370 and reach≥.994. Two registered points on one meridian give a conditional terminal material-motion lower bound 3.02887489 for any realization of the prescribed terminal curve. The margin over .3D₀ exceeds .05786414. These statements accompany nine fully periodic material curves developed on a fixed portion of the initial metric. The direct spatial Cauchy propagation for eight positive phases stops well before completing the first side. It does not give a closed alternative embedding.

## Complete initial material and its reach

A convex unit-speed planar meridian has outer-normal angle θ and radius of curvature ρ=r+A cos^(2m)θ, where m=384, P=3.035, r=1.012 and A=(P−r)/mean(cos^(2m)). Its period in material arclength u is 2πP. In the first quadrant its coordinates are

    x=r cosθ + A cos^(2m+1)θ/(2m+1)
    y=r sinθ + A ∫₀^θ cos^(2m+1)v dv.

The other quadrants are obtained by reflection. The planar spine has two sides of length .36 joined by two smooth half turns of base radius 2.148. Each half turn has arclength πR+.0001 and ramps its curvature from zero to 1/R and back, with symmetric ramps and total angle π. On each straight side a signed graph .00003 sin⁴(πs/.36) is inserted; consecutive half-spines are related by central inversion. The resulting plane curve has both signs of curvature, with smooth position through third order at every join. On the complete spatial torus

    X(v,u)=c(v)+x(u)n_c(v)+y(u)e_z,

the outward normal is n_x n_c+n_y e_z, the meridian arclength coefficient is exactly one and the mixed metric coefficient is zero. Writing σ=|c_v| and n_c'=jT, the remaining metric factor is w=σ+jx. The source exports these coordinates, normals, and all six traces for the entire closed initial manifold.

Before the tiny side graph is applied the rounded planar stadium is convex with curvature bounded by 1/R. Its support radius is at least R in the rolling-ball sense (equivalently it is an R-parallel convex set). At a matched tangent angle the smoothing of a semicircle moves its points by at most .0001, because ds−R dθ is nonnegative and has that total mass. Centering the half turns adds at most .0001. On each inserted graph the position displacement is at most ε=.00003 and the tangent and normal displacement is at most 4πε/.36. On final chords of length at least .4, the two-point formula for the original rolling radius therefore gives the reciprocal upper bound

    (1+2ε/.4)²/R + 2(4πε/.36)(1+2ε/.4)/.4 + 4ε/.4².

For shorter chords the corresponding original intrinsic path length is at most 2R asin((.4+2ε)/(2R)). Its perturbed length is less than .400641 after multiplying by sqrt(1+(4πε/.36)²). The perturbed curve curvature stays at most 1/R, including on the graph. On this short arc the usual curvature comparison gives simultaneously |d|²≥2R²(1−cos(ℓ/R)) and |d·N|≤R(1−cos(ℓ/R)). These two cases give planar spine reach greater than 2.12010030.

For an entire normal offset with |z|<.994 the horizontal displacement x+z n_x about this spine has absolute value below 1.10340111+.994<2.12010030. The planar spine projection therefore assigns a unique v. At fixed v the meridian oval itself has reach at least 1.012 by its positive curvature-radius bound. This gives a globally injective whole normal tube on the spatial torus and both regular offset signs. For the diameter, each offset of the original unsmoothed stadium is again a stadium of radius R+x. The norm is bounded by sqrt((R+.18+x)²+y²). On 1,024 first-quadrant intervals x decreases and y increases, so opposite endpoints bound this expression with directed arithmetic. The rounded turns, ripple and rotation of its normal add at most .0002+ε+x_max(4πε/.36) to each point before doubling. The true bound is 9.90336915.

The moving entry ovals have the same P, vary r to 1.07, and translate the material arclength origin by t times a quarter period. At the terminal meridian the two originally highest/opposite points are at opposite extrema of x. The triangle inequality under every rigid motion gives δmat≥y_initial,max−x_terminal,max>3.02887489 if the terminal meridian occurs on a closed realization. For two points on the same initial meridian the full intrinsic torus distance equals their shorter u-circle arclength: the meridian realizes this route and the projection to the u-circle has Lipschitz constant one. The signed and absolute Gauss budgets also distinguish the initial geometry from a standard torus of revolution. Integrating K₊ over each full meridian gives 2|j(v)|, hence its total is twice the spine's total absolute curvature, strictly larger than 4π because the simple spine turns both ways.

## Spatial evolution of a whole angular circle

For a regular unit-speed material loop let T,N,B be its Frenet frame, κ>0 its curvature and q its torsion. Prescribe C_s=w(s,u) B with w from the single actual initial metric. Arclength is retained pointwise, C_s·C_u=0 and the metric is du²+w² ds². Its Gaussian curvature is −w_uu/w. The full periodic loop is propagated; no freely integrated terminal SE(3) frame is substituted. Let Z=(w_uu−wq²)/κ. The compatible system is

    κ_s=−w q_u−2w_u q,      q_s=Z_u+κ w_u,
    T_s=w_u B−wq N,          N_s=wq T+Z B,       B_s=−w_u T−Z N.

This is the Frenet form of geodesic-foliation compatibility. The general relationship between binormal curve motion and the swept surface was already studied by Arroyo, Garay and Pámpano (Proposition 1) in [Binormal Motion of Curves with Constant Torsion in 3-Spaces](https://doi.org/10.1155/2017/7075831). Here the speed belongs to a specific closed thick initial metric, the moving curves have variable torsion, and the full spatial traces are checked against derivatives of positions. A nonconstant periodic w has both signs of w_uu. The angular characteristic speeds are (−wq±sqrt(w w_uu))/κ. A forward hyperbolic well-posedness conclusion does not apply globally.

On angular resolutions 256, 512 and 1024 the known initial side propagated to .36. At its end the finest measured position error against the independent closed initial formula was 3.78e−8. At eight positive times the true angular positions at width .03 were recovered; at 1024 angles the independent Gram error there ranged from 3.33e−7 to 7.23e−7. The largest 512-to-1024 discrepancy in the second longitudinal trace at that strip was .03987. Further continuation on the finest grid met the positive-curvature/finite-Frenet numerical gate at widths .033375 through .05625 for these phases. This is a numerical limitation of the forward Cauchy representation. Complete periodicity in the spine variable, reach of the moving completed surface, noncongruence of its image and convergence of all required metrics and spatial derivatives remain open.

Native run 47872734681, job 146816252890, artifact 16083118682, 3,643,431 bytes, SHA256 79ae69eb29cd439d6f12fa7dc0eca7741867f989b19f17db8cf1ddd6b2545137. Source 33c90defbe6fa7da31fda3fa30963c2a0f6adbe9, blob 8e4e3933c2efb9c5d069b0d85c1352d6c24e4eb7. The archive includes the full closed initial field, nine angular-periodic phase fields up to their attained widths, all three grid levels and separate cross-grid derivative errors.

[Actual evaluator and directed proof](../scripts/r940_propagate_normalized_binormal_motion_of_complete_marked_ovals_on_the_metric_of_a_closed_nonconvex_stadium_torus.py)

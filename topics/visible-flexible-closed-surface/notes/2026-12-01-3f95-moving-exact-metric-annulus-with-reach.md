# A moving exact-metric annulus with ordinary reach and a fixed material witness

For the R395 fixed metric at the actual R433 cut, retain the notation and Cauchy construction of `2026-12-01-3f95-d2-exact-metric-opening-and-material-diameter.md`. Change the coefficient of cos(2θ) in the radius of curvature from .300 to a phase-dependent a. Take h∈[0,π/2] and a=.300−.005(2h/π). In the inlet formulas replace .30 by a, the coefficient −.10 of the support function by −a/3, and the coefficient .15 of sin(2θ) in the arclength primitive by a/2. Keep the coefficient −.07 of cos(4θ) in ρ.

For each a construct the inlet and solve the same original Gauss–Codazzi system. Finally apply (q,u)↦R_h X_a(q,u−h). The radial coordinate and angular metric are the same for every a and h. All the data are real analytic jointly in u and a. Local analytic existence, uniqueness and compactness in (u,a) yield a common strictly positive two-sided width. Use its one-sided closed subannulus q_cut≤q≤q_cut+ℓ. The embedding argument below also proves its reach including both edges.

## Curvature at every inlet point

Run `node scripts/3f95_short_waist_d2_exact_cut.cjs --moving`. The input is the original fixed metric enclosed by 8192 panels in the Volterra consumer. The new consumer tests all 16 closed bins in a∈[59/200,3/10] and 2048 closed bins in x=cos(2θ). With denominator 2^112 the lower bound for N is 2736864269518084032558783885865875, the upper bound for κ_max is 13996930525623259683402609264451905, and the lower bound on the vertical component of X_q is 5032838647430144506483549555544511. Hence N>.52710, κ_max<2.695711 and V_z>.96928. Both principal curvatures are positive at the inlet. Also |f′/f|<.134.

## The two material points and the unmarked images

For a fixed a the support p=f−(a/3)cos(2θ)+(7/1500)cos(4θ) is strictly increasing on (0,π/2) since p′=sin(2θ)[2a/3−(28/750)cos(2θ)]. The centrally symmetric oval has diameter 2 max p=2(f+a/3+7/1500). The two different endpoint ovals therefore have diameters differing by 1/300.

At the initial phase the material points u=0,π on the inlet have distance 2p_initial(0). At the final phase their distance is 2p_final(π/2). The difference is 2(.300+.295)/3. The triangle inequality gives δ_mat≥119/600 on any extension retaining these material points. All rigid motions and reflections obey this bound.

Because f′ at the inlet is positive, decrease ℓ if necessary so that the far boundary has greater length than the inlet. The two ends of the exact family cannot have congruent unmarked images. An ambient isometry between them would carry their boundaries to boundaries and would preserve their lengths, so it would take the shorter boundary onto the shorter boundary. Their inlet diameters differ. The endpoint images are compact, so a sequence of rigid motions realizing Hausdorff discrepancy tending to zero would have bounded translations, a converging subsequence, and a congruence. Thus δ_E>0 for the endpoint annuli. Closing the boundary changes this argument and requires its own evidence of unmarked motion.

## Uniform ordinary reach including the two edges

At the inlet each oval has minimum plane radius of curvature ρ≥f−.30−.07>1.23. Its planar normal coordinates are one-to-one for signed distances of magnitude at most 1.2. Indeed for each such inward distance d the support p−d has positive curvature radius ρ−d, so it describes a strictly convex parallel curve with the indicated normal at each θ. Parallel curves for different d are strictly nested by their support functions. The same lower bound on reach holds in space since the nearest planar point is independent of the perpendicular height of a spatial query.

For the annulus let w be a unit proximal normal direction at X(q,u). At an interior point it is parallel to ν. On the lower edge it belongs to the cone spanned by ν,−ν,−X_q, and on the upper edge use +X_q instead. This follows directly from the one-sided first derivative test in q and the two-sided one in u. In particular w⊥X_u. Along the straight coordinate segment from (q,u) to another point, denote the tangent increments in the initial orthonormal frame by (A,B)=(Δq,f(q)Δu). The linear term w·(A X_q+B X_u/f) is nonpositive at every base point. In the same frame the second Taylor coefficient before the factor 1/2 has components

    normal to the surface: II[(A,B),(A,B)]
    along X_q:           −(f′/f) B².

The remaining component is parallel to X_u. For a unit (A,B) the Euclidean norm of these two components at every inlet angle is at most sqrt(2.695711²+.134²)<2.700<1/.37. By continuity and compactness the strict margin remains on a common thin band across all phases. Using the uniform second-order Taylor expansion at the base point and |Y−X|²/(A²+B²)→1 uniformly, there is a common angular neighborhood and sufficiently small ℓ in which distinct points satisfy w·(Y−X)<|Y−X|²/(2·.37).

For angularly separated pairs, shrinking ℓ sends their base positions to uniformly separated points on the corresponding inlet oval. Any limiting unit direction w is normal to that curve's tangent. The radius 1.2 normal discs of this curve satisfy w·(Y−X)≤|Y−X|²/(2·1.2), by comparing squared distances to the point X+1.2w. Compactness transfers the strict .37 margin to all angularly separated pairs on the thin annulus. The initial embedding is uniform near the embedded planar inlet, as follows locally from V_z>.96928 and the regular planar angular derivative, and globally by the same angular separation.

If a query at distance d<.37 had two distinct nearest points X and Y, taking w toward the query would give w·(Y−X)=|Y−X|²/(2d), contrary to the established inequality. This is a bound on ordinary reach of the closed subset with its two boundary edges.

The inlet diameters are less than 3.43. By uniform continuity choose the same positive ℓ further reduced so that all actual annulus diameters are below 3.50. With D the initial diameter this gives reach/D>.37/3.50, δ_mat/D>(119/600)/3.50, and δ_E>0. All phases are exact for the single original R395 metric on this annulus. This is a surface with two boundary components. Its common width is an existence result, and an exact closed surface or a global continuation to either missing end is open.

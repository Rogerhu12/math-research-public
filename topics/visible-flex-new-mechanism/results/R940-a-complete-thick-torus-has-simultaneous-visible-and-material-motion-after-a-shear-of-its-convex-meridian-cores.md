# A complete thick torus has simultaneous visible and material motion after a shear of its convex meridian cores

There is an explicit C²-continuous path of C² embedded material tori with initial diameter less than 9.903370, reach at least .994 at every real time, and simultaneous terminal displacements δmat>3.02887488 and δE>.62536858 modulo arbitrary Euclidean isometries. In particular, the two true motions and the full thickness requirement hold on one and the same family. Its reference Gram error reaches 10.03103383 on the measured terminal grid. A common metric to the requested tolerance remains open.

## Entire material surface

Use the closed planar spine c(v), outward planar normal n(v), and ovals Γₜ(u)=(xₜ(u),yₜ(u)) of the [preceding construction](R940-a-complete-thick-torus-on-a-nonconvex-spine-has-exact-meridian-distances-and-a-periodic-binormal-continuation-of-nine-moving-marked-ovals.md). Both material variables are periodic. The spine has two .36 sides and base turn radius 2.148. Its side perturbation is ε sin⁴(πv/.36), ε=.00003. Each meridian is parametrized by arclength on a fixed circle of length 2πP, P=3.035. Its radius of curvature in outward-normal angle θ is ρₜ=rₜ+Aₜ cos⁷⁶⁸θ, rₜ=1.012+.058t and Aₜ=(P−rₜ)/mean(cos⁷⁶⁸). Inside this arclength parameter the material origin advances by one quarter-period from t=0 to t=1.

Set r=.994 and let B̄ₜ be the compact plane convex domain bounded by the inward r-parallel of Γₜ. Its curvature radius is ρₜ−r>0. Let d be signed distance to c, positive on its exterior, and let a=.30t, β=.25t. For horizontal position q and height z define the solid

    Kₜ = {(q,z) : (d(q)−a,z) ∈ B̄ₜ},
    Jₜ(q₁,q₂,z) = (q₁+sinβ z, q₂, cosβ z).

Writing (nₓ,nᵧ) for the outward normal of Γₜ, the registered point and normal on the core are

    K(v,u)=c(v)+(xₜ+a−r nₓ)n(v)+(yₜ−r nᵧ)e_z,
    N(v,u)=nₓ n(v)+nᵧ e_z.

The complete physical surface is the boundary of JₜKₜ+rB, for B the unit ball. Its material position is exactly

    Yₜ(v,u)=JₜK(v,u)+r Jₜ⁻ᵀN(v,u)/|Jₜ⁻ᵀN(v,u)|.

The horizontal core coordinates lie in the regular spine tube proved below. The inward parallel oval is embedded and strictly convex. Thus K is a regular embedded torus. The smooth shear and the regular outer normal offset preserve its topology. The formula directly differentiates in both material variables, including across the angular and spine period seams. At zero shear and zero shift, inward and outward offsets cancel and the original closed initial torus is recovered exactly.

## One-sided supports on the whole solid

The preceding initial construction gives the inward rolling radius Rᵢ>2.12010030 of the spine. Its outward rolling radius Rₒ exceeds 40. For final chord length at least d₀=.4, use the convex unstirred rounded stadium, whose outward tangent plane supports every other point. The normal perturbation is at most 4πε/.36 and the position perturbation is at most ε. The reciprocal outward rolling radius is bounded by

    4ε/d₀² + 2(4πε/.36)(1+2ε/d₀)/d₀ < 1/40.

For shorter chords the preceding reach proof gives a connecting arc of length ℓ<.401. The outward-directed signed curvature of the perturbed curve is bounded above by k₋=4ε(π/.36)². On an oriented subarc of length s≤ℓ, the angle from its initial tangent lies above −π/2 by the absolute curvature bound 1/2.148 and its outward component is at most k₋s. Integration bounds the outward normal chord component by k₋ℓ²/2. The ordinary curvature comparison gives chord length at least 2R sin(ℓ/(2R)), R=2.148. Consequently the reciprocal support radius is bounded by k₋[.401/(2R sin(.401/(2R)))]²<1/40 on this remaining class as well. The same reasoning applies with the arc traversed in reverse, using the outward standard normal.

For any two horizontal core positions p,q write dₚ=d(p), d_q=d(q), n for the spine normal at the nearest foot of p, and Δ=q−p. Each of the two tangent-ball centers at that foot gives a bound on the signed-distance remainder by expanding its squared distance to q:

    −(|Δ|²−(d_q−dₚ)²)/(2(Rᵢ+dₚ))
       ≤ n·Δ−(d_q−dₚ)
       ≤ (|Δ|²−(d_q−dₚ)²)/(2(Rₒ−dₚ)).

For instance the exterior tangent ball of radius Rₒ has center p+(Rₒ−dₚ)n, at signed distance Rₒ from the spine. The Lipschitz inequality gives a lower distance Rₒ−d_q from q to this center. Taking smaller limiting support radii gives the displayed result without assuming strict inequalities are attained.

For core boundary point P=(p,z) and any other core point Q=(q,h), planar convexity gives nₓ(d_q−dₚ)+nᵧ(h−z)≤0. Put x̄max=rₜ+Aₜ/769−r, so that a−x̄max≤dₚ≤a+x̄max. The preceding estimate implies

    N·(Q−P) ≤ |nₓ| |q−p|²/(2 Lₜ),
    Lₜ=min(Rᵢ+a−x̄max, Rₒ−a−x̄max).

Under J, |J⁻ᵀN|≥|nₓ| and |J(Q−P)|²≥cos²β |q−p|², the latter by completing the square in h−z. Hence every boundary point of JₜKₜ has an empty exterior tangent ball of radius Lₜ cos²β, with the full solid on the allowed side. This global support inequality gives exterior reach at least this radius: any exterior nearest foot is normal, and the inequality gives uniqueness at smaller distances. Directed arithmetic on 128 closed time intervals gives Lₜ cos²β>2.01023809>2r. The inward and outward normal tubes of the r-parallel boundary are now both injective up to r. In fact an offset of signed size s in (−r,r) lies on the unique exterior normal fiber of JₜKₜ at distance r+s in (0,2r). This proves the full spatial and temporal thickness assertion, including global bottlenecks.

## Common terminal time for both motions

At the start of the top spine side take the two fixed material arclength labels u=L/4 and 3L/4 with L=2πP. Their initial separation is 2y₀,max>8.3753110. On the terminal oval the material quarter-shift puts them at its two horizontal extrema, with opposite normals parallel to the world y-axis. Here the shear leaves both the horizontal chord and these normals unchanged. The outward r-parallel restores the full terminal chord length 2x₁,max<2.31756123. Half the decrease in this registered chord gives the stated δmat bound for all O(3) and translations.

To bound image motion, choose a top-meridian core point at the midpoint of the right turn and its centrally opposite point. The terminal core height is y₁,max−r. The right-turn horizontal coordinate is at least 2.148+.36/2−.0002+.30. Applying J to this true opposite pair bounds the terminal diameter of the core. For any compact set C, diam(C+rB)=diam(C)+2r. The diameter of the compact body is attained on its boundary. The directed result is D₁>11.15410716, hence the Hausdorff distance of its boundary to any congruent image of the initial boundary is at least (D₁−D₀)/2>.62536858. Both bounds concern the physical surface at t=1.

## Actual metric and reproducibility

The spatial evaluator returns X, X_v, X_u, X_vv, X_vu, X_uu and the true outward unit normal. Four separate phase values and nine off-grid material locations gave maximum centered position/first-derivative discrepancy 5.04e−9. All six initial traces agree with the independent original initial evaluator to 2.73e−12. On the 17-time registered evaluation, the terminal relative Gram eigenvalues range from .14034930 to 11.03103384. Terminal sampled signed principal curvatures range from −.86675820 to .95673599. These samples measure the metric error. The tube and motion bounds above have independent continuous proofs.

Native run 47875432725, job 146825710777, artifact 16085755645, 12,470,629 bytes, SHA256 c7cf0d6f0463d820720725bdab0097870ab3f5a8d89802d8822fe6252fea48b0. Scientific source a10d3c0ed08fac3cb3c42ca5f5b22f2ec16769d9, blob f91a08631a8a045a9713d6ec22fda965c8a4560d. The archive contains the nine registered full-surface two-jet arrays and fixed initial metric, and the 17 independent metric/geometry evaluations. The manifest records the continuous interval proof separately.

[Whole physical evaluator and directed arithmetic](../scripts/r940_build_an_entire_visible_thick_nine_phase_torus_by_shearing_a_true_convex_meridian_core_before_rolling_the_normal_ball.py)

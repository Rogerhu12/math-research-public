# A complete visible thick torus preserves one material area form and both opposite marks throughout its motion

The registered family in this note satisfies the diameter, thickness, and both terminal displacement inequalities. It also preserves the full initial area form pointwise throughout the continuous motion. The first fundamental form still has two independent components to match after this scalar condition. The construction changes the actual spine, shear magnitude, and signed horizontal offset of the [preceding full rolling torus](R940-a-complete-thick-torus-has-simultaneous-visible-and-material-motion-after-a-shear-of-its-convex-meridian-cores.md).

## A true shape parameter with an affine area equation

The spine has the previous .36 sides and base turn radius 2.148. Its new side graph is ε sin⁶(πv/.36), ε=.00003. It joins to the unchanged rounded turns with enough derivatives to support two differentiations of the conditional area map below. Let c be the spine, T its unit tangent, A its outward unit planar normal, σ=|c_v| and A_v=jT. The plane meridian radius is now ρ=1.012+A₀ cos⁷⁶⁸θ throughout, with A₀ chosen for material circumference L=2π·3.035. Here θ is the outward normal angle of the meridian. Set r=.994, ρ̄=ρ−r and x̄(θ)=x(θ)−r cosθ. As before, shift the inward-parallel meridian core radially by a, apply J(q₁,q₂,z)=(q₁+sinβ z,q₂,cosβ z), then take its true exterior r-parallel. Use β=.075t. The shift a is determined by total area.

Put η=A·e₁, cβ=cosβ and

    H = 1−2 sinβ η sinθ cosθ−sin²β (1−η²)cos²θ,
    W(β,η) = ∫₀²π [ρ̄ √H + r cβ/H] dθ.

For each spine station and meridian angle the unshifted core tangent directions are T and U=−sinθ A+cosθ e_z. Their positive length factors are S=σ+j(x̄+a) and ρ̄. The core's normal Jacobian under J is √H=cβ|J⁻ᵀN|, |JT|²=1 and |JU|²=1−2sinβ η sinθ cosθ. Its principal curvatures before J are j cosθ/S and 1/ρ̄. Thus the area density of the physical r-parallel in (v,θ) is

    h = ρ̄ S√H
        + r cβ[ρ̄ j cosθ |JU|² + S]/H
        + r² cβ² j cosθ/H^(3/2).

This is the determinant of the actual parallel-surface derivative and includes the Gaussian-curvature term locally. Under θ→θ+π, H and ρ̄ remain unchanged while x̄ and cosθ change sign. Consequently the meridian mass is exactly

    Mₜ(v)=∫h(v,θ)dθ=(σ+aj)W(β,η).

The signed turning substitution gives ∫jW dv=∫₀²π W(β,cosα)dα>0 even on the short nonconvex sides. If Lc=∫σ dv, the single exact shape control

    a(β)=[L Lc−∫σ W(β,η)dv]/∫j W(β,η)dv

keeps total area L Lc at all times. The actual curvature radius and material period are unchanged over the motion.

## Whole geometry of this changed input

The side derivative and second derivative have bounds 3πε/.36 and 6ε(π/.36)². Repeating the two signed planar support estimates gives interior radius >2.1201, exterior radius >40, and initial diameter <9.903370. To bound the new shape control, pair the two signs of sinθ in H=1−b±h₁, where b≥0, b+h₁²≤sin²β and |h₁|≤sinβ. The average of √H lies between 1 and a lower bound from Taylor's formula about 1, with loss at most b/2+(b²+h₁²)/[8(1−s−s²)^(3/2)], s=sin(.075). The average of cβ/H is cβ/(1−b−h₁²/(1−b)). These give |W/L−1|≤.66 sin²β. It follows that |a|<.008416. Writing x̄max<1.10340111−.994, the preceding complete solid support argument gives exterior core reach at least

    cos²β min(2.1201+a−x̄max, 40−a−x̄max)>1.99104>2r.

The full registered surface therefore has reach at least .994 at all times. The terminal pair of ambient extreme core points from the earlier proof, now with horizontal shift bounded below by −.008416, gives terminal diameter >10.15844 and δE>.12753.

## A periodic registration preserving the material density and the two marks

Use v=0 at the start of the top side and choose the first material point at that station and at θ₀=π/2. Let θₜ be the meridian normal angle after a material shift of tL/4 in arclength on the same oval. The terminal angle is π. First match the spine marginals by the orientation-preserving circle map V with V(0)=0 and Mₜ(V)V′=M₀(v). At fixed v match the conditional meridian masses from θ₀ and θₜ:

    ∫(θₜ to Θ) hₜ(V,z)dz / Mₜ(V) = ∫(θ₀ to θ) h₀(v,z)dz / M₀(v).

Positivity gives a unique lifted angular map Θ increasing by 2π per turn. The composite (V,Θ) is a material diffeomorphism with hₜ(V,Θ)V′Θ_θ=h₀. The positive C² spatial densities and their continuous time dependence give the corresponding C² topology for the inverse cumulative maps. At v=0, j=0 exactly and the angular density is π-periodic. Both labels θ₀ and θ₀+π at that station therefore go to θₜ and θₜ+π. Their initial half-chord is >4.18765550. Their terminal half-chord is <1.10340111 because J fixes the opposing horizontal y-normals there. Thus δmat>3.08425439 for all O(3) and translations, at the same terminal time as the image motion.

The complete material map fixes the actual area density. For its relative Gram matrix G₀⁻¹Gₜ the determinant is one, so its two positive eigenvalues are reciprocal. The remaining task is to bring both to one with a fixed common metric under refinement.

## First registration in floating arithmetic

Run 47879322719, job 146839467816, executed the directed whole-family bounds and the nine physical registrations. The directed results were |a|<.008415438, core exterior reach>1.99104170, D₀<9.903369149, D₁>10.15844334 and the diameter-based image bound>.12753667. Independent angular and spine quadrature gave total area 271.1007412520815 and terminal shift a=.00224051239251. Terminal opposite-mark chord was 2.20680221722. The reachable relative Gram spectrum of this first, spine-marginal-first registration showed an eigenvalue exceeding 2.13 billion at t=.875. Across the .0001 spine curvature ramps the conditional map differentiates the angular density's local dependence on j. Large angular shear remains despite area preservation. Directly taking the determinant of these very ill-conditioned Gram matrices produced a terminal deviation of 1.6694e−6 from one. The numerical consistency threshold of 1e−7 stopped the run before its planned archive was written. The exact area-form identity above follows from a scalar change of variables and is independent of this failed numerical check. The recorded nine-state logs survive. Subsequent whole-torus registrations can integrate the spine dependence before redistributing the angles.

Source d7966bb448cbb6c6553879a2ef1a4994496d7b18, blob fac95711b76fe5e5019fda230399520fea6f26a8. There was no artifact for this first registration.

[Area and geometry evaluation with the first conditional material map](../scripts/r940_restore_the_same_area_density_at_every_material_point_and_all_continuous_times_on_a_complete_visible_thick_torus.py)

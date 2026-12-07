# Exact material latitude lengths on a connector with genuinely tilting oval rings

The new central shape on the inward elbow sphere has nonparallel planes that vary with both material station and time. Each material latitude has exactly its original chosen arclength density. Both longitudinal stretch and shear still vary over the angular coordinate. On the selected complete candidate the held maximum relative Gram error is .444293954, the principal curvature range reaches [−1.515294,1.493702], and opposing balls at radius .9978 overlap by .04372320 in the sampled center-distance test. These values retire this candidate as a solution.

## Representation

Write ξ=(s+C/2)/C and let B(s) be the genuine smooth full support amplitude from the previous noncircular-collar source. In the instantaneous plane write the curve Z=Hn+H_θ e, where H=R+Re(c₁ exp(iθ)+c₂ exp(2iθ)), R=1+B. The first mode translates the true section centroid and the second changes its shape. Its curvature radius is ρ=R−3 Re(c₂ exp(2iθ))>0. The world position becomes

    F=x(s,t) ex + Rz(α(s,t)) Ry(β(s,t)) Z.

The two tilts vanish through second order at the connector boundaries. The world-axis function x=s+z_t sin³(πξ) also meets the unchanged end jets. The chosen tilts depend on s, so these sections lie outside the reconstruction theorem for parallel hoop planes. Both end circles and the other genuine pieces of the closed sphere remain in their registered material charts. Exact angular registration solves

    θ−(3/2) Im[(c₂/R) exp(2iθ)] = u + χ(s,t).

The derivative of the left side is ρ/R, giving |F_u|=R independent of angle and time. Implicit differentiation supplies θ_s, θ_u, θ_ss, θ_su and θ_uu. The physical space derivatives include both the body angular velocity Ω and its derivative, using the terms 2Ω×Z_s, Ω'×Z and Ω×(Ω×Z). Curvature and rolling-ball centers are computed from these physical derivatives.

Three independent full-width profiles, with (p,a,e) equal to (.44,.52,.044), (.52,.29,.063) and (.59,.18,.066), were assigned eleven material and physical controls each. Five-time checks on the three resulting complete central inputs gave relative metric errors .438356, .465553 and .471884. The selected first shape was then evaluated at 17 times on a separate denser grid, including the narrow elbow transition zones. The single comparison tensor was the arithmetic mean of its initial and terminal actual Gram matrices. The angular Gram identity agrees within 1.78e−15 and finite differentiation of positions and both first derivatives agrees within 1.82e−8. These checks do not imply that the other two material metric components are small.

The sampled initial and terminal diameters were 9.90060423 and 11.58893671. The two unchanged polar material points have world distance 4.42726814 and 10.43584035 at the two endpoints. The central path between the two actual end angles was priced with an independent five-mode angular graph, giving upper trial values 3.93833972, 4.10925456 and 4.37591274 at times 0, .5 and 1. The central areas were 29.0914151, 29.1256937 and 29.1672359. The integrals of the negative Gaussian curvature part were 5.3790240, 5.4831490 and 5.5745148. These last figures and the sampled diameters are quadrature and grid values.

Native run 47868378652, job 146800783176, artifact 16082436346, 11,941,813 bytes, SHA256 84efc1eeace87d010572bca1d2a28f8f665d167ecb8a2f047cb16a84900e6596. Source blob 70fa7351e015d331ec10a07fd45f2a75c4f6fb46. The artifact contains nine full material two-jet banks, outward normals, the fixed comparison metric, full parameter values and all 17 geometry rows. Native scientific runtime 48.75 seconds.

[Source](../scripts/r940_recover_exact_material_latitude_lengths_on_a_genuinely_nonround_displaced_elbow_connector_and_jointly_vary_its_axis_height_and_material_phase.py) · [Parallel-plane reconstruction](R940-a-common-metric-reconstructs-the-heights-and-registered-pose-of-every-strictly-convex-material-hoop-in-parallel-planes.md) · [Previous area and curvature transfer](R940-three-noncircular-support-collars-preserve-two-total-curvature-and-area-constraints-while-changing-the-material-length-of-the-central-passage.md)

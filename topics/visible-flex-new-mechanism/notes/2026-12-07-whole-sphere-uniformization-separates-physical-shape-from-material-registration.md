# Whole-sphere uniformization separates the shape equation from material registration

The retained 65-time physical family is a family of actual images of a complete analytic sphere. Its material metric has so far been evaluated through a fixed globally defined material isotopy followed by a finite ambient basis. The new diagnostic keeps the saved physical shapes and computes independent conformal coordinates on each entire endpoint sphere. This addresses whether the chosen finite representation of the material map is imposing an additional cost.

## The exact reduction on a sphere

Let \(X_t:\mathbb S^2\to\mathbb R^3\) be orientation-preserving conformal coordinates for the image at time \(t\), so
\[
 X_t^*e=\rho_t\,g_{\rm round},\qquad \rho_t>0.
\]
An orientation-preserving material isometry from the initial image to the later image must, in these coordinates, be a Möbius map \(m_t\in PSL(2,\mathbb C)\). Indeed
\[
 m_t^*(\rho_tg_{\rm round})=\rho_0g_{\rm round}
\]
implies that \(m_t\) is conformal for the round sphere, and every orientation-preserving conformal automorphism of the sphere is Möbius. Conversely the scalar identity
\[
 \rho_t(m_t n)\,\kappa_{m_t}(n)^2=\rho_0(n)                 \tag{1}
\]
gives a material isometry, where \(m_t^*g_{\rm round}=\kappa_{m_t}^2g_{\rm round}\). A continuous material family beginning at the identity remains orientation preserving. Euclidean alignment in the macro criterion still ranges over both components of \(O(3)\).

Thus (1), with the actual positive densities and a continuous choice of the six real Möbius parameters, is an exact full-metric equation. Equal area alone is insufficient. Equality of the conformal class alone supplies no restriction for a sphere.

The calculation parameterizes the whole Möbius group as a rotation followed by a ball boost. For \(v\in B^3\),
\[
 B_v(n)=
 \frac{(1-|v|^2)n+2(1+v\cdot n)v}{1+|v|^2+2v\cdot n},
 \qquad
 \kappa_{B_v}(n)=\frac{1-|v|^2}{1+|v|^2+2v\cdot n}.
\]
It compares \(\log\rho_t(B_vRn)+2\log\kappa_{B_v}(Rn)-\log\rho_0(n)\) on separate working and held spherical points. A second finite registration enforces the same two orthogonal-component macro minima used in the [free-endpoint formulation](2026-12-07-all-endpoint-positions-are-free-and-two-global-orthogonal-minima-retain-the-material-macro.md).

## Original physical input and coordinate checks

The input is the actual final field of original run 47797963016, artifact 16051458757. Its original 32,210-vertex, 64,416-face whole mesh is restored from artifact 16040236707. The 5,000 completed analytic reference vertices are kept bitwise; only the other 27,210 mesh vertices are projected onto the same fixed analytic entropy level. The original topology, field coefficients and completed physical updates are unchanged. The dense reference and both physical endpoint six-jet arrays are retained for future work.

The coordinate implementation is the primary [LaPy conformal module](https://github.com/Deep-MI/LaPy/blob/053f62856c98d8af07d158600ca3bfd7b55a6595/lapy/conformal.py), commit **053f62856c98d8af07d158600ca3bfd7b55a6595**, file blob **2c8f75c75cd530e3bc12bfa0223f6902de13cda7**. LaPy attributes the method to P. T. Choi, K. C. Lam and L. M. Lui, *FLASH: Fast Landmark Aligned Spherical Harmonic Parameterization for Genus-0 Closed Brain Surfaces*, SIAM Journal on Imaging Sciences 8 (2015), 67–94, [doi:10.1137/130950008](https://doi.org/10.1137/130950008). It combines harmonic coordinates with a Beltrami correction. The exact installed implementation is hashed before use and its complete dependency versions are saved.

A smooth degree-one harmonic map between spheres is conformal by the vanishing of its holomorphic Hopf differential. This exact statement does not make a finite-element result exactly conformal. The script therefore measures the actual signed spherical degree, every face orientation and the Beltrami distortion of every normalized spherical element at its barycenter. A folded or wrong-degree map is not used for density registration. The resulting finite density comparisons still include mesh and chart error and are not directed common-metric bounds.

The two images also receive actual dense geometry diagnostics before coordinate registration. A failure there is retained as a failure of that physical state and is not repaired by a coordinate change.

## Reproducible original computation

Source [r940_uniformize_the_saved_complete_physical_spheres_and_separate_Mobius_material_registration_from_shape.py](../scripts/r940_uniformize_the_saved_complete_physical_spheres_and_separate_Mobius_material_registration_from_shape.py), blob **530e80bd61a4fd533cf3e4d956da668ed67f63b0**. The [unique registered input](../computations/20261207-actual-whole-sphere-conformal-registration-of-the-saved-physical-endpoints.json) is commit **78ba59d09c859218a886b32f890a458c770b3529**, blob **de263147ebbcfb00758be02f8b7023bd8e602686**.

This computes a previously unperformed registration on actual saved images. It makes no claim of a solution to (1), no claim of a closed isometric movie, and no global nonexistence claim from the finite search. If the coordinates are accurate enough to be useful, their densities provide a different residual for a full physical shape solve with a free initial metric.

## Execution route after the unregistered first trigger

The first source/configuration commit 78ba59d09c859218a886b32f890a458c770b3529 had no registered push run in repeated reads through 11:14:22 UTC. It did not perform the calculation. Its standalone workflow was changed to dispatch-only at 8589ce6c78ded660669b063e5ad1d5f4b00a20fb. The same pinned scientific source and input were attached to the already registered reference workflow at 57ac80ee796c7af2a9632af607602ae0a103efcd. The old reference job explicitly skips the `R940_SPHERE_UNIFORMIZATION` tag; a separate coordinate job runs only for that tag. The input's only additional field records this execution route.

The unique execution trigger is **3890ceed535ebb3cef8ff1cce24d1ef11405f7a1**, input blob **3fb1504ba3e761827dc42a636cf89de9d60b93ec**. Original run **47808381167** was actually registered and in progress at 11:16:27 UTC. Its original result will be read after completion. No completed reference or physical update is repeated by this execution repair.

## Original partial result and the dense geometric failure

Original run **47808381167**, job **146592113950**, completed with a coordinate-stage exception after **49.292335921 s**. The old reference job **146592115837** was actually skipped. The new 27,210 analytic reference points completed: maximum level residual **3.552713678800501e−15**, maximum mean residual **2.9980081334486216e−10**; all original 5,000 reference rows were verified bitwise equal. Their completed whole reference is retained in `actual-analytic-reference-on-the-entire-original-closed-mesh.npz`.

Before uniformization, the true saved initial physical field was evaluated at all 32,210 vertices. Its maximum absolute principal curvature was **2.457114912008498**, exceeding the necessary `1/.433` bound used by the working geometry constraints. The maximum dimensionless geometric violation was **.06393075689967964**. Its point diameter was **4.283993470308362** and its inner-ball diameter diagnostic **4.284696630462591**. Non-self rolling-ball diagnostics were also positive: ordinary inward **3.7233616273021324e−5**, opposite signs **4.592418759740847e−5**. These are true finite evaluations, not a continuous interval certificate. They show why the earlier 5,008-point feasibility checks must not be promoted to a whole-surface thickness result. The coordinate change will not repair this physical field.

The first coordinate call stopped in the primary implementation's `_ensure_nonzero_array(areas2, "triangle double area")`. That helper uses `np.isclose(values, 0.0)` with its absolute default tolerance. Small planar chart triangle areas are therefore classified as zero even though this test alone does not establish geometric degeneracy. No spherical map or density registration completed in the original run. A continuation will explicitly test each planar triangle's determinant against its own product-roundoff scale, uniformly rescale the planar chart before calling the unchanged primary Beltrami routines, and undo that scale on their coordinate output. Uniform positive chart rescaling leaves the Beltrami equation and coefficient unchanged; it does not repair folded or degenerate elements. Final degree, every signed sphere face and conformality remain separately checked.

The original partial artifact is **16054821363**, **8,265,471 bytes**, SHA256 **f884d76c46d5ec701cc93ff93128be2b99cc963bac37c9ecb3fff6d3ec4d6b92**. The continuation restores this exact completed reference; it will not repeat its 27,210 projections, the original reference construction, or any of the completed physical optimization.

## Completed coordinate continuation: one fold, no registration

The scale-aware continuation source is [the checkpoint-only coordinate driver](../scripts/r940_resume_whole_sphere_coordinates_from_the_completed_analytic_mesh_with_scale_invariant_chart_guards.py), blob **59cc093aa21216abe635b88cc8e4a9ca40b6d6a3**. Its sole input trigger **4e5ef542bc09dccfd33d7af32248455452a703cc** produced original run **47811957698**, job **146604361252**. The scientific stage completed in **4.834532267 s**, with zero new analytic projection queries; the obsolete reference job was skipped.

Both planar inputs had 64,416 nondegenerate faces under the product-roundoff check. The absolute default zero guard had rejected 28 initial and 35 final faces merely because their chart areas were small. After uniform chart scaling, independent coefficients computed in the original unscaled chart agreed with the primary Beltrami coefficients to **1.139807e−10** and **2.544754e−10**. The coordinate equations remained the same.

| Actual endpoint | Sphere degree | Nonpositive sphere faces | Maximum element Beltrami magnitude | Area-weighted Beltrami RMS | True dense maximum curvature |
|---|---:|---:|---:|---:|---:|
| initial | 1 | 1 | .7029739112 | .01365302756 | 2.4571149120 |
| final | .9999999999999999 | 0 | .3790245659 | .01272848061 | 2.5189815155 |

The initial folded face has signed solid angle **−2.1437923395071173e−6**. Both images have extremely small original mesh triangles, with minimum world areas near **7e−13**. The initial and final physical mesh areas are **41.98872985203039** and **42.33121078519483**. The area mismatch is a finite mesh diagnostic, not a directed integral bound. The final actual geometric raw violation is **.09071899621255142**. No material-density registration was performed because one spherical chart folded. The one valid final chart and both actual complete endpoint six-jet arrays were retained before any subsequent operation.

Artifact **16055262727**, **20,288,394 bytes**, SHA256 **01cce395d186c729063831e297c7e6db8666baba7b32ae8462e5612e1bd66687**, contains `saved-physical-endpoint-0.npz`, `saved-physical-endpoint-1.npz` and both `actual-spherical-conformal-endpoint-*.npz`. The next coordinate formulation starts from the already valid final sphere map on the common topology, preserves the orientation of every face during harmonic-energy descent, and retains all measured chart errors. It neither repeats the primary FLASH calls nor changes the physical endpoint fields. Its purpose remains a material-registration diagnosis, not a completion claim.

## Positive coordinates and the first completed density registration

A distinct coordinate continuation, source [orientation-preserving harmonic descent](../scripts/r940_improve_the_saved_spherical_coordinates_by_orientation_preserving_harmonic_descent_and_register_the_physical_endpoints.py), blob **60171110f9bfe7678aff03e2d5fe8fcba44c0c2d**, used the valid final sphere map for both physical images. Original trigger **7ed9efc0ec1d310ba6e4b2c953181f04806905b5** produced **47813673588/J146610248833**, completed in **116.384413646 s**. There were no new analytic projections or FLASH calls. Each endpoint accepted 120 harmonic-energy steps while every signed spherical face stayed positive and the degree stayed one. Three well-separated vertices fixed the conformal-coordinate gauge.

The resulting maximum/RMS element Beltrami magnitudes were **.145881974/.015543534** initially and **.144880417/.012543945** finally. These are still finite coordinate errors. The first actual unconstrained Möbius density fit gave held log-density RMS **.02333934385**, maximum **.12892967900**, and the eight-label two-component macro diagnostic only **.02251586929**. BFGS reported precision loss; no exact minimizer is claimed. The original eight physical labels were represented on the mesh with errors from **6.82318e−5** to **4.17954e−4**.

None of the 34 tested original registration starts satisfied the macro target 1.297; the largest tested value was **1.14338957716**. Consequently the macro-constrained optimizations in that run were not started. This is not a global feasibility test on the Möbius group. In particular, if the initial-label weighted variance exceeds the squared target in both branches, large hyperbolic boosts give an explicit new way to construct feasible starts. For a boost tending to a boundary point avoiding the finitely many exceptional antipodal label rays, all transformed labels tend to the same endpoint-world point. Each globally aligned squared error therefore tends to the corresponding initial weighted variance, regardless of the orthogonal component. This follows directly by continuity of the weighted Procrustes minimum. Such starts may have very large density mismatch; that mismatch must be optimized and measured, not inferred from their macro feasibility.

Artifact **16057325949**, **3,464,615 bytes**, SHA256 **5905f407cf8b729cb66f62e9328348dfe17d674ea7c1ae80f33082b285e183f6**, retains `latest-positive-spherical-endpoint-0.npz`, `latest-positive-spherical-endpoint-1.npz`, both accepted coordinate histories, and the completed first density fit. Further macro fitting will restore these coordinates and the old fit without repeating either.

## The previously unstarted macro-constrained fits are now completed

The actual initial variances are **1.9670856763931162** and **2.0754763906716764**. Their two-branch collapse-limit macro is **1.4025283157188364**, strictly above 1.297 in floating evaluation. The new finite construction checked 107 boosts across 24 directions and found a genuinely feasible finite start in every direction. The three selected actual starts had macros **1.3037692933**, **1.3017659710**, **1.3115192793**; no limiting point was substituted for these finite coordinates.

Source [the constrained-registration continuation](../scripts/r940_finish_the_unstarted_spherical_macro_registrations_from_actual_finite_boost_feasible_starts.py), blob **45005011d50d12e71478fe5bc99cb8e4a69c845e**, trigger **c09206e2b90d0b4ab4639a094c269039249b5c66**, produced **47815586088/J146616831652**. In **34.931363876 seconds**, the three completed SLSQP solves gave:

| Start | Iterations | Optimizer report | Held log-density RMS | Maximum held absolute log-density | Actual finite macro |
|---|---:|---|---:|---:|---:|
| 0 | 142 | success | 3.2648213858 | 9.7231297465 | 1.296999999999 |
| 1 | 180 | iteration limit | 3.2649063250 | 9.7583502685 | 1.296999999996 |
| 2 | 56 | success | 3.3007153425 | 9.8805353390 | 1.296999999998 |

Both branch constraints are active to floating accuracy. These large density residuals are actual results of the independent material representation on the saved shapes. They are not a proof of the global constrained minimum, and the remaining finite coordinate errors prevent treating them as exact geometric bounds. They provide no common-metric solution. The positive coordinate descent, original free density fit, complete physical fields, and analytic projections were all reused without recomputation.

Artifact **16055944993**, **16,100 bytes**, SHA256 **357f0175284837a89d72857ce45b1788cc8a6996dedde6ae7399884a4ae5d36f**, retains all new finite starts, the three constrained fits, and their checkpoints. This particular saved-shape diagnosis is complete. Work continues on a genuinely different complete initial carrier.

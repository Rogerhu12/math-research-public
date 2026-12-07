# A curvature-integrated area chart fixes both material marks on the complete torus

For the [whole known equal-area family](R940-a-complete-visible-thick-torus-preserves-one-material-area-form-and-both-opposite-marks-throughout-its-motion.md), let hₜ(v,θ) be the actual positive surface-area density in the spine and meridian-normal-angle variables. The true physical total area A is constant. Place the first angular anchor at αₜ, advancing by a quarter meridian arclength between the two end states. Define

    Dₜ(θ) = ∫ hₜ(v,θ)dv,
    pₜ(v,θ) = ∫₀ᵛ hₜ(w,θ)dw / Dₜ(θ),
    qₜ(θ) = ∫(αₜ to θ) Dₜ(z)dz / A.

These are doubly periodic circle coordinates on a unit-area flat parameter torus. Their pulled-back normalized area form is hₜ dv dθ / A. In the new order the local signed spine curvature is integrated first. The first material derivatives require h and its angular derivative and the integral of that derivative. They do not differentiate the short spine curvature ramps. The position and full spatial two-jet evaluator uses the implicit function theorem for the inverse coordinates at each material point.

Let h₀* and hₜ* denote the q coordinates of the meridian angles α₀+π and αₜ+π. The two designated anchor coordinates have p=0. In normalized (p,q) let the autonomous Hamiltonian vector field be

    ṗ=−sin(2πp) [sin²(πq)]′/(2π),
    q̇=cos(2πp) sin²(πq).

This smooth flow preserves dp dq, fixes (0,0) and preserves the circle p=0. On that circle cot(πq) decreases linearly by π per unit flow time. Time [cot(πh₀*)−cot(πhₜ*)]/π therefore maps the second designated material point exactly. Combining the initial area chart, this smooth Hamiltonian map, and the inverse target area chart gives a continuous-in-time family of whole-torus area-form-preserving registrations with the two true terminal displacement witnesses unchanged. At t=0 the physical family and registration recover the exact reference. Five compositions of three finite exact shears were also tested. The autonomous field had the smallest full-grid pilot logarithmic peak and was retained for the independent nine phases.

The initial/terminal material chord is 8.375311005535/2.206802217224. The exact area-form identity, whole-time reach≥.994, D₀<9.903370, δmat>3.08425438 and δE>.12753667 apply to this one complete material family. The true physical area from the evaluator is 271.100741252081. On an independent whole grid covering the spine joins and the high-curvature meridian sectors, the maximum relative change in the world area computed directly from the two tangent vectors was 3.0680e−9. Independent centered differences of world positions and first derivatives agreed with the reported first and second traces to 3.439e−7. Across angular spectral orders 768 and 1024 and separate spine interpolation orders, measured discrepancies in the full six traces were at most 6.833e−9. The archived nine fields contain true physical X, X_v, X_θ, X_vv, X_vθ, X_θθ and outward normals.

## The best common positive tensor on the retained data

Normalize each measured Gram tensor by the actual initial orthonormal frame and its positive square-root determinant. In the exact area chart its determinant is already one. A determinant-one positive tensor G is represented on the unit future hyperboloid by

    z=(tr(G)/2,(G₁₁−G₂₂)/2,G₁₂).

The Minkowski product of z(G) and z(H) equals tr(G⁻¹H)/2, hence the relative eigenvalues are exp(±dₕ). For finitely many times at a material point, the smallest enclosing hyperbolic ball has a center determined by a pair or a triple of boundary points. The pair candidate is their normalized sum. The triple candidate is the future timelike vector Minkowski-orthogonal to both independent differences, when it exists. This list is exhaustive: at the minimizer the convex hull of the active unit tangent directions contains zero, and its tangent space is two-dimensional.

If the minimum radius is R, multiplying its determinant-one centered tensor by cosh R minimizes the maximum absolute relative spectral error over arbitrary SPD tensors, with optimum tanh R. For any fixed center the two worst spectral endpoints exp(±R) are realized together at a farthest time, so the scalar choice follows by balancing both errors. The nine-state finite calculation enumerated all candidate pairs and triples independently at each point. It found maximum R=1.4350963463 and maximum optimal relative error .8927062632. Some points benefited from a genuine three-state candidate. At the terminal time the relative eigenvalues against the fixed initial tensor ranged from .05668800218 to 17.6404170517. These finite results measure the remaining shear of the actual material family. The area equality and substantial true geometry do not yet provide a common metric.

Native run 47880516234, job 146843665276, artifact 16086502776, 13,968,895 bytes, SHA256 cedc9442174c9ee86ae1fdf5a9bdb5834811e6419ab78237c58513c05daa04d2. Scientific source a53e7cd3bd6e96ddf6fb5c7bed95d2ba62815b61, blob 0b29acd17ff2839fdf54988e0a1d37bac46fd087. The archive preserves the nine registered two-jets, material coordinate evaluations, five alternative finite-shear pilot comparisons, the pointwise best finite common center, and independent derivative checks.

[Whole-torus registration, Hamiltonian flow and actual two-jet checks](../scripts/r940_integrate_the_spine_curvature_before_transporting_the_entire_torus_area_and_fix_both_actual_marks_by_an_area_preserving_map.py)

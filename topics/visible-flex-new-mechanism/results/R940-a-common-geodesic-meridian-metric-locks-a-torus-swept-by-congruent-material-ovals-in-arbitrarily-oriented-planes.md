# A geodesic meridian metric locks a torus swept by congruent material ovals in arbitrarily oriented planes

Consider the closed initial torus swept along its plane spine by a noncircular oval with everywhere positive curvature, as in the [actual rolling example](R940-a-complete-thick-torus-has-simultaneous-visible-and-material-motion-after-a-shear-of-its-convex-meridian-cores.md). Its metric in longitudinal coordinate v and periodic meridian arclength u is

    g=du²+[σ(v)+j(v)x₀(u)]²dv².

Here σ+jx₀ is strictly positive and j is nonzero for at least one spine station. Assume a second C² immersion of the same registered metric has, at every v, a closed plane meridian congruent to one fixed regular strictly convex plane curve for that immersion. The containing planes, center path, in-plane frames and arclength material origins are all free to vary with v. Then the entire second immersion is congruent to the original registered one. The downstream shear-and-rolling construction allows its physical meridian shape to vary with v.

Work on a local interval in v. By unit speed and congruence, the immersion can be written Y=Q(v)γ(u+h(v))+c(v), absorbing a constant reflection or reversal of u into the plane reference γ. The frames and phase can be chosen C¹ locally. For a noncircular oval, choose a nonsymmetric finite collection of samples that determines the registered planar pose and phase. The resulting local group action has injective differential: an infinitesimal stabilizer would be a nonzero Euclidean planar Killing field tangent to the oval everywhere with constant tangential speed, forcing a circle. The constant-rank theorem thus supplies a local smooth choice along the C² family. Discrete symmetries cause no local loss of the frame.

In the moving plane the metric's zero mixed coefficient gives

    (b + ω Jγ)·γ′ = −h′,

where b is the planar translational velocity, ω the spin about the plane normal, and J rotation by a right angle. If ω=0, integrating round the closed loop gives h′=0, and the spanning tangents give b=0. If ω≠0, translate the origin to the rotation center. The displayed equality says that the signed support of γ relative to this center is constant everywhere. Strict convexity and a full circuit of the normal imply the curve is a circle. Hence for the noncircular alternative b, ω and h′ all vanish.

Thus the full v velocity is perpendicular to each containing plane. Its signed scalar is b⊥(v)+k(v)·γ(u), with k the two components of frame tilt. Its sign is constant since |Y_v| is positive. Choose the normal orientation and absorb the constant phase into γ to obtain

    b⊥+k·γ(u)=σ+j x₀(u).

At a station with j≠0, the maximum absolute derivative of the left side in u equals |k|. A closed strictly convex unit-speed plane loop has all unit tangent directions. The same argument makes the right side's maximum absolute derivative |j|. Consequently |k|=|j|, and by a plane rigid motion the first coordinate of γ becomes exactly x₀. The unit-speed condition makes the other coordinate derivative equal to ±y₀′. The original oval's strictly positive curvature means y₀′ has precisely two simple zeros. C² regularity forces the choice of relative sign across each such zero: changing it would give opposite one-sided second derivatives there. Translation and an optional reflection therefore identify the entire registered plane loop with γ₀.

The functions 1,x₀,y₀ are linearly independent on the loop. The signed velocity identity at every other v consequently fixes b⊥=σ, k=(j,0) in this frame. Along with the zero in-plane spin and translation, these are all six components of the frame and origin velocities. The Euclidean frame ODE now reconstructs the same immersion up to a single rigid motion. Local reconstructions agree by uniqueness, including across the zeros of j and around the period.

A circular alternative cannot realize this metric. Translate its center to the origin and absorb the material phase into its circular pose. Orthogonality fixes the planar translational and effective rotational velocities to zero. At any j≠0 station the remaining velocity is a constant plus a first circular harmonic in u. Equality with σ+j x₀(u) would make the noncircular registered oval have a circular coordinate in unit arclength. Applying the projection derivative maximum and the two-simple-zero argument to the circle and the original oval would identify them by a rigid motion.

This is an exact fixed-metric obstruction with congruent planar cross-sections. It allows arbitrary tilt of the planes in space, while requiring the physical curve shape within a given realization to be independent of the longitudinal station. A genuine solution can use noncongruent or nonplanar material meridians. The conclusion supplies no quantitative lower bound for arbitrary 1 ppm approximate metrics.

[The complete initial metric and its positive-curvature meridian](R940-a-complete-thick-torus-on-a-nonconvex-spine-has-exact-meridian-distances-and-a-periodic-binormal-continuation-of-nine-moving-marked-ovals.md)

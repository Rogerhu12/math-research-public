# R3226. A strip of active directions and descent without a supporting point

**Proved.** For the uniform relative descent of R3186 keep its compactness and geometry assumptions on the frames and its intrinsic resultant test. The following conditions suffice on the normalized error tensors.

* They are precompact in spatial $C^0$.
* For each limiting pair at zero error, the two eigenlines have local $C^1$ representatives near the set $K$ where the relative eigenvalues are simultaneously $+1,-1$.
* Every such $K$ has empty interior.

There is **no common support point assumption** here. There is no restriction on individual arcs in $K$, on its area, or on the regularity of limiting eigenlines away from $K$. In the third condition it suffices to exclude open patches where both $\operatorname{tr}_g S=0$ and $\det(g^{-1}S)=-1$.

## Using R2942 at a zero-error limit

The local open-patch alternative used here is R2942, applied to marks of the limiting normalized error. In that argument label the positive and negative marks using $S$ even though the limiting immersion is isometric. Near $K$ their directions are the two simple orthogonal eigenlines, orthogonal also on the physical surface by isometry. Orthogonal $C^1$ representatives exist by the hypotheses above. They need only be used in the simultaneous flow boxes of R2942.

In detail, separation gives the two nonnegative directional stresses with equal ambient vector divergence. Their common divergence is supported on $K$ and is nonzero by testing with the immersion. On a simultaneous box the normal projection, the two tangential projections and the bounded-variation argument for a whole strip are exactly those of R2942. They use the relative tensor only to select the signed directions, and neither its size nor its derivatives away from the box. Thus the alternatives remain an open patch in $K$ or an open patch ruled in a simple active direction. The added conclusion here concerns a **uniform relative decrease** for small errors across an entire collection.

## Application to refinement

For an isometric limiting frame the second alternative is excluded by R3186. Indeed a straight patch meets an analytic chart in a nonempty open set. Shrinking there, the unit straight segments are geodesics with positive transverse Jacobi length equal to the norm of a vector affine in arclength. The R3186 calculation forces both binary forms to vanish on the tangent at each point and hence the resultant to vanish on that open set. Analyticity gives a contradiction. So empty interior of $K$ gives strict descent at each limiting pair.

For the finite cover, near-mark inequalities, interpolation in movie time and uniform quadratic estimate in R3186, the variation on each marked unit vector depends continuously on the frame in $C^1$ and the mark condition is closed for uniform convergence of tensors. Thus the stated $C^0$ compactness suffices. No derivatives of the approximating tensors enter that step. The spatial $C^2$ compactness for preserving the geometry remains in force. This gives the same correction of size at most $\tau E$ and decrease at least $c\tau E$ for sufficiently small positive $E$ and $\tau$. The threshold and preservation of the limiting hypotheses during iteration still require proof for a concrete movie.

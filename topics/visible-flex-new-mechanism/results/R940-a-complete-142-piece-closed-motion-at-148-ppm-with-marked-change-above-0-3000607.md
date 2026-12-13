# A complete 142-piece closed motion at 148 ppm with marked change above 0.3000607 of the diameter

**Proved.** A new movie on the material sphere, changing both the initial shape and the first and last gaps of the [64-cubic path](./R940-the-entire-sixty-four-piece-path-at-154-ppm-by-a-degree-nine-time-test.md), has one fixed metric $g$ satisfying
$$
   (1-.000148)g < F_t^*g_{\rm Eucl} < (1+.000148)g,\qquad
           \operatorname{reach}(F_t)\ge .298773
$$
at every material point and throughout the closed time interval. All maps are $C^2$ embeddings continuous in that topology. The initial diameter is below $2.98768$, so the reach exceeds $.10000167D_0$. There are times arbitrarily close to the terminal time at which
$$
       \delta_{\rm mat}>.3000607D_0,\qquad \delta_{\rm E}>0
$$
hold simultaneously. This uses a different path and has a qualitative unmarked estimate. The one ppm and fixed-input refinement conditions remain open.

## Exact endpoints and common tensor

Use the [43-link proof](./R940-the-complete-43-link-gap-at-108-ppm-after-two-physical-vertex-changes.md) with support choice zero on vertices 32 and 41. Keep its entire interval $0\le36t\le2$, with the stored clocks in each quarter and interpolation of positions affine in those clocks. It gives the initial diameter bound from the actual initial disk, reach at least $.2988$ and the stronger 108 ppm inequalities in that interval. Use the very same material coordinates, scale and exchange-invariant middle metric on the rest of the path.

For $2\le36t\le18$ use the seven remaining gaps of the cubic construction. Their order in physical time is $[2,4],[4,6],[6,9],[9,11],[11,14],[14,16],[16,18]$. Keep the four short cubics in each. The second half of the movie is the exchange of the first two spatial axes together with the corresponding exchange in material coordinates, in reversed time. The fixed middle position is invariant under this combined operation. There are $2(43+28)=142$ pieces.

To check the join use [the joint endpoint and cubic verifier](https://github.com/Rogerhu12/math-research-public/blob/345860a6ac1d9f4726c3635e9b4d64b25a1a7ca3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/345860a6ac1d9f4726c3635e9b4d64b25a1a7ca3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49076322212, archive 16672764534 SHA-256 09c8e39d3ea7dfdd5efb4c661afe8c3c54c87f044664c9f40e7fe5dda8f5f305, disks.json SHA-256 744cd3437df0313d3e6ada2b59099b09097433f9b65801ed74669987a2892edf. The two parameter sets here and in the first 43-link check use the same pivot-3 input, labels, scale and spline definitions through the three $24,40,80$ levels. The 120 field called extra here is the next level in the link formulation. File joined.npz is local-0.npz of the link check. The three exact array comparisons LINK_JOIN are all true, so levels zero through two are identical including the entire middle. At label 2 the last link correction is identically zero, as certified there. The two changed vertices are interior. At the first cubic of the later gaps the extra position at its starting label is zero by construction. Thus the maps agree including their first and second spatial derivatives at this join. In particular the initial position for the diameter and motion tests is the link initial position. The earlier three-level pose at label 0 printed in PATCH_WAIST is **not** the initial pose of this new movie.

## Remaining continuous cover

Use the indicated run with first 1 and last 8 exclusive, numbering by the file order of the 64-cubic proof. For each of those gaps the endpoint, two port and eleven auxiliary fields produce the same four short cubics as there. The interval kernel tests both signs of the degree-six relative Gram difference, regularity, positive height derivative and cylindrical support after pole cancellation, and both focal signs. Its additional degree-nine sufficient focal test is the triple-product Bernstein test of the 64-cubic proof, now using $\epsilon=.000148$ and $R=.298773$ divided by the scale for the radius. That argument and its [cylindrical criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) apply with these two numbers. In particular no assertion about unseen points follows from interpolation of a list of sampled focal values; the time variable is enclosed along with both spatial variables. The angular Taylor order is 17 with 240 angular panels and 70 meridian spans.

All 240 panels finished with **729108160** accepted leaves, additional depths at most 9 angular, 14 radial and 10 temporal, and no unresolved boxes. Together with the 43-link result this proves the whole-domain inequalities, since exchanging axes preserves the metric used for the comparison.

## A simultaneous time

Write $x_0,y_0$ for the two positive planar waist intercepts in the actual first pose. The link computation gives $x_0-y_0>.8964855613$. In the joint run AXIS_MOVE evaluates the first two link vertices at the first angular endpoint by the actual reflected spline basis. The first local quarter clock after zero is $1/32$. At it the first intercept changes by an amount in
$$
             (-.000759422459,-.000759422458).
$$
The initial intercept is in $(1.33517609417,1.33517609418)$ and the next one in $(1.33441667171,1.33441667172)$. In particular the first intercept $x(\lambda)$ is positive and nonconstant affine in the fraction $\lambda$ of this link. In the exchanged last piece at the reversed fraction the two fixed labels with initial half-chord $y_0$ have half-chord $x(\lambda)$. By the reverse triangle inequality every rigid alignment moves at least one of these labels by at least $x(\lambda)-y_0$. This exceeds $.3000607(2.98768)$ on a nonempty interval adjacent to $\lambda=0$.

All these surfaces have the three coordinate reflections and thus center zero. A compact nonempty set has at most one inversion center since two would produce a nonzero translation. A congruence must therefore preserve the origin. At each axis intercept the radial vector is normal to the surface, by the reflected waist and angular jets. Hence $x(\lambda)$ is a critical value of distance to zero on that image, and would be one on the initial image if they were congruent.

For completeness the critical values of a real $C^2$ function on a surface have measure zero. Work on countably many precompact coordinate squares. Where some entry of the Hessian is nonzero the critical set is locally in a regular $C^1$ curve given by one first derivative, by the implicit function theorem. Along such a curve the values in question are critical values of a one-dimensional $C^1$ function, of measure zero by covering the zero-derivative set on compact intervals by open intervals with arbitrarily small derivative bound. Take a countable subcover. Where gradient and Hessian both vanish, squares of side $h$ meeting this set have oscillation $o(h^2)$ by Taylor expansion and uniform continuity on a slightly larger compact square. There are $O(h^{-2})$ such squares, proving the assertion. One may apply this to squared distance as well.

As $x(\lambda)$ is nonconstant affine, almost every sufficiently small positive fraction therefore has no congruence, also after exchange. The rigid Hausdorff infimum is positive there by compactness after bounding translations. This proves both displacement conditions at common times without assuming an orientation of the optimal alignment.

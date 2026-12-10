# The swept screw changes the image by a volume invariant

Take a sufficiently small smoothing from the [alternating helices](./R940-four-alternating-helices-give-a-smooth-space-waist-with-an-exact-flat-screw-strip-and-a-large-four-mark-displacement.md). Assume the collar occurs on an embedded closed $C^2$ sphere with the same quarter roto-reflection symmetry, with material labels on which the full translation action of period eight is smooth and fixes two poles. Assume its induced metric is invariant under that action and the collar action is the one in the construction. Let its diameter be strictly below $2.90$, its reach strictly above $.290$, and its axial poles at $\pm H$ with $H>.53$. Take the axis through the origin as in the frame construction. These are **conditional input assumptions**.

Then a single sufficiently small nonzero bump gives a family with genuine noncongruent images, the same fixed metric along time (modified on the initial bump), and the two strict ratios in the problem. No restriction on the isometry group or curvature signature of the remaining surface is needed.

## A shorter pole requirement

Let the half-height and horizontal radius of the four labels be $h,r$ as in the construction. For either sign of $q=k\cdot Q k$ the squared residual is at least
$$
 \max\{r^2(1-|q|)+2h^2(1+q),\ 2H^2(1-q)\}.
$$
The second bound uses the two poles. For $q\ge0$ use $r^2\ge 2h^2$. For $q<0$ the first term is at least $4h^2$ if $q\ge q_*=(2h^2-r^2)/(r^2+2h^2)$. Below $q_*$ the second one suffices provided
$$
 H\ge h\sqrt{1+2h^2/r^2}.
$$
In the limit $h<.437,\ r^2\ge .8528$, giving a required height below $.53$ by a strict margin. The inequality persists under sufficiently small smoothing. The maximum residual is at least $2h>.872$, with the same labels for all rigid alignments at the last time.

## A single displaced patch

Let $\ell=1.68$. Pick the center first on the waist at $s=-.84+.01$ and transport it to $.84+.01$. The limiting squared norms are strictly different, because the squared norm in the first construction is strictly decreasing in $|s|$ there. The difference persists after smoothing, and after moving the initial center a sufficiently small distance off the waist. Thus choose a small patch disjoint from the four labels and with an entire $\ell$-sweep inside the screw region. Write $A_l$ for the corresponding Euclidean screws, $0\le l\le\ell$, and $S_l$ for the material translations. For the original embedding $X$ we have $X\circ S_l=A_l\circ X$ on this patch.

Add a smooth, outward nonnegative normal bump supported strictly in the patch and positive somewhere. The strip is smooth there. For the family use the bumped patch carried by $A_l$ at its original labels and use $X\circ S_l$ at all other labels. This glues with equality on a neighborhood of the interface. It gives a single induced metric independent of $l$ everywhere, including the modified patch. The dependence on $l$ is continuous in spatial $C^2$, also at the fixed points of the action. A smooth bump scaled sufficiently small leaves embeddings with the required diameter and reach, as justified below.

## Separation at the same last time

Let $\Omega$ be the original bounded region with volume $W$. Its centroid vanishes since the linear roto-reflection has no fixed vector except zero. Let the added region have volume $m>0$ and centroid $b$. During transport this region is carried exactly to $A_l$ of the region, since both of its faces are carried by that screw. In particular its centroid at time $l$ is $A_l b$. With arbitrarily small support and amplitude we can ensure $|b|^2\ne|A_\ell b|^2$ by the choice of center. For a region $B$ let $I(B)$ denote the integral of squared distance to its own centroid. Expanding around the two individual centroids gives
$$
 I(\Omega_l)=I(\Omega)+I(\text{added region})+
 \frac{Wm}{W+m}|A_l b|^2 .
$$
Thus the bounded regions at $0$ and $\ell$ are not congruent, even allowing reflections. Their boundaries cannot be congruent either. The infimal Hausdorff distance after rigid motions is positive since a minimizing sequence of translations is bounded and the orthogonal group compact. The material labels in the preceding estimate are unchanged by the initial perturbation.

## Uniform small perturbations

The unperturbed images are the same compact surface. Precompose at time $l$ with $S_l^{-1}$ to view all perturbed images as uniformly $C^2$ small perturbations of $X$. Embeddedness follows from immersion on compact charts and positive separation outside neighborhoods of the diagonal. To check reach, for a compact embedded surface with unit normal $N$ use
$$
 K_*=\sup_{p\ne q}\frac{2|(X(q)-X(p))\cdot N(p)|}{|X(q)-X(p)|^2}.
$$
This is the reciprocal reach by the tangent-ball formula (Herbert Federer, *Curvature measures*, 1959, Theorem 4.18). Its upper limit for $C^2$ convergent surfaces is at most the original value. Indeed pass to a limit of nearly maximizing point pairs. For distinct limits this follows by continuity. For coincident limits take a convergent subsequence of normalized coordinate differences in a common chart. Uniform second-order Taylor expansion gives the absolute normal curvature in that direction, itself a limit of the displayed quotients on the original surface. This proves the claim by compactness. The strict slack preserves reach above $.290$ and diameter below $2.90$ uniformly, so $.872>.3D_0$ is enough. The existence of the unperturbed closed metric realization under the stated bounds remains open.

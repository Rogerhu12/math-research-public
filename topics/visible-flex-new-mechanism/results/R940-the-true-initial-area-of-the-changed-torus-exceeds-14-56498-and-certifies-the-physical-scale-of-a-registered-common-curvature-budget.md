# The true initial area exceeds 14.56498

For the [closed torus with the exact area law](R940-an-exact-total-area-law-on-the-changed-world-torus-and-an-embedded-reference-with-seventeen-fixed-landmarks.md) the surface integral defining the actual initial area satisfies
$$
 A_0>14.56498960208.
$$
This enclosure establishes the physical normalization of the common curvature budget without assuming a lower reach bound for the moving world.

## A directed boundary calculation

Use the original forward spline parameter $x\in\mathbb T^2$. The computation evaluates the full returned embedding, reverses the two triangular material shears, composes the nineteen registered Fourier layers, evaluates the positive anchor-weight deformation, and applies the actual nonnegative initial physical strains. Each inverse shear has a positive lower derivative. A directed residual divided by that lower derivative bounds the error of its numerical root. A trigonometric table uses a first-order expansion and the full second-order remainder. An independent scalar interval evaluation starting from one old material point checks the order of both shears and all the layers.

The resulting complete surface map $F$ satisfies $|F_{xx}|<4640.309084$ and $|F_{yy}|<292.583989$. For these bounds differentiate every layer and its scalar inverse in the original parameter. For an anchor $a$, $d\mapsto d/\sqrt{1+|d|^2}$ has positive derivative bounded by the identity and second derivative on two copies of a vector bounded by $2|v|^2$. Thus with fixed positive anchor weights of total mass at most one the derivative of the map in the underlying world coordinates is a contraction. First and second derivatives of the actual spline weights are included separately. The final nonexpanding ambient map contributes its global Hessian bound from the [diameter proof](R940-the-complete-nonlinear-convex-hull-bound-reduces-the-same-initial-torus-diameter-to-2-632816509409.md).

Partition the parameter square into $32\times32$ cells. On an oriented boundary edge of parameter length $h$ in direction $i$, let $P$ interpolate the two true endpoint positions linearly and let $M$ bound $|F_{ii}|$. The difference of the true and polygonal vector areas contributed by this edge is
$$
 \tfrac12\int (F-P)\times(F_i+P_i).
$$
The identity follows by integration by parts since $F-P$ vanishes at the two ends. Using $|F_i-P_i|\le Mh/2$ and $\int|F-P|\le Mh^3/12$, its norm is bounded by $Mh^3(|P_i|+Mh/4)/12$.

Choose one constant unit vector $n_C$ in each cell, using a quantized vector parallel to the oriented polygonal vector area and an outward enclosure of its normalization. Stokes' theorem and $n_C\cdot(F_x\times F_y)\le|F_x\times F_y|$ give an area lower bound. Each internal directed edge error is multiplied by $|n_C-n_{C'}|$ since it enters the two adjacent cells with opposite signs. The same cancellation holds across the periodic cuts. There are 23,552 distinct directed world nodes at the final level, with 16 subedges in direction $x$ and eight in direction $y$ along each cell edge. The preceding coarser level already gave $A_0>14.17227523$. [Directed position, inverse and boundary-area implementation](../scripts/r940_bound_the_true_initial_torus_area_by_directed_material_boundary_integrals_on_a_periodic_grid_after_two_inverse_shears_and_all_nineteen_layers.py) · [run 48247761007](https://github.com/Rogerhu12/math-research-public/actions/runs/48247761007), job 148110366965, artifact 16256433925, SHA-256 `d8a962227d8e314696aaf5286d4f2b923125cd23e4bc3413b7023ba5342a92b2`.

## A realizable scale for the common curvature budget

A separate 1,112-parameter fit used two global registered material coordinates and a twelve-coefficient trigonometric addition $u$ to the [existing log density](R940-two-registered-torus-densities-have-directed-global-curvature-and-positive-gauss-mass-after-exact-area-normalization.md). The target is normalized to the same area before and after this change. The identity
$$
 K_{e^u h}\,dA_{e^u h}=(K_h-\tfrac12\Delta_h u)\,dA_h
$$
controls the positive Gauss mass and the maximum absolute curvature. For the binary reference area $A_b=14.771557688898266$, exact coefficient bounds give $\|\Delta_h u\|_\infty<.28624666$, $\int K_+dA>37.58313082$ and $|K|<13.16237697$. The complete material maps have displacement Lipschitz bound at most $756624589545/8796093022208$ throughout time and space. The change from the initial to the terminal map fixes all seventeen material witnesses exactly.

Replacing $A_b$ by the genuine $A_0$ rescales curvature by $A_b/A_0$. Consequently the actual common target satisfies
$$
 |K|<13.349052522<1/(.2632816509409)^2,\qquad
 \int K_+dA>37.58313082.
$$
In the relative spectrum the factor $A_0$ cancels between the normalized world and normalized target. Fifteen accepted steps reduced the independent ordinary error from $.53444791$ to $.49622785$ on 59 times and 4,453 sites, with generalized spectrum $[.59873606,1.49622785]$. The physical surface was held fixed in this registration step. [World registration and certified density update](../scripts/r940_relabel_the_exact_area_torus_while_changing_the_common_log_density_under_a_directed_curvature_and_positive_gauss_mass_budget.py) · [run 48246379672](https://github.com/Rogerhu12/math-research-public/actions/runs/48246379672), job 148105779743, artifact 16256853186, SHA-256 `4645836f3148b5d9e8849c511ea803db507f632e0f1f54f6c142185a6647e798`.

The unnormalized physical endpoint and the actual material roots also yield two directed Procrustes quadratics in the terminal similarity $s=\sqrt{A_0/A_{\rm raw,1}}$. The proper component clears $.3D_0$ whenever $s>.98161413534$. The improper component clears the threshold for every $s>0$. The independently evaluated terminal raw chord exceeds $2.77733243559$. In particular $A_{\rm raw,1}/A_0\le1.03781129425$ suffices for the two material signs and positive unmarked motion. This inequality still requires an upper enclosure of the raw terminal area. [Exact endpoint quadratics](../scripts/r940_certify_both_raw_endpoint_motion_quadratics_and_the_true_terminal_area_ratio_needed_by_the_exact_area_torus.py) · [run 48247197805](https://github.com/Rogerhu12/math-research-public/actions/runs/48247197805), job 148108495727, artifact 16258045190, SHA-256 `64d642616f1ab3c83cc7b95c709b66f00b21861dd5ddb8542823b59a5cac85c5`.

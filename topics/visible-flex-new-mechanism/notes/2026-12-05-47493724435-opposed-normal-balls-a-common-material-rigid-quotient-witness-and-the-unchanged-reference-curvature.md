# Saved complete spheres: opposed normal balls, actual common-label displacement, and the unchanged reference curvature

Run [47493724435](https://github.com/Rogerhu12/math-research-public/actions/runs/47493724435), job 145591999048, read the selected complete world from [47490476933](./2026-12-05-47490476933-complete-coordinate-responses-give-two-full-uniform-tensor-steps-on-the-same-fixed-reference-sphere.md). It did **zero coordinate, adjoint, Hodge, or physical fitting solves**. The new work was an exhaustive finite opposed-ball scan, an independently sampled common-material endpoint witness, and three finite differences of the fixed reference connection. The results below do not certify continuous reach or the final metric tolerance.

## 1. The stronger two-sided contact test on all saved complete clouds

For consistently oriented unit normals, write $d=X_i-X_j$, $a=|d|^2$, $b=|d\cdot(N_i+N_j)|$ and $c=|N_i-N_j|^2$. The necessary opposed inner/outer ball condition at radius $r$ is

$$r^2c+2rb\le a.$$

This is the two-sided condition already used in the [closed Whitney skin construction](../results/R938-a-closed-Whitney-skin-through-an-oriented-ribbon-with-global-diameter-and-reach.md). Its positive endpoint for a nondegenerate pair is $a/(b+\sqrt{b^2+ac})$. No new extension theorem is claimed here.

All 34 saved complete clouds, comprising 17 times on each of two layouts of 3,741 and 5,029 points, passed the floating-point pair scan at $r=0.736$. The largest defect over all scanned pairs was $-1.1112381143008005\,10^{-6}$, at layout 1, time 1, indices 5002 and 5003. The smallest sampled allowable radius was at layout 0, time 0, indices 2149 and 2192. Directed arithmetic applied to those exact saved dyadic positions and raw tangent vectors gave

$$r_{ij}\in[0.762612011146212449379459496707407279556310394677248
\ \mathbin{\pm}\ 4.95\,10^{-52}].$$

The selected extremal pair of each cloud was separately enclosed after normalizing its tangent cross product by directed arithmetic. The exhaustive scans themselves used floating arithmetic. Therefore these statements certify the displayed individual binary-data pairs, not all pair inequalities by directed arithmetic and not the intervening continuous surface or time intervals.

## 2. A common-material endpoint witness modulo all of O(3) and translations

The current nine charts, the original physical world, and the selected Cartesian coefficients were restored unchanged. The endpoint charts were inverted at the same 841 material coordinates: 25 core radial rows plus four tail rows, each with 29 angles. The tail rows were at distance 2 and 12 beyond each core end. The maximum inverse residual was $8.89\,10^{-16}$. At both endpoints a fresh actual six-jet evaluation was saved, using the registered 65-angle evaluation and frame ODE step 0.018. These are new off-grid queries; none is a refit of a surface or of a common metric.

Let $A_i,B_i$ be the saved endpoint positions, and let $w_i\ge0$, $\sum_iw_i=1$. For every $Q\in O(3)$ and translation $v$,

$$\max_i|A_iQ+v-B_i|^2
\ \ge\ \sum_iw_i|A_iQ+v-B_i|^2.$$

After minimizing the right side in $v$, set $M=\sum_iw_i(A_i-\bar A)^T(B_i-\bar B)$, and let $V_A,V_B$ be the centered weighted squared norms. The minimum over the full orthogonal group is $V_A+V_B-2\|M\|_*$. A rational block matrix

$$\begin{pmatrix}P&M\\M^T&Q_0\end{pmatrix}\succeq0$$

gives the upper bound $\|M\|_*\le(\operatorname{tr}P+\operatorname{tr}Q_0)/2$: test the block on the paired left and right singular vectors with opposite signs and sum. A numerical SVD is used only to propose the two diagonal blocks; the resulting rational positive definiteness is checked independently by exact LDL decomposition. Thus neither SVD roundoff nor an orientation restriction enters the lower certificate.

The proposed weights were rounded to nonnegative integer masses with common denominator $2^{26}=67,108,864$, preserving total mass exactly; all 841 masses were positive. Every input coordinate was interpreted as its exact dyadic rational. The smallest exact LDL pivot was greater than $9.48\,10^{-10}$. The resulting directed square root enclosed the certified lower witness at

$$L\in[2.2743254430112655032929943864923166054675173171838812
\ \mathbin{\pm}\ 4.21\,10^{-53}].$$

Consequently the exact saved binary endpoint configurations have full $O(3)$-and-translation material sup-distance **greater than 2.2743254430112654**. Reflections are included; there was no determinant correction in Procrustes alignment. The floating optimization gave weighted RMS 2.2743254011 and largest residual 2.2923218410 at its selected alignment. A separate sampled half-change in chord length was 2.2793728977, but it was not enclosed and is not used as the directed certificate.

If each analytic endpoint position at these same material labels is within 0.001 of its saved position, triangle inequalities reduce this certified lower bound by at most 0.002. In that case

$$\delta_{\rm mat}>2.2723254430112654.$$

Together with a separate proof $D_0\le7.36$, this would exceed $0.3D_0\le2.208$. Neither analytic position bound nor continuous diameter bound has been established here. The sampled endpoint diameters 7.1372135732 and 8.1340272189 are not continuous upper bounds and are not an unmarked Hausdorff certificate. The endpoint witness is specific to the selected 474904 world and its common labels; do not transfer it without error accounting to a later Cartesian world.

The artifact retains both new endpoint six-jet files, all common labels, integer masses, dyadic positions, and the proposed block in 'common-material-rigid-quotient-witness.npz'. Exact reconstruction uses the positions and integer masses, rather than treating the rounded floating display of the block's covariance entries as exact rational data.

## 3. A numerical obstruction in this particular fixed original-coordinate mean

This is the unchanged root reference: the normalized power-1400 mean of nine original-material physical tensors, pulled through one fixed reference chart. It is **not** either of the two different fitted tensors already strictly excluded by [the pooled-reference curvature theorem](../results/R939-the-two-fitted-material-tensors-of-the-registered-spindle-sphere-cannot-be-limits-of-uniformly-thick-isometric-approximations.md).

In original coordinates write the metric Cholesky coframe as $\theta_1=a\,dx+b\,du$, $\theta_2=c\,du$, and set

$$U=(a_u-b_x)/c,\qquad V=(Ub-c_x)/a,\qquad K=(V_x-U_u)/(ac).$$

The registered actual physical two-jets give the first metric derivatives and hence $U,V$. Only their last derivatives were evaluated by centered differences. The same 15 by 17 off-knot sample was used for all three new step sizes.

| Difference step | Minimum sampled K | Maximum sampled K |
|---|---:|---:|
| 0.0002 | -5.162525048045698 | 1.4601266552623926 |
| 0.0001 | -5.161799726882385 | 1.4589144074625284 |
| 0.00005 | -5.161618373837631 | 1.4586113644555514 |

The minimum was at $(x,u)=(0.8905066683909011,0.1445132620651305)$; the maximum was at $(3.5620266735636035,0.1445132620651305)$. An exact isometric realization with reach at least 0.736 would require $|K|\le1/0.736^2<1.847$. These differences are a reason to change the input reference, **not a directed curvature enclosure, a strict exclusion of this metric, or an exclusion from a single finite relative-Gram error**. The complete connection and difference fields were saved so the same three calculations need not be repeated. A true individual frame's induced tensor provides the next reference candidate.

## 4. Exact execution and recovery record

Trigger 'c2af26ac59a4650d57bf4e43cf3d52fe8e139992'; [entry](../scripts/r939_read_opposite_normal_balls_common_material_rigid_motion_and_the_unchanged_reference_curvature_on_saved_spheres.py) blob 'dfbbe233b076f239af2a029621ae2e613093d356'; [configuration](../computations/registered-strong-opposite-balls-common-material-motion-and-fixed-reference-curvature-20261205.json) blob '6243c4ba1f61234dd4eb38752d4d32738ca92b66', SHA-256 '1e97002e5a90994005d7b1845c501f47fbfe99964cb680cf4ad2e3dd6fe7af79'. Workflow blob 'b36e8b029b21a74d39056bb86160825af093c259'.

Wall time including import 47.847347348 s, scientific wall time 47.303321684 s. Summary 43,102 bytes, SHA-256 'bac18e90b0d61430e299e2c1139023d79a97c88f552343e094a18e5208f85879'. Artifact **15920769270**, 376,807 bytes, SHA-256 **17b70e8d837976d824ae4a2a360d24704eb70f64ad17b7a5b282d0c357af5bd1**. Parent artifact **15920800445**, run 47490476933, remains the physical definition and contains the complete retained original world and all selected forward fields. The small new artifact contains the new endpoint and curvature queries rather than duplicating the large parent.

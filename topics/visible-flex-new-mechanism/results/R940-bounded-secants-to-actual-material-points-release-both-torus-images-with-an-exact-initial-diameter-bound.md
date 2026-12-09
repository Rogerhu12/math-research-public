# Bounded secants release both endpoint images of the corrected torus

Let $X_t:M\to\mathbb R^3$ be the terminally corrected eight-step torus in its registered material atlas. Its initial diameter $D$ satisfies $2.63483209<D<2.63486453$. At the final time the two signed rigid-motion witnesses exceed $.3032418D$ and $.4666755D$, and its unmarked motion exceeds $.0840140$. These estimates concern the actual corrected surface. [Corrected torus and signed endpoint estimates](R940-an-enclosed-terminal-principal-curvature-excludes-the-eight-step-torus-and-a-local-physical-correction-restores-the-same-missed-point.md).

Fix material points $a_j$ and write $d_j=X_t(a_j)-X_t(p)$. For nonnegative material basis functions $b_i$ forming a partition of unity and coefficients $c_{ij}(t)\ge0$, set
$$
Y_t(p)=X_t(p)+\sum_{i,j} b_i(p)c_{ij}(t)\frac{d_j}{\sqrt{1+|d_j|^2}},\qquad \max_i\sum_j c_{ij}(t)\le u_t<1.
$$
The closed-surface domain and material chart stay fixed. The anchors move along their actual world trajectories. The displacement has norm at most $u_t$. Moreover, the coefficient of $X_t(a_j)$ in the affine combination equals $\sum_i b_i c_{ij}/\sqrt{1+|d_j|^2}$. These coefficients are nonnegative with sum at most $u_t$. The remaining coefficient multiplies $X_t(p)$. It follows that $Y_t(M)\subseteq\operatorname{conv}X_t(M)$ and $\operatorname{diam}Y_0(M)\le D$, even when material points attaining the original diameter move. If the coefficients are interpolated in time by positive neighboring weights, the row-sum constraints hold between knots with the interpolated budgets. Spatial quintic basis functions and $C^2$ spatial world data give $C^2$ maps. Continuity in time in the $C^2$ topology follows by composition, including at the time knots.

For the actual endpoint budgets $u_0\le.003$, $u_1\le.0045$, each signed material motion falls by at most $.0075$. Indeed, the supremum over material labels of the difference of the two endpoint displacements is bounded by $u_0+u_1$ for every rigid pose before minimizing over poses. The same triangle inequality holds for the Hausdorff motion and for each fixed weighted material witness using its root-mean-square norm. Thus this whole physical parameter family satisfies
$$
\delta_{\rm mat}^{+}>.300395\, D_{\rm new},\qquad
\delta_{\rm mat}^{-}>.463828\, D_{\rm new},\qquad
\delta_E>.0765140,\qquad D_{\rm new}=\operatorname{diam}Y_0(M).
$$
These estimates are independent of the number of material sites used for optimization. Immersion, embeddedness, reach and the common metric require prices on $Y$ itself.

## Physical working bank

The initial one-sided test held the terminal surface fixed. The genuine 121-time, 3,003-point bank produced a maximum relative Gram discrepancy of $.409863748$ and a maximum geometric ratio of $.998876878$. Its physical mixed derivative contraction agreed to $6.58\times10^{-17}$. The line search accepted zero updates. Four coincident material labels in the first assembly had created meaningless nearly-zero pair denominators. The second assembly retained the original 2,963 points and 40 distinct exchanged labels, using periodic material distance to coalesce repeated labels before selecting contacts. This is finite working-bank evidence. [One-sided physical solve](../scripts/r940_change_the_actual_initial_and_intermediate_torus_images_by_convex_combinations_of_real_material_points_while_pricing_the_whole_common_tensor.py), run [48213474727](https://github.com/Rogerhu12/math-research-public/actions/runs/48213474727), job 147995323883, artifact 16242760439, SHA-256 d6ad14fed0503a41030c1c12a2fad942d0c3f4c0eaa1b302a2fe77458d7e2352.

[Two-ended physical six-jet and full-metric solve](../scripts/r940_release_both_torus_endpoint_images_using_bounded_smooth_convex_secants_to_actual_material_points_and_the_complete_target_metric.py), source  c1f6dfa45c673f9e12ac18129c5381442267bce5.


## Seven actual two-ended physical changes

The joined 121-time, 3,003-point working bank accepted seven physical steps, with step sizes $1,1/2,1/4,1/4,1/16,1/2,1/8$. The complete fixed three-component metric gives an initial maximum relative Gram discrepancy $.409863748$ and a final discrepancy $.404544022$. The larger of the sampled signed focal and ball ratios is $.999568225$ on the final field. The directly measured contraction of the two-jet load with the whole physical direction matches the coefficient-space contraction within $1.02\times10^{-16}$.

All stored coefficients are nonnegative dyadic multiples of $2^{-40}$. The largest initial and terminal control sums are $.002699882291$ and $.004499999994$. Both endpoints move in this physical optimization. The preceding diameter and two motion estimates therefore apply to this actual field. The stated curvature and two-point rolling estimates cover the working bank. [Run 48213881849](https://github.com/Rogerhu12/math-research-public/actions/runs/48213881849), job 147996658859, artifact 16241642789, SHA-256 f995cf649514ff648b21a424e66984e052acdfb7ce5e0d6d50d0d4d6e06a6725.


The independent audit used 222 physical times, followed by seven $139\times151$ grids at the largest observed discrepancies or contact ratios. Its maxima for focal ratio, signed ball ratio and complete relative Gram error are $.9997995654$, $.9989792401$ and $.4068643092$. The actual stored endpoint weight sums have exact integer upper numerators 2968551972 and 4947802318 with denominator $2^{40}$. They sharpen the two signed lower bounds to $.30050922D_{\rm new}$ and $.46394292D_{\rm new}$ and the absolute unmarked motion to $.07681411$. [Independent physical audit](../scripts/r940_audit_the_two_released_physical_torus_endpoints_on_independent_full_time_and_surface_contact_grids.py), run [48214547854](https://github.com/Rogerhu12/math-research-public/actions/runs/48214547854), job 147998916153, artifact 16241923056, SHA-256 08bc71b0d045d37886e1a83805cf6289fff849c16429d2e596987b6ebee48ab4.


## Wider physical fields and individually registered endpoint points

Refining the parent $4\times5$ quintic grid to $8\times10$ preserves all six physical jets. The coefficient refinement in one coordinate sends index $j$ to $2j+k-3$ with weights $\binom6k/32$, $0\le k\le6$. These are the cardinal-quintic two-scale coefficients. The largest measured difference between all six two-scale basis evaluations on the actual bank is $5.90\times10^{-17}$.

For each of the 17 true material witnesses, the 19 trigonometric coordinate changes are enclosed at 192 bits. For the resulting point $z_j$, direct evaluation of the positive-part quintic formula encloses all $8\times 10$ positive basis weights. Outward rounding each upper endpoint onto the $2^{-36}$ integer lattice gives bounds whose largest row sum is $68719476867/68719476736$. The endpoint conditions bound $\sum_{i,a} B_i(z_j)c_{ia}$ by $.003$ and $.0045$ individually. The global row sums are allowed up to $.030$ and $.043$ at the two endpoints. A first 7,200-variable program reached its time limit with zero new steps. A solve using all 7,288 physical constraint rows and 1,220–1,248 measured physical columns per iteration accepted seven further physical updates. At 121 times and 3,018 physical points the complete fixed-tensor peak fell from $.40686431$ to $.40444284$. The largest focal or ball ratio was $.99956195$. [Full physical solve with individually enclosed material witnesses](../scripts/r940_release_wider_initial_and_terminal_torus_fields_under_directed_local_control_bounds_at_the_actual_motion_witnesses.py), run [48216252192](https://github.com/Rogerhu12/math-research-public/actions/runs/48216252192), job 148004726243, artifact 16244235241, SHA-256 a91e243d16d25800b44b9d8a3c370e5dfcf56d6e42e6779da7fd919524228231.

A sharper estimate uses the actual local weights of the saved physical corrections. At each marked point the displacement length is bounded by the enclosed local sum above. Weighting their squares using the corresponding signed rigid-motion witness and taking the square root bounds the perturbation to that witness at each endpoint. At the two raw terminal labels $(0.1963495575221239,0.5684055118110236)$ and $(0.7184734513274337,0.025098425196850394)$, taken as the stored binary coordinates, the parent chord exceeds $2.83068697615$. Directed evaluation includes both inverse shears, all comparison coordinates, the original physical patches and the final normal repair. For either new field, subtracting the local displacement bounds at these two feet gives a lower bound for its terminal diameter. Since the entire initial image stays in the original convex hull, this gives the absolute unmarked bound $\tfrac12(\mathrm{chord}_{\rm lower}-2.634864521179)$ for that field.

| Actual moving torus | Positive-sign material bound | Negative-sign material bound | Absolute unmarked bound |
|---|---:|---:|---:|
| Seven original secant steps | $>.30207139D_0$ | $>.46541549D_0$ | $>.09573529$ |
| Seven further wider steps | $>.30212738D_0$ | $>.46558014D_0$ | $>.09579840$ |

Both signs use the same final time. The ratio in each row refers to its own initial diameter. [Enclosed endpoint chord and signed witness losses](../scripts/r940_enclose_the_two_actual_terminal_chord_points_and_weighted_rigid_motion_losses_for_both_released_endpoint_tori.py), run [48216950001](https://github.com/Rogerhu12/math-research-public/actions/runs/48216950001), job 148007092912, artifact 16243896325, SHA-256 b4763273c855aa17aeed8553c7474b85259679347caeb6ae56b8f019d4e70fe9.

## A material change that retains both witnesses

After composing with the preceding positive material clock, the additional change is $z\mapsto z+\sum_i c_i(t)(1-|z-a_i|^2/h_i^2)_+^4$ in the periodic chart. All radii are below $.14$. The endpoint coefficients vanish for every support that could contain any of the 17 true registered comparison labels. The initial and terminal positions of these particular material points therefore stay fixed under the new registration. For each scalar kernel, $\sup|\nabla b_i|\le 2/h_i$. The spatial perturbation has global Euclidean Lipschitz constant bounded by $\sum_i 2\|c_i(t)\|_1/h_i$. Positive smoothstep interpolation between neighboring time knots and exact rational coefficient arithmetic give an all-time bound of
$$
\frac{173771299874017654873860915200}{1033672723040503804498404873471}<.169 .
$$
Each lift is an orientation-preserving global $C^2$ diffeomorphism. Every world image and both preceding signed lower bounds are preserved. The four accepted material corrections reduce the sampled full metric peak to $.40437480$ on the actual wider physical field. [Complete chart and its differential](../scripts/r940_improve_the_full_registered_metric_on_the_wider_two_ended_torus_with_globally_invertible_material_maps_protecting_its_actual_witnesses.py), run [48216788723](https://github.com/Rogerhu12/math-research-public/actions/runs/48216788723), job 148006551235, artifact 16244077179, SHA-256 51bcb921c30ac4f5c837697f51a4bd32a223ac81599e8dff7cbcc8aed489d35b.

# One embedded comparison metric for every time of the changed torus

The comparison metric can be realized by one certified embedded torus with exactly the area used for every physical time. Its stored material map is independent of time. For the current physical field nine changes of the comparison map reduced the independent maximum relative spectral error from $1.16305696$ to $0.69196296$. The value still exceeds the required tolerance.

## Physical world and freely fitted comparison tensors

The starting world in the first test is the [complete equal-area $16/256$ update](R940-changing_the_initial_world_surface_restores_the_entire_324_interval_tail_of_the_exactly_equal_area_torus.md). The second world is its later curvature-controlled and transported descendant. On each world independently, 92 actual times at 525 material sites determined a full two-dimensional positive tensor at each site. Its Cholesky factor in the genuine starting-surface frame was represented by periodic quintic splines in $(\log L_{11},L_{21},\log L_{22})$, with $21\times25\times3$ dyadic controls. Every such tensor is positive at every material point. Its two eigenvalues relative to the actual physical tangents were recomputed at independent times and material points.

For the certified physical world this change of the comparison tensor reduced the sampled maximum relative error from $0.67300459$ to $0.65236497$. For the transported descendant it reduced it from $0.66487640$ to $0.65308999$. The numerical lower estimates for arbitrary targets at the measured sites were $0.60292756$ and $0.60394421$, respectively. They refer to the retained registrations and are floating-point estimates.

If $H=LL^T$ is a fixed target and $T$ consists of the two true tangent rows at one site, put $U=L^{-1}T$ and diagonalize $UU^T=V\operatorname{diag}(\lambda_i)V^T$. Clipping the eigenvalues into $[1-e,1+e]$ gives the candidate rows
$$
T'=L V\operatorname{diag}\!\left(\sqrt{\frac{\operatorname{clip}(\lambda_i,1-e,1+e)}{\lambda_i}}\right)V^TU .
$$
These rows were pulled through the actual material map and periodic quintic derivative symbols to obtain whole three-dimensional world positions. On the descendant, the accepted step gave sampled spectrum $[0.39306793,1.64878033]$ and sampled focal and chord ratios below $0.99456653,0.98930160$. Its actual initial-diameter upper bound is $10716147/4194304$. At the same endpoint the marked lower bounds exceed $0.35444544D_0$ and $0.42923504D_0$, and the absolute image-motion lower bound exceeds $0.24268849$. Stronger clipped directions decreased the tensor error further but crossed the finite curvature threshold. The geometry certificate of the $16/256$ world applies to that original world.

[Run 48353378312](https://github.com/Rogerhu12/math-research-public/actions/runs/48353378312), job 148479780593, [source](../scripts/r940_fit_one_full_positive_log_cholesky_target_on_each_released_movie_and_integrate_its_clipped_periodic_material_rows.py), trigger `e50629c3da6598f28b40d4dc2451dbc9e4983c48`, artifact 16308004246, 21807554 bytes, SHA-256 `a35414561793a2c42f1d8938cb2f10503fe24def36c5367535e58c21f0c3a48a`.

## Embedded target and a single scale

Write $F_\tau$ for a raw spatial map of the certified $16/256$ family, including its original material shear and translation, and $A_\tau$ for its raw area. Fix $A_*$ equal to the initial area of that certified family. For a single material diffeomorphism $\Theta$ take
$$
g_*=\frac{A_*}{A_\tau}\,\Theta^*(dF_\tau^T dF_\tau).
$$
This is the first fundamental form of the actual embedded section $\sqrt{A_*/A_\tau}\,F_\tau\circ\Theta$. It has area $A_*$, and its physical image has the certified reach of that family. The same single area fixes the physical maps of any candidate with new raw positions $P_t$, including its initial one, by $X_t=\sqrt{A_*/A(P_t)}P_t$. Thus $g_*$, its units, its entire material registration, and its area can all be held fixed when the new initial shape changes.

Each extra shear acts on one coordinate and uses a periodic quintic scalar. For $n$ controls in the active direction its derivative has the lower bound $1+n\min_i(c_{i+1}-c_i)$. The implemented positive lower bounds are checked after each dyadic rounding. All compositions are global degree-one diffeomorphisms. The infinitesimal pullback in direction $v$ is $v^i\partial_i H+(Dv)H+H(Dv)^T$ in the row-Jacobian convention. Independent central differences gave relative error below $1.33\times10^{-9}$ for each of the three tested section charts.

For the best section, at stored time $0.7213541666666667$, nine accepted pairs of shear controls changed the held spectrum from $[0.40647942,2.16305696]$ to $[0.40016582,1.69196296]$. The other retained sections at times $0.38541666666666663$ and $0.8325892857142857$ gave held errors $0.69565799$ and $0.70367929$ after their own material-map fits. All three are independently realizable metrics. The best one is now a fixed spatial field for subsequent physical changes.

The relative eigenvalues used for these comparisons are invariant under a common global change of units. If a previous endpoint proof used $A(P_0)$ as its common physical area, multiply its absolute image-motion lower bound by $\sqrt{A_*/A(P_0)}$ and its diameter upper bound by the same factor. The two marked motions divided by the initial diameter and the reach threshold expressed as a fraction of that diameter are unchanged. The shared area and the common metric themselves are fixed by the formula above.

[Run 48354521250](https://github.com/Rogerhu12/math-research-public/actions/runs/48354521250), job 148483904570, [source](../scripts/r940_select_an_actual_certified_equal_area_torus_section_as_the_entire_comparison_metric_and_fit_a_single_positive_material_chart_of_that_section.py) blob `ed7686806b96871506d2ca19412bebfb6347dc41`, trigger `fe324ba1a94b04fd13f7028f4b68daf8a7e06284`; artifact 16309951168, 8494 bytes, SHA-256 `682d217365fd3a77afa58f5d762ea18141eb85451993809e7c39f60403473341`.

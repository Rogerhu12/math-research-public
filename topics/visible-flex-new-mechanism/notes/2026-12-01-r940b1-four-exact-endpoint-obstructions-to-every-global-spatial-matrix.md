# Four returned B1 endpoint surfaces require a non-affine change of physical tangents on the original metric

## Exact values at seven material directions

The [completed public calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/46756086995) found a strictly positive obstruction on **each endpoint separately**. Let the physical endpoint be $X$ and let $g$ be the original frozen B11 metric. For a given $3\times3$ real matrix $A$, measure the error on a $g$-unit material ray $v$ by $\left||A\,dX(v)|^2-1\right|$. The table gives certified lower bounds on its maximum over seven actual rays. They hold for **every** $A$, including singular matrices and either determinant sign. Each body and time can choose its own $A$.

| Returned physical body | Endpoint | Rigorous radial Gram-error lower bound |
| --- | --- | --- |
| `b0_material_control_samples` | initial | $96699356135367/100000000000000$ |
| `b0_material_control_samples` | terminal | $12052051537959/12500000000000$ |
| `b1_direct_fit_both_endpoint_shapes_1.0` | initial | $98285530799063/100000000000000$ |
| `b1_direct_fit_both_endpoint_shapes_1.0` | terminal | $89420599192941/100000000000000$ |

Consequently even independent endpoint affine choices in a smooth time-dependent spatial matrix path fail the $10^{-6}$ registered metric target on both bodies. Translations drop out. These are statements about the four recorded endpoint positions on $g$. Other physical endpoint fields remain available.

Every selected ray is radial in the original upper-disk chart at $.305<r<1.13$, where its $g$-length is exactly one. The script evaluates the two returned real endpoint maps using rational spatial controls at rational points of the unit material sphere. For seven such tangent vectors $s_i=dX(v_i)$, signed six-by-six minors give coefficients $a_i$ satisfying $\sum_i a_i s_i s_i^T=0$. The common conversion factor between spherical angle and material radius cancels. Thus $|\sum a_i|/\sum|a_i|$ bounds the error for every common positive metric $A^TA$, even for any symmetric matrix in its place. Exact integer arithmetic encloses the minors used for the table. Floating optimization selected labels. The archived witness for each row includes its seven rational labels, signed integer minors, bit precision and coordinatewise determinant error bounds.

## A quantitative physical change is necessary

Normalize each true seven-direction relation by $\sum_i |a_i|=1$. Suppose a new physical endpoint $Z$, on exactly these registered material labels, satisfies $\left||dZ(v_i)|^2-1\right|\le\eta$ at its seven rays. For any $A$ let $e_i=|dZ(v_i)-A\,dX(v_i)|$ and $E^2=\sum_i|a_i|e_i^2$. Writing $\rho$ for the tabulated lower bound, the cofactor cancellation, the elementary squared-norm expansion about $dZ(v_i)$ and Cauchy–Schwarz give
$$
 \rho\le\left|\sum_i a_i\right|
 \le\eta+2\sqrt{1+\eta}\,E+E^2,\qquad
 E\ge\sqrt{1+\rho}-\sqrt{1+\eta}.
$$
This also bounds the largest of the seven physical directional changes. It applies separately to each of the four rows with $\eta=10^{-6}$. It measures a material derivative of the physical correction, with arbitrary affine motion already allowed. It gives no lower bound on uniform point displacement, whole-image separation or reach.

The [two-end construction](2026-12-01-r940b1-two-absolute-physical-endpoints-and-the-certified-wide-image-on-the-original-metric.md) certified both large material displacement and an independent whole-image difference for the direct-fit body. This new run changed no coordinates. The constructive [open-disk result](../results/R940B-exact-original-metric-disks-on-the-wide-returned-sphere-with-complete-endpoint-budgets.md) allows a genuinely non-affine continuation that keeps those endpoint margins and restores the original metric on positive-area regions around a finite set of rays. Its transition collars and the remaining labels require their own checks.

## Public accounting

Run `46756086995`, job `143031886670`, main commit `fa00e28042a42d8fcbea16ab8bed5abc30c0cad6`. Official artifact `15543718862`, 4,870 bytes, SHA-256 `25cf0b8105ef078c9a16988ecb4a089136567d8a2bcda1d79f8273b7b662c3ce`. New exclusive scientific time was `20187099470 ns`. The earlier two-body physical run `46739532659` supplied the actual coefficients in official artifact `15541932464`, 387,437 bytes, SHA-256 `02b4cce381c0afd834e2130f9468369df3d810930bf62f995ee41756ecbe89b4`. Its separately recorded exclusive scientific time was `3237758771524 ns`.

[Exact seven-direction evaluator](../scripts/r940b_exact_seven_radial_tangents_on_the_flat_upper_annulus_of_the_two_returned_endpoint_bodies.py)

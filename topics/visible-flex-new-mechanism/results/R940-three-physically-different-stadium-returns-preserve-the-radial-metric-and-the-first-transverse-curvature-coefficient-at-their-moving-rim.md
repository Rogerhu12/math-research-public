# Three physical stadium returns with the prescribed radial metric and a freely moving receiving circle

The reference is the complete initial strong stadium with $d=.18$ and the return clock on $W=.30\le y\le1.34$. The new annuli retain the true moving hard 2-jet at $.025,.10,.95$. Each annulus changes its physical horizontal trajectory and solves for its vertical height. The upper boundary can change both height and normal. The calculation covers the entire return annulus. Its upper edge is available for a high cap with the same metric.

| Time | Largest relative Gram error on original geometric return | On the new annulus | Maximum absolute curvature | Receiving edge height |
|---:|---:|---:|---:|---|
| $.025$ | .004737669 | .000520916 | .999999999 | [1.33996856, 1.34029584] |
| $.10$ | .018199298 | .001937467 | .999999997 | [1.33979934, 1.34170041] |
| $.95$ | .094103780 | .008432399 | 1.041383550 | [1.33095590, 1.35119871] |

All three new radial entries differ from their prescribed values by less than $4.45\times10^{-16}$ on the held nodes. The largest difference across the six independent hard boundary traces is $4.11\times10^{-15}$. The mixed entry accounts for most of the remaining error at the terminal time. Its normalized magnitude is .008210180, compared with .000734267 in the angular entry. These results improve the return while leaving a substantial gap to one part per million.

## Shape, height and edge curvature

Use the true negatively curved hard developing map $X_\tau(s,v)$ with the prescribed angular shift. For a scalar clock $j=j(s,y)$, take its horizontal projection at $(s+\eta,j)$, with an optional smooth physical yaw field, to obtain $C(s,y)$. Set
$$
Y=(C_x,H,C_z),\qquad H_y=\sqrt{(g_0)_{yy}-|C_y|^2}.
$$
Integrate from the actual hard height at $W$. The positive radicand was checked throughout each computation. The source differentiates the horizontal coordinates by the complete chain rule, differentiates the positive speed in both material coordinates and integrates with a common angular origin. The entire moving edge at $1.34$ is retained with its true first and second derivatives.

The starting clock has the expansion $j=y-c_\tau(s)(y-W)^4+O((y-W)^5)$. Let $V=X_v$, let $N$ be the inward hard normal, and write $k=II(E,E)$ in the unit angular direction. Set $c_0=1/(2W\delta^2)$. If the additional vertical displacement relative to $X_\tau(s+\eta,j)$ has coefficient $b_\tau(s)(y-W)^4$, the prescribed radial metric gives $b_\tau V_y^\tau=c_\tau-c_0(1-V_y^0)$. The rim curvature coefficient agrees with that of the initial surface when $b_\tau k_\tau N_y^\tau=c_0 k_0N_y^0$. Thus the chosen starting coefficient is
$$
c_\tau=c_0\left(1-V_y^0+V_y^\tau\frac{k_0N_y^0}{k_\tau N_y^\tau}\right).
$$
The denominator is measured on the true hard edge. At $.95$ the resulting coefficients across the circle range from 856.61 to 1255.70, with $c_0=1041.666\ldots$. All subsequent spatial controls vanish to fifth order at entry. Satisfying the curvature coefficient removes the specific edge mismatch established for the original spatial return.

## Checks and data

The reference upper field is artifact 16005963481, with 3,072 original angular sites and the saved physical stations on all five clock pieces. The present solver uses separate 192- and 384-angle layouts and the corresponding doubled radial samples. All angular and mixed quantities in the table are evaluated from the changed Cartesian shape on the latter layout. The two near-time candidates each accepted one additional update. The last candidate accepted three. Its finite minimum support exceeds 1.42393. Continuous embedding, a uniform tubular radius and fixed-metric closure to the high cap remain open for these new spatial maps.

The original geometric return column comes from the five-component frame calculation in run `47699714028`. The actual native and registered upper-cap metric samples from that run also failed at all three times. Positive angular and radial clock derivatives and agreement with the common Cartesian pole were verified there. The cap error maxima changed substantially between the two layouts, so those values do not give a converged supremum. Independently, the intrinsic curvature test rules out all-time exact registration of that original natural return.

Run `47701399345` used source `a1a166e4513ed595a460af56a94fbf8181687b06`, blob `f1db561798d256d695ebeb610170b0cd152c425a`, and trigger `9419952fdd0d71d7810bbf32cfbcadb55b5cf699`. Each artifact contains the actual Cartesian 2-jets at all held sites, world normals, changing curvature coefficients, physical coefficients and residuals.

| Time | Job | Artifact | Bytes | SHA-256 |
|---:|---:|---:|---:|---|
| $.025$ | 146246049898 | 16009740921 | 33,400,396 | `64074ce1bf29530f0eb55eda70efda513814bdda3b3b41890a298e82c74a8a10` |
| $.10$ | 146246049629 | 16008493769 | 33,659,448 | `f50c91b2e0deb15decdc7295df11cce63156ff027ca9f303e1ec263faf7886f6` |
| $.95$ | 146246049913 | 16009552109 | 71,256,453 | `6e02645287100990c5ef17ba5c7efe2e986131f3c4e68d232283fc8348c994f0` |

[Physical shape and height source](../scripts/r940_preserve_the_true_radial_metric_and_the_first_transverse_gaussian_curvature_change_by_moving_the_actual_stadium_return_and_its_receiver.py) · [Edge curvature and finite receiving-height tests](R940-the-first-intrinsic-curvature-change-at-the-moving-stadium-rim-rules-out-every-material-registration-of-the-natural-return.md) · [Meridian registration and original geometric metric](../scripts/r940_register_the_complete_oblique_cut_stadium_caps_by_physical_meridian_arclength_and_the_shared_cartesian_pole.py)

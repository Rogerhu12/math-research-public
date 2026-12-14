# R4495. Three obstructing poses on the short native interval starting at 29/48

Use the fixed R3526 reference, with its extra initial field of artifact 16698317823. Set $a,b$ to the binary64 values $29/48,.622$. The following physical positions already exceed $.01$ ppb at single material labels. Hence no choice of interpolation between them, preserving these positions as whole surfaces with these labels, meets the target. This conclusion applies separately to each indicated position. It imposes no restriction on replacing the interior positions.

| Node | $x$ | $q$ | Price above (ppb) |
|---|---:|---:|---:|
| 6 | 1.52733500638966 | 1.4904726082809578 | .01112956481469655 |
| 7 | 1.52733500638966 | 1.4870354171938793 | .01100588982224683 |
| inserted | .043806675881208325 | .6861698939045776 | .01040488181761323 |

Material arguments and the inserted clock $u=.4512274194959679$ are binary64. For the first two rows take $u$ from the stored degree-16 nodes at indices 6 and 7. Use $t=(1-u)a+ub$. Retain the native position at $t$, including both spectral corrections with their stored time nodes and endpoint-halved alternating barycentric weights. Add the affine interpolation of the two endpoint displacements from those native positions. As in the [left endpoint test](https://github.com/Rogerhu12/math-research-public/actions/runs/49193568098), keep the left 92-mode solution and the additional 92-mode correction separate and multiply the added 112-mode field by the exact $10^{-11}$. The right endpoint includes its 603-interval field of artifact 16701930606.

Add the following zero-end position interpolants using the binary64 nodes and alternating endpoint-halved barycentric weights of the indicated degrees. Use the nodes listed in the report for each degree independently. The entries are exact binary64 data.

| Artifact | Angular count | Degree | Row array |
|---|---:|---:|---|
| 16672406870 | 83 | 8 | C at id 34 |
| 16694924080 | 92 | 16 | correction at (0,2) |
| 16711783261 | 92 | 4 | correction at 1 |
| 16713797641 | 112 | 8 | correction at 0 |
| 16720727302 | 112 | 16 | correction at 1 |

Only at the inserted clock add the final 112-mode correction from 16738380421. This fixes the complete positions independently of how the [material-frame experiment](https://github.com/Rogerhu12/math-research-public/actions/runs/49298697686) extends corrections in time. Its floating point recovery test is not used in the inequalities.

**Directed evaluation.** Use the `stored-barycentric` rows in [49350212030](https://github.com/Rogerhu12/math-research-public/actions/runs/49350212030). The native time weights are normalized degree-25 Bernstein terms on the active slab. Evaluate the shoulder quintic Hermite value and derivative and the corrected Chebyshev value and derivative by recurrence. The angular derivative differentiates every sine and cosine before summation. For each quintic spline take the six active controls and contract against the degree-zero and degree-one coefficients of their basis expansions in the increment about $x$. Use the actual open knots with their recorded internal multiplicities. At the first two rows impose the usual even and odd constraints, including the odd row-one factor $x_1/(x_1+x_2)$. No last-three seam control is needed here. Contract the static endpoint fields by the same not-a-knot cubic weights as at the endpoints. The barycentric quotients are evaluated by multiplying through all nodal differences before forming the ratio, so an evaluation at a node needs no division by its distance to that node.

For the resulting two-by-three derivatives $J,J_0$ use $G=J_0J_0^t$, $A=JJ^t-G$ and $m=\operatorname{tr}(G^{-1}A)/2$. The price at the point is
$$
 10^9\left(|m|+\sqrt{m^2-\det A/\det G}\right).
$$
The 640-bit evaluations include positive definiteness of $G$ and all roundoff. The `stored-barycentric-rounded-left-input` rows instead use the rounded left 92-mode sum and rounded scaled 112-mode input of the exploratory script. The `cosine` and `exact-dyadic-polynomial` rows change the interpolation models. These three checks are separate from the proof.

SHA-256 of the archived report ZIP, artifact 16790881056

    b0f52739a6bd0b17aba885476a9962b3873ec5f88c371955bc3c6b542fb097b8

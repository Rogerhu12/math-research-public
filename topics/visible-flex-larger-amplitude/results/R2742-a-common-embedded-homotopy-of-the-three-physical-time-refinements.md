# R2742. An embedded homotopy of all three physical time refinements

**Identical endpoints and all 27 old poses.** Let $Y_8,Y_{16},Y_R$ be the three closed-sphere paths of R2726, defined on the entire original time interval. Let $\alpha_i(t)$ be continuous nonnegative weights with sum one, independent of the material point. Then the physical path
$$
 X(t)=\alpha_1(t)Y_8(t)+\alpha_2(t)Y_{16}(t)+\alpha_3(t)Y_R(t)
$$
consists of embeddings and is continuous into spatial $C^2$. It has $D_0<3.306938$, material displacement above $.66289$, image change above $.06459$ and the R2694 reduction of reach to focal radius when truncated at $.3308$. All these conclusions are uniform even when the weights depend continuously on additional parameters. In particular this is an embedded homotopy through motions agreeing at **every** R2566 first-grid knot. The same statement for arbitrary pointwise material weights would need extra derivative terms.

**Missing physical controls.** Only the two degree-eight pieces replaced by R2642 were outside the prior estimates. Apply the R2694 control-ball method to the seven actual interior vectors of each, including the positive polar Greville division. Upper bounds in units of $10^{-6}$ are

Interval|Shoulder|$x$|$q$|Disk|$r$|$q/r$
---:|---:|---:|---:|---:|---:|---:
8|20.59|80.84|552.86|.827|3.762|1.078
13|18.15|74.14|457.54|.995|5.022|1.425

The absolute sum of the cosine cardinal coefficients at degree eight is at most $4$ by R2694. Four times each entry is less than $\sqrt{32}$ times the corresponding entry of row 4 there. Thus these two additional fields satisfy the original position and differential bounds. The rational pieces satisfy the same budgets by R2702. More explicitly, the interior field alone has position norm below $.000125$, regular shoulder derivative norm below $.00328$ and regular disk derivative norm below $.000028$ by the two sets of estimates and R2702 phase extension. These bounds pass to the displayed convex combination by linearity. Add back the common secant, and use the R2694 proof with the bounds $.00038,.0077,.0083$. The endpoint and interface claims follow from the vanishing interior terms at every endpoint. No bound on time derivatives of the weights enters the argument.

**Metric caveat.** For any $g$-unit material vector let $u_i=dY_i(v)$ in the indicated order. The signed error of the mixture is exactly
$$
 |dX(v)|^2-1=\sum_i\alpha_i(|u_i|^2-1)-\sum_{i<j}\alpha_i\alpha_j|u_i-u_j|^2.
$$
This identity can test extra continuous time weights without any geometric join cost. The nonpositive variance term can increase the *absolute* discrepancy. R2726 and R2730 describe the specified three paths themselves.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/45ac24742a57d6c868c3d7b6b5d6a069e652dd7d/.github/workflows/larger-6b811939-complete-the-physical-time-comparison-by-bounding-the-two-earlier-splines.yml) · [Public run 48970675033](https://github.com/Rogerhu12/math-research-public/actions/runs/48970675033), parts 0 and 1. Records give interval, degree and the two triples of maxima, followed by SHA-256 of coupled-report.json in part order. The pinned degree-eight inputs are those of R2586, including both replaced intervals.

```
8 8 [[2.0583646503556618e-05, 8.083001251790143e-05, 0.0005528535604997819], [8.264188210541643e-07, 3.7618305448890542e-06, 1.0777710898821233e-06]]
13 8 [[1.8146293410425315e-05, 7.413896181072762e-05, 0.0004575392262053], [9.94934773838719e-07, 5.0212660555189245e-06, 1.4245874799375506e-06]]
f7807b7c8b64fb482c5c5715ec5bd8889e4c2c317eda5e88b5bd75a4ad545e78
da48c662c02fb8ce1b7808420daeeaa915520abb91b5268e3f93078eb9d77369
```

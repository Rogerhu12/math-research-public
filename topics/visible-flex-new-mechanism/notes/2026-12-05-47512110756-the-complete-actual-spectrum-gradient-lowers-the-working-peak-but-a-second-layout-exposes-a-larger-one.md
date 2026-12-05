# Direct differentiation of the actual fixed spectrum lowers the working peak, but the second complete layout exposes a larger peak

Run [47512110756](https://github.com/Rogerhu12/math-research-public/actions/runs/47512110756), job **145649553657**, used the same physical family **47509175263** and the same actual native middle tensor as 47511104283. It restored all complete source fields, 67 reference queries and the eight already solved coordinate equations. No old coordinate equation, physical direction or quadratic was repeated.

The reference definition remains **c6fda4eee44eca1653e7bcdda439d109634051aad842eec2e7dae159f6e98ada**. All physical images and both specified material poles are unchanged. The compact charts retain literal identity on both hard polar open sets.

## The actual spectrum and its derivative

At a fixed original point let \(I\) be the actual source tensor, \(J=D\chi\), \(G=I_{1/2}(\chi)\), and \(P=J^TGJ\). The common-coordinate actual metric is \(J^{-T}IJ^{-1}\). Its generalized eigenvalues against \(G\) are exactly \(1/\nu_i\), where \(\nu_i\) are the eigenvalues of \(I^{-1}P\).

The numerical objective is the smooth maximum over the two signs of every actual error \(1/\nu_i-1\), with inverse temperature 256. If \(I=LL^T\) and \(V\) diagonalizes \(L^{-1}PL^{-T}\), its tensor derivative has the form
\[
 W=L^{-T}V\,\operatorname{diag}\!\left(
 -\frac{w_i^+-w_i^-}{\nu_i^2}\right)V^TL^{-1},
\]
where the signed exponential weights are normalized over all retained objective points and times. The coefficient derivative includes
\[
 \delta P=\delta J^TGJ+J^TG\delta J+J^T(DG[\delta\chi])J.
\]
Thus the \(J\) derivative is \(2GJW\), and the position derivative in target direction \(e\) is
\((JWJ^T):\partial_eG\).
Both derivatives of the actual target are formed from its saved or newly queried physical six jets. This uses the existing complete target-gradient calculus; it does not replace \(G(\chi)\) by its value at the original point.

One new centered directional check of this new objective, with step **2e-6**, gave finite difference **-.024185006081145488** and analytic derivative **-.024185006071171602**, relative error **4.1239957793403027e-10**. No old coordinate-response check was rerun.

## Optimization, finite read and independent failure

Eight nonanchor time-node coefficient pairs were optimized in the same 99 scalar-function space. The exact middle coefficient stays zero, and the same nine-node cubic time interpolant defines the entire movie. Only the eight nonanchor time nodes on the first working spatial layout were optimization inputs.

The optimizer completed **32 iterations and 35 objective evaluations**, then stopped at the registered iteration limit. Its success flag is false; there is no claim of numerical convergence. Including the two new derivative-check points, **37 distinct objective states** were retained. The chosen controls are evaluation **31**, the lowest actual training maximum among the new iterates, rather than necessarily the final smooth-objective iterate.

| Amplitude of the chosen controls | Maximum actual error over all 17 working times |
|---:|---:|
| 0, retained baseline | .11341718456229466 |
| 1 | .10721107706990662 |
| .5 | .10884280369343835 |
| .25 | .11021233320229751 |
| .125 | .11147240242919243 |

The full amplitude passes the whole-time chart certificate. Its determinant lower numerator is **326204644562128159379396459529249168597**, over denominator **340282366920938463463374607431768211456**, hence strictly greater than **.9586292922369346**, over **23,040** boxes. Its minimum sampled determinant on the working field is .9729825897464514.

However, the second **19-time, 7,259-point** complete field gives maximum error **.1297919222561439**, worse than its retained native value **.1138003807698218**. It therefore does not establish improvement of both complete layouts. The saved selected coefficients are a working-field selection with this failed independent read explicitly attached; they must not be treated as a globally improved state. Physical geometry is unchanged, so the failure concerns the metric registration, not a newly moved surface.

## Retained area information

The already paid quadrature tensors also give complete area estimates, adding the common exact round-cap area. Initial, middle and terminal estimates are **89.14238063100545**, **89.23370286435419**, and **89.12971292707257**. Relative to the same actual middle, the initial and terminal deficits are approximately **.00102340518** and **.00116536616**. These numbers reuse the original source quadrature and are **not directed enclosures**. They are not used as a rigorous exclusion. Exact isometry would require equal total areas, so physical corrections remain relevant even if a better coordinate map reduces the larger tensor peak.

## Costs and complete addresses

New source six-jet evaluations: **0**. New forward coordinate solves: **0**. Restored source fields read: **36**; restored old reference queries: **67**. New actual-reference six-jet queries: **363**, totaling **2,234,817 points**, plus **20 exact cache hits**. The outgoing archive has **430 distinct reference query files**. It contains every actual target six jet, coefficient iterate and gradient, the paired complete Gram fields, both layouts and exact chart controls.

Scientific wall time **101,369,305,342 ns**; outer wall time including import **102,588,711,145 ns**. Summary **121,434 bytes**, SHA-256 **c070c79a56601d67d08c8f4773264a6f9cd7081c450b3e19d54397b57f543305**. Artifact **15928884776**, **569,960,140 bytes**, archive SHA-256 **096b5da2155b33446021d35973c2f11c2294baa0b1db63a523f5f29a098efcc4**.

Source blob **7b0cd78a0893de2be5903cc0c0c1fea8eb5c6296**, trigger **0c65e89eb0e68683945a0a253eabc9f28ee5a868**, config SHA-256 **52220f3c66cdaaa8373dc8c6694f2b04394c9286e6d11e70191ad88e1fba08e5**. [Registration](../computations/registered-direct-actual-spectrum-material-optimization-at-the-unchanged-six-layout-reference-20261205.json).

Continuation promotes every point and every retained time of both fields to the objective. Their derivatives with respect to the nine shared time nodes use the exact same cubic interpolation weights. It retains the failed candidate, all 430 reference queries and all old source fields, and takes a new complete independent field after the new optimization. The old 32-step objective, old coordinate equations and directional check are not repeated.

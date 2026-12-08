# The first full-sphere pressure step in one meromorphic material chart

The 26th and 27th retained physical surfaces were compared in the same smooth material register. World displacement reaches .009604. The two material sphere exports differ in the six row slots \(Q,Q_s,Q_v,Q_{ss},Q_{sv},Q_{vv}\) by at most \(4.45\,10^{-16},3.34\,10^{-16},4.27\,10^{-14},1.17\,10^{-10},4.66\,10^{-10},2.99\,10^{-8}\). The regular pole discrepancies are zero in slots 0, 1, 2 and 4, and below \(7\,10^{-18}\) in slots 3 and 5. The calculation uses the 26th material map for both physical states. The retained baseline Beltrami samples are exactly reproduced by its physical metric. The largest material-node moduli of the two fields are .121691251 and .128099457. Their maximum change is .022250535.

Only the change in the normalized whole-plane correction was solved. The old degree-18 coefficients were read from the original archive. If \(\delta\mu=\mu_1-\mu_0\), then
\[
 (I-\mu_1\mathcal B)\delta\nu=\delta\mu(1+\mathcal B\nu_0).
\]
The finite operator has norm .10445246 and the linear algebra residual is \(5.46\,10^{-19}\). On an independent \(96\times384\) quadrature on each of the two exact disks, the baseline, increment and final residual norms are .01527504, .00210986 and .01568919. Using these numbers *as if they were upper bounds on continuous integrals* would give .00286367 as an error in the correction increment versus .03538567 by adding two separate errors. Continuous enclosure of the coefficient and its residuals is still required. [Actual shape pair and native run](https://github.com/Rogerhu12/math-research-public/actions/runs/47959995060) · [Full-plane contraction and coefficient conventions](../results/R940-the-new-smooth-two-disk-register-admits-a-full-plane-contraction-and-a-certified-physical-area-moment-error-budget.md)

Each of the 1,081,856 original material faces is evaluated with a symmetric seven-point rule. The normalized Möbius transform acts inside each spherical face. One physical area rule uses each triangle's actual world area. The second uses the physical-to-spherical area ratio from its three true material first jets, interpolated on that face and multiplied by the actual radial spherical projection Jacobian. Both physical states use the same material points.

| Physical area rule | 26th area | 27th area | 26th order-six objective | 27th order-six objective | Change |
|---|---:|---:|---:|---:|---:|
| World triangles | 189.48754339 | 189.93055998 | .6218449514 | .5995542398 | −.0222907116 |
| Physical differential on projected spherical faces | 188.85748183 | 189.30705156 | .6305562881 | .6076605726 | −.0228957155 |

The two independent area choices agree on the sign of the change. The normalized anchor differences have magnitudes .17937044 and .17920111. The fourth-physical-anchor checks have discrepancies below \(8.3\,10^{-14}\). These prices give numerical information about complete surfaces. Neither area rule has a certified continuous quadrature error yet. A continuous moment bound and the attainment of a radial density remain open.

The largest chord identified in the previous extraction joins two genuine rows of the side. The original component lengths are 131 for the wall, 808 for the side and 118 for the top. Rows 157 to 160 of the closed material map correspond to side indices 768, 767, 766, 765 and to heights 3.4352098768185995, 3.4327437942972314, 3.4302777117758634 and 3.4302773367758634. The first two differences have magnitude .00246608252137 and the third has magnitude .000000375. The long edge crosses the ordinary side step adjacent to the denser band. [Original edge and its two material indices](2026-12-08-the-complete-26-step-sphere-has-a-bounded-sampled-two-disk-field-and-a-long-soft-material-edge.md)

The unique trigger is `6a994949146b1a4e49820d947a20d3f89edce21d`. Job 147119592387 of run 47959995060 returned the two complex coefficient arrays, the two-by-two moment table, the corrected anchors and the separate residuals in artifact 16122462373, 72,323 bytes, SHA-256 `a93d46d9c5af0bcc3447e155e3cc73b520c69268bbdd2de8e0da3cb01a0a0588`. [Configuration with verified input archives](../computations/20261208-price-the-first-real-global-pressure-state-through-a-correlated-plane-correction-on-the-original-material-faces.json)

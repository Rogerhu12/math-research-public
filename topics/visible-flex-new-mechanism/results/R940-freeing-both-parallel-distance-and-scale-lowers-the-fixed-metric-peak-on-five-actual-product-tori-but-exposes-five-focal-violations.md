# Two scalar controls lower the registered tensor peak and expose five focal violations

The input is the physical product torus whose positive similarity profile repaired the focal violation at time $2/3$. Its initial diameter satisfies $D_0<2.594368118$. Keep the same material chart, comparison tensor and entire time interval. On a true physical slice with position $F$, unit normal $n$, material tangent matrix $T$ and its normal derivative $N$, the candidate is $s(F+dn)$, with $s>0$. Its exact material Gram matrix is $s^2(T+dN)(T+dN)^T$. The initial controls are $d=0$, $s=1$. The terminal parallel distance vanishes, and its scale is free within the two signed motion bounds.

For each fixed $d$, intersect the reciprocal-scale window with the bounds from both curvature signs, measured normal chords and the terminal motion estimates. If the two extremal eigenvalues relative to the fixed tensor before scaling are $l,u$, the unconstrained optimal reciprocal scale is $\sqrt{(l+u)/2}$. Projecting it onto the positive feasible interval minimizes the maximum ordinary relative error at those stations. The interval search in $d$ uses a singular-value Lipschitz bound and reports its remaining gap. Five choices of offset range, fixed intermediate knots and geometric reserve give five distinct full physical control profiles on 114 time knots.

| Physical profile | Maximum deficit | Maximum excess | Largest normalized focal curvature |
|---|---:|---:|---:|
| Retained similarity profile | .33029274 | .37717146 | .99850038 |
| 1 | .33286966 | .34767979 | 1.01185184 |
| 2 | .33286966 | .35019398 | 1.01017552 |
| 3 | .33286966 | .35116984 | 1.01176909 |
| 4 | .33286966 | .34936023 | 1.00974690 |
| 5 | .33286966 | .34767979 | 1.01052270 |

The independent check used 443 times and 9,722 material sites. Each of the five changed profiles improves the maximum relative error on this grid. Every profile exceeds the working curvature threshold at an actual sampled site. The radius in that comparison is one tenth of the directed initial diameter upper bound. The exact initial diameter may give a smaller required radius. The violations in the table concern the stated working radius. None of the five candidates was accepted. The retained profile also passed the finite two-foot checks on 2,714 sites. Its two signed motion estimates exceed $.30347682D_0$ and $.57411367D_0$. Its unmarked motion exceeds $.17477025$ in physical length.

All five terminal estimates exceed $.30153067D_0$ and $.57164633D_0$ for the two rigid-motion signs and $.16943752$ for the unmarked motion. The measured maximum marked-period discrepancy is $.08964035$ for each. The maximum logarithmic area discrepancy rises from $.01099786$ to $.04591378$ for profile 4. Profile 4 supplies a changed world for localized focal repair while preserving a measured fixed-tensor improvement. Full-time thickness and a common metric to the requested tolerance remain open.

The saved integer control profiles and their phase knots are in the artifact of run 48596280413, at commit b1dddf615a061830488792ed8da254d5597ebe2d. Artifact 16432570922 has SHA-256 `27390b50ccce46cbc4efa0e61f4f8a350cd875109ef03a6f6835962a76b8a82b`. The predecessor is run 48587317996. The coefficient file distinguishes the retained profile, indexed zero, from the five changed trials.

# The free-endpoint whole family completes forty-eight updates without a common metric

The [free-endpoint formulation](2026-12-07-all-endpoint-positions-are-free-and-two-global-orthogonal-minima-retain-the-material-macro.md) was executed in original run **47803035570**, job **146573751160**, source blob **898a123855efa6f7bdfd87f1487d870a8ef6d283**, trigger **9cb63b593dce09bd98a1c37af9bb8d071c41fbd9**. It restored the actual previous 26-update field, retained the complete 65-time material isotopy and all 605 spatial basis functions, and removed all 48 scalar endpoint-position equations. The eight material labels remained fixed as labels. Two full orthogonal Procrustes minima were recomputed for every physical trial.

## Actual result

The original computation completed in **4333.068087105 seconds**, with **48 newly accepted physical updates**, **3340 actual Krylov iterations** and **16 held-point refinements**. The working set grew from 1625 to 1666 points. The final two points were added in outer step 63 at the end of the 64-step budget; no further physical update after that last addition is claimed. All 48 used directions had zero measured positive raw linear constraint violation.

| Quantity on the independent 65-by-5008 evaluation | Restored field | Final field |
|---|---:|---:|
| Current-mean relative Gram peak | 1.7772081454201794 | 1.8112544489929503 |
| Relative Gram RMS | .2758555069198358 | .2700462785169392 |
| Peak physical curvature | 2.309461957369666 | 2.309455096547539 |
| Initial inner-ball diameter diagnostic | 4.284319741011314 | 4.290368545100964 |
| Smaller orthogonal-branch macro minimum | 1.3050210018349788 | 1.2974529052943051 |

The final two branch minima were **1.7052573361528576** and **1.2974529052943051**. The maximum departure of an endpoint label from its old fixed world position was **.023558122797841793**, so the released variables actually moved. The final intermediate-label departure was **.07246417852101024**. The finite geometry and macro constraints passed on the 5008-point set. The degree of improvement in the objective was small, while the maximum metric residual increased.

The changed material/physical Jacobian and adjoint were audited: full metric relative finite-difference error **7.75732e−9**, geometry **7.33986e−9**, and the new macro centered finite-difference errors at most **9.87399e−11**. The selected Kabsch alignment was frozen only for its local derivative; every actual trial solved both global orthogonal component minima.

## Scope and continuation decision

The run ended at its registered outer budget. It does not prove stationary constrained optimality, absence of a better field, or absence of another complete family. It also has no continuous reach certificate. In particular the separate [whole-mesh evaluation](2026-12-07-whole-sphere-uniformization-separates-physical-shape-from-material-registration.md) found geometric violations in the **earlier restored** 26-update field outside the original 5008 points. Those numerical values are not automatically values for the new final field. Neither point sampling is promoted to a whole-surface certificate.

The complete common-metric error remains far above the required threshold. Repeating this same 65-time representation and optimization budget is retired. The actual final coefficients remain available. Current work changes the construction: one closed carrier with an intrinsic rotational metric and a genuine movable rigid seat, and other genuinely different hard/soft geometries.

## Retained artifact

Artifact **16056428624**, **71,991,335 bytes**, SHA256 **aae238ed9a7e3f4089631a9c7e639bba73dfd9ac8b5f065469bbe49495e9057f**. It contains `final-actual-free-endpoint-family.npz` and the actual accepted/rejected-step history, including all added point identifiers. No original material map, previous 4 independent-time steps, previous 26 dual-polished steps, or the 48 newly completed updates will be repeated.

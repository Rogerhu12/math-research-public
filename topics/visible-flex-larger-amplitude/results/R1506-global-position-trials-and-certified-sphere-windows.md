# R1506 — Global position trials and exact coverage of eight sphere-window dictionaries

Status: the whole-sphere basis construction is certified, and all original finite position-search budgets below have ended. No trial supplies the requested common-metric movie. The smallest independently sampled operator defect is.008841249461307422, on a NEW optimized input; this is not1ppm and not a rigorous minimum over all positions.

## Actual variables and error convention

Each trial changes three Cartesian position components on the entire material sphere. Its tangent and second-derivative entries are obtained by differentiating those actual scalar functions. They are not independently adjusted frame rows. The retained finite R1475 word has m=1.000350973194; it is distinct from the exact mean-curvature-root input and from R1501's two finite boost words. Later mirror and SPD trials below are different initial embeddings and metrics.

For the actual initial tensor g=I(F_0), whiten the two material tangents to obtain a,b. The reported G is the maximum, over the stated independent points and times, of
||[[a.a-1,a.b],[a.b,b.b-1]]||_op
=abs(e+h)/2+sqrt((e-h)^2/4+f^2).
All three entries enter. RMS is a separate sample statistic. This orthonormal/operator normalization is stated explicitly; no arbitrary-coordinate error convention is silently substituted.

The analytic position formulas, interpreted with the parent's regular polar model, give continuous curves in spatial C². The floating implementation samples those formulas; a table of approximate six-jets by itself is not a spatial-regularity proof. Piecewise linear control interpolation and the stated midpoint bubbles are part of the actual movie, so a good knot value alone would not suffice. A clock flat at finitely many joins can smooth time without changing the set of states. The independent audits test the entire specified discrete time lists, not just optimized knots; they are still finite tests, not all-time enclosures.

## Exact global sphere coverage

For a unit material point p, each basic window is
b_i(p)=[(c_i.p-cut)/(1-cut)]_+^5,
phi_i=b_i/sum_j b_j.
Here c_i are the actual fixed binary64 centers from the native generator and cut=cos(5.9/sqrt(n)) as evaluated there. The positive-part fifth power is C4. The only global regularity question is whether the denominator ever vanishes. Equatorial and polar centers can only add nonnegative terms.

The [complete integer checker](../scripts/r1506/sphere-window-global-cone-source.json) verifies all eight full-sphere center sets in the original physical trials. Enclose each actual component and cutoff by integers over2^42, additionally allowing independent perturbations of size2^-40. Split each of six cube faces into18x18 rectangles. For every rectangle it chooses ONE center c for which every integer corner vector v satisfies both c.v>0 and (c.v)^2-cut^2|v|^2>0, using a lower bound on c.v and an upper bound on cut.

The open cone c.v>cut|v| is convex because cut>0. Thus the same center covers the full convex hull of all four corners, and every positive radial projection of that hull. The six faces cover S². Consequently the denominator is strictly positive everywhere; no polar chart is deleted. All actual Cartesian first and second derivatives, including normalization derivatives, are globally integrable. The full returns are in the [joint-input and cone receipt](../notes/2026-12-09-position-joint-input-and-global-cone-complete.json).

| Full-sphere centers n | Offset | Complete cells | Smallest positive integer margin |
|---|---:|---:|---:|
|94|.29|1944|1505996422222560271148998404|
|214|.29|1944|633069374145879483456688836|
|92|1.73|1944|1409041682571527224065347556|
|168|1.73|1944|809293949885223131628399516|
|70|.779|1944|1959199561787714499071539656|
|160|.779|1944|887360689509561854934993496|
|64|.921|1944|2039833045492919097544057220|
|124|.921|1944|1112982318318937209845061400|

All15552 cells passed with zero unknown. The root checked the complete source and the signs/counts of every integer return. This certificate proves coverage and C4 regularity of these specific basis dictionaries. It does not enclose any trial's metric defect, curvature, diameter or reach.

## Complete finite original position budgets

The following table reports the complete independent sample returns. Different rows do not have a common error denominator unless the text says so. Original failures, selected strength zero, and the failed preflight are retained.

| Actual problem | Original spaces/budget | Independent points x times | Initial sampled G | Selected sampled G |
|---|---|---:|---:|---|
|True unprojected L16 snapshot response|28/48/64 scalar functions;31 internal phases x8 steps|6016x97|.010671649705124861|same baseline in all3|
|Compact XYZ sphere shell|94+34+2 and214+76+2 centers;31x4 knot steps plus32x2 bubbles|9958x97|.010662327767220637|.009852671097484136 / .00930602080887892|
|Actual signed second variation|92+30+2 and168+55+2 centers;31x2 knot and32x1 midpoint steps|9958x97|.00930602080887892|.009128503029266273 / .009164392588771064|
|New exact-symmetry mirror half problem|70+24+2 and160+52+2 centers;16 half knots and16 bubbles|8066x129 reflected levels|.03300587797468891|.009854164814830542 / .009400327313928175|
|New shared input plus physical time path|64+20+2 and124+38+2 centers;22 global coefficients and8 spatial layers,up to8 iterations|8066x129 reflected levels|.009400327313928186|.00896341374303216 / .008841249461307422|

### Snapshot and genuine XYZ shell

The first native run exported the entire original cold L16 word once, without azimuth projection or a boost replacement:17 seed and33 control states,610315B,SHA25680b3fd7035008e83447b32f60d12f09cb7bb324f32d2f54707ac5ae2e01ae6ed. Its417 cold iterations are paid. All subsequent native jobs consume that same artifact; they do not silently replace it or repeat the cold budget.

The28/48/64 snapshot spaces accepted246/246/243 updates but all five guard strengths selected zero. Full-strength independent G=.043723618999249474/.07464401274602879/.07306276932291533. These failures are part of the conclusion.

The compact shell uses the actual three Cartesian position fields, with two local tangent and one local normal coefficient directions. Eliminating the normal block is an algebraic Schur operation on this real-position Jacobian, not permission to vary a nonintegrable tangent plane. The original31x4 and32x2 schedules accepted124+54 and124+61 updates. Schur residuals were2.2570178877368943e-15 and3.789546893693295e-15. Guard strengths selected.75 and.5; full-strength G=.00983830900751971/.00957909829750426. The independent selected curvature maximum6.3820659121975005 and support minimum.3120023240134061 are sampled values only.

### Real second-order stress and quartic amplitude search

For fixed weights and real coordinate increments, the Gram residual is exactly quadratic in amplitude. Its weighted squared residual is quartic. The program uses J^T J plus twice the residual-stress quadratic form and regularization; it computes the original low8 generalized modes, two shifted full-Hessian solves, and all real stationary amplitudes with four line fractions. Six discrete integral gauge rows remove tested translation/rotation moments. This is a finite search and not an unrestricted rigidity theorem.

Both original dictionaries accepted94 updates. Negative generalized eigenvalues occurred at1 and15 tested states, with minima-.013277160756681207 and-2.5079968912620996. No pure signed-eigenmode candidate won; the selected steps came from regularized full-Hessian solves. The exact one-dimensional quartic evaluation does not certify a global minimum. The first run48351734720 failed py_compile before any scientific computation; the sole missing parenthesis was repaired and the same entire budget ran as48352617548.

### Mirror half-path on the new R1505 input

The mirror problem fixes m=1,v=(.036,.036,.025), with material P and ambient O swapping the first two coordinates. The seed uses the old controls only as a shape suggestion; its endpoints are rebuilt from this new input. The half-time position functions enforce M=OMP at the midpoint, and the full film is the reflected reverse. Both dictionaries include unrestricted physical positions at the intermediate knots and independent midpoint bubbles. Their original budgets were10 steps at the central knot,15x5 at the other knots,and16x3 bubbles.

On the reflection-closed independent8066-point grid, midpoint positional symmetry errors were below1.1e-15 and relative six-jet errors below4.3e-13. Endpoint Gram error was about3.60e-12. These checks validate the implemented finite symmetry, not common-g isometry of the middle. The independent sampled maximum curvature was6.228286547273557. The old affine tube proof is not transferred to these altered intermediate maps.

### Joint input and whole position changes

Write A=F0, B=O A P and U=(A+A P)/2,V=(A-A P)/2. Since I_A=I_AP, sym(dU^T dV)=0. For any CONSTANT SPD L, A'=LU+L^-1 V and B'=O(LU-L^-1 V) have exactly the same metric and obey B'=O A' P. This changes the endpoint input and its one common target tensor.

The time solver includes6 initial log-SPD coefficients,4 commuting midpoint coefficients, and two groups of6 physical interior coefficients. Intermediate L(t) is not asserted to preserve g. All actual positions and their actual INITIAL metric are recomputed for each scored movie. The search normal equations use a lagged whitening frame; its J(t)-J0 is not claimed to be the full derivative of a parameter-dependent normalized residual. Every reported audit nevertheless evaluates the true updated g and all three actual Gram entries.

The two original8-step budgets naturally stopped after4 and5 attempted iterations, with3 and4 accepted. Guard selection was1 and.75. In the latter independent audit, G=.008841249461307422,RMS=.0031061148641179782,C=6.271898188149919,Q=.31435958818650633,minimum area factor=.2961420542342703. The sampled enclosing2R=1.5226532112782525 and two-mark displacement=.307859441576272 give the sample ratio.2021861834959958. These are not continuous geometric certificates. This new g does not inherit R1505's finite-isometry-group certificate.

## Complete sources, returns, actual pulls and native controls

Each linked package is the COMPLETE original small source or scalar receipt, with its original budgets and parent identities. Regenerable fitted arrays remain only in Actions artifacts. The610315B control body and other large numerical bodies were never read into the conversation or committed.

| Package | Bytes | Git blob |
|---|---:|---|
|[Snapshot source](../scripts/r1506/actual-l16-global-position-source.json)|12390|8417ad3012c22f0333feeef88220b4ae44ab87f2|
|[Snapshot complete return](../notes/2026-12-09-position-snapshot-complete.json)|5925|c94461e21b58769ee4a5005ba1935381df07baa8|
|[Compact XYZ source](../scripts/r1506/compact-sphere-xyz-source.json)|11910|9359b1b6b57cf6299b4d47a8c39aa55cc50f6432|
|[Compact XYZ complete return](../notes/2026-12-09-position-compact-xyz-complete.json)|5452|d1c9b526f95438c0e70265705a7398d339ec07b7|
|[Signed stress source](../scripts/r1506/signed-position-stress-source.json)|8049|1d91ffb8d342a5257560bdd7dd1241456a114765|
|[Signed stress complete return](../notes/2026-12-09-position-signed-stress-complete.json)|5777|2237f4cfc4210c137eb5335728b0bb5be75ec686|
|[Mirror half source](../scripts/r1506/mirror-half-position-source.json)|11401|2ead208754f656ea3d7c9746bbb50fc4ab77e2bc|
|[Mirror half complete return](../notes/2026-12-09-position-mirror-half-complete.json)|6131|e7320885c84b72dbd124101a82b06296fddd1c2e|
|[Joint new input source](../scripts/r1506/joint-common-input-position-source.json)|13114|127af041fd28c41452aee310641eea8a68acf062|
|[Joint input and global cone complete return](../notes/2026-12-09-position-joint-input-and-global-cone-complete.json)|8203|13b64685b758927c7d08b074dc0c83bd696e4d76|
|[Global cone source](../scripts/r1506/sphere-window-global-cone-source.json)|2705|a3989f10e86d9e167695f92d8fd351b2df9f03ff|

| Run/job | Actual sparse pull UTC / head | Runtime artifact |
|---|---|---:|
|48346894898 /148456355306|2026-12-09T16:16:29.642818200Z /16ffad1e853eb1363e3db5947cd722757e9753a5|16307595887|
|48350434350 /148469139371|2026-12-09T16:33:04.200425218Z /d559ed598ccf60eab1712a4ac500e70d4a168ef8|16306893285|
|48352617548 /148477021993|2026-12-09T16:43:27.706986003Z /8eb2218ee5fc9fb0e3a36a0820f3efa9b9c9c8d4|16307883133|
|48353919828 /148481749112|2026-12-09T16:49:40.070038410Z /5d4608d754e8e2242a070643251a96dd1e7f5e14|16307639918|
|48355553512 /148487650229|2026-12-09T16:57:29.221802934Z /65cbed8016c0b912571b9117b6ece94d0d61a7a6|16309684439|

All five runs compared root, topic and sister README contents and found the read identities unchanged; each complete receipt records those identities and full artifact ZIP SHA256. No new fits or larger budgets were run to prepare this record. A continuous common-g actual embedding path, its own all-time reach, and same-input refinement remain unsolved.

# Smaller actual integral steps reach .076; nested enrichment exposes a new conditioning defect

The computation restores only the actual accepted decimal .075 field
3a712f691d56bf9e7379f9d0a36178bdc7e8570206590cc7628a44fdedf290be.
It repeats neither the original 817 baseline correction nor the .070–.075
continuation. The six radial controls remain fixed; beta is still a
construction variable, not a common metric time parameter.

Source 73bd6dab94fb93a60bdca8655e6677d4d94ea48e,
configuration 93b52a210c2cb4654fb35f0e9d76d18762eb6c34;
native **48450306376/J148824519437**, trigger
216ed6fa3ba4b5600fc83dfc46f0fb80b744ca11.
Actual continuation wall time **3158.093206453 seconds**.
Artifact **16360310599**, 8,800,439 bytes, ZIP SHA-256
11f9c15ae12841ed4a90a6fec6d33eea47543403ef0fe9453ede0cace45f60d8.

## One further accepted field

K=16, N=256 reaches q=.076 in three full nonlinear Newton steps, with
complete physical linear residuals 5.92e-13, 2.07e-14 and 6.92e-15.
The corrector peak is **2.54682970665e-12** and

\[
\beta=.10954707576450020396274471108868512.
\]

The independent 799-by-440 literal closed reconstruction gives full relative
Gram error **7.69259899780e-7**. Its physical Gauss defect is
.00129876807459, sampled principal curvature maximum 2.97326877799,
pole height 1.02462534239, sample radius about the origin 1.02868121640
and conditional reflected material chord .0404101031981.
These are finite diagnostics of this new field. No prior tube certificate
is transferred to it.

The true accepted final member is **actual-final-nested-integral.npz**,
also **K16-N256-q0p076-actual-final.npz**, 273,592 bytes, SHA-256
**cde301dd8d0325ef2c12b932db22285ddfd21d97b04d64cf876cf762a3373ccb**.
Its portable decimal integral coefficients remain the canonical definition.

## Why .077 is not accepted

At q=.077 the retained corrector closes to 3.08587409621e-10, again in
three full steps. Nevertheless the independent closed Gram error is
**7.16730803770e-6**, and physical Gauss defect .00349190619544.
It therefore fails the declared geometry and one-ppm construction gates.
The actual failed member is 9c48bfc24d9c382574569d1388cff894bd1af279abf585679a91d7781e13aec0,
272,380 bytes. The remaining larger K16 targets are not attempted.

At .076, evaluation of all angular modes at independent radial addresses
finds retained weighted defining-equation defect .000114742918574 and
omitted-mode defect **.000740452894132**, with the latter at mode 17,
y=.884318643754. At .077, a retained mode itself reaches .00283942678481
between the defining addresses. A small collocation residual alone does
not resolve those literal spatial defects.

## Exact nested field transfer, followed by a failed new solve

The accepted .076 integral polynomials are zero-padded into K=20, N=288.
The position-height function and its first two radial derivatives differ
only by relative roundoff at most **6.916e-32**, **3.145e-32** and **0**.
Thus the initial transfer changes the equations being resolved, not the
old field or its coefficients.

The newly retained weighted defect starts at .000738029747299.
Fourteen nonlinear iterations only reduce the retained peak to
**.000586209879303**. The best complete physical linear residuals range
from .000398821 through values as large as .4540306; accepted fractions
include 1/4096 and 1/131072. Complete physical QR proposals compete but
none is selected over the refined-LU proposal on the actual merit test.

The returned failed K20 field has independent retained weighted defect
**.543121893051** at mode 20, y=.532664003524, physical Gauss defect
**.545169219952** and closed Gram error **.000757424565400**.
It is **52adcbeeaf0c3eeeb453cb1e3b61e50ebd8985272a701c1f9aba11d5cc5e7f25**,
377,932 bytes. This failed field does not replace the accepted cde301dd
parent.

The evidence separates two issues: the .076 K16 continuation succeeds
with accurate linear solves; the enlarged space develops an inaccurate
linear correction and a large unresolved between-address radial defect.
Another repetition of the same fourteen steps is unwarranted. The next
input retains the exact accepted field while changing the correction
basis and oversampled physical equations. These finite failures exclude
neither a larger well-conditioned space nor the requested complete family.

## New correction from the accepted parent, with complete mode blocks

Source **07d7b8ae3371c41e17447361100fa11a3a1b323d** restores only cde301dd,
zero-pads the same exact field to K=20, N=288, and calls the already recorded
complete-block source **dfeb713365dc240f199d2b854fa9c8b6b34e4a7a**. The old
fourteen-step failed K20 state is not an input.

Each angular mode has its own high-precision inverse block. Mode one also
contains the beta column and pole row. Arb inversion supplies a numerical
preconditioner; every Krylov product and complete physical linear residual
is evaluated on the full 113-bit matrix. The preconditioner is not an
inverse-function certificate and cannot by itself accept a new cap.

For every nonlinear proposal, the merit includes both the complete retained
equations and all angular modes at 2N+43 independent radial addresses.
The latter peak cannot exceed max(.003, twice its current value).
Thus the former .543 between-address defect cannot be accepted merely
because the defining-address residual decreases. Final acceptance still
requires the separate literal closed Cartesian Gram gate of 1e-6 and
physical Gauss gate .003. Beta remains a construction variable.
This is a new arithmetic and nonlinear-control experiment; its result
will be recorded only after the native computation returns.

## Actual mode-block return: accurate blocks do not resolve the full coupling

Run **48460565621/J148859579228**, trigger
35568223b94db9fd67d6056fb9bd14199807b45d, returned in **756.71228153 s**.
All 21 blocks inverted at 192 bits with zero regularization; their actual
113-bit two-sided inverse residuals were at most **4.027e-22**.
Nevertheless the complete Krylov linear residual was **.454402**, and
the sole accepted trial fraction was **1/262144**. A second newly
formed linear system still gave .454421; no further trial lowered the
combined retained-plus-independent-all-mode merit.

The failed enriched member **ad9cbd4e35ba9cf63a2ef15c7a32dfee77f1ac0683338b109b494fd2c8955985**
has defining peak .000738026815, independent all-mode peak .000739789355,
physical Gauss defect .00129653469 and closed Gram error 7.71613235e-7.
It is not a closed new-space corrector and does not replace cde301dd.
Artifact **16362160564** (1,575,088 B), ZIP
**8dc8b865a4dbf6c4011aea11ffadb60a893941ee8fd061e98e6deb12cfbabdfa**,
contains the exact trial and all 120-step complete Krylov records per solve.
This resolves the proposed diagonal-block arithmetic experiment. Subsequent
work changes the coupled correction space or the full linear preconditioner;
it does not repeat these two systems or the older fourteen failed steps.


## Exact retained background and new local complete-mode correction

The preceding complete block inversion did not close the coupled corrector. Its accepted input remains the canonical cde301dd field at amplitude 0.076. The next construction therefore preserves all of that input's decimal integral coefficients literally, and writes
\[
 V_k(y)=V^{\rm old}_k(y)+\sum_j c_{kj}B_j(y).
\]
The \(B_j\) are clamped degree-seven splines with cosine-spaced knots; merging the first four raw coefficients gives \(V'_k(0)=V''_k(0)=V'''_k(0)=0\) for the correction. Interior knot regularity is \(C^6\). Old angular modes and their first two radial derivatives are checked before any nonzero increment; extra modes start at exactly zero. There is no interpolation or fit of the old field.

Every angular product channel \(0,\ldots,2K\), including those previously omitted by a retained square corrector, enters the new sparse physical Jacobian. Local support is used only to omit entries that are mathematically zero. The nonlinear bilinear terms are differentiated by both polarizations; the beta column includes the derivative of the physical row weight. A complex direction check against the complete 113-bit defining equations gates the sparse proposal. Radial quadrature has four Gauss points per knot interval, and independent shifted radial addresses are separately checked in every nonlinear trial.

The candidate is only a finite construction. The saved report distinguishes a closed all-mode corrector from a candidate passing the independent finite Cartesian Gram and Gauss checks. A lower least-squares value cannot assert the frozen-metric full-time family or the whole normal tube. Canonical background strings, local coefficients, knots, all proposed directions, accepted states, line fractions, and native source/input identities are retained in the native artifact. No previously registered Newton or Krylov history is repeated.


## Actual complete-mode local correction: local gain, closed-position rejection

Native **48465583150 / J148876629048**, trigger **2c7d73aa393e805dfefadfaa605c0f3ad170c0b4**, source **b89fd011be58f72383c39f987ec915098b3e7068**, configuration **6269d12510d357f41cf2b23aab084e149e3adfe8** completed the new local calculation. At K20/N132, the literal transfer errors for V, Vy and Vyy were all **exactly zero** in the checked 113-bit representation. All 41 angular channels entered 512 quadrature radii, with 573 independent radii; the complete sparse directional derivative passed its 2e-9 gate.

The first full nonlinear step reduced the independent all-mode physical residual from **0.0007404545824754113** to **0.00011496720730229508**, with combined merit ratio **0.31297496722045076**. A further quarter-step marginally improved the combined merit; the next actual Jacobian supplied no acceptable decrease. Both LSMR proposals at each step allowed 1,200 iterations, so this is not a claim of a closed linear or nonlinear solve.

The final trial **ead3d7498d129ff8a30a0aa5363c00d7caf106b4eb5c43bdc0907570845ebc68** (202,486 bytes) had beta **0.10953292113720619204929252459148716**, independent all-mode residual **0.00011496743445252712**, and independently reconstructed physical Gauss defect **0.00022319773937568463**. Nevertheless, the **799 by 504** literally closed position had Gram error **0.0008856850767850036**, dominated by its mixed entry **0.0008852930976983521**, at y **0.0003469192585310865** and angle **5.5227204188106285**. It is rejected and does not replace cde301dd. The final hybrid file b76c46355430b19747ea5079688d587a8f3e58f2ea59cb0e79236874a9b4ab9e contains the unchanged background with a zero correction.

Artifact **16363986503** is **2,024,398 bytes**, ZIP SHA-256 **7362aceaa318c5a7dc462a7eda34bd34af2bc0cb8b92d1ff102f7358520bfe45**. Elapsed scientific time was **175.226809894 seconds**. The local physical Gauss weighting vanishes like y cubed at the waist, whereas the developed horizontal connection must also control that collar. The next correction must address this real connection/position defect; merely repeating the same weighted least squares would not certify closure. The failed field is available as an explicitly unaccepted repair input while the retained field remains cde301dd.


### A distinct connection-scaled repair of that exact rejected trial

The next source restores ead3d749 literally, including its immutable cde301dd background and local knots. It verifies the old independent physical peak before taking any new direction, while separately retaining the zero-local cde301dd fallback. The new optimization scales every physical defining row by \(y^{-3}\), removing the physical weight's cubic vanishing at the parabolic waist; work and independent merits both use that same declared scale. Interior solution sets are unchanged, and the separate final Cartesian closed-metric gate remains mandatory. The pole and waist construction constraints are unchanged. All angular-product modes remain present, and the physical and connection-scaled residuals are reported separately. This is a different collar-sensitive correction of the saved failed field, not a repeat of its old two steps and not promotion of that field to an accepted parent.


## Actual connection repair: waist defect removed, remaining radial/mode defect retained

Native **48467180730 / J148882063207**, trigger **ad452fb8caf8a5f17ccd284d186adf481750deee**, source **d5679441e97bc3ba40242ebde3b6b295d1854e09** restored exactly the rejected ead3d749 field. The separate literal background position-jet comparisons were below **2.32e-33** relative, so the new analytic Chebyshev evaluation did not change the retained background.

One actual full connection-scaled step was accepted. Its linear relative residual was **0.03960842510469884**, and its true nonlinear merit ratio was **0.020444326702392615**. The independent connection-scaled peak fell from **0.14718895515339464** to **0.0006545119044005719**. The next complete Jacobian supplied no accepted nonlinear correction. In the separate actual closed-position reconstruction, the mixed Gram entry fell from **0.0008852930976983521** to **3.675088252157177e-7**. The total Gram peak fell to **2.503477383539775e-6**, now dominated by its radial entry **2.499869315109038e-6**, at **y=0.8654690384749958**, angle **4.824588718012897**. This is still rejected against 1e-6.

The final physical all-mode peak is **0.00011496731507025489**, largest in mode **16** at **y=0.5977293287373595**; the independent physical Gauss defect is **0.00021361631555527993**. Thus the real collar defect was repaired without closing the finite system. The next experiment must resolve the remaining radial space and actual closed-metric error, not repeat this same coarse local solve.

The explicit unaccepted repair member has **201,286 bytes**, SHA-256 **3be7998ae15e0314b3b301e895b08c409255a0e149d42c92143876f944e6d3f7**. Artifact **16365120129**, **1,627,001 bytes**, ZIP SHA-256 **929f8ca6f648b8d4305a16170f3c514d5e6c4c57bc7147842098b15218cf7945**, retains it and the actual direction/history. Elapsed scientific time was **139.197073754 seconds**. The accepted construction remains cde301dd; the zero-local b76c4635 fallback is unchanged.


### Exact nested continuation of the one-step collar repair

The new input is the actual 3be7998a field, not its earlier ead3d749 predecessor. The local coefficient array is expanded to its ordinary clamped degree-seven representation, one midpoint knot is inserted into every old interval by the Boehm recurrence in 113-bit arithmetic, and the equal first four waist coefficients are merged again. This gives **N132 to N260** without a fit. Angular **K20 to K24** adds literal zero coefficients. All old modes and their first two radial derivatives are independently compared at the new radial addresses and knots before any correction; the exact old physical price is also checked on its original independent grid.

The new system has **6,501 coefficients including beta**, **49 complete product modes**, **1,024 quadrature radii**, and **841 independent radii**. It retains the connection scaling that repaired the collar. Full nonlinear trials and independent actual closed-position geometry remain the acceptance conditions. The rejected old field is only the repair input; the canonical cde301dd background remains the fallback. No old coarse-grid iteration is repeated.

## Exact local nesting yields a new retained 0.076 field, not a closed corrector

Native **48469747454 / J148890669893**, trigger **8aa98843a2ddf0eae36344125b764c45d004d045**, source **f75c20a5911e71ac63e28817a90679cdfc290247**, configuration **6b26647a5dc8f68b006e015f4cab715a2a007fc6**, restored the literal unaccepted 3be7998a collar repair while preserving the accepted cde301dd background. Degree-seven Boehm insertion changed N132 to N260, and zero angular padding changed K20 to K24. Per-mode V, Vy and Vyy transfer differences were at most **4.299893671053618e-34**, **2.885845063333824e-34** and **1.398936795228725e-31**, respectively. The merged first four waist coefficients stayed equal exactly in the evaluation. The old held physical peak was independently reproduced as **0.00011496731507025489**.

All **49** angular product modes entered the new correction on **1,024** quadrature radii with **841** independent radii. At amplitude **0.076**, two new actual steps were accepted. The final beta is **0.10952018830811273810852158837797909**. The independent physical and connection-scaled residual peaks became **7.90069985336215e-5** and **9.883674798012203e-5**. The largest physical residual now occurs in angular mode1 near **y=0.9999908559174892**. The second linear solve had relative residual **0.9999222023538732**, and the next corrector iteration found no accepted complete decrease. Thus this is not a closed nonlinear equation or a completed refinement sequence.

The independently reconstructed **811 by 568** closed-position grid has relative Gram peak **5.773537640609987e-7**, with components **[5.773329537772653e-7, 5.600102854358413e-8, 6.661338147750939e-16]**. Its worst address is **[y,theta]=[0.8692478904493284,4.568583682861213]**. The physical Gauss defect is **8.5199394812106e-5**, and the sampled height-Hessian curvature maximum is **2.9734753938147356**. These are finite independent prices. The old raw scaled high-mode diagnostic is numerically enormous near the pole and is not substituted for either the explicitly weighted defining residual or the actual physical Gauss calculation.

This newly retained construction state is **actual-final-nested-local.npz**, **306,723 bytes**, SHA-256 **0a95a0a7600f022ace6dba1887404544cc31a1c525ee5c92c75858b8f888099d**. It improves the 0.076 construction state under the existing finite closed-Gram gate; cde301dd remains an earlier retained fallback. Its conditional reflected material chord is **0.04040421194998145**, far from the required macroscopic motion.

The following amplitude **0.077** trial made eight new nonlinear updates but failed the same closed-position gate: Gram **7.593126057203127e-5**, independent physical residual **0.011713008943153923**, and physical Gauss defect **0.008968144205298229**. Its **c8f2ebf9253662f19c1a762dd43fff23715a261a3731f0c27e2425fbf0baaaaf** state is unaccepted and does not replace 0a95a0a7. The 0.078 target was therefore not attempted.

Artifact **16366526384**, **11,018,554 bytes**, ZIP SHA-256 **e8edee23df39a8afc28f2f9f12b0b95bf0a87c88b4a6c8fe99a91653759b7bf1**, preserves every direction and actual state. Native scientific time was **1244.941825669 seconds**. Further work must address the incomplete full linear correction and pole residual, not repeat the ten already registered nonlinear updates or claim fixed-g refinement from a sub-ppm sampled Gram value.

### Direct complete sparse QR successor

The new source restores 0a95a0a7 literally and solves the same full rectangular 49-mode linearization by direct sparse QR, with local radial column ordering and the beta column last. It does not repeat the completed LSMR updates. The [upstream sparseqr interface](https://github.com/yig/PySPQR) supplies the direct least-squares routine; version1.6.0 is installed from its verified source-distribution SHA-256 **3d3c373fcbe5a067be8862a6535f74d3b514f5a33b313303e08a6ee2c8aeaa2a**, with actual native runtime identities retained. All proposals are re-evaluated by the complete113-bit equations and a new independent radial grid; the existing Cartesian closed-Gram gate is unchanged. Rank tolerances affect proposals only and are not a mathematical existence certificate.

## Complete direct sparse QR does not move the retained 0a95 field

The first QR run 48474963379 failed while installing a missing
setuptools build backend, before input restoration or any scientific
step. After the pinned runtime correction, source
**feca2828cbe69294efc8c40161b3db2902db79af** completed in native
**48475685595 / J148910544136**, trigger
**4363424b1d131712b245d9869933799a78568b05**.
Artifact **16368915249** is 1498167 bytes, with ZIP SHA256
**44be83921962f8e055d7749ef66a5bec8293cfc063c0bf233bcc6b793509bd34**.

It restored exactly **0a95a0a7**, K24/N260, and reproduced the held
physical residual \(7.90069985336215\,10^{-5}\). All 49 product
modes, the radial-interleaved columns, the fixed amplitude equation
and the original \(y^{-3}\) connection weighting were kept.
The actual SuiteSparse packages and the verified sparseqr 1.6.0
source hash are in the runtime receipt. Complete nonlinear equations
were evaluated with 113-bit mantissas.

The rank tolerances \(10^{-12},10^{-14},10^{-10}\) all returned the
same literal saved direction, SHA256
**eb5995a209d069a349170f6264cab42b26bc9e18f7f4e3af7da60c528accd7d4**
(305966 bytes). The weighted linear residual ratios were
\(0.999085940396346\) in the complete complex-step derivative and
\(0.9990859403963482\) in the double matrix. Each solve took
3.49–3.52 seconds. The unchanged nonlinear and held-bank gates
accepted **zero** new steps. No later amplitude was attempted.

The physical field is therefore still **0a95a0a7**, with the same
closed Gram \(5.773537640609987\,10^{-7}\), sampled Gauss defect
\(8.5199394812106\,10^{-5}\), and conditional material chord
\(.04040421194998145\). The additional 1327-point bank finds residual
\(7.953813486516677\,10^{-5}\), again mode 1, at
\(y=.9999920564332517\). The new serialized final member
**fcb16b8eb17ff9572324b916d064944ae6d62a36e4d650233a8d44043217f10f**
(306721 bytes) contains the unchanged field with a new provenance
parent; it is not a newly accepted physical state.

The source calculation took 395.935435894 seconds. The direct solve
therefore supplies a genuine new negative solver result, rather than
an improved corrector or a macroscopic family. These three rank
thresholds and their duplicate directions will not be retried.
The next numerical change must distinguish a finite range restriction
from actual high-mode arithmetic loss, or enlarge the true physical
directions; the old scalar corrector is not declared converged.

## Complete canonical-field arithmetic audit and its interval-norm correction

Native **48479743915/J148924097844**, trigger **a2f0822f2ee810996613167a96295751a6b25588**, source **64aff045b3c461001731de81d81c67e772dd054d**, restores exactly the accepted **0a95a0a7600f022ace6dba1887404544cc31a1c525ee5c92c75858b8f888099d** decimals. At 21 specified radial points it evaluates all **49** actual product modes by a separate scalar Arb implementation, including the integrated Chebyshev background, de Boor local fields, complete angular convolution, beta dependence and physical weights. The comparison keeps each pre-existing radial-profile point value at its actual binary value; this is not an interval enclosure of the continuous profile.

The three small-data implementation comparisons have norm bounds below **4.00e-32**. At **384 bits**, the actual mode-one value at y=.9999920564332517 is enclosed by
`[-7.953813486517869486177543e-5 +/- 5.68e-30]`.
The corresponding literal 113-bit value is `-7.953813486517869486177542690338747e-5`. Thus the approximately 7.95e-5 residual at this particular point is real for the saved field and fixed profile values; it cannot be explained by loss of 113-bit arithmetic. This statement concerns this field and point, not all radial profiles or the solvability of the full equation.

The first 224-bit Chebyshev ball evaluation produces very wide intervals near the ends. Also, the original diagnostic's generic sum of products of zero-containing error balls has a possibly negative lower endpoint before square root, so some aggregate difference norms print `nan`. Those quantities are **not numerical bounds** and are not accepted as a complete precision comparison. They do not invalidate the separately displayed 384-bit mode-one interval. The corrected source **802374b89f53c48caeb919f25a0bc8bde98b3fad** bounds each absolute value by `abs(mid)+rad` before squaring and repeats only this missing arithmetic audit at 512 and 768 bits. It performs no nonlinear or QR step and preserves the same actual coefficients.

Artifact **16369786323**, **56,514 bytes**, ZIP SHA-256
`937f27d1704a0c9684552f9cbe4fcd065e1ec2ecbf0c1fdafb52565405fc4e79`,
preserves the complete point values, both original precision levels and runtime receipt. The literal arithmetic computation took .789477939 seconds. The earlier direct-QR failures remain registered; repeating their three thresholds is not a new direction.

### Completed directed comparison at 512 and 768 bits

The corrected source **802374b89f53c48caeb919f25a0bc8bde98b3fad** completed as **48480769461/J148927515701**, trigger **8dc1da3127a8ff4b01e97080ce5d5f9df91fd2a8**. All 21 points and 49 product modes now have finite directed upper enclosures. At 768 bits the norm of the complete difference from the literal 113-bit evaluation is less than **1.082910e-26**; the corresponding physical-height value, first-y-derivative and second-y-derivative differences are below **1.171471e-30**, **5.354598e-29** and **1.066983e-27**. The complete 512-to-768-bit difference is below **4.166739e-65**.

At y=.9999920564332517, the full mode-one interval begins
`-7.95381348651786948617754269033710074207940194628591324291092335484146e-5`,
with displayed radius **5.02e-145**. The difference vector from the 113-bit evaluation at this point has norm below **2.487082e-34**. Therefore additional evaluation precision is not a mechanism for removing this actual residual. The investigation must change the equation correction, radial/angular space or actual construction parameters; the result does not establish a lower bound over any such changed choices.

Artifact **16369692083**, **179,322 bytes**, ZIP
`31103a7b6e559b9020b98ffbb7bf2ad9d7869f363d46dc71f9710872584cab4e`,
contains the full directed comparisons and all scalar values. The arithmetic loop took **.598737644 seconds**; the wrapped native process took **1.805150108 seconds**. No coefficient or physical position changed, and no continuous profile or whole-domain residual certificate is claimed.


## K48与六个实际径规控制的三步真回件

6fe4f308e7db8b292f3a56f3ce9b1602d94822ef从同一0a95精确补零至K48、N260；113-bit高度零/一/二导的转移误差均为0。六个实际径规列的有限差分相对误差为3.356e−11、3.244e−10。完整97乘积模、工作和检查两非线性库一起进入180905×12746实矩阵；非零项由31887634变为54465911。未重做旧接受步。

新run48482833905/J148934391003，触发1c1f3729d0245fa4d5112a24922be2e97e0d85c5，art16372367481、3605982B，ZIP SHA-256 a097fadf7e6aff6d77b6ef3494742ad1a52623ab4a4585984440e9a2cf4ae050。

三个新的完整113-bit线性相对残差依次为.3373207947921、.3359810031547、.3345616884585；相应双精度矩阵价只差约2.2e−13。相较此前固定径规QR的.99908594，这次释放真实径规列改变了线性可校正部分。完整方向的径规控制最大值约18，而β方向约3.4；非线性只接受约.0008659、.0008804、.0008955的整方向比例。三个真实内部下降均保存，未把线性预计当实际下降。

真末成员K48-N260-q0p076-final.npz（与actual-2字节同一）487770B，SHA-256 **394f3babddf91f44f5352eaa8480bab0148110422ed2c81614af3d0e375f146a**。其β=.11863363967434761777885598042023965，六控制为
[-.30798028912910946,.29283846040797773,.22754979295750077,−.2502219797043668,.06650538276241408,−.04120390767623914]。
新的工作、检查、独立完整物理残差分别为7.1732792041e−5、7.8798133165e−5、7.9327881224e−5；独立最坏仍在mode1、y=.9999920564332517。连接缩放独立峰9.858276104e−5；尚未关闭完整校正方程。

811×952真实闭位置的三Gram峰 **1.0900477421199559e−6**，在(y,θ)=(.698183624326924,0)，超过原1e−6门。实际物理Gauss绝对缺陷8.4506304520e−5，样本主率上界2.975210248，条件反射弦.04039708173。旧逆幂缩放诊断字段仍返1.339096e156/2.381720e304；按原字段保留，不能把它们混作物理曲率或全模已经收敛。

因此这三个内部步没有成为新的合格建设候选，q=.0765/.077未执行。0a95继续保留为此前合格基线；最后名actual-final-released-profile-enriched-field.npz的2688030592fe86166d6e4c4e70d0c6a02a34f61c3eddfff1026344c5f9c9f649只是原基线的K48补零序列化，不是三步真末。下一校正若使用394f3bab，必须把它明确当修复输入，调整实际步长/正规化后继续，不重复这三步。原生科学1414.860499347s，外包1460714226288ns。径规在本次建设中发生变化，未提供冻结共同g的时间族或宏观成功。


## 四个完整正规化真步恢复笛卡尔门，最坏模由1转到16

源 **471b13e4b3038c44f91375d8f155e1c693f4db58**，触发
**6f680cb2e021b9f790c3a657a5abd1ac821e793d**；
原生 **48489532594 / J148956726987**，工件 **16376470615**，
4227163 B，ZIP SHA-256
**66989b0aff9fb05546a11b8ca4351395b9827481e8818860eed9f520ed962dff**。
只恢复上段实际失败的394f3bab；没有从旧0a95重新算三步。

K48/N260、全部97乘积模、180905×12746真实矩阵、工作/检查两完整非线性库与113-bit价保持。
正规化在列归一后向线性最小二乘添加λI，不修改定义方程。
六个径规控制和β仍是建设变量，不冒充已冻结的共同g。

| 新步 | λ | 完整113-bit线性残比 | 实际比例 | 实降/线性预降 | 检查物理峰 |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.003 | 0.9651409411970644 | 1 | 0.9999904571443482 | 0.00006790798781492944 |
| 2 | 0.001 | 0.9998738885284296 | 1 | 1.0000177109764958 | 0.00006345060021135487 |
| 3 | 0.0003333333333333333 | 0.9995319462427036 | 1 | 1.0001158143703601 | 0.000037477861814063866 |
| 4 | 0.0001111111111111111 | 0.9994484380722468 | 1 | 0.9988931543638183 | 0.00002123114120565429 |

全部四步以真非线性评价接受，不再用上一轮约千分之一的小比例。
初始mode1独峰7.9327881224e−5降到7.4895338271e−7；
完整独峰则为 **2.107711230316108e−5**，转到mode16、y=.635727630219765。
工作/检查峰为2.102252202300799e−5、2.123114120565429e−5。
独立连接缩放峰仍为9.854768517703336e−5，所以完整校正未闭合。

真实最终成员 **actual-final-damped-repair-state.npz**，
486604 B，SHA-256
**7dc6030d6db90f3adde67631617bd7023a7c72b51c117b429041ea3de952372f**；
与第4步实际成员字节相同。β=
.11837985303491135379276028937176721，六控制为
[-.3084784757438286,.2933153905254841,.22684832823840836,
−.2505784817530297,.06623853601151383,−.04041455530052592]。

811×952的真实笛卡尔闭位置三Gram峰
**1.864432282812434e−7**，在(y,θ)=(.8666184313467933,6.250185384347761)，
通过原1e−6采样门。三个分量为
[1.8643597581430093e−7,1.607324117618383e−8,3.605047989657573e−16]。
物理Gauss绝对缺陷3.2940844009265e−5、样本主率最大2.975498491985183，
条件反射弦.04040088854134971；这些是实际数值，不是全域管证书。
旧逆幂缩放诊断仍有1.2159842456e150/3.2601106572e297，
字段保留，不能解释成物理曲率或完整残已小。

因此7dc603是新的通过建设几何采样门的真实候选；旧0a95仍作为历史合格基线保留。
下一次只从7dc603继续，四个已接受步不重复。正规化最后适应值λ/3=
.00003703703703703704可作为新校正起点；未执行更大幅度。
本轮科学1821.784119675 s、原生外包1830883204058 ns。
仍欠固定g全时间闭族、冻结参数精化和宏观两号，不能以本条代替完成。


## 2026-12-10 09:11 UTC：真三喷分解续12步后外部Gram门失败

源 `64ef8c78875fb6f55e0f112bea0b28ea213d9eeb`，触发 `cdef0d791b9f0f4e36e2765cfd7502280878146c`，[原生48498824445](https://github.com/Rogerhu12/math-research-public/actions/runs/48498824445) / J148987741814 / art16387290742。ZIP 11716069 B，SHA256 `24cb6f4af055f29516310c2b869d6da473241f4838b9318a54ed15a866f89ee6`。只从7dc603续，不重四步，科学段4768.645193028 s。

K48 N260，113位，同一97模完整方程。1024及841径向库的完整雅可比为99328×12741 / 81577×12741，非零29316264 / 24064508；三偏导分解后对原始复步方向相对差4.81963e−16 / 4.85140e−16。1601点另价。十二个内部接受场如下，不等同空间指标接受：

|新步|实际分数|守卫PDE|场SHA256|
|---|---|---|---|
|0|0.5|0.00002121490759792966|`5a8c5ae1f8da64f82e9608b514eda1a9e1468b88663de7165bcd13f0ade9f99b`|
|1|0.036642995445828434|0.000021204377634175262|`71385c6f1d450fd01de3824cfe8226d7a678e7622b114b76c4f2c256e1fe0f0c`|
|2|0.03669088017200015|0.00002119369658788974|`4ef7da355e27c27bf6e2314c431f1f0a2a37b7abfaaa159612104f1da3050e99`|
|3|0.036737214767278724|0.000021182863613898122|`585bfc7a3f6a01471a007f58899a9c7499919f34ca514957c391981b838fba59`|
|4|0.03678223113650654|0.000021171877651446125|`11870734267f82e24ba97335a0895849578cb08affc00a5a22827fcb613ffe02`|
|5|0.036826121375959454|0.00002116073744885265|`099fab4d3c15d59da1739e61f0b0433d922604c82b301174509cbf01174a3b2d`|
|6|0.03686904318063369|0.000021149441584893723|`3a732fbe57c809d6d330a3c2401a80c5a26900a78179793cc01f62358d593806`|
|7|0.03691112473032886|0.000021137988487167913|`55b243d8cbd8f559627ea18b212e1dce8d0f447894b1f3665d8e2957d506d266`|
|8|0.03695246901022621|0.00002112637644774671|`1aa5f930ff5de33e610b3876effd00556f28942e5d575b837d757431da5c75a6`|
|9|0.03699315757058445|0.000021114603636428343|`2827b6ddd7538ef1de5bcdc282f22a92b299bbb5f62b648b2f2e4ef555391402`|
|10|1|0.000021075312228912976|`d106c3aa73415a573fc4035b23194b4f81765a20b48a482c236ea90744f353b1`|
|11|1|0.000021036221958602044|`c515277c1d497814f6dde1618d3bb6aae365cd3c9c68391e0fc6891d12290e7a`|

末场 `actual-final-factored-continuation-state.npz` 486182 B，SHA256 `c515277c1d497814f6dde1618d3bb6aae365cd3c9c68391e0fc6891d12290e7a`。β=0.12190711742988678319141096289774543，六控 [-0.32919003900607285,0.3245433761686901,0.20879293243231142,-0.2673647463820823,0.04872037843886914,-0.016585109156394516]。工作/守卫/独立完整PDE 0.000020838612252252568/0.000021036221958602044/0.000020993200509670798，连接 0.00009311964013024764/0.00009720669447461694/0.00009690286251657367；独立仍在mode16,y=.61771843910111。原有逆幂量3.86043e149与3.15179e296保留。

真正811×952闭合Gram **2.0398073190346325e−6**（径/混/角分量2.0398073190e−6、3.5781214429e−7、3.6708887714e−16），最坏(y,θ)=(.8666184313467933,π/2)，与绝对Gauss残4.1203626486980225e−5的位置(.8650688323373832,π/2)相近。样本曲率2.99092999393，投影面积平方比最小.85958037166，弦.04043468971。PDE和连接的轻微下降没有维持原有空间误差门。**外部通过基线仍7dc603，c515277c只作修复输入**。需把真空间径向峰的响应纳入后续步，不重复这12步或把原有控制误差消隐。

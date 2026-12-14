# Fixed-metric refinement and continuation toward a large closed sphere

This continues [the full conformal and Gauss–Codazzi computation record](./R940-conformal-material-gauges-and-curvature-controlled-continuous-spheres.md). The prescribed target is still the complete topic README: one connected closed $C^2$ family, a single fixed metric, all-time one ppm and fixed-input convergence, reach at least one tenth of the initial diameter, material displacement at least three tenths, and positive registered image change. No computation in this note currently meets all of these.

## The frozen ninth input

The rotational metric is $g=e^{2h(x)}dx^2+r(x)^2d\theta^2$ on the complete ninth reference sphere, with the same reflected polar construction and the four smooth metric profiles specified in the previous note. The exact floating input is

- profile coefficients $(-0.024804483503863144,\ 0.000003159077252478794,\ 0.018593234954351723)$;
- polar quadratic coefficient $h_2=-0.00001563263259224231$;
- the fixed nonzero amplitude window $[0.015,0.05]$.

The root of the meridian shooting, the profile definitions, and this window are unchanged across the following refinement sequence. Amplitude is a solved variable in that window, not a change of the target input.

| Physical angular frequency | Run | Actual recovered closed-position metric error, ppm |
|---:|---:|---:|
| 28 | 49227382336 | 0.696373866 |
| 36, exact axisymmetric background | 49230464017 | 0.0653837311 |
| 44, added radial knots | 49232265548 | 0.00753365018 |

The last actual amplitude is 0.029984739798969682 and its four-label displacement is 0.05994492607705416. The exact same-input frequency-48 computation is run 49240221264, from source revision f6ecd937f0ed5f97781f8c5927434c3fd0850afb. It adds 27 knots at the independently identified low-mode radial residual peaks. It also preserves the restored amplitude as the numerical initial guess and changes the sparse linear solver, without changing $g$ or the amplitude window.

The recorded metric errors come from integrating actual positions and material variations, including the explicit $C^2$ waist correction. They are not identified with the formal Gauss–Codazzi residual. The sampled curvature diagnostic does not replace a global reach proof. A phase change of one fixed nonrotational image alone would have zero registered image change.

## Input search toward larger amplitude

The earlier three-profile continuation reaches amplitude .04 with a finite physical error of 51.23285249 ppm at frequency 28. Its coefficient state is retained by SHA-256 in the preceding record. Two continuations start from that state: one uses all three shape entries through frequency 56, and one represents $n=(K+m^2)/a$ exactly while extending $a,m$ through frequency 72. Both retain actual position recovery and the principal-curvature constraints. They may alter the three original smooth metric coefficients and the polar compatibility coefficient while selecting a larger static input.

A separate one-control branch fixes the other two profile coefficients and $h_2$ at zero. At amplitude .03, exact Gauss through frequency 52 gives 4.06147104 ppm in actual positions; its first unresolved Codazzi angular tail is at frequency 54. Run 49235754526 extends that branch through frequency 72.

These searches have different quantifiers from the frozen sequence above. On finding a useful larger input, freeze its metric and amplitude conditions and continue a separate refinement. A macroscopic static input still needs an actual image-changing closed movie and the all-time geometry estimates.

The whole-time branch currently has a rigorous 92.05 ppm upper bound with its material displacement and reach already proved; see [the 1565-term actual motion](../results/R940-the-1565-term-physical-motion-with-the-same-true-middle-and-a-perturbative-curvature-test.md). The [moving position and differential centers](../results/R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) allow substantially larger corrections while keeping a precise global tube criterion. Those results concern a different input from the ninth reference and are not transferred numerically between the two.

## One free metric coefficient at frequency 72: .03 improves, .04 remains unresolved

[exact-Gauss frequency-72 source](https://github.com/Rogerhu12/math-research-public/blob/73aa0415cec9388a8e23546db297dbcb2f1ed371/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/73aa0415cec9388a8e23546db297dbcb2f1ed371/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49235754526. This continues the branch with $p_1=p_2=h_2=0$ and only $p_0$ adjustable. It is a metric-input search, not refinement of the frozen ninth metric at the beginning of this note. Here $a,m$ have physical angular frequencies through 72, and $n=(K+m^2)/a$ enforces Gauss exactly.

At amplitude .03 the solved coefficient is $p_0=0.012048439190515126$. After 18 accepted steps the work Codazzi residual is $1.689202469557803\,10^{-6}$. Actual integrated and waist-corrected closed positions have relative metric error $9.051035767077817\,10^{-8}$, or **0.09051035767 ppm**, sampled radius 1.032258225755598, principal curvature 3.826322924549477, focal diagnostic 0.7899506626526828, and four-label displacement 0.05683885879270366. This slightly retuned $p_0$ differs from the frequency-52 input. No fixed-input convergence claim is made from comparing the two.

The next amplitude .04 takes 8 accepted steps and stops at $p_0=0.02400655166593684$. The independent Codazzi residual is $0.0004842828774751626$, while Gauss is $3.1928177196087487\,10^{-16}$. Actual position metric error is **47.98967167 ppm**, with focal diagnostic 0.8003467897553023, curvature 3.8606368430109894, and four-label displacement 0.0749592161579875. The minimum sampled $a$ is 0.3681339440728139; the positive-$a$ chart has not failed.

The independent second Codazzi equation has angular modes 74, 76, 78 and 80 of size $1.2451948415786334\,10^{-4}$, $8.019778880829821\,10^{-5}$, $5.1456531903536966\,10^{-5}$ and $3.529199821881812\,10^{-5}$, mainly near $x=.89$. Lower modes around 10–20 are also unresolved. The largest waist correction jet is 0.018004274790478614 at .04, already included in the actual metric. It cannot be hidden by reporting the zero Gauss residual. A smaller amplitude step and an enlarged representation are the next tests.

The run used 3001.933 seconds and 10969 MiB. All states remain reproducible from the pinned script and parameters:

| Object | SHA-256 |
|---|---|
| .03 coefficient state | 9d7316aa5189e55fd101766be6d4b4587b6fe0e7dcfe0a5071adfe53c338dcc2 |
| .03 recovered positions | cffb48ef7f2343181fa017086b1f5c440843641b26e14333488e8946371b7274 |
| .04 coefficient state | aa36a2c9e702986cb77a3108f27471f3ee9b5b9215824ad4862b0fc245ff6e89 |
| .04 recovered positions | 03519392c5f38819becee229e38cf9ee69ec69d9e42bd76d4048340068326b67 |
| report | fca12db6a5b03819a7e4336d6e279ac7694d099b5ae5e84c4bbd6f5893f2b36c |
| artifact 16730231950 ZIP | 927c39e91fc6dc93367863412d967d22f4e70e2364459fd1e15b90b5fc82134b |

## The same frozen metric reaches 0.002717 ppm at frequency 48

[frequency-48 fixed-input source](https://github.com/Rogerhu12/math-research-public/blob/f6ecd937f0ed5f97781f8c5927434c3fd0850afb/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f6ecd937f0ed5f97781f8c5927434c3fd0850afb/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49240221264. The metric, reference, polar coefficient and amplitude window are identical to the frozen sequence above. The new representation retains all old knots and adds 27 radial knots at the prior independent peaks; it extends the angular basis through frequency 48. The restored initial amplitude is kept rather than reset.

At solved amplitude 0.029984736650141168, 22 accepted steps give work residual $8.162813728802217\,10^{-8}$ and independent residual $9.32358969996581\,10^{-8}$. The actual integrated and $C^2$ waist-corrected closed positions have relative metric error $2.717173375188536\,10^{-9}$, or **0.002717173375 ppm**, on the enlarged recovery grid. This adds a fourth decreasing value to the same-input sequence:
$$
 0.696374,\quad 0.065384,\quad 0.007534,\quad 0.002717\quad\text{ppm}.
$$
The sampled radius is 1.0429383674179713, principal curvature 3.8615822851123225, local focal diagnostic 0.805478464817041, and four-label displacement 0.059944882945369315. The unprojected waist position, tangent and second-jet errors are $4.061642133734722\,10^{-10}$, $4.711551704339456\,10^{-10}$ and $1.7251599315759591\,10^{-9}$; all corrected ones are zero by the explicit construction. The largest correction jet is $8.009784685514276\,10^{-8}$. The amplitude, whole-time and image-change gaps remain.

The remaining independent Codazzi second mode peaks at $x=0.39758359226153944$, with size $8.362181224275488\,10^{-8}$; the Gauss second mode there is $5.274385865138948\,10^{-8}$. A fourth Codazzi mode peaks near $x=.42933$. The first omitted Gauss modes 50, 52 and 54 are $4.171728684371798\,10^{-9}$, $1.780105341071354\,10^{-9}$ and $7.816004561850548\,10^{-10}$. Several smaller interior angular residuals hardly changed from frequency 44, so a numerical regularization floor is a testable possibility, not yet a proved explanation.

The newly separated timing shows approximately 61.8 seconds to assemble each normal matrix and 2.65 seconds to solve it by sparse Cholesky. Checked linear-system backward errors are between $10^{-17}$ and $2\,10^{-16}$. Total time is 1729.921 seconds and peak memory 13268 MiB. The next same-input computation removes the solution-bias regularization, retains step damping, adds knots at the remaining peaks and reuses the normal matrix between rebuilds with the current residual gradient and the existing descent checks. Its output must still pass the separate position recovery and independent grid.

| Object | SHA-256 |
|---|---|
| coefficient state | 9c898a251578db7e936f0ea66ea0faace4d4253bfb91463820d2b63a5e502bf4 |
| actual position archive | 214211e28011a9622aa8a2ab570740238f8288d02a2b73963ced23e72a0045a5 |
| report | 4685e5dc4ba70f62debd9e9eed2baf356b4675ce992b768ffbc8a7a43b6949a5 |
| artifact 16731510296 ZIP | c9f954bc64da89ff8bb45cf80101c10dac59c678b18f82ccce1565669a5aa513 |

## Same metric, frequency 56 and zero regularization

The [pinned actual-position solver](https://github.com/Rogerhu12/math-research-public/blob/4142abe018032616290afd553b992a41bd087836/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4142abe018032616290afd553b992a41bd087836/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49245748701 keeps exactly the previously frozen three radial metric coefficients, the same pole coefficient, and the same amplitude window. It restores the frequency-48 state, adds 20 radial knots around the previously observed peaks, and uses 28 angular harmonics. All solution regularization coefficients are zero. The normal matrix is reused for at most eight iterations, with the current exact gradient and actual descent test; failure after reuse triggers a rebuild. This changes the numerical solution method, not the prescribed tensor.

Seventeen steps were accepted. The resulting amplitude is 0.02998473307698652. The working Gauss–Codazzi peak is 4.669658430173571e-8, and the separate grid gives 5.2343969744364853e-8. The **actual recovered and waist-corrected position metric** has relative operator error 8.861986079214474e-10, or 0.000886198607921 ppm. This extends the same-metric sequence from 0.696373866 to 0.0653837311, 0.00753365018, 0.00271717338 and now 0.000886198608 ppm. It is still a static small-amplitude computation; this is not completion or a full-domain interval bound.

The actual radius bound sampled here is 1.0429383679190765, curvature 3.8615822692507003, local focal ratio 0.8054784618955139, and the four-label lower bound is only 0.05994487597881667. Raw waist position, first-jet and second-jet discrepancies are 1.6141987746465247e-10, 1.8687309338849545e-10 and 6.971272725753153e-10; the explicit correction makes all three exactly zero in the represented surface, and its largest tested jet is 1.5568748741590088e-8. These corrections are included in the actual metric computation. The focal ratio is only a necessary local test and does not establish global reach.

The remaining independent low-mode peaks moved: mode 4 in the second Codazzi equation is 2.42224e-8 near x=0.281260, and mode 2 in Gauss is 1.81464e-8 near x=1.434125. Intermediate angular modes still have several-e-9 Codazzi defects near x=0.77–0.86. Thus zero regularization has not removed the remaining discrepancy. Since angular and radial resolution also changed, the improvement cannot be attributed solely to removing the regularizer. The next same-metric refinement targets those radial locations.

The computation took 906.117 seconds, with peak resident memory 8689 MiB; Cholesky backward errors were at most 1.285e-15. State SHA-256 `3500463c25d96015e600faf484f836759b2ff9aa14f8379f365d1b60147da76d`; recovered positions `3bd22bde1484f845cad0d136e8ddcd1b421ee1f1cfdd071f97fdde5d3a89149b`; report `75cbf2721b3da8abd3ed93b69cc56bf8832f81ced570d5345580fde8d155cc3a`; archive 16733160349 SHA-256 09d04756dacb7a7137f3a2cdaa7bc22e7d6e18101acbe04bcefaaff15a56fea5. All geometric parameters and the frozen tensor are preserved for the next refinement.

## Compact angular functions for the macro input search

The [localized angular source](https://github.com/Rogerhu12/math-research-public/blob/ed36ca1f8f44e7b672b83cd02a699402ccdbc687/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ed36ca1f8f44e7b672b83cd02a699402ccdbc687/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49250779903 keeps fourteen global Fourier harmonics and adds 3427 real coefficients in the three shape fields. Each new field is a tensor product of radial and angular quintic splines, supported on $.58<x<1.06$. Setting the first and last three radial coefficients to zero gives zero value, first derivative and second derivative at both support boundaries. The added fields therefore leave the pole and the waist collar unchanged.

The angular basis enforces even reflection of a,n by zero first derivative at both meridians, and odd reflection of m by zero value and second derivative at both meridians. The a,n supplement also vanishes in value at theta=0; this chooses the search subspace and is not claimed to be a general geometric gauge. There are 23 radial functions and respectively 50,49,50 angular functions. No old polar or equatorial compatibility equation is relaxed.

All added terms and their actual first derivatives enter both Codazzi equations and Gauss. Their first and second angular derivatives enter the frame integration and actual position two-jets. The directional Jacobian test includes all new coordinates. Zero-amplitude linear-kernel and actual-metric checks precede the finite-amplitude solve. Separate grids test the returned finite representation. The initial coefficients are the already saved amplitude-.04 state, with zero new local terms.

This calculation tests whether an alternative angular representation can resolve the large-amplitude tail efficiently. The three radial metric parameters and the polar compatibility coefficient remain design variables, so it is **not** part of the fixed-metric convergence sequence. The scalar curvature, recovered metric, waist correction, actual marked chords and global reach requirements are unchanged. A successful collocation solve alone would not settle them.

## Nested radial refinement at unchanged angular order

The [frequency-56 radial refinement](https://github.com/Rogerhu12/math-research-public/blob/1657aa8ba233c4cb6f24406b7aee6a7e1f33ca8f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1657aa8ba233c4cb6f24406b7aee6a7e1f33ca8f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49249127425 preserves the frozen metric, amplitude window, all old knots and all 28 harmonics. It adds 47 interval midpoints in the three specified residual bands. Forty-four steps give amplitude 0.029984733801115476, working GC peak 1.7121888401814368e-8, and independent peak 1.7913174700339267e-8. The corrected **actual position metric** error is 2.859975199635637e-10, or 0.000285997519964 ppm. Thus the same-input actual-error sequence continues from 0.000886198608 to 0.000285997520 ppm.

The four-label diagnostic is 0.05994491560104364; radius 1.0429383678335957; sampled actual curvature 3.861646691690985; focal ratio 0.8054918995564401. The changed curvature sample uses a denser actual-position grid, and is not a global reach claim. Raw waist discrepancies are 2.9304225712678544e-11, 6.950959252627342e-11, 2.545104127449349e-10; the represented corrected two-jets agree exactly. The largest correction jet tested is 7.839709825763208e-9.

The previous intermediate-mode residuals near x=.8 have dropped substantially. The independent leading peaks now lie in unrefined neighboring bands: second Codazzi mode 2 is 1.79375e-8 near x=1.324700, mode 4 is 1.05819e-8 near x=.236881, and mode 6 is 5.06494e-9 near x=1.040001. The first omitted Gauss mode 58 is 3.14765e-10. Continue nested radial refinement before attributing the remaining error to angular truncation or a nonzero geometric obstruction.

Time 972.328 seconds; peak memory 10293 MiB. State `de7c39e4c3f6d6d941c123c90c5337c7142770d1cdce43429ec876702e48468a`; actual positions `21f598ac59c38d7c6c850f2b22f0b98d1df85e0d45e9569373964c52e28a375d`; report `67d959604b98b973138f81f221a75d129f93993ba24657f240d4759e6ef42513`; archive 16732659229 SHA-256 7a49d85753f620323fbf55b454544dbb487c69d5d6af6e8183c674dc0922a76f. The macro amplitude, changing image and whole-family requirements remain unresolved.

## The next unchanged-metric radial level

The [next nested radial level](https://github.com/Rogerhu12/math-research-public/blob/6c9b9f608b8113f9b752e6d6986a5dc8a10dba95/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6c9b9f608b8113f9b752e6d6986a5dc8a10dba95/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49253106091 has 127 midpoint knots relative to the original frequency-56 grid, including all 47 of the preceding level. It therefore adds 80 genuinely new radial knots. The tensor, amplitude window and angular order are unchanged. Five accepted steps give working GC peak 1.0876707880261123e-8, independent 1.1755153661306965e-8, and actual corrected metric error 1.619210450096301e-10, or 0.000161921045010 ppm. The amplitude is 0.029984733564950985 and the four-label diagnostic 0.05994491509123848.

Raw waist discrepancies have fallen to 5.176525874617255e-12, 1.025704521318005e-11 and 5.738920449971374e-11. The actual-position grid is unchanged from the preceding level; its radius is 1.0429383678660467, curvature 3.861646689981344 and necessary focal ratio 0.805491899224893. This remains a static, small candidate.

Remaining second-Codazzi peaks include mode 2 at x=.442279 with 7.80582e-9, mode 4 at x=.190585 with 6.81221e-9, and mode 6 near x=.477422 with 2.50794e-9. Gauss mode 58 remains 3.11032e-10. These are independent-grid diagnostics, not full-domain residual enclosures. Peak memory is now 13015 MiB, so the next representation must also manage allocation rather than blindly doubling the whole grid.

Time 384.307 seconds. State `88508aa576d64aaf480468bc826b8cd91e25913092ef556c7d0f76423e8ac3bd`; positions `242a7690a46d755abb655c917bf56650e1218faa06a3fd1b346280a07383c780`; report `dd5672b015ae6c4b96d3083b6333bf9bafccb78eb9d766aa9fda2ffe2e19f9f8`; archive 16734829352 SHA-256 233bff464aba9f6c40f6dd47061a85692fe5a8d5954fec00914cc0096bdd9fd5. The metric-refinement chain now reaches 0.000161921045 ppm without retuning g. It has not yet reached the requested solver/machine limit.

## Three analytic metric directions on the complete negative belt

[The analytic-belt metric continuation](https://github.com/Rogerhu12/math-research-public/blob/5af0f5216fc85677ad63f1a3414ed991fd4fd941/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5af0f5216fc85677ad63f1a3414ed991fd4fd941/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49260633856 starts from the saved one-profile amplitude .03 state of run 49235754526. The other two metric coefficients of that state and its polar metric coefficient are exactly zero. The new mean metric space is
\[
 h(x)=c_0 b(v)+c_1v b(v)+c_2(2v^2-1)b(v),\qquad
 v=(x-.67)/.3,\qquad
 b(v)=
 \begin{cases}\exp(1-(1-v^2)^{-1}),&|v|<1,\\0,&|v|\ge1.\end{cases}
\]
The first profile is unchanged. The two added coefficients start at zero; the reader explicitly rejects a change of metric basis if either old coefficient is nonzero. Thus this enlargement preserves the starting metric exactly before its subsequent design updates. All three profiles vanish in fixed waist and polar neighborhoods and are analytic throughout the original negative belt and across its two reference turns. The actual turns of any new large solution must still be checked to stay in the analytic part.

The solver uses 28 angular harmonics for the two free shape fields, exact algebraic Gauss, the moving exact axisymmetric background, and all derivatives of that background in the two Codazzi equations. The polar metric coefficient stays zero. It retains the old three-variable metric interface but frees all three entries. This addresses the restrictive single radial metric direction without introducing the unrestricted radial drift seen in the earlier full-field experiment.

Normal matrices may be reused for six steps, while the gradient and the actual descent test are current. The work and independent angular grids have 97 and 193 samples; actual frame recovery uses 113 angles. The prescribed amplitude moves in .001 increments initially. Each bounded native solver chunk writes its resumable state and actual position check. This is a search over metrics, not a refinement at one fixed input, and it supplies no large-amplitude or tube conclusion until those are separately verified.

## Further radial resolution lowers GC without lowering the actual error

[The next frozen-metric radial solve](https://github.com/Rogerhu12/math-research-public/blob/046044708725e56c659823f4ca723b4f47fc9e7b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/046044708725e56c659823f4ca723b4f47fc9e7b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49256298202 retains the exact metric and all 28 angular harmonics. It adds the .16–.205 band and another nested bisection on .425–.55. The system has 34784 variables, and restoration preserves the preceding amplitude and polar parameterization exactly to the reported representation check.

After 62 accepted corrections the amplitude is .029984733705939993. Working GC is 2.62132720545e-9 and independent GC is 2.94029571518e-9, down from 1.175515366e-8. The actual corrected position error is **1.64553856720e-10 = .000164553857 ppm**. This is slightly above the preceding .000161921045 ppm; it is **not** a further reduction of actual metric error. A smaller differential residual alone is not a substitute for that measurement.

The sampled radius is 1.042938367845, principal curvature 3.861646690723, focal diagnostic .805491899363 and four-label witness .059944915417. The three raw waist mismatches are 8.2121e-12, 8.6924e-12 and 4.0102e-11; their explicit correction is included and its maximum jet is 7.36622e-9. These are finite evaluations, not continuous certificates. The independent residual now has a second Codazzi mode near x=.41318 at 2.34408e-9, a second Gauss mode near x=1.43481 at 2.55864e-9, and a frequency-58 Gauss tail at 3.10920e-10. The next check must distinguish angular, polar and recovery errors rather than declaring monotone refinement from GC alone.

The solve took 1671.41 seconds and peaked at 14033 MiB on a 15983 MiB host. Its saved state SHA-256 is **765274f245a3d9ad32b70dd5dd49fd99cd4dc98e17771b7b3ad653373c232fff**, positions **330cf9b01f35d90330356058d2850f0c78aa6f3ea9934e5a891e36180c4fdcc4**, and report **d2e472861973ef54aeee75f724adfda0af74e62df8ca40b95c10f9a65d2c0fe0**. archive 16738081726 SHA-256 b0a219a09b75a1f991f3d6962bd7946e6959547ae76c697de4c6091250b8fe9b.

## Exact moving axisymmetric baseline through physical frequency 96

[The one-profile continuation with an exact moving baseline](https://github.com/Rogerhu12/math-research-public/blob/6e48725ecb936443ca5dfea6690eff547b3fe7c8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6e48725ecb936443ca5dfea6690eff547b3fe7c8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49244253291 restores the previous .03 one-profile state, uses 48 harmonics for a,m and sets n=(K+m²)/a. The reference baseline is recomputed at each current radial metric, with its exact derivatives included in the Codazzi Jacobian. Its initial recovered reference error is 1.30341e-13 and the directional Jacobian check is 5.924e-9.

| Amplitude | Actual closed metric error, ppm | Four-label witness | Sampled focal ratio | Free radial metric coefficient |
|---:|---:|---:|---:|---:|
| 0.03 | 0.0033768401408 | 0.056838395136 | 0.7900428528 | 0.0120484328613 |
| 0.032 | 0.0061939058299 | 0.060523326977 | 0.7921061084 | 0.0139536523721 |
| 0.034 | 0.026163517674 | 0.064182906790 | 0.7941721680 | 0.0160672719636 |
| 0.036 | 0.13264862610 | 0.067812991735 | 0.7962468563 | 0.0184165499318 |
| 0.038 | 0.60837785399 | 0.071408442863 | 0.7983354668 | 0.0210364723117 |
| 0.04 | 3.0166507942 | 0.074962536638 | 0.8004458569 | 0.0239729951615 |
| 0.043 | 66.575330217 | 0.080198542423 | 0.8036275111 | 0.0289543811708 |

Only the first radial metric coefficient is free; the other two and the polar metric coefficient stay zero. The values in different rows therefore use **different input metrics**. In particular the .03 error .003376840141 ppm and the .038 error .6083778540 ppm are useful position measurements, not fixed-g refinement of the earlier three-profile tensor.

At .04 the actual error is 3.016650794 ppm, considerably smaller than the earlier physical-frequency-72 value on that one-profile path, but still too large. At .043 it rises to 66.57533022 ppm. The final independent Codazzi peak is .000826363352 while Gauss is at rounding error by algebraic construction. The leading unresolved Codazzi-m coefficient is frequency 98 near x=.84886 at .000163702858, followed by 100 and 102. Thus exact Gauss and a wider global Fourier space do not remove the angular tail. Low modes in both equations remain too. The continuation stopped at its finite acceptance gate and the research continues with local angular functions and independent mean-metric directions.

The .038 state is **83e7c25325c1040e80da6a7b2ff51818869ba70b4cd0882f33f1a093f0bf81ae**, with actual position file **c80c7773af91897c88ce5c2fe72aad6fcaf30907b94563d29252cab980fc249b**. The .04 state is **31789c1b31a7e9b366d9ba809e03ff14535433548aca1c2b79e9be55ca0c901a** and .04 positions **a841b0d7587a9dbe3cd8d0849163d4f1a4fc34d3671c50b848f14501755ab2d3**. The final .043 state is **a27eb089a1f801eb63dac1c0efdae43a9def421bc9e98a8fee4def7c9da44240**. The report SHA-256 is **ac822377d878247bd9687a808feac913f0da5d849ac5a6c1984fd304da00f3b3**. archive 16739450422 SHA-256 cdba77492d2a0944ee35169df14c3a3b050f6ea9a461c0aa918d189e00c22c52. The run took 6337.95 seconds and peaked at 11377 MiB.

Every quoted metric measurement includes the explicit waist two-jet correction and integrated angular derivatives. The .038, .04 and .043 maximum correction jets are respectively .0002996732, .0015181094 and .0315332787. The positive sampled focal margin is not a global reach certificate, and the material witness is still far below .3D.

## The compact angular supplement reaches amplitude .04 below one ppm

[The local-angular continuation](https://github.com/Rogerhu12/math-research-public/blob/ed36ca1f8f44e7b672b83cd02a699402ccdbc687/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ed36ca1f8f44e7b672b83cd02a699402ccdbc687/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49250779903 retains fourteen global harmonics and adds 3427 real compact quintic tensor-product coefficients to a,m,n. All 60 allowed steps were accepted at each of its three stages.

| Amplitude | Actual closed metric error, ppm | Four-label witness | Sampled focal ratio | Working GC peak |
|---:|---:|---:|---:|---:|
| 0.04 | 0.38916560652 | 0.082304370378 | 0.8289001183 | 0.000005217778285 |
| 0.045 | 6.8522256429 | 0.092815734516 | 0.8388127399 | 0.00002993370164 |
| 0.05 | 26.971932712 | 0.10412215308 | 0.8478544805 | 0.0001220174168 |

At .04 the actual error is **.3891656065 ppm**, compared with 51.23285 ppm before this continuation. The three metric coefficients are retuned to [-.040502780136239924,8.951196255274308e-7,.03177407415047302], so this comparison is not fixed-input convergence. The .04 raw waist position, tangent and second-jet discrepancies are 7.34024e-9, 1.05774e-8 and 2.37063e-8; the largest correcting jet is 1.10787e-5 and is included in the actual metric check. Corrected jets agree to rounding error. The marked amplitude remains only .08230437.

At .045 the actual error is 6.852225643 ppm, and at .05 it is 26.97193271 ppm. The final independent GC peak is .000123286926. The largest added coefficient grows from .05346 through .16244 to .48005, while radial-boundary and unresolved angular components remain. The supplements have not produced a large admissible sphere. Their useful improvement at .04 motivates continuing with more resolved local functions and exact Gauss, not treating their collocation equations as solved.

The .04 state SHA-256 is **d5e918c43930f2b83188888af09994113c040ee221b0d381f8c727ba43bf9a5f**, positions **babe6c3019853efb5a8a9da8e94f98d317da21281637b6c6de3fb19cd89b79a0**. The .045 state is **9b8eeb6adb0e261a0e4a3b640d5ca2abf446f6e14a319e1af09862707d93ede5**, and the .05 state **75a6b327ce5bafce653185b50b4bd813700fa6db2021383e8478baa1eb730823**. The report is **332c630e60e7d0dd534efd895321b8b9b061bb7d4a321fed549f9834647b7a5b**. archive 16739656369 SHA-256 7559ebdef4ed94c89f78da6d0846e361e8391591747f44a754e60a57971167ba. Runtime was 4124.96 seconds, peak memory 10550 MiB.

## The added analytic mean profiles still need the angular tail resolved

[The three analytic belt-profile solve](https://github.com/Rogerhu12/math-research-public/blob/5af0f5216fc85677ad63f1a3414ed991fd4fd941/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5af0f5216fc85677ad63f1a3414ed991fd4fd941/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49260633856 starts with exactly the old one-profile metric, because its two new coefficients are zero. Its angular space, however, has 28 harmonics instead of the restored state's 36. Consequently the initial complete field is **not** preserved: the restored working Codazzi peak is 2.04264e-5, compared with 1.68920e-6 on the old state's own grid. This loss of resolution must be included when interpreting the result.

One hundred accepted steps at amplitude .03 give independent Codazzi 2.402377194e-5 and actual closed metric error **1.781564505 ppm**, with Gauss at rounding error. The selected metric coefficients are [.015659849527016486,.004021232363401342,.0016104189804731427] in the new b,bv,b(2v²−1) basis; h2 stays zero. The actual four-label witness is .05678019175 and the focal diagnostic .790769243. The frequency-58 mixed Codazzi coefficient near x=.89751 is 7.57588e-6, followed by 60 and 62. Hence this run does not establish that the extra mean directions help or hurt the resolved nonlinear branch. It requires a larger angular space before continuation.

State SHA-256 **be9dbbf6e58f42f6304943068253d8005d8dbc90ee7a32e8afc563a30322fb91**, actual positions **04911d74b972a204746989c2457a74c04f0e878ab6733cdfb55ce12f7b3711cc**, report **aca7b2a7b417e4c948774798728f9541de2f3d7d734b7df4c166df60b1c608c2**. archive 16740033527 SHA-256 9e8c0869240a6666c7049ca819199e95f25cb3bde94736c18389d177da7b8fc5. The run took 1653.48 seconds and used at most 6352 MiB. The next continuation retains this complete state and extends its angular space, rather than dropping its unresolved tail again.

## Exact moving background for all four radial metric coordinates

The two new continuations use [the full two-mode solver](https://github.com/Rogerhu12/math-research-public/blob/da685b0775ef656613e9ac2e450aefb612d8b785/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/da685b0775ef656613e9ac2e450aefb612d8b785/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49266056018 and [the full three-mode solver](https://github.com/Rogerhu12/math-research-public/blob/af955fdf1eba839dc6ceb3f4b12845f74b4bfb31/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/af955fdf1eba839dc6ceb3f4b12845f74b4bfb31/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49265896493. Both now parameterize the same mean metric family by the three interior coefficients and the polar coefficient h2 directly. The whole metric is still being selected. Neither continuation is part of the frozen ninth-metric sequence.

Write
\[
 g=s^2dx^2+r^2d\theta^2,\quad s=e^h,\quad
 a_h=\frac{\sqrt{1-r_x^2e^{-2h}}}{r},\quad n_h=\frac{K_g}{a_h}.
\]
This representation is used only where the axisymmetric radicand stays positive. That is a restriction of this numerical search; a general nonaxisymmetric solution is not ruled out when the radicand becomes nonpositive. Near a regular pole the code evaluates the equivalent exprel formula rather than subtracting two nearly equal quantities.

Set \(a=a_h+A,\ m=M,\ n=n_h+N\), keeping all three remainder fields independent. The exact baseline identities \(a_hn_h=K_g\) and \(r(a_h)_x+r_x(a_h-n_h)=0\) give the three residuals
\[
 \begin{split}
 f_0&=rA_x+r_x(A-N)-sM_\theta,\\
 f_1&=rM_x+2r_xM-sN_\theta,\\
 f_2&=a_hN+n_hA+AN-M^2.
 \end{split}
\]
Thus an arbitrary representable axisymmetric metric does not have to be rediscovered by fitting its radial second form in the finite remainder space. All nonlinear GC constraints on the nonaxisymmetric shape remain.

Let \(\kappa_h^2=\kappa^2+2h_2/\text{cut}^2\), and let \(\chi=1\) for the second angular mode and \(0\) for higher regular fundamental modes. The required constant polar remainder is
\[
 \mu_{\rm rem}=\sqrt{\kappa_h^2+\chi\nu^2}-\kappa_h.
\]
Its derivatives with respect to \(\nu,h_2\) are included:
\[
 \partial_\nu\mu_{\rm rem}=\frac{\chi\nu}{\sqrt{\kappa_h^2+\chi\nu^2}},
 \qquad
 \partial_{h_2}\mu_{\rm rem}
 =\text{cut}^{-2}\left((\kappa_h^2+\chi\nu^2)^{-1/2}-\kappa_h^{-1}\right).
\]
For the regular C3 input the physical pole remains umbilic. The saved original h2 is read from the full state, not recovered from a rounded printed principal value.

Away from the origin,
\[
 \delta a_h=\frac{r_x^2 e^{-2h}}{r^2a_h}\delta h,\qquad
 \delta n_h=\frac{\delta K_g}{a_h}-\frac{n_h}{a_h}\delta a_h .
\]
For the h2 column the regular polar limit of the first coefficient is \(\text{cut}^{-2}/\kappa_h\); other mean profiles vanish near that point. Consequently
\[
 \delta f_2=n\,\delta A+a\,\delta N-2M\,\delta M
                     +N\,\delta a_h+A\,\delta n_h .
\]
The Codazzi and principal-curvature Jacobians include their corresponding metric and baseline derivatives too. The frame recovery uses the full a,m,n from these formulas.

Restoration subtracts the change of the axisymmetric background from the old zeroth angular coefficients, preserving the physical pole and the original metric parameters before subsequent solving. The radial representation of that change is fitted and its actual discrepancy is measured. The native programs first check a nonzero-metric axisymmetric sphere, then test the Jacobian at the restored physical state. Actual position checks follow every saved stage. The bounded chunks save resumable states; the results of these new solves are still pending.

## The same frozen ninth metric reaches 0.00004316 ppm in actual closed positions

**Numerical evidence at the identical metric.** [Source](https://github.com/Rogerhu12/math-research-public/blob/6c37fbd8412105d170e8377bd115cd6025e76704/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6c37fbd8412105d170e8377bd115cd6025e76704/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49263781310 retains the previous radial spaces and adds the specified local midpoint bands, extends 28 harmonics to 30 (physical frequencies through 60), and raises the polar order from ten to twelve. The three metric coefficients remain exactly [-0.024804483503863144,0.000003159077252478794,0.018593234954351723], with h2=-0.00001563263259224231 and the same amplitude window [.015,.05]. No metric fitting occurs.

There are 40339 free shape coefficients. After 33 accepted steps, the normalized GC peak is 1.6708654624247605e-9; on the independent 193-angle grid it is 1.7828310412827212e-9. The fitted amplitude is 0.029984733625330703. The actual position recovery, including the complete waist correction, gives relative operator error **4.315730461662785e-11 = 0.0000431573046166 ppm**, below the preceding 0.000164553857 ppm. The recovery uses the tightened ODE requests and maximum step sizes in the pinned parameters.

The newly recorded metric maximum is at x=0.18134954084936206, theta=0.14726215563702155, inside the explicit waist correction collar. Its three normalized Gram defect entries are [8.901768211444505e-13,-1.0577860680708042e-12,4.313083223905778e-11]. The sampled radius is 1.0429383678551063, maximum actual curvature 3.86164669180988, necessary local focal product 0.8054918995978534, and four-label diagnostic 0.05994491526861864. The raw waist position, tangent and second-jet discrepancies are 1.5797363417391352e-12, 6.108898109591365e-12, 2.23670804100351e-11; the largest correction jet is 2.172317992155115e-9.

The leading independent remaining Codazzi coefficients are frequency four at x=.1387712594, 1.31633e-9, and frequency two at x=.3853296460, 1.28664e-9. The largest Gauss coefficient is frequency four, 4.23992e-10; frequency 62 is 1.04023e-10. The residual stagnates within this finite radial space before the requested 2e-10 GC threshold. The next refinement therefore targets those radial bands, rather than repeating the same solve. This is still a small-amplitude static input. It supplies neither macroscopic displacement, a changing image, nor a whole-domain reach certificate.

Resumable state SHA-256 71cf0506df1326366b7e2e9ef590e99e4502061a677a513c916d3df874dcae43; actual positions cab66a052b19be6c9333f5abb5f10f55ac9063b0c944d000c25e1b46af0ce654; report 36c2716be2e9c09daa89a48872ad834bba275d506aef94f83a10aea63788b8ba; archive 16743421149 SHA-256 81c514f1da029396a1b59e9cc7272bc55f547fcb1ac27a083ede151c6133c80e. Native elapsed time 2668.04 seconds, peak memory 14526 MiB.

## Local angular fields lower the complete frequency-96 branch at amplitude .038

**Numerical evidence with the metric still free.** [Source](https://github.com/Rogerhu12/math-research-public/blob/1f81234628275d0922f33c22cdee3a2cd8ef0d50/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1f81234628275d0922f33c22cdee3a2cd8ef0d50/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49264204149 retains all 48 global harmonics of the one-profile .038 state and adds the compact a,m quintic fields on x in (.58,1.06). The local radial and angular partitions have 32 and 64 spans. The mean metric coefficient remains free; Gauss determines n exactly from the actual a and m. Both local angular derivatives enter Codazzi and the actual frame recovery.

The state has 26547 variables and uses 161 angles in the working grid. After 31 accepted steps, the normalized Codazzi peak is 0.0000025101977072167976; the independent 225-angle check gives 0.0000026878730235416977. The Gauss defect remains at floating-point roundoff. The actual recovered closed-position metric error is **5.311325045070083e-8 = 0.0531132504507 ppm**, compared with 0.608377854 ppm before adding the local fields. The radius is 1.0354550606981472, actual curvature 3.8548133468298325, necessary local focal product 0.7982971976043424, and four-label diagnostic 0.07140850195921591.

The sole free metric coefficient moved from 0.021036472311744225 to 0.02103645655266115. Thus even this small parameter change means that the comparison is not fixed-g refinement. The other two coefficients and h2 remain zero. The largest waist correction jet is 0.00044949346749945107; although the actual Gram error fell, this second-jet quantity did not fall. No C2 convergence is inferred from the Gram improvement.

The remaining independent Codazzi coefficients are spread across modes 24,26,28,30 near x=.7994 and a frequency-two component near x=.3976. The largest listed coefficient is 3.16659e-7. The bounded solver chunk ended at amplitude .038 after 2574.90 seconds; it did not fail the 5e-6 continuation gate. The next solve starts at .039 using this saved complete state. The sampled geometry is not an all-domain reach proof, and the material displacement remains much too small.

Resumable state SHA-256 da85c9c2f49dd21ef4abf431d3ee0e7242249014a7556314cf8104f2cf8dd79b; actual positions 61437a17613880dd163df90075a45395191b766e75830fcbc4fef6be06c6928a; report 0bf85943460b8750fe8717c59c83941edebd26984532934fd6a0cfbad9869efc; archive 16743041684 SHA-256 b49d09cc09f00924e6a960f871569e4514b5073fb29980f91babd3a9e57143fb. Peak native memory was 15289 MiB.

## The complete moving metric background passes its native gates and gives .24299 ppm at amplitude .04

**Numerical evidence, with all four metric parameters still free.** [Source](https://github.com/Rogerhu12/math-research-public/blob/da685b0775ef656613e9ac2e450aefb612d8b785/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/da685b0775ef656613e9ac2e450aefb612d8b785/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49266056018 uses the algebraic moving-background representation derived above. The nonzero-metric rotational baseline has normalized GC defect exactly zero in floating-point evaluation and actual recovered metric error 1.6265222502198888e-10. At the restored nonaxisymmetric state the directional Jacobian defect is 3.1953482370911807e-8. These checks include the independent polar coefficient and its effect on the leading mean.

At amplitude .04, 73 accepted steps give working GC peak 0.000001334963459830639 and independent peak 0.0000013348954812643867. The actual closed-position comparison, including all waist jets, is **0.242986279724 ppm**. Its peak is at x=0.17699715186897738, theta=0.04908738521234052. The radius is 1.0540653370871076, actual maximum curvature 3.9327130678185553, local focal product 0.8290673050994077, and four-label diagnostic 0.08235569073997179. The maximal correction jet is 0.00001100216289745548.

The resulting three metric coefficients are [-0.04091422682293296,0.000012701902857832482,0.03201440236841973], h2=-0.00007007173380715768. The polar mean is 0.849514548399982 and anisotropy 0.08589301652301903. The remaining independent Gauss tail starts at physical frequency 58, with coefficient 4.87683e-7 near x=.82997; frequencies 60 and 62 follow. This is finite angular truncation evidence, not a geometric obstruction. The bounded chunk ended while the 5e-6 continuation gate was satisfied; the saved state is continued at .041. The enlarged nine-profile calculation is a separate nested input family.

The new representation still restricts the current rotational background to have positive squared azimuthal curvature. It does not establish that all suitable metrics obey that restriction. Neither the sampled focal test nor the small material witness completes the topic.

State SHA-256 6ab2667cabf8a6e8c1bcaa7256306aad2a67624957efc599b8c8b6f6eff3f924; actual positions 045f8991f560a8de869730b37cb53da6af2569eb89adcd3b32ac8dbd99431212; report ed247f27bddd13a89726e53ed292185b5ae5905cf6f0d3a3492a5c864cc712b6; archive 16743142433 SHA-256 1bf84af0f13f12a4b4a986c2c3f3ea14895726648bdc2825eedff8905de17aac. Time 2462.51 seconds, memory 9019 MiB.

## Three belt-analytic metric profiles at frequency 96 give .003315 ppm

**Numerical evidence in a free-metric family.** [Source](https://github.com/Rogerhu12/math-research-public/blob/247070e75cb6970bda520a28cdb514006597f6ab/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/247070e75cb6970bda520a28cdb514006597f6ab/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49266581213 restores the previous three-profile amplitude .03 state without discarding any of its 28 harmonics, adds the missing harmonics through 48, and retains the exact moving rotational baseline and algebraic Gauss equation. The radial profiles remain b, bv and b(2v^2-1), with v=(x-.67)/.30 and b=exp(1-1/(1-v^2)) on |v|<1; h2 remains zero. They are analytic throughout the reference negative belt, with smooth cutoff outside it. The eventual actual transition locations must still be checked before using an analytic-belt theorem.

After 51 accepted steps, the working Codazzi peak is 4.875086283276763e-7; the independent 225-angle peak is 5.765871074485178e-7. The actual complete corrected-position error is **0.00331475336068 ppm**, compared with 1.781564505 ppm in the lower angular space. The fitted coefficients are [0.015868127835036844,0.0042608977568746355,0.0016925101154508996]. This changes g, so it is not a fixed-metric refinement claim.

The actual sampled radius is 1.0334266243423087, curvature 3.826177698928439, local focal product 0.7908147807074879, and four-label diagnostic 0.05677657248429109. The maximum waist correction jet is 4.1716687632087357e-7. The computation ended at its bounded chunk, after 2427.87 seconds, while satisfying the continuation gate. The next state is sought at .031. The geometric and macroscopic completion gaps are unchanged.

State SHA-256 b6044c7f267831d15e7cc1afe6fcde4f50c4469ba8df25d8a88640b4613d3faf; actual positions 28767f7490a6d47a7e113062692a8eaba4ee57aad8128a8b682917af97fdd554; report a69668ee76be702adce6591b716b07948a7f08f6f33bcd1b7769a8797f4d3c8d; archive 16744390545 SHA-256 bad9951a9d5038400db0a4894c4b1416a9c76ec82b9ec29b22ce3881ac38f38e. Peak memory 13372 MiB.

## An actual two-meridian chord replaces the waist coefficient as a continuation load

**Exact implementation formulas and numerical evidence for their evaluation.** This specializes the existing [marked-path adjoint](../results/R935-fixed-metric-Gauss-calibration-and-a-finite-right-inverse-for-weak-Codazzi-moments.md) to the present complete sphere; it is not a new abstract development theorem. On either mirror meridian, measure the reference radial variable $t$ from the north pole. Put $s=e^h$ and let $n_j$ be its actual longitudinal shape entry. The planar Cartesian frame satisfies
$$
 \psi_j'=s n_j,\qquad R_j'=s\cos\psi_j,\qquad Z_j'=s\sin\psi_j,
 \qquad(\psi_j,R_j,Z_j)(0)=0 .
$$
At the fixed material station $x_*=.69$ let $t_*=L-x_*$ and $Q_j(t)=Z_j(t_*)-Z_j(t)$. Direct differentiation and reversal of the integration order give
$$
 \delta R_j(t_*)=\int_0^{t_*}
 s\{\cos\psi_j-n_jQ_j\}\delta h-sQ_j\,\delta n_j\,dt .
$$
The new row includes the exact moving-background derivative, the independent polar parameter, all nine interior metric profiles, and the derivative of the canonical linear correction through the now-free waist amplitude. It therefore differentiates the actual meridian position, rather than an entry of the formal shape matrix.

The station is outside the explicit waist correction collar. Half-turn symmetry gives actual opposite-point chords $2|R_0|$ and $2|R_1|$. Under a quarter material phase the first pair maps to the second, so every rigid registration has maximum error at least $\big||R_0|-|R_1|\big|$. The two current radii are positive. Thus their signed difference, with its chosen sign retained on the continuation, is a valid material-displacement lower-bound load for the associated static material phase. Pure phase still has zero image change.

[Source](https://github.com/Rogerhu12/math-research-public/blob/bde3be98c7540d88ecb8660cc82dfa18ca13589d/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bde3be98c7540d88ecb8660cc82dfa18ca13589d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49275569370 evaluates radii 0.610593662622244 and 0.5399941330615368, giving the true half-chord difference **0.07059952956070725** at amplitude 0.04. The complete-state directional derivative is 0.6404266065644543, with centered finite-difference discrepancy 3.2758088963635856e-7; the metric-only direction gives 0.10004109687456404, with discrepancy 6.419730916307209e-8. These are numerical checks, not interval derivative certificates. The new continuation tightens this scalar ODE and quadrature, additionally compares the two radii with the independent full Cartesian frame, then imposes increasing actual chord targets while freeing the old waist coefficient.

The first run is a diagnostic only and does not produce a larger sphere. The continuation keeps the curvature gate and records full position recovery at every saved stage. Its exploratory GC gate is explicitly looser than the required final metric tolerance; no such exploratory stage is counted as a completed solution.

Report SHA-256 95c55a63fd86434debe42f323507cd07a9327510c143a6e07a4b29caf1a98bfb; archive 16744857382 SHA-256 2747dcf684bd3394c5843e4bc90ed6732b1904a0b6202942156fbc3773f2d969. Native time 124.73 seconds, memory 9090 MiB.

## 九个内部剖面在完整动态基底上的幅度 .04 续解

[源码](https://github.com/Rogerhu12/math-research-public/blob/ae6d532ecb631bbe1586a60eca7efd2b83fcd80d/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ae6d532ecb631bbe1586a60eca7efd2b83fcd80d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49270243801；archive 16747780171 SHA-256 a23697e2a20502ab3452ad1c93b6bfe6d9f3b16589a19f82dc07143df3474831。这是完整三分量形算子、28 个谐波、九个内部度量剖面加独立极点参数；原三剖面嵌入新族时新增系数全零，未删旧自由度。非零度量的旋转基准 GC 为零，实际恢复误差 1.706713e-10；恢复态 Jacobian 差 2.955568e-8。

85 次接受更新后，幅度仍 .04。工作/独立 GC 峰 1.17804994e-6 / 1.17867725e-6，独立 Codazzi 峰 4.20048762e-7。实际笛卡尔位置（含腰部二喷校正）完整相对 Gram 峰 **2.1027349893350477e-7，即 .21027349893350477 ppm**，位于 x=.17699715186897738、θ=.04908738521234052；半径 1.0537362884002035，最大主曲率 3.9321662948540386，必要焦比 .828693263382375，四材料标签量 .08235278630788213。腰校正二喷最大 .000009557825418643473，不能据小 Gram 推断其二喷收敛。

终态内部参数
`[-.04272506936827095,.000028241221419154414,.03183199471026904,-.008756968386749392,-.0024685564471117454,-.0050036226587881535,.00018612971281222412,-.0007521405304108325,.0012544650115481298]`，
极点参数 `-.00014560035993726995`。这是**自由选择 g**，不是冻结 g 精化。最强 Gauss 尾仍为物理频率 58（4.26149119e-7，x=.83274414），并有极端基本模残差；只扩内部剖面未消除形场截断。

状态 SHA-256 `262f5ca5b8449ac5f648ba8b64536ee1b3aac27687397618f7283c25e2d246d0`；实际位置 `146d101df086f1cb55c7850fc0d063ca2173bbbfad9d0187c452872a42f1b724`；报告 `3719026618f08168c0cffbe33c3056f691683aae0927611772025b7e49bf7867`。2484.21 秒、峰值 9082 MiB。分块结束时已满足探索续步门，下一块从 .041 开始，不继续消耗在已经低于 1 ppm 的 .04。全时固定 g、宏幅、真实 reach 和真换像仍未完成。

## 冻结同一 g 后径向加密的实际误差没有再降

[源码](https://github.com/Rogerhu12/math-research-public/blob/faaa83619b1d2abfbd7bd93b336bb6dc51d6358a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/faaa83619b1d2abfbd7bd93b336bb6dc51d6358a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49273079435；archive 16745780369 SHA-256 65a77b511316af3a94cbd317af18a7bfca7e5d180cafd388b0b2e7dd9c51e36e。继续保留此前所有结点、30 谐波和 12 极点项，仅增加 [.12,.16]、[.38,.39]、[.55,.58] 的嵌套结点。三个内部参数和独立 h2 原值全部不动，幅度只在原 [.015,.05] 窗内自由，终值 .029984733607463745。

6 次接受更新后的工作 GC 峰 1.320584730132757e-9，独立峰 1.4079653237630066e-9（上一轮 1.78283104128e-9）；独立 RMS 6.49673210954403e-11。可是实际位置的完整相对 Gram 峰是 **4.33077079606601e-11，即 .0000433077079606601 ppm**，比上一轮 4.31573046166e-11 略高，**没有再改善实际度量**。最大点 x=.17893154697137056、θ=.14726215563702155，规范化三项 [-6.432632204678157e-13,-1.2242441971349586e-12,4.3273606920024577e-11]，仍在真实腰校正领内。

实际半径 1.0429383678570319、主率 3.861646691744106、必要焦比 .805491899585621、四标签 .05994491524010656；腰二喷校正最大 2.1788465476291208e-9。独立 Codazzi 峰的主要残余已移至 x≈.2896 的四次模和 x≈.3777 的二次模，Gauss 二次模在 x≈.39743，角频 62 尾约 1.043e-10。把所有残差一起压低仍不是对实际 Gram 峰的直接控制。

保存状态 `efc9bc94e067fc1e37feb582f0196672d2de2202d2d34ed1961b471385026391`，实际位置 `abfd3ab63ea96431818b8e0e9eaff48bfbb26eb03d4d5dd336dba402c91219ab`，报告 `7fa8450a0bfbd1c1e3276d292db66fa9b91c5492419113dd324bd01d57314240`。918.32 秒、14679 MiB。停止理由是当前离散步无法再降工作目标，不是求解容差达标。已建立的同 g 精化证据保留；后续采用真正场的 Gauss 校准及实际位置误差/标记控制，不能把本轮称为达到机器容差。

## 原三剖面大步续幅 .04 → .05 的独立失败点

[源码](https://github.com/Rogerhu12/math-research-public/blob/90a579496823f25c34b6e895a28a912984d0a94d/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/90a579496823f25c34b6e895a28a912984d0a94d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49241014344；archive 16748367354 SHA-256 9266579ac346c4df9f696dd1d30928f4d41978b81a0605436a9a95f90da6abe7。此任务早于动态基底和九剖面改进，用完整 28 谐波、三个内部参数和独立极点参数，重新构建每次正规矩阵。它允许实际形场角向主项过零，并没有使用 n=(K+m²)/a 的正性限制。

| 腰幅 | 接受步 | 工作 GC 峰 | 实际完整 Gram（ppm） | 必要焦比 | 四标签量 |
| --- | ---: | ---: | ---: | ---: | ---: |
| .04 | 80 | 1.2024782845e-6 | .22312607536836776 | .8290352730365818 | .08233109934571968 |
| .05 | 30 | .00020346183486275575 | **42.60849808461949** | .8474875843593805 | .10420375368719152 |

幅 .05 的独立 GC 峰 .0002252265471955742、Codazzi 8.086183834516894e-6，实际主率 3.989603883100995、半径 1.0621199612687549。腰二喷校正最大 .0021024502066779582；它已不在 1 ppm 内，未继续执行更大预定幅度。终态 g 参数 [-.044571993041765456,.00023195921594413953,.039636793086617494]，极点均值 .8833252536236003、各向差 .1098700918583898；整个搜索没有冻结 g。本计算只排除当前大步和截断达到验收，不排除更密续步或改变输入。

两状态 SHA-256：.04 `195021a35a6b608590421b0346f2da2de9560c8df600bd8c489f9e84350debae`，.05 `7672e79f2aba16f7d93b135f3da53254aab590d6cf09f2dbd465cec2a8c0fdf5`。实际 .05 位置 `dca164dfa9ce275cf0f4e42cc2c5f87906f4b4ca43b657aab36e6ef826848c69`，报告 `55eb0d0f07da91fc2d9a1b0981dcb6bce634db98d7ad0cccd0d8c171f49984b4`；13284.94 秒、14944 MiB。动态九剖面的小步续解及真实弦控制已经另行启动，避免重复此 .04→.05 大跳。

## 完整动态三剖面的小步 .041 与 .042

[源码](https://github.com/Rogerhu12/math-research-public/blob/6d4b180d96b1a12cb0778eedabd9bee17bec2d59/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6d4b180d96b1a12cb0778eedabd9bee17bec2d59/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49274056436；archive 16747808374 SHA-256 e59a5b5178a3056ebec1320410133381be4887e15a8be6d68029cad7b420d000。恢复非零态 Jacobian 差 3.410487788e-8。保持全部 28 个谐波及四个自由度量参数，从已完成 .04 继续，未缩小空间输入。

| 幅度 | 接受步 | 工作 GC 峰 | 实际 Gram（ppm） | 四标签量 | 必要焦比 |
| --- | ---: | ---: | ---: | ---: | ---: |
| .041 | 24 | 2.562801335810886e-6 | **.5024323145215999** | .08476475469481098 | .8308602547148256 |
| .042 | 19 | 6.792466789385211e-6 | **1.6831310769072956** | .08718445823498039 | .8305541709422485 |

.042 在本次分块时间点保存，并未满足探索续步门；独立 GC 峰 6.8157301420121194e-6。实际误差峰 x=.02590707726419458、θ=.04908738521234052；半径 1.0588596666968384，主率 3.9219275087377747，腰校正二喷最大 .00004393101379387976。其主要方程峰已经变成 x≈1.402 的极侧基本模（Codazzi 6.538e-6，Gauss 4.756e-6），不应只增加高角频来处理。末 g 内部参数 [-.0450816500502767,.0022818830331050133,.03598569848405551]、h2=-.00000226664764940107，仍为自由 g 选择。

状态 .041 `a11c149d922e5fcd519dab233a5630df4160b5254047f282e2c81ed8818a8f9a`，.042 `8a7b161a0aa10a78cd2d8056d706359f9f44e9ee008a77c059d12c1549b661b7`；对应真实位置 `49eafcaa2e5c7764090add7feddafc096e66aab9e735dfba1666c8f1979928a4` 与 `3da99ff8a37de0e4d17ce073e41c901268d6493f01f998b2f7f5bf1fa7636f68`。报告 `3e8da1d74fa8ff21296bca4ef32ace0dec4d655d00a06f9bb8bc6d404f876804`；2427.46 秒、9039 MiB。下一块保留 .042 的全部状态并加极侧径向结点，先闭此幅再向上续；不能把 .042 当作已过 1 ppm。

## 96 物理角频与紧支角向场续到 .039

[源码](https://github.com/Rogerhu12/math-research-public/blob/8e2fb4f92766d4333428dfc91f1a98c0ed0308ae/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8e2fb4f92766d4333428dfc91f1a98c0ed0308ae/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49272938927；archive 16747732907 SHA-256 cec4d6c9caa79ac08083c1343ebd85ff908604c7be7bb40b77d6d508f7580585。完整恢复上一轮非零局部场，恢复态 Jacobian 差 3.128479224e-8。48 全局谐波与径向 32 /角向 64 的紧支 a、m 场都保留，n=(K+m²)/a；此表示仍有 a>.025 的额外限制。

25 次接受更新到 .039，工作/独立 Codazzi 峰 4.512284460287729e-6 / 4.3209443062653695e-6，Gauss 为舍入量。**实际完整 Gram 1.0524216292385941e-7，即 .10524216292385941 ppm**；半径 1.0359755560999628、主率 3.857944749740926、必要焦比 .7993472915031575，四标签 .0731914004400063。实际腰校正二喷最大 **.0010189093050727016**，其增长必须保留，不能仅据度量小量声称 C² 精化。局部场峰仍有 x≈.7994 的频率 24/28 约 3e-7，另有 x≈.39758 的基本模。

首内部度量参数 .022461675839449205，另两项及 h2 为零；g 继续改变。状态 SHA-256 `5eb703fac416bb04137e6a08dc7016cbc58bd348becdd4a057999eaccf87101e`，实际位置 `d70c178769d5ff34f5411cd4a53bdf2fac8efe1031c78c3b026b57c50d52495d`，报告 `60c0c28c2c44f66a3f8fcb7e52e917ffcd939387e8da16f4c0f877c4049799ca`。2518.77 秒、15278 MiB；分块已过探索续步门，下一块从 .040 开始并保持内存预算。全幅和全时结论尚缺。

## 已有 R935 余因子校准接入实际闭球：代数及全导数通过，未经联算的 Gram 变差

本段复用 [R935 已证校准](../results/R935-fixed-metric-Gauss-calibration-and-a-finite-right-inverse-for-weak-Codazzi-moments.md)，不另立相同定理。实现入口 [源码](https://github.com/Rogerhu12/math-research-public/blob/3cf4cf0e91875a1ef64d277f867ff7a2f0a598b8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3cf4cf0e91875a1ef64d277f867ff7a2f0a598b8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49281225828；archive 16746809531 SHA-256 508743b3894f22f58eef58e96b0e977e10cdbb5ad0ebbf48fdd45cde38a51135。完整保留九剖面 .04 态的三个形分量，物理场为 B+λ cof B，其中 λ 取 R935 的稳定根；Gauss 恒等式无需除以单个 a。校准的一阶空间导数及二阶角导数都用于同一实际位置恢复。g 参数未改，未作优化。

含 a=0 与抛物原始矩阵的代数检查：det B−K 为 1.11022302e-16；一、二导数独立差为 8.34946e-11、5.46820e-7。全恢复态 Jacobian 差 3.15948170e-8。独立网格 Gauss 峰 5.77203713e-16，Codazzi 峰却增至 .00013925613608015854，主要是 x≈.39608 的低模导数；这说明消掉代数 Gauss 缺陷本身不控制 Codazzi。

实际含腰校正 Gram 是 **1.8423584425613774 ppm**，高于原未校准 .2102735 ppm；实际半径 1.0537362879808552、主率 3.932166293855337、必要焦比 .828693262842112，四标签 .08235280125391671。最大误差 x=.03481911184307752、θ=1.4971652489763858，腰校正二喷 .0005474961628770814。故目前仅通过表示与导数检查，不通过 1 ppm；后续必须解校准场自身的两条 Codazzi，并检查其完整位置，不能把机器级 Gauss 残差称为机器级实际度量。

保存原始控制态 `cdac4ccb3dcd161896315eaa238d38d037c4115e593d97f94e8ccf0dfff8710d`，实际位置 `a8dc0c5eb69f687c66297eefe5e78a53804b5b8b69670a9df7ca623c0a6f1e19`，报告 `92e21b27b5afa05adaeb66c1e3c5348f02fa3683f592a1177a43097c81039369`；78.25 秒、6412 MiB。本表示仍要求可用的旋转基底和 R935 根的判别量正，未声称覆盖全部形场。

## 真半弦约束的独立位置检查通过，但首个 .075 靶未闭

[源码](https://github.com/Rogerhu12/math-research-public/blob/226cedda5c3cc18a09b96669fb12dc0b8075884f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/226cedda5c3cc18a09b96669fb12dc0b8075884f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49277038446；archive 16746534682 SHA-256 34abc0f12b8d73db67fea0f95ce0651810cb65c103c67d085729214b9f737206。两真实镜轴经线取 x=.69，位于腰校正领之外；控制量是其半弦半径差，非腰幅或切向角。加严经线 ODE 和二十阶分段积分后，恢复态值 .07059952955837034，实际两径 .610593662618489、.5399941330601187；独立完整笛卡尔恢复得到 .07059952956584947，两者差 **7.47912842768983e-12**。全方向/只动 g 的伴随梯度检查差 2.36180724e-8 / 1.46190678e-8。

放开腰幅、九个内部 g 参数和 h2，30 次接受步后的真半弦 .07499904920120426（靶 .075 尚差 9.50799e-7，未过既定 1e-8 门），腰幅 .04106968889503746。工作/独立 GC 峰 .00010979106133161643 / .00010973503634311866。**实际 Gram 37.41884737964714 ppm**，未过 1 ppm；真实半径 1.0779469544532232、主率 3.8316082876648343、必要焦比 .8260540968692076，四标签 .0869929079004635；腰校正二喷 .00035614402592273886。最后两步分数 .03125、.001953125，暂有强非线性/目标权衡，不能把控制量接近靶当成闭解。

终态内部参数 [ .10743652106113348,.011401378807707698,.04597202287877763,.3218777888246626,.25461508301356883,.19787780634437208,.1037937613789128,.05176043581742574,.013947072456524802 ]，h2=.001679416015844318。全部空间方向仍保留，但 g 尚在选择。状态 `555b9155d5aa97a697397a219132d378c63de255d1c9b9685832c217489ae71d`，位置 `8c2a9173c43038e2578b249dde9616b39fc8b97ef79e5a4324a7389608bd890b`，报告 `e0d7d43d8c928672498a2831f9996d7aa01b3ef341232125c72a9d6017c24d59`；1477.48 秒、9090 MiB。

继续原态的闭合优化；并把同一真实半弦梯度通过 R935 校准的全导数传递，另检校准场的真实半弦后再续。这里纯角相位仍不改变像，δE>0 的转移问题独立保留。

## 解析负带三剖面在 96 物理角频下续到 .032

[源码](https://github.com/Rogerhu12/math-research-public/blob/31dddc3dd98c4cadb8f6acab6dee4bc9b49d0e2a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/31dddc3dd98c4cadb8f6acab6dee4bc9b49d0e2a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49276321524；archive 16749846338 SHA-256 49d4845754b27eb71960d4ec2018f173c7b6dd859674f061b6b4c4f11fbe0756。三个剖面均在参考负带内解析，极点 h2 固定零；整个三个内部参数仍在选，并非冻结 g。48 个全局谐波、实际位置和两条 Codazzi 均保留。

| 幅度 | 接受步 | 工作 Codazzi 峰 | 实际完整 Gram（ppm） | 四标签量 | 必要焦比 |
| --- | ---: | ---: | ---: | ---: | ---: |
| .031 | 28 | 5.509977527433584e-7 | .004678064602359216 | .05863795738962512 | .7918885046966859 |
| .032 | 28 | 6.293588335796081e-7 | .0054910746921009165 | .060516660252220654 | .792838185859912 |

.032 独立 Codazzi 峰 7.462005645128646e-7；Gauss 保持舍入量。实际半径 1.0339237816437308、主率 3.834122978579034、腰二喷校正最大 .0000012879305009150244；最终参数 [.020379103753368297,.004534765758152968,.006071252394844828]。这些离散实际误差有较大 1 ppm 余量，下一块从 .034 起，将每幅接受步预算缩至14，依原探索门决定能否继续；不在 .032 反复精化自由 g。

状态 .031 `d085c2ed83e52a7b177cdd0742898ff4efe2720534ca2a53e107850fe13681bb`，.032 `90d70192e38cc6b4d2ce96cb92108a8a2736197984355996a7732a716efdb9e5`；实际位置分别 `6a7e2c8b6cf66892addd10d3c8b3b6f94190f5e83cc8234812f6330c048e48c6`、`d6312bae226a328818fb6439045c4d6447752469f31208d0e4c2cf47ef2cf210`，报告 `0f9470cb91fc103f41387dea239e838f791dd92b5ea4c9d5cd0aa4fcbacec0a3`；2413.40 秒、13372 MiB。负带是否保持所需全区、全域误差、宏幅及真实换像转移还须另核。

## 早期 72 频有理大步 .04 → .05 同样未完成

[源码](https://github.com/Rogerhu12/math-research-public/blob/6c011edaaf6f1fce5c5dae66afef4af5ab6dd736/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6c011edaaf6f1fce5c5dae66afef4af5ab6dd736/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49242153226；archive 16749431675 SHA-256 08b49f4c5883a810d5fc4a5ce4d7b5d63d8afcedd34c80d37ae99531bc8c018c。该早期任务用 36 谐波、三个内部剖面及极点度量变化，n=(K+m²)/a，100 次更新后才进下一幅；不同于现有更高角频、紧支方向或真实半弦小步程序。

.04 100 步后工作 Codazzi 3.3708304967964465e-6，**实际 .20560545369309418 ppm**，必要焦比 .8283027241392072，四标签 .08218265810503862。直接 .05 再作 100 步后，工作/独立 Codazzi .00106207357982875 / .0010634365568163687；**实际 266.1541943441148 ppm**，半径 1.2010839617865627、主率 4.019911673051169、必要焦比 .9656502876600696，四标签 .10418017389384526，腰校正二喷 **.020863806370585825**。极点均值漂至 3.825373043062462，各向差 .19453863150164752；这是真正的非线性输入漂移，不是达到误差门。

两状态 `6a664896e9a1b7661e61b6d2f1bca691590e85521387e63c3466884842ba7965`、`a933122e0a7a9dbd16f57401c6650a642293f22eafa9a584c1da80a27921d5b2`；.05 实际位置 `6d17c05e42a8f3c8cec2a24d852565277caab8b61afa729a4f0cff1159ea152a`，报告 `d41cd344a4503bbc2edab05871f9fa6dbf60cc8245883298181dffb6db88ebf6`；13900.70 秒、14959 MiB。仅登记此旧截断与直接大步失败；后续已改变为更高角频、更多度量形、校准表示以及受控真实弦小步，未把该点宣告成几何不可能。

## Nine profiles at .041 and .042: the second stage fails the actual one ppm gate

[Pinned complete nine-profile continuation](https://github.com/Rogerhu12/math-research-public/blob/37bdf1f1ec3a40c566232b3426b2b92dc41bbdf7/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/37bdf1f1ec3a40c566232b3426b2b92dc41bbdf7/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49280488897. Starting after the already completed .04 stage, 28 accepted steps at .041 give a working Gauss–Codazzi maximum 2.71584933785e-6. The separately integrated and waist-corrected actual Cartesian surface has sampled relative spectral error 4.58686978172e-7, focal diagnostic .83516461097 and four-label diagnostic .08443890547. Its state SHA-256 is ef7e2b315ee6981cbc752549ec0a8273d26b70f9bb1c2fbfb06e114ece1978f0 and positions SHA-256 951ed90f418b4f655e253417b28700b970b3f96e0a0a789d2771dd1d579ff353.

The next 28 steps at .042 give working maximum 7.00328548859e-6 and independent maximum 6.43660755122e-6, but the actual metric maximum is **1.39407218527 ppm**, near x=.1828003372, theta=.6381360078. The focal diagnostic is .84212940273, and the four-label diagnostic .08668327982. The state is 03a72112a380b41a2d245c027cd74a2a9a941b02b7529ee52069758a58811a29 and positions 603bb5030bb5f7aee52cf689cd9594b03e65acc581370c79f3b8a73a98530f82. The actual C2 waist correction has maximum jet 2.98817581918e-5. The run stops at its advance gate; the .042 stage is not accepted as a one ppm result.

The report SHA-256 is 6b1007cd112301727d6c7971409c4b8ae361a4b6bc5f035654b89ced513aed60. Archive 16751067686 SHA-256 5c80ec8f76cdb4abb01c94f86c73f2c18fa6cf90a1cd907869291248df11a143. Total time 2072.526 seconds, peak memory 9085 MiB. The ten metric controls change during this search; this is neither fixed-g refinement nor an all-time certificate. The next representation controls the actual position Gram matrix directly.

For the independent thick-motion route, the [seven disjoint physical patches](../results/R940-seven-simultaneous-changes-of-real-position-on-the-thick-142-link-motion.md) now certify **76.65 ppm** on the whole material–time domain. The sharper test changes only the common comparison tensor. I checked that the 372 changed pairs cover every originally unresolved pair, that the 11868 exterior pairs retain their bounds, and that the final pair (111,76) is covered by the new 76.65 test. The [radial material-only change](../results/R940-the-original-forty-span-images-below-77-25-ppm-by-moving-only-the-radial-material-coordinate.md) separately gives 77.25 ppm on the old images, with the complete finite coordinate change and its neighboring-span remainder enclosed. Neither supplies the missing one ppm result.

## Cofactor Gauss optimization: exact determinant is not exact actual metric

[Complete cofactor shape optimization](https://github.com/Rogerhu12/math-research-public/blob/ca49b019ffb3ba7d34415278e678c563cef49692/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ca49b019ffb3ba7d34415278e678c563cef49692/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49282485432. With all nine internal metric profiles and the polar metric coefficient free, 28 accepted steps at amplitude .04 reduce the sampled working Codazzi maximum to 7.66503488656e-6; the independent value is 8.60014693914e-6. The calibrated determinant error is below 5.8e-16. The independently integrated, waist-corrected physical map has relative spectral error **.396244594403 ppm**, focal diagnostic .82874299095 and four-label diagnostic .08235181495. The actual metric peak is near x=.03481911184, theta=1.54625263419. Its C2 waist correction has maximum jet .000164393451481.

Thus solving the new two-equation representation lowers the 1.842358 ppm initial projection error, but has not improved the original unprojected .2102735 ppm state. Neither determinant roundoff nor this finite Codazzi residual implies fixed-g convergence. The run ends at the working advance gate before .041.

State SHA-256 105f6186ba5fc0a650db0fa6959365c5d07e23b3e091144d421b1915a161d1ae; actual positions fb3d21505bb818918d2a8fc10d62503b7cf6cb0d0ae25e86498e71d92b38b4ee; report a70ce6c68010d764eb0a0d70bf452c7e4c26d28a8e3f1f155225652ce7c52410. Archive 16751066260 SHA-256 2db7f705903ae77269fe32f0676dbbb935c43b866857eb5d8285c3cfbf81d14c. Total 1018.627 seconds, 6374 MiB peak memory. This is a sampled static closed-sphere result with a metric still being selected. The actual-position formulation is the next independent control of the physical error.

## The 96-frequency shape with local fields at .040

[Rational full-field continuation after .039](https://github.com/Rogerhu12/math-research-public/blob/3fa88e89791c35e214f0b6fda0ef164cad7b746b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3fa88e89791c35e214f0b6fda0ef164cad7b746b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49281673296. All 48 global angular shape harmonics and the 32-by-64 local angular field are retained. At .040, 28 accepted steps give working Codazzi maximum 9.11367459996e-6 and independent maximum 9.58078059081e-6; the Gauss identity remains at roundoff. The actual corrected Cartesian map has sampled relative spectral error **.215227605105 ppm**, focal diagnostic .80040673151 and four-label diagnostic .07496295797. The maximum C2 waist-correction jet has grown from .00101891 at .039 to **.00227067703**. The free first metric parameter is .0239728815406; the other internal metric parameters and polar parameter are zero.

The run ends at its working accuracy gate without starting .041. A larger true-position error and waist correction despite a very rich auxiliary shape space motivate the direct actual-metric solve. There is no fixed-g convergence assertion.

State SHA-256 621382df1c2cdac8360f99ae6b30ec6be48219271368ecface8fdd8c093b8fab; actual positions d6d41658875ca8862c5437b7a085d27e8a260bad813230ca2ee486bf713fb09e; report f4cb7dc085ae733f5504644bc0e0dacc5f3d34fb3d9d066ab2af844b39a377fd. Archive 16750972832 SHA-256 9517486545448c7dfb1a7ff965405f5bfe951f9abdc292b3b638754d40b3dfc7. Total 1533.665 seconds, peak memory 15288 MiB. All metric, curvature and displacement numbers in this section are finite-grid diagnostics of one static input, not a whole-time certificate.

## The frozen-metric cofactor chart does not improve the recovered Gram error

[Frozen tenth-order pole and 30-harmonic cofactor trial](https://github.com/Rogerhu12/math-research-public/blob/f2d958cee95d170d4c43bdc1a1def1d3d8cf26a1/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f2d958cee95d170d4c43bdc1a1def1d3d8cf26a1/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49283801388. The run preserves the union of all restored radial knots and all four fixed metric parameters. It accepts 24 steps, ending with working Codazzi maximum 5.38842753096e-8 and independent 5.40036590570e-8; the calibrated Gauss error is below 5.8e-16. The raw shape control moves to .0299847298861 within its previously specified window.

With tighter ODE tolerances and independent physical differentiation, the actual relative spectral error is **1.26289635529e-10**, or .000126289636 ppm. This is larger than the unprojected 4.33077079607e-11 input value, and larger than the preceding best 4.31573e-11. The peak is near x=.1063917306, theta=.0122718463. The physical focal diagnostic is .80549189966, and the true C2 waist correction has maximum jet 1.24634436660e-8. Exact Gauss determinant calibration has therefore not demonstrated a finer actual solution on this fixed metric.

State SHA-256 edafbb27a0d0e3c6af2f0c6618e21a25df9bef4af82f0915df99f002f79923d5, positions fc7bff1213d026ecce52868207565e3626132cb8dfefc3f3aa13232f40f03c89, report 8b4d6444b16cdeac081083cc4a68e08cc89b0b88c37c3784bd7ad00a6fd3e536. Archive 16750024377 SHA-256 1aed8369026cfd344eb3acacea977e5f2decf9d1efd4c65d643e4a06f66df82c. Total 1206.270 seconds, peak 8497 MiB. Further refinement must pay the actual Cartesian Gram error; this finite trial provides no lower bound or convergence obstruction.

## Resolving the last polar shoulder in the three-profile continuation

[Nested radial continuation of the unfinished .042 stage](https://github.com/Rogerhu12/math-research-public/blob/f113b7a368382b7e5b2de378a8e54e959ea2d625/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f113b7a368382b7e5b2de378a8e54e959ea2d625/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49281585578. After adding radial knots only in the previously identified interval [1.37,1.44], 28 steps at .042 give working maximum 4.82728022982e-6. The actual corrected Cartesian map has sampled relative spectral error **.913930220956 ppm**, focal diagnostic .83006613885 and four-label diagnostic .08717163055. The state is e9b831516ac0f050f6bc1e69b9baec466189a396fcfe5728dd6d3e47cbdb96df and positions cf821c684b1be08d478f7aaab0c0a45d2cd1a309fe49bbdaa2f14eb255b06da5.

The next 28 steps at .043 give working maximum 9.13421274301e-6 and independent 9.13237273330e-6, with the Gauss component dominant. The actual metric error is **1.75659745546 ppm**, near x=.1740955592, theta=.0490873852. The focal diagnostic remains .83231461039, but this stage fails the one ppm test. Its state is 8490ba0437eb49c5c81ace001e7f3ec67f63231cdf6a05a5d0c4941c60f3d27f and positions 7312fab9c371b0e86e6ead23cd63604f8c7e7b26cab5aeedc069e23b2ec0b950. The waist-correction maximum jets grow from 4.07488416343e-5 to 7.85715954399e-5.

Report SHA-256 a2d47226b60924f6f4bcb941a2cfd9f7fdf03539e419b119b4e35e5592415e86. Archive 16750629534 SHA-256 80da6c98c1be61d4e69f4e39dfd7a078b50e40b5fb6b2317d691dbe057681e15. Total 2157.312 seconds, peak 9461 MiB. The metric parameters are free at both stages, so this does not extend the fixed-g refinement result. The larger-amplitude static input remains open.

## Small actual-chord increments preserve sub-ppm physical error

The small-step run has now completed the target .071 and then .072, with physical derivative regularization and all nine internal metric controls. The first uses 18 accepted steps, working GC maximum 1.24195621283e-6 and actual corrected Cartesian metric .219556598428 ppm. The second uses 17 accepted steps, working maximum 2.04532227655e-6, independent maximum 2.02374584627e-6 and actual metric **.259093713868 ppm**. The true meridian half-chord differences are .0709999999865 and .0719999998429, both within the specified 1e-8 tolerance. Their focal diagnostics are .82947768902 and .83145380740. The run's chunk ends after the completed .072 state.

This corrects the earlier large first chord step, whose metric-control drift had produced tens of ppm. The small-step controls remain moderate, although they are still changing and therefore do not define one fixed-g refinement. The actual C2 waist-correction jet at .072 is 1.17009417307e-5. The four-label diagnostic is .08390346186, still far from the required macroscopic motion.

At .071 the state SHA-256 is 0ffec8ac47cc1ac31955a7979e1a70d02d5faefe2026ae67ff20a2f4aa9005d3 and positions e09a2afa1e30c2c8fa127b1a04535763db7d5e5a21451a16f9462605be12dd53. At .072 the state is 08bde1e13f60f1356fbe0c2e941c28da67fcb2995e23a37c62a7866f5a2de59f and positions 3f7153a7ce7479b7c241bd74a8e3df002fa2cc1be18ce0d57a20fca24c289ebf. Report b284bad629990128557b36d33394a808671973aef5a3cb2dd3ffda21bdc742a9; archive 16752798178 SHA-256 54650bed14ab19910ebefaaf1bb4b1be02d6c52722a45bbc6d963e76fdf9eedc. Total 2505.574 seconds, peak memory 9299 MiB.

[Pinned completed small-step source](https://github.com/Rogerhu12/math-research-public/blob/e96bd8fc2b0790af1784ea5ea6dd7f4f9562ba49/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e96bd8fc2b0790af1784ea5ea6dd7f4f9562ba49/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49284377238. The continuation starts from the complete .072 state, without repeating either successful stage.

## Further closure of the unprojected .075 chord is still outside one ppm

[Unprojected true-chord closure](https://github.com/Rogerhu12/math-research-public/blob/67053be8f1c2532f4ce67ea49a744bff8790bd0a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/67053be8f1c2532f4ce67ea49a744bff8790bd0a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49282820763. The saved .075-target state is continued for another 20 accepted steps before the time chunk ends. The actual chord is .0749992032694, missing the specified 1e-8 tolerance by about 7.97e-7. The working residual is 5.84740315181e-5; the actual corrected physical metric is **17.88869838398 ppm**, improved from the previous 37.418847 ppm but still failing. The focal diagnostic is .82652288505. The nine-profile coefficients drift as far as .3435863561 and the polar parameter reaches .0019810708591. The actual waist-correction maximum jet is .000179137920.

State SHA-256 58c62daa06cfb56e6924f7f1774a2646ff42f4ea3292af9f85a57f1a48507fe3; positions 85c3a50ae1b723a8ad82961b09a747a5415cada4d8645738653bd86bbd2aaf33; report fa6aa19b13aea7dba7c5a25b76f944ade49ff87a1fdfe71d228e5b2166d3ff6d. Archive 16753001530 SHA-256 79ccbce3e0093e071de6a179f5113e0930ae4349cb3e94ecff798b08093b8c74. Total 2448.052 seconds, peak 9091 MiB. The successful .071/.072 small-step states above are the continuation source; this large-step state is not treated as solved.

## Exact Gauss calibration with the .075 chord does not close the physical metric

[Cofactor true-chord solve](https://github.com/Rogerhu12/math-research-public/blob/88a0b9094b3a4ad8948f42bd4544d4603bcb4e9b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/88a0b9094b3a4ad8948f42bd4544d4603bcb4e9b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49282752410. Before optimization, the actual chord from the scalar adjoint is .0705901776857 and differs from the independent full Cartesian frame by only 2.514e-12. The full and metric-only derivative checks have errors 2.533e-9 and 1.479e-8. Thus the target functional and its calibrated-shape chain rule pass their independent gates.

After 24 accepted steps the true chord is .0749964744714, still below .075 by 3.526e-6. The Gauss determinant is at roundoff, but Codazzi reaches .00492893827 and the actual corrected Gram error is **385.675505423 ppm**. The sampled focal diagnostic .78260245749 is admissible while the metric is not. The polar metric parameter has grown to .004956884277 and the actual waist-correction jet to .001956757242. A favorable curvature number does not repair this failure.

State SHA-256 0064b6b9c3be93403db9a36fb057468d61ed926a2a8bb669188a64120ad07ccb; positions 00388043c00eddcf10171a6b74fda9d216cc63cb60a2d3eb0be8a036d9687022; report 36dd0fab76ba25fca2c755240cc769b0b0df4b12e7204e7dac12598e423ba035. Archive 16752956707 SHA-256 e647e3662ec8f77cd316f61c10eed593ef3ea42dc4d26954c7ef7ec9178f8902. Total 2503.284 seconds, peak 6382 MiB. Further growth uses small physical increments and the direct actual-position formulation.

## The analytic three-profile family at .034 and .036

[Analytic metric-profile continuation](https://github.com/Rogerhu12/math-research-public/blob/8d786d414127cbbefcd0863b4c897a16b7d7b1f0/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8d786d414127cbbefcd0863b4c897a16b7d7b1f0/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49284671957. With 14 accepted updates at each stage, .034 gives working Codazzi maximum 8.41954957228e-7, actual Gram error **.012189858522 ppm** and focal diagnostic .79486805356. At .036 the working maximum is 1.81418691406e-5, independent maximum 1.83442657753e-5 and actual metric **.629355576098 ppm**, with focal diagnostic .79734642147. The second stage stops at the auxiliary advance gate. Its actual waist-correction maximum jet is 7.80881872925e-5, and its four-label diagnostic is .06792161362.

The .034 state SHA-256 is 36902cd3ce6fb205d1a9cf77418c5263ad0c16b569d1dcff1af5464cc34eae33; .036 is c91f23f8e2353702a9ee795f528c146f081dad468fdc96b958c4d615a5c6f234. The respective physical arrays are 75c7931a1fc68ca82ed8629484ba36994d906b8fc27df366ab914adc2e1db809 and e1f399cc78734f7bfda007d55d995ac3ea956210c94ca57c7e348f9da57de50e. Report 881142c6bef271294f715ed59546142b0683f12756665aa1c8a603778a16c6b2; archive 16752982246 SHA-256 c48c92957400e12559e3c0db4c6f3995924cf6e10ccbfc624172fe9459ae6fa5. Total 1703.770 seconds, peak 13373 MiB. These are sampled actual errors on two static inputs with different selected metric parameters, not one fixed-g refinement.

## 2026-12-14 — Correct the actual true-chord continuation targets

[Pinned GC source](https://github.com/Rogerhu12/math-research-public/blob/d13d6597f96ab4ae4a2e1350d8a8a7d8c6648b22/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/d13d6597f96ab4ae4a2e1350d8a8a7d8c6648b22/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49293450461 returned successfully as a process, but its continuation configuration was wrong. The new `amplitudes` list began at .073 while the active `marker_targets` list still began at .071. This solver uses the latter whenever a material marker exists. It therefore spent 28 accepted iterations repeating .071 and .072, and reached the wall-clock checkpoint after only one .073 step. The stated purpose of skipping those completed stages was not executed.

The repeated .072 state has actual recovered metric error (2.580635696830442e-7), focus .8318079657725339 and true chord .07199999991150241. Its state SHA-256 is `23aa58f75b69ffc150a57c6b7e490e84ee4f3fc8392b5602d5e8f0657bdc160d`; the recovered position digest is `22c554073ed7f262418dbdab79b576714b10c7d047c0acfc6b47a5759a4d5deb`. This is another free-metric small-chord state, not advancement to .073.

The single .073 step reached .07300324301527827 but has actual error **245.4365859382751 ppm**, despite focus .8332513047087806. Its state `a571e552448add120d707c4206702e61beadca4a133eb3e82c840472101cbb3d` is rejected as a sub-ppm seed. The report digest is `7776393f6bcc2eabb3a9ddbd6ea489a70862e0616fc987bcad5db6679bc92972`; archive 16759561990 SHA-256 828a986ec749bafb2b679c5a8ac0f1d9bf83c3d3ef6ee59bcbb93cf522a5c852. Runtime 2474.092 seconds; reported peak memory 9299 MiB.

The correction deletes the inactive amplitude list, advances the **actual** marker list from .073, restores the last accepted .072 state, and asserts before solving that every requested chord is strictly larger than the restored value and that the list is strictly increasing. The independent direct-position secant continuation uses `chord_targets` and is unaffected. No completion criterion is inferred from this erroneous run.

## 2026-12-14 — The corrected GC marker run really starts at .073

[Corrected continuation](https://github.com/Rogerhu12/math-research-public/blob/751e658f69d85c914a8887fc085eb32daf4b324a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/751e658f69d85c914a8887fc085eb32daf4b324a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49303789089 logs restored chord .07199999991150241 and first requested target .073; the inactive amplitude list is absent, so no completed .071/.072 stage is repeated. After 24 accepted steps its actual recovered error is .30359009636974165 ppm at true chord .07299999984541472, focus .8344004325409647. State `0258628896eac0f4a2108155b26fbc956bea14a521e2463e68519bd7d93e1c29`; actual position `311bbcb68f901e8e4e7a5298a54ab5d33f4542641c57c3c0deefeafa59755015`.

The .074 target receives only three corrections before the checkpoint and remains 2.2769739389829856 ppm. It is unfinished. Report `416f4b110b687978f429a02ebc645b472d1799da2783b67af666a22bdb5114af`; archive 16763413767 SHA-256 0a1a8ca43866be7002fe1bbe53b435e7fa1765585fb4aad5cef0c645161830ae. Runtime 2575.020 seconds; memory 9347 MiB. The direct actual-position branch has already advanced farther with lower errors, so further continuation uses that branch, retaining this corrected GC return as reproducible supporting evidence.

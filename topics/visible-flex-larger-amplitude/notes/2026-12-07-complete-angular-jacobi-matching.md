# Complete angular-Jacobi shoulder and positive-cap diagnostic

This executable static matching experiment joins the R1384 hard-belt input to a complete positive-curvature Robin cap. Its actual cold return has large metric and closure discrepancies. It supplies complete numerical source and independent coordinate checks for the continuing closed-boundary problem.

## Complete source and literal input

The initially published [full solver](https://github.com/Rogerhu12/math-research-public/blob/b45403e7e672a7e0b1b39d14a10cb4a319f0629a/topics/visible-flex-larger-amplitude/computations/larger_angular_jacobi_moment.js) was 22,845 bytes, Git `9e95a844580fab7ba9bb5ed39ac48153977f46f7`, SHA-256 `eeace765a687745102bcd4378f4c38d49e769d6508ee7405d8c773ec443b7c39`. Its only scientific dependencies are the complete [hard-belt source](../computations/r1304_round_port.js), 6,330 bytes, Git `d324442220f44329012845c3d7ea073c26303b58`, SHA-256 `906ad28cdeab1030a1eb433ee3b18dd0d712e3edf02fd8c368fcadf605d0b387`, and [positive-cap source](../computations/r1381_sphere_mixed.js), 8,356 bytes, Git `d430031dcdd1614f21db819d7e774a791b27ba7e`, SHA-256 `d99b271d9c1160768c05210d1b6e1ff68d3b5e7af25c5eb96660466453b5b964`. Both entire dependency blobs are checked before use. The initial coefficient word is completely specified in the solver.

From the computations directory, use absolute dependency paths:

```bash
node larger_angular_jacobi_moment.js /absolute/path/r1304_round_port.js /absolute/path/r1381_sphere_mixed.js wide_scaled 3 24 4 3 385 0 - 129
node larger_angular_jacobi_audit.js larger_angular_jacobi_moment.js
```

The numerical parameters are angular degree J, shoulder cells N, free Codazzi basis size V, radial-shape basis size CN, hard-belt quarter nodes H, and optimization iterations. The next argument is a runtime word JSON or `-` for the literal cold seed, followed by independent coordinate quarter nodes and optional optimizer ray count. N is even, H is 1 modulo 64, and the coordinate grid must divide H−1. Default derivative constraints use 33 evenly distributed quarter angles plus the listed transition samples; the radial/angle re-evaluation doubles the shoulder cells and uses at least 65 quarter angles plus transition samples. The cold command above uses 44 and 75 actual derivative angles.

`canonical` and `canonical_scaled` select the original unscaled and normalized cutoffs. `wide_scaled` selects the [wider normalized cutoff](2026-12-07-wide-waist-and-shorter-material-phase.md) with e=0 and h=pi/2−.49. `soft` is a separate numerical design. Changing radial parameters or waist choice changes the design; fixed-input refinement must subsequently freeze the selected whole word and g.

## One radial metric and the retained endpoint equations

For shoulder length W and t in [0,1], define
\[
P_0(t)=p_c+(1-t)^2[A+Bt+t^2\sum_jc_j\cos(j\pi t)],
\quad A=-r_s-p_c,\quad B=WK_0r_i+2A.
\]
The complete code integrates this expression by polynomial primitives and the elementary recurrence for t^k cos(j pi t). Let I_0 denote that primitive. Then
\[
R=r_i-WI_0(1),\quad \sigma=W(1-p_c^2)/R,\quad
P=P_0+\sigma t^2(1-t)(1.5-2.5t),
\]
\[
r(t)=r_i-W[I_0(t)+\sigma t^3(1-t)^2/2],\qquad K=P_t/(Wr).
\]
The correction has zero integral, so the same R defines both the shoulder endpoint and the complete cap. The endpoint K is (1−p_c^2)/R^2.

The bound on |dr/dt| is W times
\[
|p_c|+|A|+4|B|/27+\sum|c_j|/16+2|\sigma|/9.
\]
Nearest-endpoint Lipschitz margins cover each entire radial cell. Inconclusive cells are bisected with the same analytic primitive; nonpositive radii or unresolved cells after 14 subdivisions are rejected. The returned positive margin is floating arithmetic, not a directed certificate.

Each retained angular mode uses the established complete Codazzi moment formulas, including the mean. Hermite endpoint data and an interior moment correction impose the retained l,m,n traces up to the specified quadrature. The full H-node hard input is used in the Fourier projection. The Gauss residual includes all product modes through 2J. Higher hard-belt and cap trace modes remain unpaired at finite J. In particular, the projected hard-end l can produce a physical second-derivative jump; retained endpoint matching does not establish a C² seam.

## Actual coordinate curvature and independent development

For Y=(X,T,E,N), the meridian equations are
\[
X_s=T,\quad T_s=lN,\quad E_s=mN,\quad N_s=-lT-mE.
\]
The solver differentiates them twice in the material q and evolves all 36 scalar components of Y, Y_q and Y_qq. For example,
\[
(T_{qq})_s=l_{qq}N+2l_qN_q+lN_{qq}.
\]
Retained Fourier derivatives are explicit. Initial jets use full hard-belt coordinates, reflected parity and sixth-order differences.

The physical tangent pair is T and X_q and its unit normal is their normalized cross product. The actual first form is (|T|²,T dot X_q,|X_q|²); its second-form coefficients are
\[
\langle lN,\nu\rangle,\quad \langle T_q,\nu\rangle,\quad
\langle X_{qq},\nu\rangle.
\]
These two forms determine the actual principal curvatures. The prescribed l,m,n spectrum remains separately labeled as a proxy. True Gram, true coordinate curvature and the whole-pole position/unwound-frame discrepancies enter the design objective.

The independent coordinate audit uses per-step rigid-frame rotations and differences of the resulting Cartesian coordinates. The whole cap is separately developed from its genuine polar data and aligned by one Euclidean map at one rim frame; every other rim point and frame uses that same map. The original 9e95 output gives position/frame seam errors. The complete physical second-jet audit added below measures both ends; all omitted angular traces and the limiting equations remain to be solved.

## Actual cold return

Root ran the literal wide command with exit 0. The sampled hard-belt curvature was 3.6000004044, a numerical value near its independently proved bound 3.60.

| Quantity | Returned value |
|---|---:|
| Floating entire-cell radius lower margin | .6117417009770076 |
| Gauss maximum after radial refinement | 3.099425095252468 |
| 75-ray derivative Gram maximum | 3.344236988018589 |
| Independent coordinate Gram maximum | 3.344860648347394 |
| 75-ray actual curvature maximum | 3.6787598335645706 |
| Independent coordinate curvature maximum | 3.678759833564569 |
| Complete cap actual curvature maximum | 1.4054129364333843 |
| Complete cap Gram maximum | 4.9765969385197454e-11 |
| Rim position discrepancy | 1.0122253674838573 |
| Rim frame discrepancy | .869482003365431 |
| Twice sampled center extent | 3.951902784794479 |
| Endpoint radius difference | 0 |
| Endpoint K residual | 2.220446049250313e-16 |

The two derivative methods agree on the curvature peak while exposing large metric and closure errors. The sampled extent and local curvature samples do not certify the global reach.

The [analytic-shape audit](../computations/larger_angular_jacobi_audit.js) evaluates the elliptical cylinder X=(s,1.2 cos q,.4 sin q), whose exact maximum curvature is 1.2/.4²=7.5. Root independently evaluated the exact same source function in V8 at 32/64/128/256 q points, obtaining 7.5000053309/7.50000008378/7.500000001310/7.500000000020. The supplied auxiliary angular frame is not the ellipse's arc-length frame, so this checks the use of actual coordinate derivatives.

The separate narrow-cutoff cold experiment had actual shoulder curvature 18.09714845 and prescribed-form proxy 3.82900093. Its waist differs from the wide input, so this is a design comparison.

The existing [finite angular second-form rigidity theorem](../../visible-flex-exact-nearby/results/R150-supplement-finite-angular-second-form-rotational-sphere-rigidity.md) applies to the entire second form on a smooth two-pole sphere. These finite retained spaces are numerical approximations. The entire fixed g, nonzero angular tails, all physical jets, full closure and continuous normal tube still have to be paid by one final object.

## First complete public run of the 9e95 source

Public run 47796188747/job 146550401008 completed successfully on 2026-12-07 at 10:03 UTC. Actual pull/read caf9f9eb3e70144245baacb2f72fdabb8f476504 gave empty root, topic and definition README differences. Root read the actual source checks, analytic-cylinder output, both cold returns and full 20-step design output. All four sources were authenticated; the independent audit file has Git f3f0a2566dc1b3e151095dbd43e4d78c292ca461 and SHA-256 0aba96636360f7fb0f998fec368da1eedb1b353ad82fc426d0e7e8cdc349fcab.

Node 22.23.5 reproduced the cold findings, including narrow true C=18.09714845054699 against proxy 3.829000932527314 and wide true C=3.678759833564569. The wide 20-step design used J=3,N=36,V=5,CN=5,H=385 with the literal cold seed. Its independent actual-coordinate Gram was .4282013403112229, true sampled curvature 3.678759833564569, twice center extent 3.2532132071652806, and their product 11.967790076541405. Rim position/frame discrepancies were .1054592187855222/.11190251739065217. The refined Gauss maximum was .9057984192186725; full-cell floating radius margin .8311561114349424. Its cap Gram/Gauss maxima were 8.416156416525273e-10/8.267285028784599e-8. The program exited normally after its specified design iterations; none of these numbers establishes closure, ppm, sufficient thickness or convergence.

Artifact 16049140859 holds nine complete runtime files, 4,820 ZIP bytes, including the actual final parameter word and all cold returns. Its uploader SHA-256 is 1314f37228b18b2ebcab4ce141c8df8378b01dd4792ea29425f57bbc44401e33. The full word is reproducible from the specified public source/command and is retained as generated runtime output, not copied into Git. This receipt relies on actual job stdout and artifact metadata, without claiming a separate local download.

## Complete physical two-jet audit in the 291379 successor

The full solver successor is 24,234 bytes, Git `2913797687b1e148cff1c4d208da27a8d50a336e`, SHA-256 `e0d85d8a0d3bd294826f9776aee1a50654b3040e42a4b14e929b7a575b4eb5ca`. The analytic-cylinder audit is now pinned to that source: 1,096 bytes, Git `f2d77e89df53c02acd0eeebcfc8f4d92f9bc7b27`, SHA-256 `e4e11e196958e2d26395e5065f17cbe10d7f07660efffc43608ad496c5b163ca`. The two scientific dependencies and literal seed are unchanged. The solver, audit and workflow pins below identify this same complete source.

At the hard/shoulder weld the source compares the actual unprojected Gauss value l=(K+m²)/n against the retained shoulder l in X_ss=lN. At the cap/shoulder weld it compares X_s, X_q, X_ss, X_sq and X_qq using the same single Euclidean alignment already used for positions. The cap meridian points in the opposite material direction: its s and sq derivatives change sign, while ss does not. The q, sq and qq values use sixth-order differences of actual Cartesian X and T; these are sampled numerical discrepancies, without an interval or continuum bound.

Root independently executed both literal cold inputs and the analytic-cylinder audit with this exact complete source; all exited zero. The actual returned discrepancies were:

| Physical derivative gap | Narrow, H=129 | Wide, H=385 |
|---|---:|---:|
| Hard/shoulder ss | .9728147854001026 | .3510255350637474 |
| Cap/shoulder s | .9083119100202051 | .869482003365431 |
| Cap/shoulder q | 1.11357462530334 | .9454009875686102 |
| Cap/shoulder ss | .7793303868564632 | .7500397891387826 |
| Cap/shoulder sq | 1.2284256734311405 | 1.170921481688626 |
| Cap/shoulder qq | 35.75622700945204 | 2.304336994723378 |

The actual-coordinate Gram maxima remained 4.371280737390008 and 3.344860648347394 respectively. The cylinder test again approached 7.5 through 7.500005330915908, 7.500000083778827, 7.500000001310388 and 7.500000000019969. These cold inputs fail physical C² closure as well as the metric condition. Retained Fourier endpoint coefficients alone do not settle either requirement. The earlier 47796188747 receipt is specifically for the historical 9e95 source; public execution of this successor must have its own receipt.

## Actual public return of the complete two-jet successor

[Run 47799429469](https://github.com/Rogerhu12/math-research-public/actions/runs/47799429469), job 146561368385, completed successfully on 2026-12-07 at 10:22:35 UTC. The job's actual pull/read 2534aeb693036c43d48190cd749a63d69dc2210a gave empty root, topic and definition README differences. Node 22.23.5 authenticated all four complete source identities and reproduced both cold inputs and the analytic-cylinder test. Root read all scientific records and uploader metadata.

The same literal 20-step wide design returned actual-coordinate Gram .4282013403112229, curvature 3.678759833564569 and twice center extent 3.2532132071652806, with product 11.967790076541405. Position/frame discrepancies remained .1054592187855222/.11190251739065217. The complete physical derivative discrepancies were:

| Physical derivative gap | Actual 20-step return |
|---|---:|
| Hard/shoulder ss | .3510255350637474 |
| Cap/shoulder s | .09102670106577886 |
| Cap/shoulder q | .19386303425916046 |
| Cap/shoulder ss | .07836163105382361 |
| Cap/shoulder sq | .2363507748476004 |
| Cap/shoulder qq | 2.384565203121796 |

The complete cap alone had sampled Gram 8.416156416525273e-10 and Gauss 8.267285028784599e-8. The shoulder and weld still fail; the cap's small residual does not repair their actual metric and second-jet gaps. Artifact 16050815834 contains nine complete runtime files, 5,138 ZIP bytes, with uploader SHA-256 5445fe67e1f78fd0cae8f966481c1a83b794a1a47b3a0b320d71360663d239d5. The full generated 30-parameter return remains in this runtime artifact. This receipt is for source 291379 and relies on actual logs/metadata, without claiming a separate local ZIP download.

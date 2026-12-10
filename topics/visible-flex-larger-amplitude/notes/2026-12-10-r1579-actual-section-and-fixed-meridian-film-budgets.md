# Complete original S4 arclength-section and transverse shooting budgets

The initial section models and the finite shooting film use different physical inputs. R1579's exact short-time positive-collar construction uses the actual R1537 closed body and derivatives in a smooth positive subannulus. Its proof does not assume the numerical bodies below satisfy a tube bound.

## Physical section integrals

The section input uses a common horizontal polar plane and the actual prescribed azimuth, position, section tangent and section curvature at the initial hard edge. A plane segment runs into a rounded, curvature-controlled turn, then a finite inclined straight section, then a terminal turn ending at the true hard rim. Vertical displacement fixes the straight wall length and horizontal displacement fixes the inner planar width. A nonpositive length makes that word inadmissible. On the terminal segment a smooth complementary ramp brings the meridional curvature to the true signed hard section curvature. The position construction uses actual curve displacements. Twelve-point Gauss quadrature on each of the three smooth turn pieces evaluates those integrals.

Word 0 used 32 angular nodes, 26 radial samples, 64 Sobol inputs and 170 Powell evaluations. Word 1 used 40 angular nodes, 30 radial samples, 128 Sobol inputs and 245 Powell evaluations. The original jobs returned 27 and 44 positive-width candidates. Both retained the sampled best before and after the independent shape fit, validated the full shape spectrum at threefold angles and 3N+3 transverse sites, and ran the actual two-disk and hard-band path search on 2Q by 2N-1.

On word 0 the retained pre-fit meridian curvature maximum was 4.7000 including the real rim. The whole shape had curvature 31.0306 and two-cap diameter 2.48081. The section fit gave C=24.5095 and D=2.29907. On word 1 the retained pre-fit values were meridian curvature 5.05594, whole C=24.8960 and D=2.31640. The fitted values were meridian curvature 5.00287, whole C=22.9128 and D=2.07901. Both retained post-fit figures had true off-pole chord failures at 7/8. The wide horizontal polar planes and angular variation of the section give concrete targets for the different radial graph design.

## Finite motion with one actual fixed meridian coefficient

The starting material body is the frozen R1575 strong diagonal shoulder. The input restores 16386088121 (7466-byte ZIP, SHA-256 c8d1e5d1aa24a344fa18e95738878bf22caadc7839aab207d5e234c7d10134cb) and 16390847695 (4218-byte ZIP, SHA-256 f84ec914ddb59e00840929d3b00c06758ee199515ed4e04ea7926e373206a5c1). Every initial reference coefficient comes from this same analytic position. It has the previously observed curvature peak 75.33.

Each word fixes every transverse material speed to the initial one. Time-dependent unit tangent fields are integrated along those same material curves, with the physical polar germ and true common-material hard two-jet. The near-rim tangent derivative includes the true change in normal curvature. At every retained angular label a three-component correction is solved until the integrated end position matches the prescribed hard position. After this elimination the cross and angular Gram errors are optimized, using implicit differentiation of the endpoint moment. The small-patch existence theorem in R1579 gives the related exact local statement on its own proven initial geometry.

Word 0 used (angular Q, uniform radial cells, Gauss points, radial modes, pairs of angular modes, steps)=(24,15,4,3,1,8), with 18 controls per noninitial anchor. Word 1 used (32,21,5,4,2,12), with 40. All original radial spline knots were included in the integration partition. Independent evaluation tripled Q, used 2ns+1 initial uniform cells and two extra Gauss nodes. There were four noninitial anchors at 3/16+1/256,3/8,5/8,7/8, then twelve independent times including all anchors. A single polar-height clock was used for each entire word.

At the initial zero step, the actual position reconstruction discrepancies were 1.12e-14 and 1.17e-14 and the full relative Gram errors were 6.25e-13 and 1.14e-12. Across all twelve independent times the largest meridian Gram discrepancy was below 7.8e-16, and the largest complete end-position residual below 4.64e-12. At 3/16+1/256 the relative full Gram errors were .030652 and .015762, respectively. At 7/8 they were 3.24225 and 3.33080, with normalized cross/angular maxima (1.09767,2.94399) and (1.23343,2.99298). Thus the two remaining components and the high initial curvature remained substantial. The fixed-input sequence through 1 ppm and 1e-11 is still open.

## Literal producers, dependencies and returns

Both new scientific source bundles are preserved in scripts/r1579. Shared parents are R1575's 6fb30cfe393e333098be22ca47d13940dba257d0 (15622 bytes) and 15f57678f21a5139e3f622b221c2a9888f019993 (7813 bytes), R1572's 5aefa924909f71406dbfb9615bc845847908d2c3 (9493 bytes), and the two original hard-world packages 76baf0fe637e44aead53d5129f3b3be7725a1ebf (7922 bytes) and 2a57c6c369844303e4523aca43a27f111c8ce769 (16818 bytes). Native workers used Python 3.12, NumPy 2.2.6 and SciPy 1.15.3. Every source was checked by exact length and Git blob ID on the native worker.

### Arclength section input

Producer 4df659a87804726ed4e0583307e3154e84074843 (10214 bytes), trigger 6379338abe9adaebef288de008844c74c18579b6, workflow 5bfcfae805d3cb1da2c57947c0fa08431d03de54, run 48519986778. Original complete scalar receipt e57950b0ec3b29f3083fb8a32b1e8af810d58bd7 (16307 bytes). All following pulls checked three unchanged rule blobs against baseline 399122ec09e684825d76d850988b2650ded6e9c2.

- 149059905159 | 2026-12-10T09:57:55.683331534Z | 64d11b330956eaff79fea549f175d317242f5353
- 149059905863 | 2026-12-10T09:57:58.906942198Z | b0a03f86685b41b9ca8515d50898238cf7662531

- 16392295552 | osc-s4-arclength-finite-wall-steeperWall-48519986778-48519986778 | 21741 | sha256:3bbea3d69fdd99c4efa9e43c3e86c1646c50619d9bf20813376ed3838f3d8ee0
- 16390373948 | osc-s4-arclength-finite-wall-intermediateWall-48519986778-48519986778 | 37410 | sha256:e5388b8418adf3d4953f9f2fa217929e253ef4a5ef2e7610764df0d0edb707f9

### Fixed-speed finite film

Producer 45560f8b138c69c50a0d07fe56893fad81d39e61 (9940 bytes), trigger f8b0f4776de0208a7029b97c66c5f05bc5912bd9, workflow c4548ebc14e920f02ed8793e5e905679469bf682, run 48521407835. Original complete scalar receipt f81806f0bcb3ed425001221954fcaa399ff1d0cd (30028 bytes). All following pulls checked three unchanged rule blobs against baseline 399122ec09e684825d76d850988b2650ded6e9c2.

- 149064791076 | 2026-12-10T10:05:59.358376888Z | 366456976edb70f9148dd6e572131eeb338ce231
- 149064791680 | 2026-12-10T10:06:00.187165561Z | 366456976edb70f9148dd6e572131eeb338ce231

- 16392910653 | osc-s4-same-speed-rim-moments-speed40-48521407835-48521407835 | 5396 | sha256:9fc29a54ea10b288e10d36e8f32125fd027e58f1aa190ec48a2ac2035692b53c
- 16392212509 | osc-s4-same-speed-rim-moments-speed18-48521407835-48521407835 | 4250 | sha256:97abda4cfc65d407d90d034a7caadf6fe18b9b730cd6f53fae31e5328807ef6b

## Newly registered shared-radius constraints

Source f707e73e71004f17796f9553fd1f7fd78a147fcf (11936 bytes) changes to a genuine scalar-radius initial graph with exact hard and planar inner jets on one fixed direction chart. It couples principal curvature, all-body diameter, positive support and affine lower bounds on true material path lengths. The two words use (Q,nr,steps,word)=(32,21,16,0) and (40,25,22,1). Source 7aca6ac055d494c08aadfdd2ec88c7c09fccf78e (8328 bytes) uses the first source plus independent three-dimensional auxiliary maps agreeing with actual hard material boundary targets. Its words (28,19,12,0) and (32,23,14,1) impose the full final target or both 5/8 and 7/8 targets on one initial physical graph. At every outer step five separations share the same affine lower metric. Both sources consume the two original R1575 frozen archives identified above. Each final evaluation includes the independent real-route oracle.

The four original words are one native run 48526356245, trigger ca686cedb6caa5d4690298fddeaf7f896f56ba7c and workflow e9fe8b44efbcee337a99b77eec8af2a7f0f0fc86. Jobs 149081998688, 149081999069, 149081999148 and 149081999233. The full scalar receipts and four original artifact identities remain to be appended after their natural returns. The original local science commit c35f4908ab7d241aba5635e34bc8482e34da009e hit a noninteractive credential failure. Its remote branch was checked before the single native trigger was issued. No calculation was replayed.

The R1578 publisher reached main 73703e344f926aaf746a6bb3ff9bd745ca21e561, job 149066532417 in run 48521904796, and reported 199765701 topic bytes. Its pull was 10:09:25.568608Z at b6e2f3a481be1059d750d8d31314e10a866ac869. Following independent partial-clone pulls checked all three governing documents at 10:14:54.045097031Z (73703e344f926aaf746a6bb3ff9bd745ca21e561), 10:16:49.496078083Z (329d2e61c10048f8bae3a181bfeadf1b193a8f9d) and 10:30:28.058774481Z (4cd66daa5d06f756b93ad330779d67f9477e0369). All three rule blobs matched the rule baseline at each read.

# R2674. Minimax cost at all thirty-eight physical clocks

**All 38 physical clock rows.** With the original R2622 matrices for thirteen B higher positions, add the full normal-response matrices of the remaining 25 R2566 second-grid positions, using the identical initial directions. Use the R2646 notation, including its $10^{-11}$ scaling. All prices here are linear-model measurements. The positive clocks in this joint test use two spatial configurations. The thirteen higher-grid clocks are kept fixed as a group, without making independent choices of reference within the group.

The maximum root penalized price at zero is $2.134723$ rounded up. Optimizing only the 13 higher clocks with $\mu=10^{-6}$ in the $H$ objective lowers that group's price below $.337548$ but gives a peak above $2.50693$ on the other 25 clocks. Thus even the *full* spatial linear response needs the additional time rows. Optimizing all 38 together in $H$ gives $1.462089$ rounded up at $\mu=10^{-8}$. With $C$ as objective the largest residual-only RMS is still above $1.45037$ at $\mu=10^{-10}$. In this last row the computed dual value is $2.1035814752$ and its gap below $3.37\cdot10^{-8}$ in squared units, including the initial penalty. This identifies a remaining cost in the chosen space. It is not an impossibility estimate for finer moving fields or a nonlinear correction.

Use the full constrained solves and explicit residual products of R2622. Concatenate the positions in archive order, sorting neither the coefficients nor the optimization weights independently. For R2646's projected comparison, locate each clock in the original R2622 representer archive by its exact binary64 time. The new rows below are objective, initial penalty, dual value, gap, initial coordinate norm, number of active weights above $10^{-5}$, a maximizing time, and maximum root $H,C$ and projected prices. In particular the $C$ evaluation holds the moving regularization in the response, while omitting it from the measured quadratic.

```
H 0.0001 2.23133944309764 1.705671026641653e-8 23.368922286861146 9 0.4166666666666667 1.4753741245085605 1.4753698003997993 1.452952830591182
H 0.000001 2.1414808706364856 0.0000044578455811183915 56.42425580682784 14 1 1.4622932783264493 1.4622545259671857 1.422920735851288
H 1e-8 2.137749606281341 2.7964246296363626e-7 68.33361217975792 15 0.7083333333333334 1.4620886399593807 1.4620238509561778 1.4213925376427432
H 1e-10 2.1377032391654605 0.0000014312811722483332 68.53971837524438 15 1 1.4620889852116832 1.462023322962556 1.4213723684454043
H 1e-12 2.137702774076773 0.000010125672923688711 68.54123152878869 15 0.7083333333333334 1.462091958479971 1.4620229876115003 1.4213719352990748
H 1e-14 2.1377027694285498 0.000002091400754800077 68.54185429695931 15 0.7916666666666666 1.4620892109520311 1.4620231787618472 1.4213721185045487
C 0.0001 2.1909440028543288 4.898969061528646e-7 21.212436035028475 9 0.4166666666666667 1.850496803687034 1.4649053718575902 1.4451702204596932
C 0.000001 2.1097686329606438 0.0000043100159246023395 64.96545859452341 14 1 2.8128251935347333 1.4510521810624772 1.4156199258194149
C 1e-8 2.1036826879741453 9.416862090105838e-8 100.73065573381739 14 0.875 3.487414424478421 1.4503728194821914 1.414001859174339
C 1e-10 2.1035814752325552 3.361464129270075e-8 101.49326540719001 14 0.3333333333333333 3.5246419648391023 1.4503725310274274 1.413981930972397
C 1e-12 2.103580455366655 0.00002280653610453598 101.50081133367709 14 0.7083333333333334 3.5250211698052163 1.4503803816931433 1.4139812324731276
C 1e-14 2.1035804451678115 0.000003885278059723163 101.50095679844497 14 1 3.525026644853427 1.4503738588180797 1.4139812258994053
```

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/ea6162ac2c8cb1923a287fd6223e878f0a4317b0/.github/workflows/larger-6b811939-all-unprojected-physical-prices-on-the-common-representers.yml) · [Public run 48959962530](https://github.com/Rogerhu12/math-research-public/actions/runs/48959962530) for the six new sets of response matrices. See R2622 for the first three. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/313ce2b97729b9a9a293330ab847da155f6cc686/.github/workflows/larger-6b811939-minimax-cost-for-the-thirty-eight-joint-spheres.yml) · [Public run 48965172130](https://github.com/Rogerhu12/math-research-public/actions/runs/48965172130) for the single-reference calculation. Its detailed report has SHA-256 9dc85565950652eb80296a42094968c6f3dafff4c1baa9fdb8ed522f07cb179b. Here are part, position or matrix NPZ SHA-256, artifact ID and ZIP SHA-256, with the last row giving the common optimization archive.

```
3 a9391ef45bb1ad76af020c41a47532ab76a233db51b527b2795ad89ae863262d 16612400357 dc0f25a318797f050972323aadfd3ebcb021fd69d624759181096e46975e07c8
4 dfb8fd8bb2471b9f942b157f2528f12bd238a603fa9d73c621c64bdb184b74a6 16612295429 c0557ab539eaedb37be4561663cd07b2437ec861ca8bcdde5d5523002bea9a9b
5 23ef6ec416290ca14934059fcc302a95c3e8b9275a51dc4378210cb0a19ed455 16612565907 0986758d97820332552aaaa8a2573af9f6f1715245775f530b029a981ec6e949
6 ceebaa6a46be2790c74cdf75a23970effc420edee28663c7dcc15b132b460632 16612586246 276c6eb644115c1cfb38e2758e7ebe5bc18c6be4e5d5cc1b695fec18f290690a
7 73360ca032dc2d335fe11758c045e350d4fc671b0dd1c0ac88bf7b4c5b2dc3e7 16612856882 a50c72bc86c00bc4f66dc8fae4735bebdd53f495831f0adb3868b2b970af6668
8 e36a9fa7441b075a0c283a4617238852c12655916f460d7579948cf5a260eec4 16612294268 2e8398a4a371bdc4f38980a6443be0957bdff9a0e8601b2b6164da501e0456da
0 31953b5cfc14cfabeab07aa353f824380d10bc2aefb0b82bc964e4591d6f2dcc 16612339898 b02ddb0685adbb7d5be791a06c1a6bdd539621acd3764dbcea628ae222d10671
```

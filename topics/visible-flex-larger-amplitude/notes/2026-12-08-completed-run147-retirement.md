# Completed Run147: retained source closure and ordinary retirement

Astra-larger-6b811939-20261207, 2026-12-08. This records finished finite runs, not a new successful surface. Only the named derived observations may be retired after this note is published. Scientific sources, parameters, request and delivery remain current; unknown or unreturned runs are untouched. This audit read the original reports and checked the current source identities; it did not rerun their optimization.

## Common reproducible input

Run 46418667512, attempt 1; source commit fdd44b1857003921c218a457a02f027dbf73fe91. All three families declare the same 12 roles (128923 bytes). Every current Git blob matched the declared identity. Paths below are relative to this topic.

| Current source or parameter | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| scripts/resume_20261130/r1148_curvature_reserve_capped_mount.py | 7752 | b0ec76f7122cfa030d22d1f1cc09ca4436a99fcc | e4ac28a6d76b4830b31f635de58216166cf5df84c735346aa26421a52bf67f15 |
| scripts/resume_20261130/r1152_moving_parallel_thick_sphere.py | 6250 | be39acdf7337b7f4e00e8482c733906be64c81c7 | 35af2c493e4b1515e14ae043e7b9c793d41b2ea8381f0fae0d764f7842f30a23 |
| scripts/resume_20261130/r1155_unit_speed_neutral_axis.py | 5429 | 79c3ab8a3652c6fcaccb58833c9d1dbbe1d76194 | 37c64f9c2e50a41934abee7f2666c2d063c1b46ac01c2aadf18944ae2561fca1 |
| scripts/resume_20261130/r1155_constrained_world.py | 11721 | 264c0e4cfa4516bd507e7e6e9cc6873f7987f4cd | 71832750e102c92a2066be33062941fbaee45aa83e8232ba087b86345376dbc0 |
| scripts/resume_20261130/r1155_constrained_inverse.py | 13699 | 14db580e0789f024e69a2c19b4c729a89cbf5eb1 | 5d2477db728565aa68826ce36cbc3a0830fcb30fec33a68b7c1447c99689cfb4 |
| scripts/resume_20261130/r1155_constrained_measurements.py | 9719 | cde55a2fecccf0dc06d60ce35b6b4996cb431cd4 | 16a4ddf3b20be5384822c49017c3447374640d65f537349b9fad97680919c8d8 |
| scripts/resume_20261130/r1155_run147_finite_geometry.py | 9545 | f42f1ff06a8b75b7e5e8fe83c3f3f61567f6a8c0 | 4ed21a4cdb631e574c63ce0374592517d4c3024833f0da0a198b84ee3b2047d5 |
| scripts/resume_20261129/r1036_wide_physical_rows.py | 7066 | ee3a33b80f95af7713990aa860b2069e6230105d | e7fc18c4a36ebd38e138b1268b8aae4b53ffab67e9c074242d1d67623f10d227 |
| scripts/resume_20261129/r1036_wide_whole_sphere_terminal.py | 18585 | 61819934c446199b1b860879e44c3454a800c148 | 60add03e7db092d1953a1f3232c9f0f899a9064d8671161941195f55f27184d4 |
| scripts/resume_20261128/closed_body_mesh_terminal.py | 16874 | e86f09bfd360b67abfe8075f0a1b6bf0dace7279 | fca64a1a1b16822b39f7c4bc12bb559f394eb88f81da932fbaa13c161914d197 |
| scripts/resume_20261128/closed_body_mesh_geometry.py | 8315 | 23ce25eeb6c3ca89667537152fe59c59a5c2d1a1 | eadff92d30352db738e8642f3fcad051661d6a48a3628c22101a58967f1b0050 |
| computations/run147-r1155-finite-geometry-parameters.json | 13968 | 63ecc03e1817d0188f84f14c7cfcda918ca9cbb1 | 89b456bb316c6eb0a45cecca647604c60c4800c5f6e8916f5fa8431f41829af7 |

The retained computations/run147-r1155-finite-geometry-request.json is 18948 B, Git a476a02b1ad8c1375aebf0e1788145a35614bd7a, SHA-256 c9617ed578b2bc995a5dc14c6ea1a1158f26dd707be7303b5ba0a94342fb9304. The complete delivery remains computations/run147-r1155-finite-geometry-complete-delivery.json, Git a40715d3160abf7b4b08adc8a058e75501d50fd2. Both are provenance inputs, not retirement targets.

Cold invocation from repository root (set WORK to a scratch output directory):

```sh
export PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -u topics/visible-flex-larger-amplitude/scripts/resume_20261130/r1155_run147_finite_geometry.py --parameters topics/visible-flex-larger-amplitude/computations/run147-r1155-finite-geometry-parameters.json --family cap-and-rim --out "$WORK/run147-cap-and-rim"
```

For the other two independent families replace cap-and-rim in both locations by joint-cartesian or signed-sheets. Actual environment: Ubuntu, four logical CPUs, Python 3.12.14, NumPy 2.2.6, SciPy 1.15.3. The current complete parameter file, not a selected checkpoint, controls every initialization, solver and measurement.

The common target is the original R1152 zero-phase five-chart metric; target SHA-256 ff1fa8175c068f00dfe5570b3c41be1f77e1dc4e61a1fee08e6f052c240f8b8d. The physical R1155 unit-speed carrier keeps the original open grip and frees the remaining cap/lip/wall Cartesian positions. D_upper=8.65, tested normal-ball radius=.865. Finite training uses buffer .9, geometry weight multiplier 20, relative feasibility tolerance 2e-10 and inverse limit 1.1560693641618498. A training feasible flag is not a continuous geometry certificate.

## Entire original budget

Three independent coarse seeds 114803,114839,114889 each take five iterations. The selected coarse word continues through orders 3/4/5, with 6/8/10 attempted iterations. Each of the six stages returns native and doubled measurement grids; validation phases are 11/11/11/17/33/65. Three unchanged-word checks use 17/33/65 phases. Three fixed-initial-metric refits attempt 6/8/10 iterations at orders 5/6/7 and time degrees 4/5/6; all radial/angular/trust/Krylov settings remain in the parameter file above. The terminal grid has 73 radial and 96 angular intervals, native and doubled; 65 regular phases plus .1,.3,.7,.9 give 69 distinct phases. Mesh phases are 0,.125,.25,.5,.75,.875,1. No cancelled attempt is counted as an iteration or returned world.

## Cap-and-rim: complete actual return

PID 3103 ran 2026-11-30 12:26:58–14:14:10 UTC and exited 0. All six stages, three frozen checks and three refits have status complete and empty errors. Terminal choice fixed-metric-refit-02 returned 69/69 geometry reports, 69 detail files and 7/7 meshes with empty terminal and phase errors. The original 274 scalar stdout lines were returned; stdout 307402 B, SHA-256 2d1cba86b1033be9945fb901106798b1a080cf550b3c520f1b614bf0aa4bf73d. Family-return 24752 B, SHA-256 028c752eaf19ab95bc0e5f7b40faa77fb3307deed27eebe6b1ebfd82e6cbddbc. Receipt 71170 B, SHA-256 661f3d6dd4383639295291e12b9d725ea941ea8a61cf5e4dfd0617149baa0d60. Terminal index 20621 B, SHA-256 d4e1abf42a6e3683e4343a754a5881dfb7f3a3b400e8c34553c6d77e3a3f8587.

| Stage | Parent | Seed | Accepted / attempted | Doubled G | Doubled C | Ordered inverse |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | - | 114803 | 5/5 | 0.391277687784345 | 1.0960989048354253 | 1.0882834118956053 |
| 1 | - | 114839 | 5/5 | 0.3914550311874331 | 1.077146273912132 | 1.074719882343565 |
| 2 | - | 114889 | 5/5 | 0.391013365447748 | 1.1016016171192295 | 1.098370407168507 |
| 3 | 2 | 114889 | 6/6 | 0.38731117722192926 | 1.2201815592316123 | 1.1893649646606623 |
| 4 | 3 | 114889 | 4/8 | 0.3866060413286414 | 1.2381533177477737 | 1.1952710359224863 |
| 5 | 4 | 114889 | 2/10 | 0.3915974185987654 | 1.2871620713577632 | 1.2692364874947564 |

| Check level | Frozen doubled G | Refit accepted / attempted | Refit doubled G |
|---:|---:|---:|---:|
| 0 | 0.39160212849468207 | 0/6 | 0.39160212849468207 |
| 1 | 0.3915936409088876 | 0/8 | 0.3915936409088876 |
| 2 | 0.3915841770039744 | 0/10 | 0.3915841770039744 |

Final doubled G=.39156636000914424, C=1.2470596676804986, ordered inverse=1.2743984601948397, held ratio=.17822184598193633, .865-ball shortfall=.011501534821762194. D0=8.610517091852683; all five adverse extrema occur at phase 1. These data fail ppm, macro held displacement and the required thickness checks. Sampled zero contacts or orientation errors do not prove global reach.

The immutable pre-refit field is 4065 coefficients, word 6ee7b09ccafd6a7cedc1f7e4b66f3a080963a7541da9389bfdb7bf2353256557; archive 41134 B, SHA-256 885e2c466197f25c21bb98fc9a070b7ae7d33b49deaf9f5e51be24fa4b2cb69b. Final 13251-coefficient word b61f6733b1044c45fa0e46abf24598cccd835f61e844c23770788daa9dae14b9; NPZ 120382 B, SHA-256 88990e6f571fe3936857b707664e034e35f03a345b6205e89f83844fba074660. Raw arrays are regenerated, not committed.

All seven reported decompressed PLY byte/hash and little-endian float64 vertex hashes agree with the original terminal index; this is an internal report audit, not a fresh decoding of the binary archives. Every PLY is below 5 MB.

| Phase | PLY bytes | PLY SHA-256 | Vertex SHA-256 |
|---:|---:|---|---|
| 0 | 805430 | 7fb819e4cd9cf1e01ce70f08efab73260ab89909a4f84e52f75e1f9ffdba260d | f6a4fb0d438ffe48e12449a73f29a659a8076d6fb67abfaaa5f9d7eae2fb8c47 |
| 0.125 | 805442 | da69674c53521862f98ce6d5de042ac37410d993c12fb464623884beb092e512 | 323df64a35f13d63ce40e7020e9e3304a2063d64250c64b3b9c249c36fe7372b |
| 0.25 | 805442 | 81aaaa2936296df7df02ea576b990fabf6467a9efe336fccbbc9023a693a631d | 0630738fae53f4068cead6456a194eb36791cbf3d97be414450fd31e03cc2237 |
| 0.5 | 805442 | c04f71aa14412ea67ec99b9d82506b85e6ecbe968f5c88d9973a45a957bfcafd | f248dd162d6b0569c011d9ac7d96af5a2b9ed299ab43369e7bbecd7a0cd88549 |
| 0.75 | 805442 | 0c6de5a34216465f506741fb4920f6cc9294e089c2d9b142c8421840f4b8133a | bebf56b6ab0972179b22764c5903beb70290cf48afce08bf21ffefa6d6ccff3c |
| 0.875 | 805442 | e49601deb078f6f07c0cbf04adaf3321c0397d5eb2be2ad8e4695ac68bc786b9 | b94070aab96ce10831949d6c31f4d1d054d19d2a810b360e6498eb233091f1a8 |
| 1 | 805442 | 8aeec813ead6e90c17346126caf0264af3a5393a13482e1154ec8f6027faeba7 | 7febe2acb7fc4d84e3738d65e325ce62030fb1053814f18cc50e1ed60cfdd1bd |

## Exact recovery and deletion scope

The cap observation is notes/run147-r1155-finite-geometry-cap-and-rim-46418667512-1.json, 75568 B, Git ab97c9e44246066b576b2237dee2ab8e63a8c39f, SHA-256 3b0274dfaf41af3ee9c803acf02953b03bb8e2f544ed3f9080b09444767547ac. It is complete and derived from the retained input above. Restore the exact original without depending on Actions retention:

```sh
git show bdf0361c4253a80644c5c860c3cc4097770e5257:topics/visible-flex-larger-amplitude/notes/run147-r1155-finite-geometry-cap-and-rim-46418667512-1.json > "$WORK/run147-cap-original.json"
sha256sum "$WORK/run147-cap-original.json"
```

This original includes every stage/field/check/report identity and all 69 actual detail hashes; it is not replaced by a best-row summary. Its typed stage table is decoded by column_paths, presence_patterns, row_presence_pattern and values. The previously retained recover_completed_family_terminal_summaries.mjs uses these observations as recovery inputs for old summaries; restore the named files at their original relative paths before running that historical recipe. The mathematical executable has no dependency on the observation reports. Existing notes/2026-12-01-run144-run147-actual-whole-summary-recovery.json and all earlier scientific conclusions remain.

At this first publication only the cap-and-rim report is eligible for ordinary deletion after the note is on main. Joint-cartesian and signed-sheets remain until their entire actual budgets and recovery identities are appended here. Nothing in this note upgrades any of the three finite runs to an exact or globally thick family.

## Joint-cartesian and signed-sheets: complete actual returns

The common input closure and entire budget above apply independently to each family. This continuation was prepared from both complete original reports and the already checked matching current source hashes. Every six-stage, three-frozen and three-refit record is complete with empty errors. Both families returned 69/69 geometry reports, 69 detail-file identities and 7/7 meshes; terminal and phase errors are empty. All seven PLY and raw-vertex identities reported as actually decoded agree with each corresponding index. This is an audit of those returned receipts, not a fresh optimization or binary rerun.

### joint-cartesian

PID 2830, 2026-11-30T12:26:54Z through 2026-11-30T14:13:59Z, exit 0. Actual scalar stdout lines: 274. Stdout 310918 B, SHA-256 6b9a0f44f4ad4a630a3b2edaa9c4e497aeafa6d729cf798a1b9586385d573413; family-return 24763 B, SHA-256 10fa04127fd5317d48271ce91e46372e707fdfcf318824ab17771134171daadf; receipt 71437 B, SHA-256 29d17b556594447605359b1b6e4fff9dd94812b65e9a610f7c937fd36d7d11f1; terminal index 20628 B, SHA-256 eff53aa4e225ec241f45ce560ad57b65c9367ffdf06cbaf9fbd44aa3ae24ff13.

| Stage | Parent | Seed | Accepted / attempted | Doubled G | Doubled C | Ordered inverse |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | - | 114803 | 5/5 | 0.3907293433141919 | 1.151647790211608 | 1.1423193335764317 |
| 1 | - | 114839 | 5/5 | 0.3912895825866196 | 1.0975992569274928 | 1.0933645600659954 |
| 2 | - | 114889 | 5/5 | 0.3906917103573225 | 1.1227005054209047 | 1.117644538305869 |
| 3 | 0 | 114803 | 4/6 | 0.390735720279316 | 1.2094403921375898 | 1.183831431331614 |
| 4 | 3 | 114803 | 1/8 | 0.3902404810611808 | 1.2108260345405124 | 1.1811680345206756 |
| 5 | 4 | 114803 | 3/10 | 0.39065241181186905 | 1.2107712902711316 | 1.2065899450143256 |

| Check level | Frozen doubled G | Refit accepted / attempted | Refit doubled G |
|---:|---:|---:|---:|
| 0 | 0.3906419380540973 | 1/6 | 0.39038831187432854 |
| 1 | 0.390643829916438 | 0/8 | 0.39038697777741327 |
| 2 | 0.3906587868102676 | 0/10 | 0.39040381094569754 |

Terminal choice fixed-metric-refit-02. Final doubled G=0.3903108665255623, C=1.1998622421761347, ordered inverse=1.2081722217715916, held ratio=0.17735315059017065, .865-ball shortfall=0.003348687540350781; D0=8.610517091852683. These do not meet the metric, held-motion or thickness requirements. No finite feasible flag replaces the terminal tests or proves global reach.

Immutable field: 3465 coefficients; word 05c4e2b4a8a7c9daa3f4cc4421f4ffd1cf5d4082294475bb82ef6965013275e1; archive 35710 B, SHA-256 a780b728e6cdc1ee8c517f9f0793b6d5766b7c62e2628bf3d1f298daa01bc2c2. Final field: 12075 coefficients, word 212088992d471fe3588cfec6e03b48491b2205f996610febc6e474c89c2fe056; archive 110094 B, SHA-256 5229c6a3b6b0a9b119edd8f8afc73cbee672772d5cda8abb25d6be2784d4e4dd.

| Phase | PLY bytes | PLY SHA-256 | Vertex SHA-256 |
|---:|---:|---|---|
| 0 | 805430 | 22f21371b2257d4aa3cdeb4cf1c49edb7e249511751081a86422541c072c705a | f6a4fb0d438ffe48e12449a73f29a659a8076d6fb67abfaaa5f9d7eae2fb8c47 |
| 0.125 | 805442 | 5156585708810a80764e5559c86b50cf97fbfffc062b51083a417baa55cc5aa8 | ce2c4075ed8680790a165b4b38032e3aa4dfb669c37681e5fb7de6a7793e2900 |
| 0.25 | 805442 | 687ae9485276c6a8fb622487cf5913de0ce06b0b2b19b6b679ddad08cc529155 | ff130f430c71a6789ad0253d7fd04c7163c8a5d736d50ab64eb4df601e355f95 |
| 0.5 | 805442 | 71d0a6f9565f1fee40ae7c78d5b23d455eca38009b872df6053662d12ceae463 | f09ce60341eb78d5809161fd47d2cd466d7314aeb49426f938c936cd82b9e945 |
| 0.75 | 805442 | c96aa9d77c272d7847b8850774dce5e5969f84c5fee863b23a01aad63f620f8c | e076259ff4e6659bd4810fcb46292f9b2d0c781365527786b3a7a76b842815f7 |
| 0.875 | 805442 | 2812dc7e3b7f76569436f667038f57cf0b3dd0dc7bde3772bf26a8906f71e284 | 16488801d38a1ec1b45bde7f2e5b170b3d4fdfe383704f9840bc295a7e96f7cd |
| 1 | 805442 | eb55077c878068bd514a4cb5d7ef3dc66bdaa8bd174ba637fbb4eafe8431a614 | b284bd7404f8a97febabcd5a486a258f14137e8620f702aa45deb1b10a05a7bd |

Derived observation: notes/run147-r1155-finite-geometry-joint-cartesian-46418667512-1.json; 72235 B; Git 6edb35fe18b41fecc296951e5652d2a576bca819; SHA-256 a30e8627cfe89f71ee869c7ecb671efdfb7726108ed65e8430ce933f31c2c7ad. Exact full receipt, all stage identities and all 69 detailed hashes recover as follows:

```sh
git show bdf0361c4253a80644c5c860c3cc4097770e5257:topics/visible-flex-larger-amplitude/notes/run147-r1155-finite-geometry-joint-cartesian-46418667512-1.json > "$WORK/run147-joint-cartesian-original.json"
sha256sum "$WORK/run147-joint-cartesian-original.json"
```

### signed-sheets

PID 3237, 2026-11-30T12:27:05Z through 2026-11-30T13:56:44Z, exit 0. Actual scalar stdout lines: 274. Stdout 308468 B, SHA-256 3d42ca552a74410a97acf82f9cdc741fa266823b1ba4117dd5ade10a3a136ff2; family-return 24716 B, SHA-256 ddbc9516fb34df22597cedd26b03a4a050fb656434b4a7045e4913653c0d6b12; receipt 71076 B, SHA-256 e6aeef12e93eacb67bfc96966b26a8cb3ed846168a8cf9793b79c3e5a822172e; terminal index 20583 B, SHA-256 753cbc45db30af3d7329ee1f30f63182538bc99a958468e660ba3361202df522.

| Stage | Parent | Seed | Accepted / attempted | Doubled G | Doubled C | Ordered inverse |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | - | 114803 | 5/5 | 0.3950498752581074 | 1.1240618796795494 | 1.1239030386917317 |
| 1 | - | 114839 | 5/5 | 0.3949057351117702 | 1.126059673147386 | 1.1261962198407585 |
| 2 | - | 114889 | 5/5 | 0.39362752701656245 | 1.1278524000816446 | 1.127468811731086 |
| 3 | 2 | 114889 | 5/6 | 0.37980570331029206 | 1.1667473438540623 | 1.1639646570509172 |
| 4 | 3 | 114889 | 0/8 | 0.37980379273837794 | 1.1697613309762336 | 1.1640659946358523 |
| 5 | 4 | 114889 | 3/10 | 0.3830707958187256 | 1.1615690634197031 | 1.1598774955098003 |

| Check level | Frozen doubled G | Refit accepted / attempted | Refit doubled G |
|---:|---:|---:|---:|
| 0 | 0.3831024432263967 | 0/6 | 0.3831024432263967 |
| 1 | 0.3831172019818058 | 0/8 | 0.3831172019818058 |
| 2 | 0.38311719422213397 | 0/10 | 0.38311719422213397 |

Terminal choice fixed-metric-refit-02. Final doubled G=0.38308244951605763, C=1.1598109914532841, ordered inverse=1.1604514793199139, held ratio=0.17721557198251056, .865-ball shortfall=0.00009204535763918109; D0=8.610517091852683. These do not meet the metric, held-motion or thickness requirements. No finite feasible flag replaces the terminal tests or proves global reach.

Immutable field: 4335 coefficients; word f7a5e8e386167ba8925b2a0ed0943fada90f59baf01df7b272ee674d16ab7709; archive 43590 B, SHA-256 56844cf3c13c7a9aeb416c2c555db3efee118f0b1524c4b565d74316ac679636. Final field: 13713 coefficients, word cb556de1d59fb0c40046b62f5c29bcbecf2717ed022f48ce981173ec5032de0b; archive 124438 B, SHA-256 d826c1c83a083b0c2c1a39672ca682bf59664c8066230189836ca75457dbf0a3.

| Phase | PLY bytes | PLY SHA-256 | Vertex SHA-256 |
|---:|---:|---|---|
| 0 | 805430 | 1c2e17e1adf70cabf96088b422cc06da460aee36c62ab0e90b8dae0f9c6cd63d | f6a4fb0d438ffe48e12449a73f29a659a8076d6fb67abfaaa5f9d7eae2fb8c47 |
| 0.125 | 805442 | f85d8c3ab352bfc3021e119099bbfcfecd171ddf83c62aff192822e0416d30b0 | d369c1380b58d68be90823e8c71be16b6923961e8fa00d988466dd2f98c7992c |
| 0.25 | 805442 | 644925d971dfcf882e7531a85b5e9074d410b6887bf201ddb36b7e92128f68cd | 6d675769659793a5a2606f20da2896474a0338d3c76c74a9e5ecf2413dfc0535 |
| 0.5 | 805442 | 77d8b0a00368970d847565c43e9857ee4388ecb383dc112ddc864e36f1c72390 | f84d3f32b07a59e45403b4926dbfeca551f666bd5ce35c6b8d7fb684c38a1f8f |
| 0.75 | 805442 | c8880b1a6dd528a5c07ec348617367a20596392a662d4ac25875753c19d76127 | df46edd67c0df7783aace3ffad706d2126a4b4663c9f3d77fd19e1460fa3cfe0 |
| 0.875 | 805442 | a180bbda02143d21d6d7b8f3fb9db54c884ac6cb7884ed733fa0142b429e6ba2 | a1a25b0500a25a744c85948c4610a31fd83b765794500fa80f021d71c867b37a |
| 1 | 805442 | 9a6ba4c3600f8715b3967388975f6d4e4c892b1420a64c5723cb1b3db39bdb60 | c9002d4e217b668554004111474bae90b096978bf882f057201dd0b98af396ba |

Derived observation: notes/run147-r1155-finite-geometry-signed-sheets-46418667512-1.json; 72355 B; Git 7a2ef9c73db18e13eb73d83f49588a3f076398a2; SHA-256 b1898d5d1a9315f836c1f0fb4aaf79e39e7567acef44d2fe161658b3e5505644. Exact full receipt, all stage identities and all 69 detailed hashes recover as follows:

```sh
git show bdf0361c4253a80644c5c860c3cc4097770e5257:topics/visible-flex-larger-amplitude/notes/run147-r1155-finite-geometry-signed-sheets-46418667512-1.json > "$WORK/run147-signed-sheets-original.json"
sha256sum "$WORK/run147-signed-sheets-original.json"
```

Only these three completed Run147 observation reports are covered. After this continuation is published, the two remaining reports may be removed by ordinary commits. The 12 current scientific roles, request, delivery, old recovery recipe and all scientific notes stay. Restoring the three historical observations is required only for the older summary-recovery convenience script; the cold scientific solver reads its retained source and parameter closure directly. No other Run number or unresolved source is authorized for retirement by this note.

The cap observation was retired in 85bcb34aaba4058404b58379d5ee716a74bced38 after the complete preservation commit 94dda4deaa4ee6ab575cbec94c23bc172c7f78c9.

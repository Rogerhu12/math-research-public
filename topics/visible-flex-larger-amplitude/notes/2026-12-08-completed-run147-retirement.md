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

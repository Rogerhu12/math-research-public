# Run 66. Natural terminal return of the three half-turn Darboux torus fits

Public Actions run [46200027573, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/46200027573), job [141149908644](https://github.com/Rogerhu12/math-research-public/actions/runs/46200027573/job/141149908644), used source and initial rules commit `17b2cfba2ead8c3d1beb5c345cc8759d90151d04`. The original child PID 2696 started at 2026-11-28T23:07:44Z and returned exit 0 at 2026-11-28T23:22:57Z. The job succeeded. The original program marked each of its 18 stages complete, with zero stage exceptions. It returned all 69 physical phase measurements and all seven requested two-periodic meshes for each of the three families.

## Whole-surface outcome

In the table, the two stage Gram columns use the original stage diagnostics. The closure columns use the independent physical-coordinate measurements on the 69 terminal phases. All entries in the last five columns are maxima over the respective returned family. The finite Hausdorff lower entry is expressed in world length units. The contact column counts possible extra contacts from the finite triangle test.

| Family | Level 2 stage Gram | Level 3 stage Gram | Closure Gram | Absolute principal curvature | Ordered inverse normal chord | Finite mesh Hausdorff lower | Possible extra contacts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| derived-frame | 0.9782004301760945 | 1.2484414069220726 | 1.9873690742528916 | 1039.7350130564441 | 731.5107325912309 | 0.463008255252055 | 0 |
| free-connection | 0.9958301359080708 | 1.2472350092627895 | 1.9864856054891087 | 1043.2053624941618 | 733.709127507724 | 0.46307885887762246 | 0 |
| localized-connection | 1.3119246357122938 | 1.770738928476018 | 2.0527011043786216 | 2450.538296262923 | 2587.903529959661 | 0.4692352095553486 | 416 |

For each family, the finest stage increased the Gram defect relative to level 2. The independent closure measurements exceeded the allowed relative Gram error of $10^{-6}$ in all three cases. Releasing the connection independently changed the closure error from 1.98737 to 1.98649. Localization produced 2.05270 and 416 possible extra contacts. The held-motion samples therefore do not give a solution of the simultaneous metric, reach and embedding problem. In particular, even the initial cross-section diameter $2A=0.18$ requires reach of at least $0.0054$. Each sampled maximum absolute curvature exceeds 1000, corresponding to a local reciprocal-curvature scale below $0.001$. These are numerical evaluations of the returned surfaces.

## Original identities

The terminal public note at commit `2d2ae64377182516628fe25e7c60bb93da1a76d2` is `notes/run66-halfturn-darboux-46200027573-1.json` (Git blob `a0c7e00f77de716a7702f13108fb08c4571301ad`). The executable request has 19812 bytes, SHA-256 `3390088417102353a44f6b5b5bebfb923cb613a0495a81c79efe3c9e7af6c5ac`. The command identity is `864375d1e389d70a78cf00fc690159371ac54731d8cef3b38de4efe27568491e`.

| Original complete object | Bytes | SHA-256 |
| --- | ---: | --- |
| Scientific stdout and stderr | 189266 | `10708366fc74cd71699f5ba228caf8b1bd5257db6779d7c1eaa75022be12dbe6` |
| Scientific summary | 32147 | `b8155e8f974b8f36b54a622ddacc30b2e055270252850493a3f4772255e27206` |
| Terminal inventory of all 271 original files | 40158 | `edb44150f32df59f1d68be83ad4c7e9c3e7928ff4798fe1470fbb4a7003e58d4` |
| Supervisor inventory of 18 stage files | 3799 | `cd40729d9661c06ca587e1108143d5b9adb6d357af6b75517f87c95abd5a1254` |
| derived-frame closure index | 31974 | `716f61652b1bfa360690bd49003dd163ab83ed61e249d856c4033dae79f82b5f` |
| free-connection closure index | 31996 | `a226f4b05750c4215e914589442ec32c5d0196577468f9739393a024bd2323cf` |

The two individual closure index identities were recorded in the live observer note at commit `55eff4ab170cf3a7f7e2ee85f6cb9e0fef7b71aa`. The terminal note assigns each set of 69 measurements and seven meshes to these final coefficient SHA-256 identities, in family order.

- derived-frame uses `0a962e84b86127f5d7c960805c3b5ab8dabda73dd0c4f0a02a2964333d0d0979`.
- free-connection uses `72bcc3c30fb28851e1d1dfbace4e2e56f40f9f9e5a2af76367c49b4e1f02fc06`.
- localized-connection uses `7f542935a143db942955713014465a7a9d989728d0168dcef0cf2b0246b21dcc`.

The terminal observer published the complete 271-file inventory identity and the three completion flags. Its full inventory exceeded the per-file listing threshold. The public observer records provide no separate whole-file SHA-256 for the localized closure index or for any of the 21 individual meshes. The original phase progress lines identify the phase geometry reports. They do not identify the separate mesh bytes. The third index and the mesh files are covered by the overall inventory identity.

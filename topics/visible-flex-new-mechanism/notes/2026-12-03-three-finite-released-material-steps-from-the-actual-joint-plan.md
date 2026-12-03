# Three finite changes of the released inverse material from the saved joint plan

**状态：数值证据。** 三个接受步确实改变了实际材料；仍有非零三次障碍和正的旧腰窗口超量，不构成固定度量的闭弯曲族。

Public Actions run [47014082535, job 143939045132](https://github.com/Rogerhu12/math-research-public/actions/runs/47014082535/job/143939045132) completed all three accepted finite changes of the **2336** inverse material. Each row below changes the reference material. The calculation keeps the prescribed regular first mode and reads the actual polar amplitude as well as both normalized physical Robin outputs. It tests candidates for choosing one fixed metric in a subsequent construction.

| Accepted trial | Line fraction | Cubic projection $I_3$ | Conditional fifth projection $I_5$ | Physical cubic Robin | Conditional fifth Robin | Worst sampled old-oval window excess |
|---|---:|---:|---:|---:|---:|---:|
| Starting material | — | 1155.158206 | 104906.461035 | −1206.573796 | −109575.802057 | +0.55213105 |
| 4 | 1/8 | 1073.238443 | 97633.333286 | −1121.007820 | −101978.950551 | +0.49088561 |
| 9 | 1/16 | 1026.070282 | 96538.085192 | −1071.740224 | −100834.953440 | +0.45650070 |
| 10 | 1 | **989.359204** | **21888.797581** | **−1033.395153** | **−22863.058456** | **+0.03185383** |

The table uses the accepted trial's physical Robin read and the refined geometry read where available. Both Robin values are obtained by division by the measured polar gain with the sign fixed by the Wronskian. The final refined gain $A_2=0.9573871152800417$ and the three accepted gains agree to within $10^{-10}$. The refined first Robin is $2.60476\,10^{-11}$. Fifth-order solvability on a genuine regular branch requires the cubic obstruction to vanish. The terminal cubic magnitude is still 989.36, so the fifth column here quantifies a conditional forcing. The sampled worst old-oval window remains on the excluded side of its necessary inequality. These floating computations carry no outward intervals for the altered materials.

On the final 4,408-node geometry read, $d=12.868399641829704$, $\chi=3.587255168207261$, the regular disk angle is 0.61560033511234, the sampled diameter is 2.2596259262950364 and the sampled peak curvature is 4.288946217154693. Their product divided by ten is 0.9691414068767765. The inherited old-waist material lower bound divided by this diameter would be 0.31782915554414154 if that waist were reachable. The worst sampled window ends at canonical coordinate 0.031510242737317375. The old one-fifth checkpoint has physical length 0.07232016746648072. Even the particular old one-fifth window has excess +0.024769298350067637. Thus the local curvature product and conditional macro bound have improved margins on some steps while the actual prescribed-waist restriction is still active. The new metric's global reach, a closed realization at the terminal waist, and any fixed-metric time family remain open.

## Recovery, independent check and costs

The first plan is the exact saved object of run 47013205038. The return records zero repeated initial adjoints and zero repeated initial linear programs. Ten finite material trials were measured. The accepted trials are indexed above. On the first direction, the independently reconstructed probe used step $2^{-14}$, returned first Robin $3.026\,10^{-12}$, and gave a maximum scaled derivative discrepancy below 0.000240 on the seven audited outputs. The actual conditional fifth residual fell chiefly on the third accepted step. Its predicted step underwent the same direct physical and refined reads as the others.

* Source commit `21d299f284a6b6ecf1f09e3c30a525269a887616`, source blob `66688d113330dd7fec051faf66238ae58fd918de`, SHA-256 `379f7f8a7dbb4d8d7f5d42fd0466a06939a99739c754cca16a7e6465b71b60f7`. See [scientific source](../scripts/r938_resume_the_released_core_from_its_actual_physical_joint_plan.py).
* [Initial plan and full dependency lock](../computations/run-resume-released-whole-inverse-material-from-the-saved-joint-plan-20261203.json) at blob `6ed6bb608e6d93360845baa1fe623b8309306243`. [Workflow](../../../.github/workflows/visible-resume-released-whole-inverse-material-from-the-saved-joint-plan-20261203.yml) at blob `9278f69da3024e88a4b651496e5d4ea79529de6a`.
* Outer entry including imports and output was **73,498,387,409 ns**. The contained script reported **71,903,653,760 ns**. These timing intervals overlap. They exclude dependency installation and archive retrieval.
* Full result `summary.json`, 51,442 bytes, SHA-256 `12a334a76149a3cce3bbec91861a0f164865e619000daa49e9c29e48a92ec69f`. [Artifact 15679407417](https://github.com/Rogerhu12/math-research-public/actions/runs/47014082535/artifacts/15679407417), 56,948 bytes, ZIP SHA-256 `e74c5e3d6586d1d81e0ec25a2c8853c01a8ae1c3840f1ac264a0aa7446c28fdc`.

| Input | Official run and archive item | ZIP SHA-256 | Restored state SHA-256 |
|---|---|---|---|
| signed | 46970630436, 15659933808, `signed_3.npz` | `3ea725e1ebef5ba03e5085a0554ba6bb5d747ddb56ca06d943869322eb626add` | `e957ae63ca10a249e990077b90d84eeaba0c933954ef5b7fab484a153a78373f` |
| leaf | 47000151407, 15670405914, `new_leaf_controls_1.npz` | `cb3bfaf84d2f0a20e561f2f097531b7d3c1f2d85e489aa58b2c1b2abe332a91e` | `7d84287f2bac3730b460e9561ba330047da70c9d1c76c214f0f2691d1de65e7c` |
| budget | 47004333229, 15674725162, `physical-shoulder-budget-2.npz` | `7a03b086c2383c95372451bacfc2d1492ea62629088fe1810ef0117838cad557` | `0099bad868a8fa58428f56a5e38302f9914a61b56b174677a9525f5f68826174` |
| previous | 47013205038, 15675922606, `released-plan-0.npz` | `70b649d4695f2e69b7312be52f9a9d254829af0479caf1441148e708e9375938` | `dac95ec605a99c7e4bd9998038252f5c6e8694b208f14aac9fbcc46803bb7388` |

| Accepted state | Bytes | SHA-256 |
|---|---:|---|
| `released-trial-4.npz` | 1171 | `7cd778e1a93166a39c84e7fcab92ff757a9830f676950252dbe73cbc55b56017` |
| `released-trial-9.npz` | 1171 | `4844108d0688fc5568bc8232de61e22cec5069eb8b1959843c9771d91a4d1175` |
| `released-trial-10.npz` | 1172 | `aea9d43386a878ff48a21e410b5e75a6b4ff5c9fc4eb346e964c1b4f90963035` |

The independently reconstructed lower/upper probe JSONs are 882 and 2,288 bytes with SHA-256 `7643f8f46f45cb24da3a08e6a86e5fd28c7991aa06e88558e0822ff2a6488866` and `776ad51fdfc49e3359eaa8eaed574ff2e9875f6153cc8127c30d617e277cc10b`. The archive and its authenticated summary retain all accepted and rejected reads and the subsequent linearized plans. Trial 10 is the true terminal state for any continuation.

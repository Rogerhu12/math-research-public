# 旧 CI 执行日志的容量清理

2026-12-07，Astra-exact-e68bc6c3-20261206。依根README§15，只从当前树移除旧process.json、execution.json及运行日志；这些是已有计算的冗长执行输出。保留各目录的科学短结果、报告、程序、输入及参数，不动当前物理输入，不改写任何历史提交。

容量run47919892325/job146979734250在2026-12-07T21:10:54.212339Z读取7d0085843f24968c0e92449b919a5bb977b7ada6，题目录199994392B、17642文件、剩5608B。随后新增已需要清理。此次51个文件共1185469字节；用以下小清单替代冗长日志。

完整旧文件均可从提交f9006a0698010c77341c2bbc1d07ae0b833f4e48的topics/visible-flex-exact-nearby/下原样读取；下表同时固定每个Git blob。各run号保留在路径；原命令、源提交、stdout及所有执行细节仍在该历史对象中。示例：

```sh
git show f9006a0698010c77341c2bbc1d07ae0b833f4e48:topics/visible-flex-exact-nearby/notes/actual_GH_source_fees_ci/run-44736533396-1/execution.json
```

| 题内路径 | Git blob | 原字节 |
|---|---|---:|
| notes/M32_body_cross_weighted_Green_ci/run-43637596465-1-M32-body-cross-weighted-Green/process.json | 76958533045ffa3b42628b98dda39f7660f15b86 | 14348 |
| notes/PWA_height_phase_saved_ci/run-46151738667-1/execution.json | a732a04d9722f10a4ee1fd1ccfda87b2b1bd2724 | 15179 |
| notes/Taylor_Hessian_Green_ci/run-43634452052-1-Taylor-Hessian-cut-Green/process.json | 313231db49b95fa005f4f6672054d95e5d734a01 | 10073 |
| notes/actual_GH_saved_response_ci/run-44740105701-1/execution.json | bff0a8a5a29029a00e51f6a19382486fcf2f66dd | 10580 |
| notes/actual_GH_source_fees_ci/run-44736533396-1/execution.json | 2d70cbc682060279f71846c0c61af8b677c90685 | 54316 |
| notes/actual_GH_weighted_response_ci/run-44746534556-1/execution.json | b09ab3accfffd0e39b81a27f582543c6f6705857 | 57850 |
| notes/actual_airy_primitive_ci/run-43605453793-1/consumers/process.json | abfedafe5e2b8937ff513d1c179d83f353f56d53 | 15075 |
| notes/actual_first_Airy_forcing_ci/run-43622131835-1/consumers/process.json | 0e4f0afa24670f407e714673481b3eb1720b16f9 | 13342 |
| notes/actual_first_Airy_forcing_ci/run-43623626229-1/consumers/process.json | f4e76897ed704112ea2e265f4832edbe2c77ec56 | 28411 |
| notes/actual_first_Airy_forcing_ci/run-43624260519-1/consumers/process.json | 8e83b225a350bc9e6f0785a200d066ab75a3bda4 | 36229 |
| notes/actual_first_Airy_seam_operators_ci/run-43625828234-1/consumers/process.json | 845f909e236ce73738e8ff953c91c2b36c4e05f6 | 40085 |
| notes/actual_root_parametrix_interface_ci/run-43608838195-1/consumers/actual-root-parametrix-interface.stdout.log | 10e0820333b86c292b4f58898b23db20fb6a4b97 | 231 |
| notes/actual_root_parametrix_interface_ci/run-43608838195-1/consumers/process.json | 13e208e45aa2e7a10bd426f4f12e8093b7266b9e | 16029 |
| notes/adaptive_collar_geometry_ci/run-43736004806-1-adaptive-collar-geometry/process.json | 319c44a1d2d7da979fed262a7c30283cc4d5b8cd | 17365 |
| notes/all_segment_Darboux_scalar_receivers_ci/run-43746008734-1/execution.json | 64dab676807dbd3ee0913bdde1bb7cd732d8410a | 35387 |
| notes/analytic_Airy_old_circle_sources_ci/run-43634456797-1/consumers/analytic-Airy-old-circle-sources.stdout.log | 5f515a99d80997a17de0437993615f13fce6a43d | 114 |
| notes/analytic_Airy_old_circle_sources_ci/run-43634456797-1/consumers/process.json | 3d055f2af4d09a1908523d437e8f7e732b3bc579 | 51260 |
| notes/anchored_auxiliary_root_fold_direct_leading_ci/run-43646714623-1/consumers/process.json | e6076de87f1577b692d6f029b86acdc7ee155930 | 29348 |
| notes/anchored_auxiliary_root_fold_direct_leading_v2_ci/run-43647998272-1/consumers/anchored-auxiliary-root-fold-direct-leading-v2.stdout.log | 595c0f604fea718039dfd7bf692f0eb0c7ff4ce2 | 254 |
| notes/anchored_auxiliary_root_fold_direct_leading_v2_ci/run-43647998272-1/consumers/process.json | 68c6aa98272fa6190b5e5a9a7fd3d4fdd82a6ee4 | 46443 |
| notes/auxiliary_root_complex_third_jets_ci/run-43640181602-1/consumers/process.json | fee96b78c80c9ce1b70755768652599a03cc54ab | 38267 |
| notes/body_mean_norm_ci/run-43588192611-1-complete-mean-norm-and-phase-direction/process.json | 001d47d57fffe2f252155725ccfe7dae141840e3 | 4624 |
| notes/body_mean_norm_ci/run-43589465579-1-complete-mean-norm-and-phase-direction/process.json | 42be8c312b34221e63a2aff854599ab4f59ad239 | 5376 |
| notes/cached_cap_L1_endpoint_ci/run-43692857656-1-cached-cap-L1-reference-endpoint/process.json | 114109e2d1b3980354ca4c3a3080bb0100c9cd09 | 13372 |
| notes/cached_cap_adjoint_proposal_ci/run-43662395328-1-cached-cap-adjoint-proposal/process.json | 9e833f2cf08de768eb7f9e9b51fc9e14d665aa79 | 15114 |
| notes/cached_cap_adjoint_proposal_v2_ci/run-43662865692-1-cached-cap-adjoint-proposal-v2/process.json | 30792416336c5731ce29db84bb24d0e0fccfe294 | 20571 |
| notes/cached_cap_intrinsic_ci/run-43674917925-1-complete-cap-cached-intrinsic/process.json | 6ffd3108db52c7e0832e86f34b9dfbc75c7d8f80 | 6912 |
| notes/cached_full193_matrix_pilot_ci/run-43645186441-1-cached-full193-local-matrix-pilot/process.json | 8fc8cbc0d62aa01f7bf390d22cce29131a9bd52f | 6991 |
| notes/cached_quarter_centre_Hessian_v2_ci/run-43628443697-1-cached-quarter-centre-residual-Hessian-v2/process.json | 53652576edbbbfe672d2cde79a472a3f0cecf1d0 | 22912 |
| notes/cached_weighted_cap_Q_ci/run-43694827122-1-cached-weighted-cap-Q/process.json | 8aac3a825081847c352509a456556e65bb709658 | 20886 |
| notes/cached_weighted_cap_Q_ci/run-43695160055-1-cached-weighted-cap-Q/process.json | c4983cf6f9a78d4935f7375ec2e7f3a8c70d1fdb | 18414 |
| notes/cap_Z_joint_coefficient_ci/run-43674204314-1-complete-cap-Z-joint-coefficients/process.json | 60a64abb7b12d225cefe7531f8bfe36f5a3029df | 6397 |
| notes/cap_adjoint_boundary_high_Grams_ci/run-43666716585-1-cap-adjoint-boundary-high-Grams/process.json | 85e017d8e72245298ca93dbf7d4bddb66a1ac8b6 | 20113 |
| notes/cap_adjoint_residual_Gram_pilot_ci/run-43664278200-1-cap-adjoint-residual-Gram-pilot/process.json | 99ca72f1ab5349c375c80d2908469ab1055326c4 | 18571 |
| notes/capped_Hhalf_saved_budget_ci/run-44745355257-1/execution.json | dda07d6d2e07e860d03c7047b022f5c27bbb179d | 11639 |
| notes/centre_mean_floor_ci/run-44727185157-1/execution.json | ef1838582da5c3dbfc29025bded3841ad90f3f02 | 56440 |
| notes/clipped_scalar_trace_residual_ci/run-43901776543-1/execution.json | 51c9089f70cdab615d3505133544fae95f04ad16 | 39658 |
| notes/closed_leading_airy_amplitudes_ci/run-43612196888-1/consumers/closed-leading-airy-amplitudes.stdout.log | 3a6f90d806466980fa341334fe736fae18894d09 | 344 |
| notes/closed_leading_airy_amplitudes_ci/run-43612196888-1/consumers/process.json | cbcae82a9ebbf410cd4dcc4ea627cef467e244fb | 14413 |
| notes/ephemeral_parallel_matrix_Green_Poisson_ci/run-43680721302-1-ephemeral-parallel-matrix-Green-Poisson/process.json | 597c95cc3efa5c777ded66e87b41e92aa0dccd09 | 45479 |
| notes/ephemeral_parallel_matrix_Green_Poisson_v2_ci/run-43681612825-1-ephemeral-parallel-matrix-Green-Poisson-v2/process.json | bfeeff63769914cc02512ff55d47653cfacecec4 | 39023 |
| notes/ephemeral_parallel_matrix_Green_Poisson_v3_ci/run-43690634784-1-ephemeral-parallel-matrix-Green-Poisson-v3/process.json | cb9b5eaeffede6c41e2979376116544d92b6eeda | 48681 |
| notes/ephemeral_parallel_matrix_Green_Poisson_v4_ci/run-43711315338-1-ephemeral-parallel-matrix-Green-Poisson-v4/process.json | ff451539a265fd2f15de101378e4c8f5d138f068 | 58225 |
| notes/true_root_trial_residual_ci/run-45806282910-1/execution.json | fe9146919336606026c3a80bd907687d2d702b30 | 5169 |
| notes/true_root_trial_residual_ci/run-45881752490-1/execution.json | 032fce0685904d76744cd144634bc173ad95f8e2 | 12482 |
| notes/true_root_trial_residual_ci/run-45884668422-1/execution.json | bb20eb68b6556a61fbe1e2fda5f4f88c016de810 | 23095 |
| notes/true_root_trial_residual_ci/run-45889161044-1/execution.json | a802b64018314bb7efc3739514489f97f7ac77c4 | 22721 |
| notes/true_root_trial_residual_ci/run-45920124552-1/execution.json | 3a22fd04fbb6c2eebf1ab16fd942ef2e0356e470 | 12583 |
| notes/true_root_trial_residual_ci/run-45926154640-1/execution.json | 091eeea5859065c100e223f4a3b0d12616580dc2 | 27324 |
| notes/true_root_trial_residual_ci/run-45928452441-1/execution.json | 1c7958c89d9d23c23d85e1ca31770b355bb1a48c | 26901 |
| notes/true_root_trial_residual_ci/run-46117170011-1/execution.json | b7cd207bde18cdfc9ece5198d69724e37367f05f | 30853 |

# Byte-exact sharing of historical Python sources

Each listed historical source is reconstructed from its unchanged local base and explicit line edits before execution. The full original bytes are checked by SHA256. The helper and wrappers contain plain Python text. The original source can be emitted by running its wrapper with --restore-original-source. Existing historical Git versions retain the original files as well.

All selected sources were screened against tracked executable and serialized source files and all small workflow files for original-source hashes. Exact basename references were checked individually. Selected references are direct command-line invocations or workflow path triggers with the complete topic available, and there are no source-text loaders or serialized executable filename consumers. The shared helper and unchanged bases remain within that same topic. Historical hashes in prose identify the reconstructed original source bytes. The reconstructed sources were compared byte for byte and syntax checked. This change executes no scientific iteration and changes no registered result, completed budget or unfinished budget.

| Original path | Base path | Original bytes | Wrapper bytes | Original SHA256 |
|---|---|---|---|---|
| notes/audit_actual92_p3_inner_bytes.py | computations/root_20261115_audit_actual93_inexact_p3_bytes.py | 40837 | 10027 | 56d1ca0f44216250b1ebc0535cbb862e971738428a3931e31109d01db968e7bc |
| computations/geometry_20261114_continuous_cover_budget_v2.py | computations/geometry_20261114_continuous_cover_budget_v3.py | 25458 | 1768 | 65badab8ef602fa74afaee3e6ebb4aa62e0af89d0a36536f6482bf555e7cafab |
| computations/root_20261116_current_C_ten450_original_or_refined_postsolve_necessary.py | computations/root_20261116_current_C_ten450_live_query_postsolve_necessary.py | 24739 | 2087 | a565bc881fc3909ba4a4bb7769dce59202611b00c0d15597fabef28f6a5f4235 |
| scripts/resume_20261120/actions_closed_geometry_combine_v2.py | scripts/resume_20261120/actions_closed_geometry_combine.py | 32519 | 12412 | 6c02b43e451b5e98107e6cd2638fe442f31b5eed8fe288da61ed8e5302c92156 |
| computations/root_20261116_current_C_frozen450_mesh_necessary_readout.py | computations/root_20261116_current_C_frozen_M_necessary_readout.py | 25196 | 6698 | 3949b61a4d7c5d96b5751f33ca1fd20288a176b73a9df97dd087ae828e65428c |
| scripts/resume_20261130/r1216_static_gram_model.py | scripts/resume_20261130/r1221_static_gram_model.py | 18141 | 1053 | 0045e56e1567ec31e56f3c59469d2ad38c5bd4c377b1bf9bad712a3fb38984f7 |
| computations/geometry_20261114_fifteen_query_collocation_observer_warm.py | computations/geometry_20261115_thirty_nine_query_collocation_observer_warm.py | 16716 | 1237 | 3e9124137fa5ff8fb81bee17bfdce9dfffca6d2e61f90f223adf7e61f34b5d23 |
| computations/root_R171_M20_complete_continuous_residual_v4.py | computations/root_R172_correlated_Bernstein_residual.py | 15956 | 1224 | 86c1a7aab0df68b5b11054a7da22b1f015035309f2e8ebd8f0a845d1c79ce671 |
| notes/2026-11-17-parallel-model-pulse-gram-cancellation-certified.py | notes/2026-11-17-parallel-model-pulse-gram-representative-cells.py | 17729 | 4831 | 0609703352cbd0814425df5164a49adceed8922349445e38c76c3196ff7bc04e |
| notes/2026-11-17-parallel-geometry-implicit-lm-quintic-readout.py | notes/2026-11-17-parallel-geometry-implicit-frenet-quintic-readout.py | 17736 | 8359 | 823ee1faca98fa3fedc0ee6bc5cbcb4fce560730186bedf1a9263c2366bf9f3d |
| notes/2026-11-13-strong-old17-derived-geometry-cleanup-r1-first-validation-source.py | computations/remove_completed_old_m28_geometry_arrays.py | 9025 | 1159 | da9ccbab0a4e4bd283fbecca70d8264fd724cbac7b07c42c013c0146a83ff5a2 |
| scripts/resume_20261120/fullclosed_point_cotangent_proxy_failure.py | scripts/resume_20261120/fullclosed_point_cotangent.py | 8147 | 846 | 582321af3a041448fdb6dfd88e285ece357e60e9083161666e1cc3a3a9e2d0d9 |
| scripts/resume_20261130/r1216_ellipse_static_seed.py | scripts/resume_20261130/r1220_tall_ellipse_static_seed.py | 8717 | 1829 | 6131ae57e420b02cd7806262aa2c9cedc77e49a3080f84ac6721b74b3e47c905 |
| scripts/resume_20261130/r1147_ten_channel_sphere.py | scripts/resume_20261130/r1151_thick_dwell_sphere.py | 9344 | 3167 | d42d9670e7c0ff4b7180431854fbaf1a78713d0efe4b711f762545f64b22f663 |
| scripts/r1797/whole_cap_arclength.py | scripts/r1779/latitude_pose_arclength.py | 16194 | 10369 | cc0191067e5e61126361a0af67388a5d4d7270cb67567b6d2cd0c68b99b5e14d |
| scripts/r1586/fixed_width_before_operator_fix.py | scripts/r1586/fixed_width_arb.py | 6980 | 808 | cd4a4015bcaab04fb2fa07a661df3bec64df1ed6c9abed8b7d0ccd25e7981aaf |
| scripts/r1623/free_pole.py | scripts/r1619/rim.py | 10088 | 4837 | e4c83396642900cb8a4312cb81a6dbfb7f22f0edf09cdd1b5a5e076ca95b1085 |
| scripts/parallel_20261117_prefix_arclength_readout.py | scripts/parallel_20261117_pulse_arclength_readout.py | 7539 | 2111 | 0ad4400b648cfd2937b58c59a811c3a2cdb30af68e3b3c3e261091e097dbdaf2 |
| computations/root_R171_owned_batch_driver.py | computations/root_R174_owned_batch_driver.py | 6653 | 1224 | 96f816276fdfe10247f064d3f7b82838f1a5a6c7065c487cc962791a25c06d43 |
| scripts/r1632/forms.py | scripts/r1652/powers.py | 7262 | 2102 | 6fcd541d2c3ccf6d8edaab40f7c2473949b37fa4fe2c8f6e068853f987ed2461 |
| scripts/r1593/short_meridians.py | scripts/r1593/short_continuation.py | 7257 | 2285 | b93efe9ca15ad42f4a44a62c6bfa3d77a160e198f76b5b240705477a8549db5d |
| notes/2026-11-17-parallel-root-normalized-pulse-curvature.py | notes/2026-11-17-parallel-root-normalized-component-curvature.py | 5805 | 1434 | 0a37e776b74a7fdaa87f7b5015500d24609303ebdc5783f7dca682b8657dfb46 |
| computations/larger_r1330_cartesian_basis.py | computations/199e704e_normal_vector.py | 4570 | 1900 | 9ac439989488be545bbeb7634d17aa3c0d7e3cd98c30e9028f13178f170db17f |
| scripts/r1547/directed_spindle_body.py | scripts/r1551/directed_coaxial_axis.py | 5668 | 3148 | fdb895ad8e88aa131b3b31974630c6c7864a999d63360d40f71e083274d880f0 |
| computations/root_20261114_ci_job.py | computations/root_20261114_public_job.py | 3980 | 1379 | 50c6883f2699c3766ff728b1a3c8da061ec1648c35c056906a5e9f10558829e8 |
| computations/tail_r33_refined_high_joint_box_before_floor.py | computations/tail_r33_refined_high_joint_box.py | 2647 | 821 | b27785f57335d8e9f288f30132afc25cba51995ad87152e3242b5a5311d8e212 |
| computations/199e704e_normal_shoulder_tube.py | computations/199e704e_normal_replay_check.py | 5977 | 4314 | 5ef9ee8930b1f7fee44537875f959bbb2b1e8387b11b15489419bbfacdf9a9c9 |
| scripts/r1826-physical-step-film.py | scripts/r1834-actual-common-metric-film.py | 2769 | 1755 | 24b1d351786322e0640c5352c9d83347ac832fca107a06ccd74888906814fb8c |

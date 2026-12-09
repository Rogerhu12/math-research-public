"""Insert this q151 session's signed receipt entries into the current main manifest."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

SESSION = "Mech-q151-4f20805d-20261202"
OWNER = "extension_4f20805d"
RECEIPTS = (
    ("extension_progress16_recovery_4f20805d.json", "7980888c3c37f0a106eb163a41199279f8b4f1a1a0104d105824523d1f44b2a7",
     ("progress16_recovery",)),
    ("extension_progress17_recovery_4f20805d.json", "03cc4d1b6935eee3de7d8cd36f454cc4f5e64979202d6ff999225769fd83e6a0",
     ("contact_fixed_free_sync_completed",)),
    ("extension_progress18_prepared_4f20805d.json", "2d08a8fa3ae7a2854d06d056506b7e4f1334130490eb4ee1fc39dd2f98ec94bc",
     ("batch15_source_fold_and_contact_implementation",)),
    ("extension_progress19_prepared_4f20805d.json", "d39e77837420e85972992df5d95d9a0d4eaa5bf4303384343a257eb1716e0c48",
     ("f90_source_spans_preparation", "fold_K25_secant_support")),
    ("extension_progress20_returned_4f20805d.json", "da69933476ef27991bad061859f45235acb310264fcb30abd6f072e62d7f43ae",
     ("H150_h080_K17",)),
    ("extension_progress21_source_4f20805d.json", "0d66f19878be55c1a696e6f3662f9a01d20bf53696311ef82d7bcb264ebc4533",
     ("radial_zero90_source_equilibrium", "H020_compliant_free_L2_prefix94", "batch16_actual_prefix_and_radial_path")),
    ("extension_progress22_returns_4f20805d.json", "e34d2842398e952d062edcba865ab656a0ffc5120ed02ab500905f8c7de78fe2",
     ("H020_fixed_sync_L2_prefix85", "D150_K17_first_reception_prepared", "radial_well30_source_equilibrium", "contact_software_and_local_angle_returned")),
    ("extension_progress23_source_followups_4f20805d.json", "88d9dd8d2849a78651ac3bfad740b4101c6ad64daf4a3436b56f77b867d6cbe4",
     ("H150_h080_and_D150_archive_verified", "F90_G3_G5_fixed_path_returned", "source_K25_G3_fold_returned", "source_full90_K21_K25_returned", "batch18_actual_parent_followups")),
    ("extension_progress24_release_targeted_4f20805d.json", "62bc2a978daa8d4763448b040fd4d199d72a9bef9977d0ca9dd3a284830b9782",
     ("H020_compliant_sync_L2_release_prefix", "F90_targeted_tail_angular_prepared", "batch19_release_and_targeted_readback")),
    ("extension_progress25_source_returns_4f20805d.json", "f2e4ce9ab57b3acab5c2aab462e35110ada602ccc270217d7d5a94be78cc761e",
     ("contact_h060_source30_returned", "free_H060_a90_source_profile25_returned", "free_H060_K33_and_four_tangents_returned", "F90_targeted_returned", "batch20_actual_parent_and_archive_followups", "H020_compliant_sync_L2_completed")),
    ("extension_progress26_returned_and_levels_4f20805d.json", "ded5442b5ec95837b69c8426430ada384ab28e3d6a7abef4475b50fc7ee7dc30",
     ("H150_K25_two_full_archives_received", "fold_K25_G3_G5_center_returned", "zero_well_complete_source_tangents_returned", "source_full90_K41_returned", "hand_angular_zero_rule_failure", "batch21_actual_parents_and_strict_recovery")),
    ("extension_progress27_space_and_phase_4f20805d.json", "65ecf3292aee57c54b51b192906e0f7415885a44140947ddeedbc77d29dd9f0b",
     ("hand_angular_two_parents_closed", "source_H060_K49_three_states_returned", "H010_phase5_K41_source_returned", "K17_zero_arc_existing_data", "old_F5_analytic_cap_returned", "batch22_actual_parent_space_followups", "engineering_original_gate_scope")),
    ("extension_progress28_true_extrema_and_phase_4f20805d.json", "a54f6f45de8481dc4ff73ee0e08cdd7c8ccb126e9e6bbf02b6e3cd63e9f87137",
     ("held_physical_extrema_source_failed", "H010_phase5_K41_F7p5_returned", "batch23_actual_peak_and_phase_followups", "optional_source_efficiency_helpers_prepared")),
    ("extension_progress29_locations_and_extrema_4f20805d.json", "1e4be59f32967a8f3745d4b0503d5d1800a6ab84b1a648959f6b70aaf8fb0595",
     ("H060_K57_three_source_anchors_returned", "fold_a90_K33_G3_returned", "held_three_archives_physical_peaks_received", "hand_return120_frame_failure_recovery", "H020_compliant_free_L2_completed", "batch24_actual_locations_and_extrema",)),
    ("extension_progress30_true_peak_and_angular_4f20805d.json", "4cd5871b4833cfd9182535914d16589a528420b78d0eb19b743175fd18efb249",
     ("H010_K41_F3p75_returned", "fold_a90_K33_two_source_centers_returned", "H060_K49_K57_meridian_locations_returned", "hand_outgoing80_source_nonstationary", "batch25_actual_physical_followups",)),
    ("extension_progress31_source_peaks_and_local_space_4f20805d.json", "4251fc59c6946295be5d7ff48ac2d49d49d7ba5c04870497bed8b8879dc923db",
     ("three_held_source_peaks_equilibrated", "H010_F3p75_theta256_returned", "H040_K25_and_a30_K21_archives_authenticated", "H020_compliant_free_true_cycle_received", "batch26_actual_parent_continuations",)),
    ("extension_progress32_single_direction_and_actual_prefix_4f20805d.json", "08efdceae1af23815806ea7e7b49565b0936e85f190f181853ad2055bcf5ad57",
     ("H020_fixed_free_original_complete", "batch27_single_true_F5_and_real_h040_prefix", "hourly_rules_0935_unchanged",)),
    ("extension_progress33_local_anchor_and_native_angle_source_4f20805d.json", "97438b13ae8348522846894da1b5d8e507e9f8368d6e3032f6d428cce28a9725",
     ("H060_local_L1_three_actual_equilibria", "a30_K21_actual_source_pair", "actual_K33_thin_fold_location_request",)),
    ("extension_progress34_contact_grid_and_actual_successors_4f20805d.json", "62996aaf227ed39f9085922bc29c295b464abf9280f58001d612e87dca516135",
     ("held80_actual_fine_contact_axis", "three_new_original_complete_held_cycles", "actual_K33_mode_location_received", "H010_one_true_direction_and_D150_archives_received", "batch29_four_actual_parent_axes",)),
    ("extension_progress35_independent_source_axes_4f20805d.json", "793983cce69339fa7acb5851b7965d6e8bf4831ec6403efde320226d898ca3bc",
     ("H060_local_L2_three_actual_equilibria", "H010_F1p875_original_sampler_rejection", "batch30_independent_fold_source_axes", "hourly_rules_1035_unchanged",)),
    ("extension_progress36_actual_hand_space_and_source_receipts_4f20805d.json", "51128f07031f856465bb2880ede22a92a876c1ea778a9530aab169af2625daf2",
     ("hand_30deg_K16_actual_up_down", "hand_80deg_kp256_actual_fine_grid", "fold_a45_a60_original48_K21_source_pairs", "fold_a90_K33_actual_theta256", "H060_L1_L2_actual_full_distribution", "batch31_actual_hand_successors_and_archives",)),
    ("extension_progress37_actual_space_and_peak_followups_4f20805d.json", "7bc9abba21f55d310182e8cc6041ddb94b3e606e05e62ebfed9e58d4d621738f",
     ("hand_H020_fixed_sync_second_actual_prefix", "hand_H040_compliant_sync_original_completed_wrapper", "batch32_actual_space_peak_and_prefix_requests",)),
    ("extension_progress38_exact_ancestor_and_original_h040_sync_4f20805d.json", "568ca967256bf96eb801cb25e5d278daf8abd12c06178d23b8ce871ad3f8919d",
     ("hand_H040_compliant_sync_complete_original_archive", "hand_H020_second_ancestor_identity_restored", "hourly_rules_1135_unchanged",)),
    ("extension_progress39_actual_source_and_peak_returns_4f20805d.json", "fb363336ea87b7001f366b57f0b1c305421e6b277bc2080bab30110f942220e6",
     ("fold_a30_same48_K25_actual_source_received", "H010_F1_sampler_and_original_M7_a45_archive_received", "H060_full90_real_L2_to_broad_L3_received", "fold_a90_K33_same_field_peak512_received", "batch34_actual_source_and_peak_followups",)),
    ("extension_progress40_actual_K20_and_source_path_segments_4f20805d.json", "d2180906fb77b44a044153e57b228eb21248f477fae9d2f7dcf90e9e53065bb7",
     ("hand_actual_K20_both_30_degree_branches_received", "batch35_real_K24_and_L2_source_path_segments", "batch34_actual_workflow_identity",)),
    ("extension_progress41_actual80_and_sampler_peak_returns_4f20805d.json", "5e90b1f59d7e10fd7fb99ebca53de85fa31e2ca651744ada965140aeb038ed8f",
     ("hand80_actual_K16_received", "H010_F1_actual_registered_Gauss_sampler_rejected", "H060_L2_L3_same_field_global_angular_peak_received", "batch35_real_zero_equilibrium_failures_repaired", "batch36_actual_hand_successors_source_recovery_and_original_archive",)),
    ("extension_progress42_plan_name_recovery_4f20805d.json", "066b4c577f3c515294045027c01cbfe32ef373adf6a3e99fd3ecfab13efb08e5",
     ("batch36_plan_label_recovery",)),
    ("extension_progress43_source_folds_and_extended_phase_4f20805d.json", "dfbc47e5d9fce15ea9ff6be2948e7522cff57040c1392cf9dfc6a6505f4bd5f4",
     ("H020_fixed_sync_actual_original_cycle_complete", "a90_same64_actual_K49_source_received", "a60_same48_actual_K25_source_received", "critical_thickness_scope_clarified", "batch37_actual_source_and_extended_new_direction_requests", "hourly_rules_1235_unchanged",)),
    ("extension_progress44_actual_hand_azimuth_and_amplitude_paths_4f20805d.json", "ce6c06f0e9d495fad50071090ca3d9ad95f6685e3556600930a29737b5e48ca7",
     ("a45_own48_actual_K25_source_received", "H060_actual_L2_high_amplitude_first_intervals", "hand_actual_outgoing30_K24_received", "batch38_actual_hand_azimuth_and_peak_band_source_paths", "independent_signed_fold_figure_prepared", "batch37_four_actual_jobs_running",)),
    ("extension_progress45_actual80_K20_and_H080_original_4f20805d.json", "9c3e918045b59c9be68bfd44f179798ed94e6726bb89525b550580da295e3be8",
     ("hand_actual_fine80_K20_received", "H080_fixed_free_original_header_received", "batch39_actual80_K24_and_signed_original_H080_read", "batch38_actual_five_jobs_started", "executor_retry_1318_unavailable",)),
    ("extension_progress46_actual_L4_phase_and_thickness_4f20805d.json", "490a614c011696137d9637092ac6222e75e8ef1ffc5f637bfeaa731459db2ec6",
     ("free_H060_full90_L4_actual_received", "free_H010_actual_F1p875_phase_axis_received", "free_fold_a60_48ring_K33_received", "free_fold_a90_64ring_K65_received", "free_H060_actual_L2_middle_phase_received", "free_H060_L2_zero_arc_reuse", "H080_compliant_free_original_header_received", "H040_fixed_sync_original_return_observed", "batch40_actual_parent_followups", "rules_1335_executor_1350",)),
    ("extension_progress47_actual_fold_sides_and_L2_tails_4f20805d.json", "0f7a1d26bfc2b7ea856c1c4a1924004ab0ae86cdcda93ff1672bce4a94c829a8",
     ("batch40_started_and_phase_interface_failure", "batch41_same_K65_actual_sides", "batch41_real_L2_fixed_tail_points", "existing_H060_full_amplitude_descent_necessary_condition",)),
    ("extension_progress48_actual_M_and_thickness_4f20805d.json", "ff68d502aeaa006b5eb37069b3d56d2265ded44dcb82216b061b879290097ed9",
     ("batch42_actual_followups", "hand_actual_30_M12_and_return_K24", "H060_two_actual_low_L3_returned", "other_thickness_actual_L2_source_anchors", "fold30_45_K33_actual_received", "h080_free_native_loops_actual_received", "rules_1435_executor_1455",)),
    ("extension_progress49_actual_angular_and_soft_finger_4f20805d.json", "a790851d9063fb3ede057c32335ecc5fddd4ee6c6e94048d27495980636c2cdc",
     ("batch42_actual_started", "batch43_actual_independent_successors", "H060_two_low_L3_formal_reception", "H060_61_actual_L2_source_path_points", "fold60_actual48_K49_returned", "H080_compliant_sync_original_stage_received",)),
    ("extension_progress50_actual_phase_arc_and_junctions_4f20805d.json", "31d0eba7b8dcda38ca37972fc85e40e94437b14973074ef182092cd4cf64a1b3",
     ("batch43_actual_started", "batch44_actual_successors", "actual_phase45_reached_zero", "H060_actual_21_tail_source_points", "fold90_actual_K65_upper_side_received", "rules_1531_executor_1529",)),
    ("extension_progress51_actual_hand_and_phase135_4f20805d.json", "52492e829cb8ad29990ff5a94c796052f7d273fbf97a0242e690a19e5206e874", ("progress51_actual_receptions", "batch45_actual_successors", "hand_actual_M16_M12_and_soft_H080", "H060_actual_M7_three_and_same_L2_table", "H060_actual_history_135_exit", "fold30_45_actual_K49", "rules_1531_executor_1615",)),
    ("extension_progress52_actual_sides_and_remaining_spaces_4f20805d.json", "9ed608b80f0b38f7edb39a8a61d69684faff617d8e39483837cc27370f340494", ("progress52_actual_receptions", "batch46_actual_successors", "fold90_K65_original_two_sides", "H060_five_interior_junctions", "D150_four_full_source_anchors", "rules_1628_executor_1615",)),
    ("extension_progress53_actual_curves_and_complete_sections_4f20805d.json", "9d778c44835b1ab94cab3ba677306524582bb726ccaac035a01ab4efaf82c0dc", ("progress53_actual_receptions", "batch47_actual_successors", "fold60_actual_K65", "H060_actual_phase180_and_terminal_connections", "H060_source_curve_PNG", "released_polar_hand_pose_symmetry", "rules_1628_executor_1648",)),
    ("extension_progress54_actual_return_and_common_thickness_4f20805d.json", "5580e6485c97f8f0f0144146c08f94cd909a6bb1a824ae906159639022df9132",
     ("progress54_actual_receptions", "batch48_actual_successors", "contact_H080_actual_K16", "H060_actual_A15_to30_and_return", "a30_actual_K65", "actual_fold_sides_and_common_h_request", "H010_K57_actual_representation_stop", "rules_and_execution_at_batch48",)),
    ("extension_progress55_actual_sources_and_phase_return_4f20805d.json", "e76c4da0068aa351baf9567e0adf734b86d53d83145e2eec119ddc1f4d887ded",
     ("progress55_actual_receptions", "batch49_actual_successors", "batch49_rules_and_execution",)),
    ("extension_progress56_actual_hand_D150_and_fold_sides_4f20805d.json", "db343ea18f6cb8636f5b9cb48ebdefefef5d26563edbbe49c7831d1b3fab2338",
     ("progress56_actual_receptions", "batch50_actual_successors", "Q4_local_barrier_thickness_slope", "batch50_rules_and_execution",)),
    ("extension_progress57_full_native_hands_and_true_thin_pairs_4f20805d.json", "f8cfad3b59475f8cde91a79d008bde74c2381bb5289883de7075af4b4f3bdd40",
     ("progress57_actual_receptions", "batch51_actual_successors", "M7_six_completed_spectrum_coordinate_recovery", "batch51_rules_and_execution",)),
    ("extension_progress58_actual_thin_hands_M7_sections_and_angular_axes_4f20805d.json", "e5bfeda50585ae74434df781ada5211e0f84b1a3d862e22eaecb4d6bf1e24d3a",
     ("batch52_actual_held_source_successors", "batch52_H020_fixed90_K16", "batch52_H020_soft_two_actual_295", "batch52_H040_soft_actual_K16", "batch52_M7_four_accepted_two_JSON_failures", "batch52_original_H150_32_source_states", "batch52_a45_K65_actual_two_sides", "batch52_a30_original48_K81_actual_center", "batch52_source_angular_reads_prepared",)),
    ("extension_progress59_true_M24_peak_and_fixed_path_angles_4f20805d.json", "07af1f12bc8de0ff3765f506b95861385c08293bdc10521015f4702b373e78ee",
     ("batch53_H060_out30_actual_M24_and_M28_successor", "batch53_a30_actual_original48_K81_two_sides_prepared", "batch53_fixed_amplitude_47_actual_fields_source_angular_prepared", "batch53_D150_H150_ten_feasible_competitors", "batch53_H080_soft_M12_fixed_only_helper_removed", "batch53_four_actual_source_followups")),
    ("extension_progress60_hand_successors_and_resolved_M11_low_anchors_4f20805d.json", "b078ed58b352f4239d28aab40b7758ae7e91629bbb86d7c0ab512e8cee7ad836",
     ("batch54_five_remaining_actual_followups", "batch54_H040_fixed75_actual_K16", "batch54_H060_fixed80_actual_M20", "batch54_H080_soft_sync_actual_held_and_two_releases", "batch54_native_sixteen_actual_endpoints_read_prepared", "batch54_H010_actual_K57_and_membrane_location", "batch54_H060_M11_low_M_axes_passed_full90_remaining_peak")),
    ('extension_progress61_actual_hand_neighbors_and_phase_geometry_4f20805d.json', '875ee58cc31f1b9cfae6ab43818f48d740d194e2c9ca8c46d19cf2b99c13dec2',
     ('batch55_four_actual_held_neighbors', 'batch55_contact_fine_pad_and_material_phase_followups', 'batch55_H_D_47_actual_source_angular_fields', 'batch55_H060_original_F15_actual_cycle', 'batch55_H_D_five_true_F5_first_states', 'batch55_H060_M7_actual_angular_and_M11_low_reads', 'batch55_two_M7_well_JSON_only_recovery', 'batch55_H010_actual_membrane_location', 'batch55_canonical_material_geometry_and_polar_reader', 'batch55_execution_and_rules')),
    ('extension_progress62_hand_peaks_thin_barrier_and_material_phase_4f20805d.json', '696f51783f18dfbbbe888d71eb12fdecec216350f836eb78876f5892493d3c66',
     ('batch56_four_returned_hand_sources', 'batch56_four_hand_successors', 'batch56_common_h005_a90_real_barrier', 'batch56_thin_actual_H010_meridian_successor', 'batch56_three_fold_M_successors', 'batch56_forty_H_first_nodes_and_sixty_D_inner_nodes', 'batch56_canonical_material_F5_geometry_only', 'batch56_execution_and_rules')),
    ('extension_progress63_hand_history_and_anchor_angular_checks_4f20805d.json', '632119ca49c3d1f10f16119b9ad01c34037b4346c4de3be37186bec826365f3a',
     ('batch57_held_H040_actual_fine_pad', 'batch57_five_held_successors', 'batch57_free_H060_actual_full_M13', 'batch57_K65_common_h010_angular_barrier', 'batch57_sixty_D_eight_H_source_angular', 'batch57_H010_two_true_segments', 'batch57_execution_and_scope')),
    ('extension_progress64_actual_hand_and_D150_histories_and_M7_well_4f20805d.json', '15229aa117f33545c4361bc6576cf56358e5c48b34eb762fda83cdb2da20c83b',
     ('batch58_H020_two_true_held_neighbors', 'batch58_two_held_source_recoveries', 'batch58_D150_remaining_forty_and_five_zero_meetings', 'batch58_thin_native_and_five_peak_recoveries', 'batch58_common_h005_source_angular', 'batch58_M7_saved_complete_spectra_and_canonical_reference', 'batch58_execution_and_scope')),
    ('extension_progress65_native_endpoints_two_releases_and_source_folds_4f20805d.json', '7a2e60d2ba3409e3de970d71d3af0d5ae0fde2e16242cb4470d08a05e9c76528',
     ('batch59_native_sixteen_cycle_endpoints', 'batch59_H020_actual_return_zero_and_two_releases', 'batch59_H080_two_boundary_source_states', 'batch59_H020_fine_pad_neighbors_and_recoveries', 'batch59_actual_M11_low_angular_and_sections', 'batch59_actual_60deg_M7_fold_and_M9', 'batch59_90deg_common_h005_barrier', 'batch59_execution_and_scope')),
    ('extension_progress66_second_cycle_material_release_and_absolute_barriers_4f20805d.json', '12f76c46ce5b34cd6222a460d681813022218c05500197de8f13fe8bcc6ad805',
     ('batch60_four_actual_held_space_neighbors', 'batch60_H020_four_second_cycles_and_return_release', 'batch60_full90_M13_source_orbit_and_fixed_section', 'batch60_D150_sixty_measured_source_angles_and_remaining', 'batch60_H150_eight_original_binding_recovery', 'batch60_same_absolute_h010_actual_K81_and_h005_successor', 'batch60_canonical_phase_first_point_implementation', 'batch60_execution_and_scope')),
    ('extension_progress67_measured_fine_pad_paths_and_same_wall_angles_4f20805d.json', 'a2b339edbfc1453a32f996ea459b8c16ec8f4a07b725e52b485b69bdf6423d21',
     ('batch61_H080_measured_fine_pad_and_displacement_successor', 'batch61_H040_two_distinct_held_successors', 'batch61_K65_fixed_wall_h005_source_angular_comparison', 'batch61_H150_measured_interiors_and_registered_histories', 'batch61_five_angular_midplane_source_peaks', 'batch61_execution_and_scope')),
    ('extension_progress68_held_fine_pad_sources_and_four_radial_fold_brackets_4f20805d.json', '4ce77a178ace3830f7378c657592f56c25ae96f73036d744fcda23b13efcef05',
     ('batch62_actual_soft_return295_and_fixed_out30_fine_pad', 'batch62_actual_H040_force_and_surface_candidates', 'batch62_actual_H8_D40_angular_source_fields', 'batch62_actual_a30_K81_M5_radial_bracket', 'batch62_four_true_successors')),
    ('extension_progress69_held_strain_peaks_and_two_independent_thin_wall_axes_4f20805d.json', 'c1eb249efc61a0651db9ef508a25515087fa91f488b29a14ca222f40d49546f0',
     ('batch63_held_three_layer_strains_at_fourteen_selected_fields', 'batch63_actual_H020_K24_fine_fixed_90_and_two_penalties', 'batch63_actual_H060_pressure_local_successor', 'batch63_actual_three_H010_original_paths', 'batch63_actual_original64_M7_G3_outer_budget_and_common_wall', 'batch63_actual_H010_local_reference_not_yet_identified', 'batch63_prepared_five_source_requests')),
    ('extension_progress70_actual_fixed_material_F5_geometry_and_first_point_4f20805d.json', '12d1d996f21766a9678641d65d8d18f119b23f75898da3664e18fbc975b4ce34',
     ('batch64_fixed_material_geometry_and_state_transfer', 'batch64_actual_one_F5_qualified_first_point_next', 'batch64_actual_full_cycle_successor_preparation', 'batch64_registered_single_request')),
    ('extension_progress71_measured_shell_spectra_and_common_h005_barrier_4f20805d.json', '230e7a7de4f9d9d905a39ba587cd97f3fa313263bc045418e8c989ba6f856803',
     ('batch65_true_held_fine_penalty_and_returning_K20', 'batch65_true_highest_controlled_spectra_in_three_F15_fields', 'batch65_true_fixed_h005_K65_to_K81_and_other_source_axes', 'batch65_signed_sources_and_registered_requests')),
    ('extension_progress72_measured_contact_axes_fold_and_path_segments_4f20805d.json', '54b862fbdb16d455e7facbb33593765914528f598c2a466e886c5ee8bcf1acc7',
     ('batch66_measured_penalty_pad_radial_and_synchronous_responses', 'batch66_measured_90_original64_M7_fold_and_successor', 'batch66_measured_positive_amplitudes_and_three_membrane_peaks', 'batch66_first_phase_diagnostic_and_near_zero_resolution', 'batch66_nine_registered_requests')),
    ('extension_progress73_canonical_frame_replay_and_selected_membrane_peaks_4f20805d.json', '30d6c4d2fa36cbabf18c4b28278d7b1fe36b21ec4bf0e681eff9964db58f1b9a',
     ('batch67_canonical_material_frame_and_first_physical_point', 'batch67_measured_two_spring_angular_successor_and_synchronous_readback', 'batch67_measured_108_fixed_fields_and_two_wall_roots', 'batch67_registered_requests')),
    ('extension_progress74_measured_contact_phase_work_and_membrane_peaks_4f20805d.json', '06ce20187a8d9e2d8c9248537de90540d14e0d7e25d4e93aa62416412f0eb95b',
     ('batch68_soft_out295_phase_first_variation', 'batch68_return310_same_field_and_angular_successor', 'batch68_twelve_measured_midplane_peaks', 'batch68_canonical_frame_replay_received', 'batch68_registered_requests')),
    ('extension_progress75_fixed_pad_penalty_and_original48_fold_4f20805d.json', '80e78f623102dfd02df537a6dabc0d2703797537b221a81fe08afedb2896dd1a',
     ('batch69_measured_fixed75_penalty_and_angular_successor', 'batch69_original48_measured_a30_M7_center', 'batch69_registered_requests')),
    ('extension_progress76_measured_pressure_regions_and_explicit_phase_4f20805d.json', '8ebe3d20a2300c02dc07378e0aae48a8ae6e1a2392f77c8accd1f75fcd1b662d',
     ('batch70_out80_measured_pressure_region_field', 'batch70_explicit_material_F5_first_equilibrium', 'batch70_original48_measured_fold45_M7', 'batch70_h010_five_positive_suffixes_and_zero', 'batch70_registered_requests')),
    ('extension_progress77_two_thin_paths_and_paired_loaded_fields_4f20805d.json', 'b9aee1a15d4a2014ae42ce024479c274e9438b102579d98dfb5260eab729e673',
     ('batch71_H040_soft_K24_M12_measured', 'batch71_H080_fixed_sync_K16_same310', 'batch71_H020_five_measured_positive_suffixes', 'batch71_H010_H020_unread_G5_angles', 'batch71_registered_requests')),
    ('extension_progress78_shared_wall_angular_space_and_soft_hand_4f20805d.json', '8f95fcd9f1fd4215c9d46ac08a15db3568f128b5b1f02c8a5b56e4dd229f4724',
     ('batch72_H040_M16_same_fine_pad', 'batch72_K81_M5_h005_source_orbit', 'batch72_K65_M7_h005_angular_space', 'batch72_K65_M7_h005_source_orbit', 'batch72_registered_requests')),
    ('extension_progress79_released_material_phase_and_D150_positive_curves_4f20805d.json', 'aa4eab70d3faaed69ec8be3d7be657fbed733ec036fa732dde435f702771b755',
     ('batch73_H020_release_and_admissible_material_phase', 'batch73_D150_measured_positive_amplitude_curves', 'batch73_D150_actual_zero_end_resume', 'batch73_other_thickness_material_coordinates', 'batch73_registered_requests')),
    ('extension_progress80_measured_second_cycles_and_thin_wall_angular_checks_4f20805d.json', 'b9b268b2a170ace44cdf4017ab904fcf116e4a0f3e89e150a4d897573b980bcf',
     ('batch74_H020_four_second_cycle_prefixes', 'batch74_H150_150_sources_seven_midplane_peaks', 'batch74_thin_M7_K65_pair_and_M5_K81_saddle', 'batch74_registered_requests')),
    ('extension_progress81_canonical_first_point_released_shape_and_M9_continuations_4f20805d.json', '94374973b18eae4b3358b88a1fdc493bd972d98cc702df29e4be01d15e94e452',
     ('batch75_actual_H060_fixed_material_F5_first5', 'batch75_soft_H080_M16_and_H020_G3_prefix', 'batch75_actual_60_M9_single_rule_center_and_G5_continuation', 'batch75_released_polar_K16_first_downhill_seed', 'batch75_registered_requests')),
    ('extension_progress82_pressure_regions_positive_paths_and_fold_direction_4f20805d.json', '83e9541201a8e7beafd9f99759ca00d0a7ecfe4f979316434c6899b94ab6baa1',
     ('batch76_fixed_H060_80_actual_pressure36_G5t1024', 'batch76_H040_measured_three_positive_tails', 'batch76_H060_five_half_amplitude_space_and_single_fold_direction', 'batch76_registered_requests')),
    ('extension_progress83_synchronous_return_and_five_material_anchor_sets_4f20805d.json', 'bc82bcb5f275ee42bfbac0ff6b0f61a53cc5ab74cf1e8e2610954f2e5aaf6713',
     ('batch77_actual_H080_M12_and_H020_G3_return', 'batch77_H150_D150_actual_fifteen_L3_anchor_registrations', 'batch77_registered_requests')),
    ('extension_progress84_released_natural_field_and_two_displacement_checks_4f20805d.json', '0e350d43fff9e55c9c3bdd33d9a46587ffb2866201d00c6d78c801fcb7112584',
     ('batch78_H020_actual_release_to_unloaded_reference', 'batch78_measured_half_fields_and_fold_phase_direction', 'batch78_two_registered_comparisons', 'batch78_registered_requests')),
    ('extension_progress85_hand_repetition_and_independent_material_histories_4f20805d.json', '8874faa7b16f236786be4757565eba98abe337b6175261bcd44974d216de582d',
     ('batch79_measured_hand_repetition_and_phase_equilibrium', 'batch79_four_canonical_preparation_stops_and_separate_histories', 'batch79_D150_current_sources', 'batch79_registered_requests')),
    ('extension_progress86_held_source_extrema_and_single_phase_correction_4f20805d.json', '626476fdb91c48cd32866c03b5dfc00e5c72b40c6bbae7aa854c95c5a5e43911',
     ('batch80_held_fixture_extrema_and_same_angle_turns', 'batch80_f15_fold_and_fixed_control_phase_relaxation', 'batch80_registered_requests')),
    ('extension_progress87_measured_positive_curves_and_radial_anchors_4f20805d.json', 'b383ba09af7add878f271e1a2db81f1b9b43a6d7f7e93287b334f0d81283a235',
     ('batch81_signed_curves_and_material_peaks', 'batch81_l3_radial_anchors', 'batch81_actual_held_axes')),
    ('extension_progress88_measured_control_paths_and_real_checkpoints_4f20805d.json', 'a8f19f3d56212637c6c5a62df6bf1a67088c9a6b74849c5db0937402d303f1f2',
     ('batch82_H060_fixed_paths_and_actual_H040_controls', 'batch82_signed_held_chronological_and_spatial_fields', 'batch82_actual_M9_source_checkpoint')),
    ('extension_progress89_first_phase_tangent_and_three_second_turns_4f20805d.json', 'fdbd52056fdceaa5f5649e043f9e975d80b1507d23f23503bb538fd93daeff7f',
     ('batch83_fixed_free_second_turn', 'batch83_actual_chord_at_restricted_center', 'batch83_first_phase_stability_and_L3_material_sources')),
    ('extension_progress90_measured_H040_paths_and_actual_angular_sources_4f20805d.json', '118030552c49b5c1953d4457aedcd0b910383c3a2fecd3a0f439a5f2b061d82d',
     ('batch84_H040_actual_positive_amplitude_paths', 'batch84_L3_stationary_material_angles', 'batch84_measured_hand_pressure_sites_and_penalty', 'batch84_fixed_pad_continuation_and_chord_fold')),
    ('extension_progress91_four_actual_second_turns_and_phase_space_4f20805d.json', '8c8bd849d51d9b5895c189d6c98febb7380d86cd71200ca64a674d1bf3a9550a',
     ('batch85_all_four_measured_second_turns', 'batch85_retained_real_phase_and_pressure_endpoints', 'batch85_actual_positive_orbits_and_terminal_resume')),
    ('extension_progress92_canonical_first5_tangent_and_original_W1_4f20805d.json', '0d6b6ae91bd2e9897b68c393258a66eb5ab82c23295f0c26097f19628507ba21',
     ('batch86_actual_canonical_first5_complete_tangent', 'batch86_captured_original_grid_and_meridian_read')),
    ('extension_progress93_held_native_extrema_and_h020_terminal_4f20805d.json', 'db76c67685303aae6639335b042b520ec87337330d32427c88f2438de2ebe281',
     ('batch87_native_extrema_three_held_fixtures', 'batch87_signed_zero_terminal_continuation_h020')),
    ('extension_progress94_native_held_phases_and_135_material_fields_4f20805d.json', '3044cdc4eba22f78844b04ab7f4f699a50bc6b02ffdd45d8d072295b959510f2',
     ('batch88_three_held_fixtures_actual_phase_work', 'batch88_original_w1_source_and_135_measured_states')),
    ('extension_progress95_fixed_return_and_material_phase_directions_4f20805d.json', 'fdf4817e2c32269c7636bc72e0ac484c5479b9398fdcc76adfa602df87040210',
     ('batch89_held_return_310_M16_on_fine_pads', 'batch89_four_outer_meridional_comparisons_and_thin_wall_work')),
    ('extension_progress96_held_phases_and_actual_shoulder_fields_4f20805d.json', '1cd82a6208f4a4eaa971b48099bbcbe72e97c06cb6183cb212959e7d837a6a1a',
     ('batch90_three_held_histories_and_two_local_pressure_regions', 'batch90_D150_true_end_progress_and_material_bands')),
    ('extension_progress97_four_thickness_curves_and_synchronous_fields_4f20805d.json', 'bb95d88d38f6c4db8e834dc3a72ba121293053203d001519f23509afeab06d00',
     ('batch91_four_H150_fixed_amplitude_curve_coverage', 'batch91_synchronous_same_control_and_source_geometry')),
    ('extension_progress98_measured_phase_loading_and_wider_spaces_4f20805d.json', '31f4ddb678fb715ec67769fcfe2e470e73db4a43cc5e6eeeb781c6eedce40532',
     ('batch92_measured_canonical_phase_histories', 'batch92_measured_source_stationarity_and_material_enrichments')),
    ('extension_progress99_phase_space_comparison_and_common_roots_4f20805d.json', '2f666ade4b6d4351d0b3943d032d91d7aaf14ec060030b2f9d55980664f5c702',
     ('batch93_actual_same_control_phase_comparison', 'batch93_wider_meridian_and_two_measured_parents')),
    ("extension_measured_returns_and_batch154_155_manifest_4f20805d.json", "9333757c7f0ebd5edd72d5086318518b07ebbf0ee7a55e6223238b0eeff7b53c",
     ("measured_return295_and_h005_with_batch154_155_requests",)),
    ("extension_measured_phase_paths_and_batch156_157_manifest_4f20805d.json", "bb67eeccf1fc0958187a979647c2559797a3cfafc2fe1abc6fdee839289c6a55",
     ("H020_and_H080_paths_D150_fine45_and_batch156_157_requests",)),
)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def replace_bytes(path, raw):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        try:
            f.write(raw)
            f.flush()
            os.fsync(f.fileno())
        except BaseException:
            tmp.unlink(missing_ok=True)
            raise
    try:
        os.chmod(tmp, path.stat().st_mode & 0o777 if path.exists() else 0o644)
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def source_manifest_value_span(text, wanted):
    """Find one exact root key by JSON grammar, independently of indentation."""
    decoder = json.JSONDecoder()

    def whitespace(i):
        while i < len(text) and text[i] in " \t\r\n":
            i += 1
        return i

    i = whitespace(0)
    if text[i:i+1] != "{":
        raise ValueError("The source manifest must be an object")
    i = whitespace(i+1)
    found = None
    while text[i:i+1] != "}":
        key_start = i
        key, i = decoder.raw_decode(text, i)
        i = whitespace(i)
        if not isinstance(key, str) or text[i:i+1] != ":":
            raise ValueError("Invalid source-manifest root member")
        start = whitespace(i+1)
        _, end = decoder.raw_decode(text, start)
        if key == wanted:
            if found is not None:
                raise ValueError("Ambiguous source-manifest root key")
            found = (key_start, start, end)
        i = whitespace(end)
        if text[i:i+1] == "}":
            break
        if text[i:i+1] != ",":
            raise ValueError("Invalid source-manifest root separator")
        i = whitespace(i+1)
    return found


def compact_source_manifest_bytes(raw):
    """Remove layout whitespace while retaining all original JSON token bytes."""
    before = json.loads(raw)
    packed = bytearray()
    quoted = escaped = False
    for value in raw:
        if quoted:
            packed.append(value)
            if escaped:
                escaped = False
            elif value == 92:
                escaped = True
            elif value == 34:
                quoted = False
        elif value == 34:
            quoted = True
            packed.append(value)
        elif value not in (32, 9, 13, 10):
            packed.append(value)
    if quoted or escaped:
        raise ValueError("Unterminated source-manifest string")
    text = bytes(packed).decode("utf-8")
    # Old already-running publishers still locate this exact root-key marker.
    key = "engineering_archived_run_manifests_4f20805d"
    span = source_manifest_value_span(text, key)
    if span is not None:
        at = span[0]
        if not text.startswith(json.dumps(key) + ":", at):
            raise ValueError("Different literal legacy source-manifest root key")
        text = text[:at] + "\n  " + text[at:]
    result = (text + "\n").encode("utf-8")
    if json.loads(result) != before:
        raise ValueError("Source-manifest whitespace edit changed a value")
    return result


def wanted(task, status):
    additions = {}
    for n, expected, keys in RECEIPTS:
        try:
            raw = (task/"results"/n).read_bytes()
            if sha(raw) != expected:
                raise ValueError("Receipt SHA-256 differs")
            receipt = json.loads(raw)
            if receipt["session"] != SESSION:
                raise ValueError("Session differs")
            if keys == ("progress16_recovery",):
                if receipt.get("source_manifest_increment_deferred_until_executor_recovery") is not True:
                    raise ValueError("Missing explicit deferred progress16 marker")
                patch = {keys[0]: {"receipt": "results/"+n, "receipt_sha256": expected,
                                   "new_physical_equilibria": receipt["new_physical_equilibria"],
                                   "new_physical_spectra": receipt["new_physical_spectra"],
                                   "new_cloud_requests": receipt["new_cloud_requests"]}}
            else:
                fragment = receipt["source_manifest_pending_merge"]
                if not isinstance(fragment, dict) or set(fragment) != {OWNER}:
                    raise ValueError("Patch names another manifest namespace")
                patch = fragment[OWNER]
            if not isinstance(patch, dict) or set(patch)!=set(keys) or any(
                    not isinstance(patch[k], dict) or k in additions for k in keys):
                raise ValueError("Patch member names or values differ from the frozen increment")
            additions.update(patch)
            status["verified_receipt_sha256"][n] = expected
        except (OSError, ValueError, TypeError, KeyError) as exc:
            status["deferred_receipts"][n] = str(exc)
    return additions


def whitespace(s, i):
    while i < len(s) and s[i] in " \t\r\n":
        i += 1
    return i


def owner_start(s):
    # Skip each complete root value using JSON grammar, including quoted braces.
    decoder = json.JSONDecoder()
    start = whitespace(s, 0)
    if s[start:start+1] != "{":
        raise ValueError("The source manifest must be an object")
    i = whitespace(s, start+1)
    found = None
    while s[i:i+1] != "}":
        key, i = decoder.raw_decode(s, i)
        i = whitespace(s, i)
        if not isinstance(key, str) or s[i:i+1] != ":":
            raise ValueError("Invalid root member")
        val_start = whitespace(s, i+1)
        _, end = decoder.raw_decode(s, val_start)
        if key == OWNER:
            if found is not None or s[val_start:val_start+1] != "{":
                raise ValueError("Ambiguous or non-object session namespace")
            found = val_start
        i = whitespace(s, end)
        if s[i:i+1] == "}":
            break
        if s[i:i+1] != ",":
            raise ValueError("Invalid root member separator")
        i = whitespace(s, i+1)
    return start, found


def insert_owned(raw, proposed):
    text = raw.decode("utf-8")
    before = json.loads(text)
    root, subgroup = owner_start(text)
    existing = before.get(OWNER, {})
    pending, identical, conflicting = {}, [], []
    for k, value in proposed.items():
        if k not in existing:
            pending[k] = value
        elif json.dumps(existing[k], sort_keys=True) == json.dumps(value, sort_keys=True):
            identical.append(k)
        else:
            conflicting.append(k)
    if not pending:
        return raw, [], identical, conflicting
    # Insert into the old text once. Every original character is retained verbatim.
    at = (root if subgroup is None else subgroup) + 1
    block = {OWNER: pending} if subgroup is None else pending
    siblings = before if subgroup is None else existing
    newline = "\r\n" if "\r\n" in text else "\n"
    indent = "" if subgroup is None else "  "
    lines = json.dumps(block, indent=2, ensure_ascii=False, allow_nan=False).split("\n")[1:-1]
    insert = newline + newline.join(indent+line for line in lines) + ("," if siblings else newline+indent)
    result = text[:at] + insert + text[at:]
    expect = dict(before)
    expect[OWNER] = {**existing, **pending}
    if json.loads(result) != expect or result[:at]+result[at+len(insert):] != text:
        raise ValueError("Manifest edit changed existing content")
    return result.encode("utf-8"), list(pending), identical, conflicting


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--task", type=Path, required=True)
    p.add_argument("--base-commit", required=True)
    p.add_argument("--status", type=Path, required=True)
    args = p.parse_args()
    status = dict(schema="q151-owned-manifest-publication-v1", session=SESSION,
                  parent_main=args.base_commit, helper_sha256=sha(Path(__file__).read_bytes()),
                  verified_receipt_sha256={}, deferred_receipts={},
                  added_keys=[], identical_keys=[], retained_different_keys=[])
    try:
        path = args.task/"SOURCE_MANIFEST.json"
        raw = path.read_bytes()
        status["original_manifest_sha256"] = sha(raw)
        patched, added, same, conflicts = insert_owned(raw, wanted(args.task, status))
        patched = compact_source_manifest_bytes(patched)
        if patched != raw:
            replace_bytes(path, patched)
        status.update(result_manifest_sha256=sha(patched), added_keys=added, identical_keys=same,
                      retained_different_keys=conflicts, publication="with_deferred_items"
                      if conflicts or status["deferred_receipts"] else "synchronized")
    except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
        status.update(publication="deferred_error", error=str(exc))
    replace_bytes(args.status, (json.dumps(status, indent=2, ensure_ascii=False)+"\n").encode("utf-8"))


if __name__ == "__main__":
    main()

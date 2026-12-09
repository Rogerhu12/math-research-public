"""Restore exact registered historical engineering source records; no program is executed."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess

TASK = "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
BASE = Path(__file__).resolve().parents[1]
REGISTRY = "parameters/registered_historical_batch_record_locations_page3_4f20805d.json"
REGISTRY_BYTES = 91291
REGISTRY_SHA256 = "6112e0b9a1eb647ff0a741fcd7ab35e7443940c37d5f43f32088118b68d26d81"

HISTORICAL_RESULT_RECEIPTS = frozenset((
    "contact_H060_eleven_actual_parents_direct_phase_work_4f20805d.json",
    "contact_h020_compliant_free_held_4f20805d.json",
    "contact_H080_soft_sync_measured_half_steps_on_70_to_90_4f20805d.json",
    "contact_H040_actual_fixed_105_sync_and_75_free_4f20805d.json",
    "contact_H060_fixed_sync_and_soft_free_actual_natural_A_prefixes_4f20805d.json",
    "contact_family5_h020_fixed_free_4f20805d.json",
    "contact_H020_released_actual_phase_run66_4f20805d.json",
    "contact_H060_fixed_free_actual45_50_and_pending55_4f20805d.json",
    "contact_H080_fixed_free_natural_A_actual25_unfinished30_4f20805d.json",
    "contact_family5_h060_compliant_free_4f20805d.json",
    "contact_saved_branch_chord_4f20805d.json",
    "contact_family5_h060_fixed_free_4f20805d.json",
    "contact_H040_fixed_75_K24_matched_physical_received_4f20805d.json",
    "contact_H020_fixed_sync_out270_actual632_penalty256_received_4f20805d.json",
    "contact_h040_compliant_sync_full_cycle_received_4f20805d.json",
    "contact_h040_compliant_free_full_cycle_received_4f20805d.json",
    "contact_h080_fixed_sync_full_cycle_received_4f20805d.json",
    "contact_h040_fixed_free_full_cycle_received_4f20805d.json",
    "contact_h020_fixed_sync_full_cycle_received_4f20805d.json",
    "contact_h020_fixed_free_full_cycle_received_4f20805d.json",
    "contact_H060_fixed_free_out30_M28_received_4f20805d.json",
    "contact_H060_fixed_sync_out300_actual632_penalty256_received_4f20805d.json",
    "contact_h020_fixed_free_archive_recovery_4f20805d.json",
    "contact_H060_fixed_out30_M28_finer_pad_received_4f20805d.json",
    "contact_h040_fixed_sync_full_cycle_received_4f20805d.json",
    "contact_h080_compliant_sync_full_cycle_received_4f20805d.json",
    "contact_h080_compliant_free_full_cycle_received_4f20805d.json",
    "contact_h080_fixed_free_full_cycle_received_4f20805d.json",
    "contact_H040_fixed_free_75_K16_measured_4f20805d.json",
    "contact_H040_fixed_free_75_source_received_4f20805d.json",
    "contact_H020_soft_sync_out65_actual_phase634_4f20805d.json",
    "contact_H020_soft_sync65_fine_pads_penalty256_actual_4f20805d.json",
    "contact_L2_end_control_4f20805d.json",
    "contact_H080_soft_sync45_actual_634_waist_and_polar_release_received_4f20805d.json",
    "contact_three_fixed_gap_measured_axes_4f20805d.json",
    "contact_phase_nested_common_n8_t64_4f20805d.json",
    "contact_L2_observed_4f20805d.json",
    "contact_three_remaining_native_controls_4f20805d.json",
    "contact_16_native_endpoint_closure_received_4f20805d.json",
    "contact_H080_returned_phase_source_axes_4f20805d.json",
    "contact_H060_fixed_sync_and_soft_free_measured_prefix_25_35_4f20805d.json",
    "contact_held_cycle_peak_sampling_4f20805d.json",
    "contact_H060_source2048_H080_sync_pad_H020_second_turn_4f20805d.json",
    "contact_H040_soft_295_275_G5_source_received_4f20805d.json",
    "contact_H040_out75_M8_M12_and_out270_source1024_4f20805d.json",
    "contact_L2_release_poses_4f20805d.json",
    "contact_H020_soft_sync_out65_actual634_finer_fingers_reception_4f20805d.json",
    "contact_H080_soft_sync_45_source_and_releases_received_4f20805d.json",
    "contact_H020_fixed_90_and_sync270_H040_soft_sync115_actual_4f20805d.json",
    "amplitude_M7_four_complete_sections_and_two_JSON_failures_received_4f20805d.json",
    "free_shell_H150_four_thicknesses_actual_L2_zero_and_30well_received_4f20805d.json",
    "free_shell_H150_K25_two_cases_received_4f20805d.json",
    "free_shell_H150_h040_K17_archive_audit_4f20805d.json",
    "free_shell_H150_h080_K17_archive_audit_4f20805d.json",
    "amplitude_H060_canonical_first5_complete_tangent_received_4f20805d.json",
    "free_shell_D150_h060_K17_archive_audit_4f20805d.json",
    "four_outer_anchor_distributions_received_4f20805d.json",
    "four_measured_outer_wide_received_4f20805d.json",
    "fold_a90_common_h005_K49_K65_actual_pair_received_4f20805d.json",
    "free_shell_H150_h080_K17_text_gates_4f20805d.json",
    "free_shell_D150_h060_K17_text_gates_4f20805d.json",
    "fold_actual_K33_meridian_received_4f20805d.json",
    "fold_a90_K81_h010_actual_pair_received_4f20805d.json",
    "amplitude_M7_six_complete_spectra_coordinate_failure_received_4f20805d.json",
    "fold_a90_K65_actual_common_h005_received_4f20805d.json",
    "free_shell_H060_original48_L2_from_i1_a0_a30_a60_received_4f20805d.json",
    "free_shell_H060_two_low_L2_L3_actual_received_4f20805d.json",
    "free_shell_H060_three_actual_M9_anchors_received_4f20805d.json",
    "free_shell_H060_actual_M7_three_anchors_received_4f20805d.json",
    "amplitude_H060_L2_five_actual_interior_path_meetings_received_4f20805d.json",
    "free_shell_H060_L2_true_phase135_forward_to180_received_4f20805d.json",
    "free_shell_true_F5_five_pilots_received_4f20805d.json",
    "free_shell_H060_three_actual_M11_source_peaks_received_4f20805d.json",
    "free_shell_H060_K57_meridian_locations_received_4f20805d.json",
    "free_shell_H060_K57_three_anchors_received_4f20805d.json",
    "free_shell_H060_actual_natural_to_phase15_received_4f20805d.json",
    "free_shell_H060_full90_L3_L4_actual_received_4f20805d.json",
    "free_shell_H060_original48_L2_interiors_phase_received_4f20805d.json",
    "amplitude_D150_h060_four_actual_L2_full_anchors_received_4f20805d.json",
    "free_shell_H060_original48_L2_high_amplitude_intervals_received_4f20805d.json",
    "free_shell_H060_signed_full90_M13_M11_received_4f20805d.json",
    "amplitude_M7_saved_spectra_JSON_recovery_received_4f20805d.json",
    "free_shell_H060_three_M7_angular_received_4f20805d.json",
    "free_shell_H060_three_L1_to_L2_received_4f20805d.json",
    "free_shell_H010_actual_F1p875_sampler_M7_and_a45_K25_received_4f20805d.json",
    "free_shell_fold_a90_source64_actual_K65_center_received_4f20805d.json",
    "free_shell_H060_full90_L2_L3_whole_G5_peak_pair_received_4f20805d.json",
    "free_shell_H150_fixed32_source_angular_received_4f20805d.json",
    "free_shell_D150_h060_K17_cycle_received_4f20805d.json",
    "free_shell_fold_a90_source64_actual_K49_center_received_4f20805d.json",
    "free_shell_H010_K41_phase5_F3p75_received_4f20805d.json",
    "free_shell_H060_three_L1_anchor_equilibria_received_4f20805d.json",
    "fold_a90_K65_common_h010_field_angular_received_4f20805d.json",
    "fold_a90_K65_actual_h005_source_orbit_received_4f20805d.json",
    "free_shell_D150_h060_actual_L2_zero_and_30well_received_4f20805d.json",
    "free_shell_H010_K41_phase5_F7p5_received_4f20805d.json",
    "free_shell_fold_a90_K33_G5_theta512_peaks_received_4f20805d.json",
    "free_shell_fold_a45_K65_actual_lower_side_received_4f20805d.json",
    "free_shell_fold_a60_K65_actual_lower_side_received_4f20805d.json",
    "free_shell_fold_a90_actual_K65_upper_side_received_4f20805d.json",
    "free_shell_fold_a45_K65_actual_upper_side_received_4f20805d.json",
    "free_shell_fold_a60_K65_actual_upper_side_received_4f20805d.json",
    "fold_a90_actual_K65_M7_common_h005_received_4f20805d.json",
    "free_shell_H060_L1_L2_energy_distribution_received_4f20805d.json",
    "fold_a30_K81_actual_both_sides_received_4f20805d.json",
    "free_shell_fold_resolution_4f20805d.json",
    "free_shell_H150_four_thickness_16_actual_full_endpoints_4f20805d.json",
    "free_shell_fold_K25_local_delta_1273_1333_4f20805d.json",
    "free_shell_measured_spectra_wall_and_path_4f20805d.json",
    "free_shell_H150_four_thickness_competitors_4f20805d.json",
    "free_shell_H150_h020_K17_summary_4f20805d.json",
    "free_shell_fold_K25_lower_pair_quadrature_v2_4f20805d.json",
    "free_shell_H150_h040_K17_summary_4f20805d.json",
    "free_shell_H150_h080_K17_summary_4f20805d.json",
    "free_shell_H150_h010_K17_summary_4f20805d.json",
    "H150_h010_actual_terminal_connections_received_4f20805d.json",
    "H150_four_thickness_twelve_actual_L2_L3_anchors_4f20805d.json",
    "actual_108_fixed_fields_and_K81_angular_received_4f20805d.json",
    "free_shell_fold_K25_lower_pair_readback_angular_4f20805d.json",
    "amplitude_H060_a45_90_actual_L2_from_i1_within_segment_4f20805d.json",
    "amplitude_H060_a60_90_actual_L2_from_interiors_tail_4f20805d.json",
    "amplitude_H060_a0_30_actual_L2_from_interiors_tail_4f20805d.json",
    "free_shell_D150_h060_K17_summary_4f20805d.json",
    "actual_L3_anchor_source_angles_received_4f20805d.json",
    "free_shell_H060_zero90_K41_K49_source_receipt_4f20805d.json",
    "free_shell_H060_L2_five_actual_terminal_zero_connections_4f20805d.json",
    "free_shell_H060_K17_zero_well_tangent_receipt_4f20805d.json",
    "free_shell_H060_K17_a90_source_profile_receipt_4f20805d.json",
    "F90_fixed_path_4f20805d_summary.json",
    "free_shell_H150_h060_K17_summary_4f20805d.json",
    "amplitude_actual_canonical_F5_first_point_run76_4f20805d.json",
    "relaxed_fixed_path_thickness_readback_4f20805d.json",
    "free_paths_smoke_readback_audit_4f20805d.json",
    "free_shell_fold_a90_k17_4f20805d.json",
    "free_shell_H060_well30_K41_K49_source_receipt_4f20805d.json",
    "free_shell_fold_K25_lower_pair_readback_384_4f20805d.json",
    "free_shell_H060_K17_full90_uniform_radial_4f20805d.json",
    "free_shell_fold_a90_h010_true_K49_K65_4f20805d.json",
    "F90_same_fields_thickness_4f20805d.json",
    "free_shell_fold_K21_schur_readback_4f20805d.json",
    "free_paths_H150_h010_K17_readback_audit_4f20805d.json",
    "D150_actual_terminal_progress_and_seven_peaks_4f20805d.json",
    "F90_source_span_returned_4f20805d.json",
    "free_shell_actual_L2_other_thickness_zero_ray_signs_4f20805d.json",
    "free_shell_fold_K25_lower_pair_readback_4f20805d.json",
    "D150_H080_archive_returned_4f20805d.json",
    "D150_h060_actual_zero_connections_received_4f20805d.json",
    "H060_L2_fixed_125_summary_4f20805d.json",
    "H060_canonical_two_actual_prefixes_received_4f20805d.json",
    "H060_five_actual_half_amplitudes_L2_L3_4f20805d.json",
    "H060_five_half_fields_joint_material_virtual_work_received_4f20805d.json",
    "H150_h010_L2_125_actual_zero_connections_4f20805d.json",
    "H150_h010_actual_terminal_budget_4f20805d.json",
    "H150_h020_L2_125_actual_zero_connections_4f20805d.json",
    "H150_h040_L2_125_actual_zero_connections_4f20805d.json",
    "H150_h040_actual_terminal_budget_received_4f20805d.json",
    "H150_h080_L2_125_actual_zero_connections_4f20805d.json",
    "H150_two_actual_positive_curves_and_seven_peaks_4f20805d.json",
    "amplitude_H060_L2_actual_active_phase45_received_4f20805d.json",
    "amplitude_H060_true_L2_zero_arc_45_to_135_received_4f20805d.json",
    "fold_source_a90_K33_G3_received_4f20805d.json",
    "free_paths_H150_h060_K17_readback_audit_4f20805d.json",
    "free_shell_D150_K25_and_two_native_folds_received_4f20805d.json",
    "free_shell_D150_fixed15_source_angular_received_4f20805d.json",
    "free_shell_H010_K41_F3p75_theta256_received_4f20805d.json",
    "free_shell_H010_actual_F1p875_extended_phase_density_received_4f20805d.json",
    "free_shell_H010_phase5_F1p875_actual_K49_received_4f20805d.json",
    "free_shell_H010_registered_F1p875_actual_Gauss_sampler_received_4f20805d.json",
    "free_shell_H060_K17_axes_summary_4f20805d.json",
    "free_shell_H060_full90_K21_K25_source_4f20805d.json",
    "free_shell_H060_full90_K33_source_receipt_4f20805d.json",
    "free_shell_H060_full90_K41_source_receipt_4f20805d.json",
    "free_shell_H060_full90_real_L2_to_broad_L3_received_4f20805d.json",
    "free_shell_H150_actual_four_all_i1_to2_corrected_received_4f20805d.json",
    "free_shell_H150_four_actual_L2_five_i1_to2_received_4f20805d.json",
    "free_shell_fold_K25_local_delta_4f20805d.json",
    "free_shell_fold_a30_original48_actual_K65_received_4f20805d.json",
    "free_shell_fold_a45_original48_actual_K65_received_4f20805d.json",
    "free_shell_fold_a60_original48_actual_K65_received_4f20805d.json",
    "free_shell_fold_a90_K65_actual_two_sides_and_local_hc_4f20805d.json",
    "free_shell_frozen_thickness_4f20805d.json",
    "free_shell_nested_smoke_4f20805d.json",
    "contact_H020_fixed_90_K20_actual_neighbor_4f20805d.json",
    "contact_H020_fixed_90_K24_actual_neighbor_4f20805d.json",
    "contact_H020_fixed_free_90_source_received_4f20805d.json",
    "contact_H020_fixed_free_measured_90_K16_received_4f20805d.json",
    "contact_H020_fixed_out90_K24_finer_pad_received_4f20805d.json",
    "contact_h020_out90_k24_kp256_received_4f20805d.json",
    "contact_H040_soft_sync_actual_first_return_measured_prefix_4f20805d.json",
    "contact_H040_soft_sync_out115_actual634_penalty256_received_4f20805d.json",
    "contact_H040_soft_sync_out115_actual634_phase_received_4f20805d.json",
    "contact_H060_soft_sync_188_accepted_first_return_prefix_4f20805d.json",
    "contact_H060_soft_sync_202_accepted_first_return_prefix_4f20805d.json",
    "contact_H060_soft_sync_natural_A_actual10_unfinished15_4f20805d.json",
    "contact_H060_soft_sync_return90_actual634_received_4f20805d.json",
    "contact_H060_soft_sync_return90_fine_and_free270_comparison_4f20805d.json",
    "contact_H060_soft_sync_return90_mapped_polar_641_release_4f20805d.json",
    "contact_F15_30deg_K24_M20_received_4f20805d.json",
    "contact_F15_30deg_K24_M24_measured_4f20805d.json",
    "contact_F15_30deg_K24_two_directions_fields_received_4f20805d.json",
    "contact_F15_30deg_K24_two_directions_readings_4f20805d.json",
    "contact_F15_30deg_decreasing_K12_K16_received_4f20805d.json",
    "contact_F15_30deg_decreasing_K16_K20_received_4f20805d.json",
    "contact_F15_30deg_decreasing_K20_K24_received_4f20805d.json",
    "contact_F15_30deg_increasing_K12_K16_received_4f20805d.json",
    "contact_F15_30deg_increasing_K16_K20_received_4f20805d.json",
    "contact_F15_30deg_increasing_K20_K24_received_4f20805d.json",
    "contact_F15_30deg_increasing_K24_M12_M16_received_4f20805d.json",
    "contact_F15_30deg_increasing_K24_M8_M12_received_4f20805d.json",
    "contact_F15_source_30deg_received_4f20805d.json",
    "contact_F5_201_290_30deg_returned_4f20805d.json",
    "contact_H020_compliant_sync_second_turn_received_4f20805d.json",
    "contact_H020_fixed_free_192_actual_chronological_prefix_4f20805d.json",
    "contact_H020_fixed_free_actual_first_return_measured_prefix_4f20805d.json",
    "contact_H020_fixed_free_return_zero_and_torque_release_source_received_4f20805d.json",
    "contact_H020_fixed_free_second_turn_received_4f20805d.json",
    "contact_H020_fixed_sync_actual_first_return_measured_prefix_4f20805d.json",
    "contact_H020_measured_phase_and_second_turn_received_4f20805d.json",
    "contact_H020_measured_second_turn_first_59_4f20805d.json",
    "contact_H020_soft_free_192_actual_chronological_prefix_4f20805d.json",
    "contact_H020_soft_free_actual_first_return_measured_prefix_4f20805d.json",
    "contact_H020_soft_sync_205_accepted_first_return_prefix_4f20805d.json",
    "contact_H020_soft_sync_actual_first_return_measured_prefix_4f20805d.json",
    "contact_H020_two_sync_first_and_second_phase_candidates_4f20805d.json",
    "contact_H040_fixed_free_207_accepted_first_return_prefix_4f20805d.json",
    "contact_H040_fixed_free_actual_first_return_measured_prefix_4f20805d.json",
    "contact_H040_fixed_sync_actual_first_return_measured_prefix_4f20805d.json",
    "contact_H040_soft_free_actual_first_return_measured_prefix_4f20805d.json",
    "contact_H060_first_phase_and_chronology_4f20805d.json",
    "contact_H060_fixed_free_215_measured_first_return_through65_4f20805d.json",
    "contact_H080_fixed_free_188_accepted_first_return_prefix_4f20805d.json",
    "contact_H080_fixed_free_202_accepted_first_return_prefix_4f20805d.json",
    "contact_H080_fixed_sync_192_actual_chronological_prefix_4f20805d.json",
    "contact_H080_fixed_sync_actual_first_return_measured_prefix_4f20805d.json",
    "contact_H080_soft_free_actual_first_return_measured_prefix_4f20805d.json",
    "contact_H080_soft_sync_191_actual_chronological_prefix_4f20805d.json",
    "contact_H080_soft_sync_206_accepted_first_return_prefix_4f20805d.json",
    "contact_H080_soft_sync_actual_first_return_measured_prefix_4f20805d.json",
))

HISTORICAL_ADMINISTRATIVE_NOTES = frozenset((
    "batch544_preserve_original_M20_before_expiry_4f20805d.json",
    "batch569_actual_held_fields_and_registered_readonly_diagnostics_4f20805d.json",
    "batch570_original_case_name_contract_and_unchanged_numerical_jobs_4f20805d.json",
    "batch571_exact_historical_administrative_records_and_rules_R39_4f20805d.json",
    "batch575_completed_original_natural_matrix_delivery_template_4f20805d.json",
    "batch577_completed_natural_matrix_readback_and_saved_diagnostic_vectors_4f20805d.json",
    "batch578_historical_record_capacity_and_actual_H060_H080_readbacks_4f20805d.json",
    "batch579_continue_verified_H060_H080_fields_and_preserve_free50_inputs_4f20805d.json",
    "batch580_receive_the_completed_H080_neighbour_force_JSON_4f20805d.json",
    "batch581_free50_verified_K32_controls_and_original_input_preservation_4f20805d.json",
    "batch582_H040_verified_short_trial_continuation_and_original_return_readback_4f20805d.json",
    "batch583_historical_capacity_and_verified_original_free50_input_preservation_4f20805d.json",
    "batch572_receive_original_model_JSON_and_preserve_historical_contact_receipts_4f20805d.json",
    "batch573_actual_models_and_retained_H020_H080_continuations_4f20805d.json",
    "batch574_ordered_natural_tangent_and_exact_same_point_diagnostics_4f20805d.json",
    "batch576_exact_original_capture_input_and_six_complete_phase_histories_4f20805d.json",
    "H080_soft_sync90_657_recent_total_gradient_source_review_4f20805d.json",
    "batch557_actual_H040_fields_and_preserved_contact_continuations_4f20805d.json",
    "batch559_actual_model_scale_and_pose_evidence_with_output_capacity_4f20805d.json",
    "batch561_future_H040_radius_updates_and_full_H060_physical_motion_4f20805d.json",
    "batch562_actual_657_field_and_local_source_precision_4f20805d.json",
    "batch558_saved_H060_row_observations_and_actual_657_readback_4f20805d.json",
    "batch560_deliver_the_original_successful_657_reader_JSON_4f20805d.json",
    "batch563_same_field_positive_rectangles_and_saved_array_observations_4f20805d.json",
    "batch564_registered_historical_results_and_current_observation_execution_4f20805d.json",
    "batch565_restart_interrupted_H060_and_preserve_unbound_paired_work_4f20805d.json",
    "batch566_read_original_H080_free50_archive_4f20805d.json",
    "batch567_read_actual_H080_two_neighbour_archives_4f20805d.json",
    "batch568_actual_positive_sources_and_preserved_historical_records_4f20805d.json",
))

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def identity(body):
    return (len(body), sha256(body).hexdigest(),
            sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest())

def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)

def ordinary(path):
    require(path.is_file() and not path.is_symlink(), "Missing or nonregular original/location: " + str(path))
    mode = path.stat().st_mode
    require(stat.S_ISREG(mode) and not mode & 0o111 and path.stat().st_size < 100000,
            "Different mode or oversized original/location: " + str(path))
    return path.read_bytes()

def run(args=None):
    if args is None:
        args = argparse.Namespace(only=None, verify_only=False)
    table_path = BASE / REGISTRY
    raw = ordinary(table_path)
    require(len(raw) == REGISTRY_BYTES and sha256(raw).hexdigest() == REGISTRY_SHA256,
            "Different signed completed-reception location table")
    table = json.loads(raw)
    require(table["schema"] == "q151-immutable-historical-batch-record-locations-v2"
            and table["task"] == TASK and re.fullmatch("[0-9a-f]{40}", table["source"]),
            "Different immutable source declaration")
    root = Path(git(BASE, "rev-parse", "--show-toplevel").decode().strip()).resolve()
    require(BASE.relative_to(root).as_posix() == TASK, "Different engineering task directory")
    require((BASE / "notes").is_dir() and not (BASE / "notes").is_symlink(),
            "Different batch-record parent")
    require((BASE / "results").is_dir() and not (BASE / "results").is_symlink(),
            "Different historical result receipt parent")
    entries = {}
    for row in table["entries"]:
        require(len(row) == 7, "Different location record")
        name, size, digest, blob, psize, pdigest, pblob = row
        parts = PurePosixPath(name).parts
        batch_record = len(parts) == 2 and parts[0] == "notes" and (
            re.fullmatch(r"batch(?:539|54[0-9]|55[0-6])_[A-Za-z0-9_.-]+_4f20805d\.json", parts[1])
            or parts[1] == "H080_3027_finite_physical_input_inventory_after_M20_A_H0_recovery_4f20805d.json"
            or parts[1] in HISTORICAL_ADMINISTRATIVE_NOTES)
        require((batch_record or (len(parts) == 2 and parts[0] == "results" and parts[1] in HISTORICAL_RESULT_RECEIPTS))
                and name not in entries and all(type(v) is int and 0 < v < 100000 for v in (size, psize))
                and all(re.fullmatch("[0-9a-f]{64}", v) for v in (digest, pdigest))
                and all(re.fullmatch("[0-9a-f]{40}", v) for v in (blob, pblob)),
                "Invalid or repeated completed-reception path")
        entries[name] = row
    sources = table.get("entry_sources", {})
    require(isinstance(sources, dict) and set(sources).issubset(entries)
            and all(re.fullmatch("[0-9a-f]{40}", value) for value in sources.values()),
            "Different per-entry immutable source")
    chosen = list(entries) if not args.only else args.only
    require(len(chosen) == len(set(chosen)) and all(name in entries for name in chosen),
            "Unknown or repeated requested original")
    pending = []
    originals = 0
    for name in chosen:
        row = entries[name]
        actual = identity(ordinary(BASE / name))
        if actual == tuple(row[1:4]):
            originals += 1
        else:
            require(actual == tuple(row[4:7]), "Local content differs from both exact original and location: " + name)
            pending.append(name)
    if args.verify_only or not pending:
        print(json.dumps(dict(verified_originals=originals, verified_locations=len(pending),
                              restored_programs=0, numerical_recomputations=0, executed_receivers=0)))
        return
    groups = {}
    for name in pending:
        source = sources.get(name, table["source"])
        groups.setdefault(source, []).append(name)
    for source, names in groups.items():
        probe = subprocess.run(["git", "cat-file", "-e", source + "^{commit}"], cwd=root,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if probe.returncode:
            git(root, "fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", source)
        paths = [TASK + "/" + name for name in names]
        for name, path in zip(names, paths, strict=True):
            oid = git(root, "rev-parse", source + ":" + path).decode().strip()
            require(oid == entries[name][3], "Different immutable-source path identity: " + name)
            require(identity(ordinary(BASE / name)) == tuple(entries[name][4:7]),
                    "Location changed before exact restoration: " + name)
        git(root, "restore", "--source=" + source, "--worktree", "--", *paths)
    for name in pending:
        require(identity(ordinary(BASE / name)) == tuple(entries[name][1:4]),
                "Restoration did not produce the exact original: " + name)
    print(json.dumps(dict(sources=list(groups), verified_originals=originals,
                          restored_programs=len(pending), numerical_recomputations=0, executed_receivers=0)))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", action="append", help="One registered task-relative batch-record path; repeat as needed.")
    parser.add_argument("--verify-only", action="store_true")
    run(parser.parse_args())

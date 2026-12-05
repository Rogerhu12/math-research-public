# Extension201 — measured M11 fields, remaining source blocks and the thicker side

Session: Mech-q151-4f20805d-20261202.

## Actual source and accepted work

The original physical run is47498768423/job145607815051, source commit `a401e240c8df2316cc9ea8902ca8b57e98620a81`. Its numerical archive is15930078665,2104549463 bytes, SHA-256 `939fba1cd33392a22b36b57d9144dd51b55d82922dc3f30aa6c22b4ba7513a98`.

Run47517057903/job145664886912 read this original archive. The received32484-byte `M11_original_pair_and_checkpoint_readback.json` has SHA-256 `6fc3eb2f256e9ce14feb258a3ff9da3084426e0764ea3e57d04980d44db93078`; the1783-byte run manifest has SHA-256 `da7ca570b014580ece12fe50c5244a50c761bae8a350a15ad959c0f22b5497fe`. These were published at `c747f16c4b9dd6bb7926e5eeda69821c740a3f28`. The readback artifact15932225902 is8376 bytes, SHA-256 `f11b456c22fff69fc457b95d8474822993e34cd994b484cc91e0d163b40f341f`.

The original physical contract is `6d7095cc650f83344ca270b0ea5ff590691d8e53baa94b8ec8a29c0362e64a7a`. M11 retains3744 coordinates and adds780, giving4524 physical coordinates and4516 directions at fixedC,S after six rigid gauges. Its natural reference matrix is retained in142 upper-triangular parts, with raw matrix hash `a88c3619a6593d2220865f27ee083303022327d756be3eee79b4777fae6f9b37`. The exact original physical D/L arrays and original source rules are reused.

## Same-control comparison

The formal result `results/source_receipts/a90_h00218_M9_M11_at_the_same_high_amplitude_4f20805d.json` is11426 bytes, SHA-256 `42703e5d65c78fadc80f3e54f68875b19756737145ff9acb66e7d7fac06b2a9f`. Its receiver binds the two original numerical records, original readback manifest and archive registration. The root independently reproduced the complete JSON and both sets of seven relative differences.

At90 degrees and h=.00218 mm, the two separately relaxed fixedC,S sections use identical C=8.052865587887288 mm and S=0. Relative differences below use the absolute M11 value as denominator.

| G5 quantity | M9 | M11 | Relative difference |
| --- | ---: | ---: | ---: |
| Total energy, J | 7.79519851535606e−9 | 7.727403985039807e−9 | .877326078% |
| Membrane energy, J | 5.182925006142692e−10 | 4.506379050526178e−10 | 15.01307254% |
| Bending energy, J | 7.2769060147417914e−9 | 7.2767660799871884e−9 | .001923035% |
| Middle absolute strain peak | .000010520221966625355 | .000009108894273230833 | 15.49395186% |
| Exterior absolute strain peak | .000037256050716587665 | .00003549537758881254 | 4.96028849% |
| Interior absolute strain peak | .00004204781560579817 | .00004101732878884754 | 2.51232064% |
| Relaxed radial stiffness, N/mm | 2.975109112837627e−7 | 4.262138466159216e−7 | 30.19679824% |

Both numerical quadrature sources are reported. The G5 total-energy decrease at this one fixed control is6.779453031625384e−11 J, or1.5239407037412043 times the old M9 well-to-saddle barrier4.44863308328345e−11 J. This ratio compares a single-control space relaxation with the old barrier. It does not determine the new M11 barrier; both actual M11 roots are required. It explains why convergence of total energy alone cannot accept a much smaller energy difference.

The original embedded M9 saddle, middle and well have actual new-direction residuals5.0504403086560234e−5,6.290466798119884e−5 and6.379054447875387e−5 in G5. The original complete3744 gradient entries and all780 additional virtual works are retained. None of these embedded fields qualifies as a stationary M11 root.

## Connected M11 sections and continuation

The actually relaxed common middle has C=7.571154714225928 mm, x hash `8e28f4aa0df7a44a6024a5d80d61870834e0dac06696b433964c4cb201d8737e` and G5 checkpoint `3d4115ad8b4f3840ad7a0f8242d85bb418457c1d248c515d8a086e86f48f2e1e`. Its measured radial-force interval is[−6.75952261679051e−8,−6.658155161426387e−8] N. The next accepted section at C=8.052865587887288 mm has interval[5.2885962562706905e−8,5.392905623258553e−8] N and G5 checkpoint `9e87faf54f5c2263d70f35c0d33574b892aa75f90cc57fcbaf13d3d78230d06e`. Their fixedC,S tangents are positive in the recorded finite space. They bracket a radial-force zero, with no new root yet assigned.

The next actual C=7.927558542773594 mm field has completed G3. Its G5 checkpoint `75e0cebee8be657002a620e8c73c8280481ab398dbec3a4e454137131c74498c` shares x hash `43ab97f39fd743d30473af462683c19047a264216a14f895a2b114f025d89c2d` with that G3 state. The saved full-section accumulator is236/556 blocks, index SHA-256 `83807780cf595796862acdb8f036d718cf67b81e84e0182768d2daac31630bb2`. The minimum worker resumes the remaining320 blocks. The saddle worker starts from the same actually relaxed negative middle, with its own original continuation and branch-orientation tests.

The continuation verifies the original archive and every restored source part, natural-matrix identity and physical coordinate array. It checks both complete original material-work accumulators before calling their existing reader. No original natural integral, already completed source block or accepted section is intentionally recomputed. New case/execution identities are recorded separately from the retained physical contract. An interrupted continuation retains its new actual state and source cursor.

## Original1.01-side failure and the physical-coordinate check

The original local M9+24 fold center is at h=.0022636133749746315 mm and C=7.555844063556434 mm. The thicker requested side is exactly1.01 times that h, namely.002286249508724378 mm. These finite-space controls are separate from the M11 h=.00218 continuation.

Run47513089527/job145652604635 stopped before computing a side section. Its original111-byte failure record has SHA-256 `505cc2d2ae8e022a36d1dd188ae3b1bdf12de458756a083f639c7ef7615da702` and reason `Different wall, source, controls or frame`. Its original archive15932045149 is9655 bytes, SHA-256 `1274f1c27a1d1830666ef358774d7f16972f6c4a31ba9d3332bc9c0ff9a2e493`.

The new entry keeps the original authenticated physical field, source rule, profile, current Cartesian Hessian and complete natural-matrix hash. It writes each original/current identity before accepting anything. A difference in the raw D/L coordinate representation is permitted only after checking the original and reconstructed full eight physical constraint rows, rank8, both row-space projectors, all3736 nullspace columns, natural whitening, and both unit harmonic lifts. The original physical six-jet witnesses and full Cartesian-H response replay remain required. A changed field, source, reference or allowed space still fails.

The root checked that `center.frame` supplies the original measured `reference_whitening_error`; the new entry does not substitute zero for it. This recovery remains conditional until the actual job returns. No new1.01-side result is asserted here, and the independently running0.99 side is not restarted.

## Reproduce

Use the existing source restoration scripts first, from the engineering directory:

```sh
python scripts/restore_completed_optimizer_diagnostics_4f20805d.py
python scripts/restore_archived_run_manifests_4f20805d.py
node scripts/receive_a90_h00218_M9_M11_at_the_same_high_amplitude_4f20805d.mjs . parameters/receive_a90_h00218_M9_M11_at_the_same_high_amplitude_4f20805d.json results/source_receipts/a90_h00218_M9_M11_at_the_same_high_amplitude_4f20805d.json
```

The exact three numerical entries, arguments and parameter hashes are in `parameters/extension_jobs_4f20805d.json`, request SHA-256 `49d40ea6fad2ecd74a36adf9914764bb3a9ca05371dbe3e743c8eb1dfcf594aa`. The minimum and saddle use `scripts/fold_a90_M11_follow_original_measured_branch_4f20805d.py`; the thicker-side recovery uses `scripts/fold_a90_positive_neighbor_from_full_physical_rows_4f20805d.py`.

The immutable source receipt records the root checks and source qualifications. Adjacent relative acceptance remains2%, with barrier, component energies and strain peaks examined separately. The20 report images and accepted prefix/suffix are unchanged. The60-degree branch remains explicitly limited by its unresolved additional chord. Two older numerical tables are preserved verbatim in the source note. All new artifacts remain inside this engineering directory and large numerical arrays remain in the original archives.

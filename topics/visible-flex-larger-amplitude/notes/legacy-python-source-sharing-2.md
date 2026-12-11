# Byte-exact sharing of historical Python sources

Each listed historical source is reconstructed from its unchanged local base and explicit line edits before execution. The full original bytes are checked by SHA256. The helper and wrappers contain plain Python text. The original source can be emitted by running its wrapper with --restore-original-source. Existing historical Git versions retain the original files as well.

All selected sources were screened against tracked executable and serialized source files and all small workflow files for original-source hashes and code-loader references. Historical hashes in prose identify the reconstructed original source bytes. The reconstructed sources were compared byte for byte and syntax checked. This change executes no scientific iteration and changes no registered result, completed budget or unfinished budget.

| Original path | Base path | Original bytes | Wrapper bytes | Original SHA256 |
|---|---|---|---|---|
| scripts/resume_20261120/fullclosed_gauss_physical_height_streamed_lm.py | scripts/resume_20261120/fullclosed_gauss_angular_h2_lm.py | 35579 | 5641 | 7b21e8ce397d98d387d47577a0e9fc3bb81005006359bba88e348f3a72954c3b |
| scripts/resume_20261120/fullclosed_integrated_h2_projected_lm.py | scripts/resume_20261120/fullclosed_gauss_angular_h2_lm.py | 25162 | 7360 | 2a3e29101ad0fbbb1c8be50895a7bf6f4bfa62d8dab532bb22a57e5489764cac |
| scripts/parallel_20261117_direct_gram_integrated_budget.py | scripts/parallel_20261117_implicit_integrated_budget.py | 29007 | 12374 | efe92eb460c73719b1db067df7bb32383732ab46140ab13dc98ee5bceffcf460 |
| scripts/resume_20261120/fullclosed_integrated_h2_lm_v2.py | scripts/resume_20261120/fullclosed_integrated_h2_lm.py | 17564 | 2915 | 107e0c58a240b6d3c5a8a338b279e03cec405fd43f2900272605d8f906d2b0aa |
| scripts/resume_20261120/fullclosed_augmented_lm.py | scripts/resume_20261120/fullclosed_integrated_h2_lm.py | 16235 | 7641 | dc559be406dadc1680c04d9cabda5cfb54c5559f71015c2d49ed55a8cce4d02a |
| scripts/parallel_20261117_continue_growth.py | scripts/parallel_20261117_continue_family.py | 16159 | 2732 | 0b51cd0a46b149b6a67bd9697833a70656aba2f38c40f879c1c76662a19de62d |
| scripts/parallel_20261117_controlled_tail.py | scripts/parallel_20261117_controlled_tail_v1.py | 13508 | 1552 | af1e7628859f8285379fa19e43e0e6edccc39d7d6594c82e303271515d76bfe9 |
| scripts/r1585/terminal_elliptic_transfer.py | scripts/r1585/regular_join_trial.py | 10646 | 1670 | 1d6d0e19f39573f16bf475461638afc95c8db1175df379ef1b1d888cf3dfed90 |
| scripts/r1589/two_polar_responses.py | scripts/r1585/regular_join_trial.py | 11343 | 7724 | eee75826c45d92881631b9bc4c6b1c16416ea60b9562548188ffe6934b7ac388 |
| scripts/parallel_20261117_weighted_tail_qr.py | scripts/parallel_20261117_weighted_tail_seed.py | 10689 | 2019 | 14af29744d1941caec5c3c0225d57319bc6cd7f9026dd7a4d969044fcb091303 |
| scripts/parallel_20261117_weighted_tail_bvp.py | scripts/parallel_20261117_weighted_tail_seed.py | 8064 | 1313 | 1daac938d529a1f87f7eccba81ca4e0753fc27bbe2bfcc827d69ef0b57199746 |
| scripts/r1542/earlier/wide_cone_and_flat_pole.py | scripts/r1542/earlier/new_two_sided_cone.py | 10477 | 2501 | 8ba429bad54a0bd0427320f0334a351fc01820bc47c1a1c830b71c4489730669 |
| scripts/r1542/earlier/noncircular_gauss.py | scripts/r1542/earlier/new_two_sided_cone.py | 7422 | 1927 | 84db06462c55dd48bdd760755549cc4f286cf33cb239ef462583916da1907df1 |
| scripts/r1542/earlier/whole_disk_bounded.py | scripts/r1542/earlier/whole_disk_physical.py | 9916 | 2159 | be33dbcec3c1a5d18e002d0f0f762491106f64871726ccaf4a0032ddcb48b190 |
| scripts/20261210-fejer-periodic/fejer_periodic.py | scripts/20261210-fejer-periodic/fejer_periodic_024.py | 8894 | 1186 | d780b3508cf1b673621336587929d0f693ca386519a14f58d1786a8059039988 |
| computations/root_R174_complete_residual_composition.py | computations/root_R171_complete_residual_composition.py | 8939 | 1922 | 4a78d0a3f09420719262cf1b302d25a734e2c9bf1480c9e323005c10dfa788cf |
| scripts/r1554/polar_prebent_checked.py | scripts/r1554/polar_prebent_original.py | 8232 | 1404 | 13b004474277d79a2b807f55a0d820100fb87acfbdb6c2901297e9a8c0b284bf |
| scripts/r1549/actual_spherical_cylinder.py | scripts/r1542/actual_spherical_cylinder.py | 7363 | 776 | cac8954175b99faf25c45065ed507eea8689966ba976dc83c5a77c2928baba34 |
| scripts/parallel_20261117_prefix_tail_bvp.py | scripts/parallel_20261117_tail_dirichlet.py | 7938 | 2447 | 1a838ec97447664a2187fa0b942b1d668da36029403f570f270935b76203353a |
| scripts/r1542/earlier/five_mark_cylindrical_hardware.py | scripts/r1542/earlier/original-91135469/five_mark_cylindrical_hardware.py | 6643 | 1949 | 278347ea44985564325aaf39e3ce402a0aef1318925c062d442d0ffaa9681d3b |
| scripts/r1542/earlier/milder_thick_cylindrical_hardware.py | scripts/r1542/earlier/original-91135469/five_mark_cylindrical_hardware.py | 6214 | 2029 | 202b4c68977ad97c3486872ac1b0658f6a21d9aef2d8e9845b0716ebdd423abb |
| scripts/parallel_20261117_core_sensitivity_family.py | scripts/parallel_20261117_core_sensitivity.py | 5853 | 1860 | ab9a301c6ab1e22f39a8d6504c3d162e6c874d413a848e90fe3db8340490f9e3 |
| scripts/resume_20261120/read_known_geometric_basins_v2.py | scripts/resume_20261120/read_known_geometric_basins.py | 6580 | 2839 | 03edefb832daefd5500099e33d30e0eb279ea2e6d22770b393200aa0eaaa5556 |
| scripts/r1597/inputs.py | scripts/r1585/normalized_potential.py | 5603 | 2488 | 0ef5c8115d89d74717fc895df89992c4423116cea9af5ac6303decf38f040590 |
| scripts/r1589/three_condition_search.py | scripts/r1585/normalized_potential.py | 6361 | 3578 | afa9b2d244c7d98662f7601e17763f9ee39b4127693be5a6c26ede8df299aabd |
| scripts/20261210-gqrz-periodic/gqr_determinant.py | scripts/20261210-gqrz-periodic/gqr_periodic.py | 7311 | 4336 | b8f731ab0b4351891d78078e6c9278b425a901f52dd56a960a4f96844f8acdbc |

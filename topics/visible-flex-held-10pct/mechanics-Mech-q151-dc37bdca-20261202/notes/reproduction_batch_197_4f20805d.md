# Extension 197 — actual hand-load refinement and unfinished amplitude controls

Session: Mech-q151-4f20805d-20261202. All paths below are relative to this engineering directory. This batch preserves H150, PA12 E=1300 MPa, nu=.38, the nonlinear-geometry/material-linear Koiter model and the2% adjacent-response gate.

## H080 fixed waist, free lower pole,50 degrees

The source is run47501539093, job145616514905, case `contact-H080-fixed-free-out50-actual1041-to1245-K20-K24-fine-kp256`, first public commit `155535bf3c7b38e277a2f51335d7c7d71448a50f`. Its artifact15928619265 has25227404 bytes and SHA-256 `467fe0a503ad09ebd682a0d0a03f293c93fddf0cff316eaa700c5286f9cb31f2`.

Run the published receiver from this directory:

```sh
python scripts/restore_completed_optimizer_diagnostics_4f20805d.py
python scripts/restore_archived_run_manifests_4f20805d.py
node scripts/receive_two_H080_fixed_actual_local_refinements_4f20805d.mjs parameters/contact_H080_fixed_free_out50_true_K24_fine_kp256_4f20805d.json results/runs/47501539093/extension-1-contact-H080-fixed-free-out50-actual1041-to1245-K20-K24-fine-kp256/run.json results/runs/47501539093/extension-1-contact-H080-fixed-free-out50-actual1041-to1245-K20-K24-fine-kp256/output results/contact_H080_fixed_free_out50_true_K24_fine_kp256_4f20805d.json
```

The formal parameters bind the exact source files. The root independently evaluated the same receiver core on the four whole original JSON bodies. The23732-byte result SHA-256 is `b7f36552ff447c6fa7b0bdfaaea317928278ab268e3fb504c4220c9feb78cd07`.

The actual1251-coordinate shell /1245-direction constrained field gives13.76640052885277 N opening force per finger, upper torque.4129537998466503 N m, membrane energy.01010767065101346 J and bending energy.0955218800086967 J. Shell energy is.10562955065971016 J and contact penalty energy.00037392586302146657 J; total is.10600347652273164 J. The vector force norm and integrated scalar contact pressure have different meanings and are retained separately in the formal result.

The complete tangent is positive at the stated sign resolution: minimum+.008402410585453025 versus.0002. This classifies the current finite-dimensional field, not spatial convergence. K20 to K24 changes force8.38217504%, torque4.33949684% and shell energy6.87813231%. The matched48-by512 surface sampling has membrane peak.0017210180731461542, exterior peak.00815058780297749 and interior peak.010582306003072334; their adjacent changes are3.19923431%,.213406015% and2.58648348%. Force, torque, energy, membrane peak and inner-face peak still fail2%.

The K28 job restores the same physical.8-mm natural H0/W/A, actual terminal field and27 original phase columns. It adds204 radial directions, producing1455 shell coordinates and1449 admissible directions. Its38 original pad-band weights and original centers are bound individually. It does not substitute a matrix from another thickness. G5-by512 equilibrium, independent G3-by512/G5-by256 quantities, full allowed spectra and a common face grid are requested.

## H020 half-amplitude fields

Original run47491015309, job145583539243, case `H020-five-half-fields-short-G3-search-from-measured-force-and-inverse`, publication `0d64e447ecae5d934de92973cad2794f302c114a`, artifact15929287461:285108460 bytes, SHA-256 `5d37f49317de19b62e6c3b5bfcf4b3c3f69a60862ecabea2f88fe458150ed6de`.

The new receiver is `scripts/receive_H020_half_fields_two_pending_from_three_measured_material_states_4f20805d.mjs`; its registration is `parameters/H020_half_fields_two_pending_from_three_measured_material_states_4f20805d.json`. The25300-byte formal receipt SHA-256 is `89b5aef359a3091199246267ab31ee56582ccecfb7e95729299c1a1f761030e4`. Eleven whole original JSON bodies were read and verified before the root reproduced the receiver result byte-for-byte.

```sh
node scripts/receive_H020_half_fields_two_pending_from_three_measured_material_states_4f20805d.mjs parameters/H020_half_fields_two_pending_from_three_measured_material_states_4f20805d.json results/source_receipts/H020_half_fields_two_pending_from_three_measured_material_states_4f20805d.json
```

The30/60/90-degree fields pass their recorded two-source comparisons but their membrane-peak adjacent-space changes are2.045797%,4.2681166%,6.1468026%; the30-degree amplitude reaction also differs3.2732456%. Small near-zero torque/reaction differences remain absolute discrepancies, not relative2% successes. No new full deformed spectrum is claimed.

The0-degree source has244 of556 fine-source blocks already stored: only the remaining312 are requested. The45-degree field resumes actual iteration190 with its original x, complete gradient and inverse; its G3 maximum residual is2.3254815014680894e-5. The three completed controls return their original results after source/field checks. The execution plan remains SHA-256 `1c30c5f97ab9d5db2b81c4fa0208c3f2968c75b5083a63a7c833ccdfb96c8000`.

## H080 positive-amplitude spectrum recovery

The196 job145652604610 failed in the archive-restore step; the numerical step was skipped. No physical result was produced. Its cause has not been established from the available bounded original records. A direct rerun request returned403 because workflow47513089527 was still running. This batch therefore registers the identical script/plan again; the other196 jobs continue separately.

Both original restore entry points now use a small shared failure recorder. Original SHA256, Git-object, path and ownership checks are retained. Only identified transient Git fetch/restore transfer errors retry, at most3 attempts with2/4-second delays. Other failures still raise. A short `archive_restore_failure.json` in the workflow output directory records stage, exception and allowlisted error phrases; it contains no raw command arguments, server text or credentials. The existing always-upload path includes it even if the solver never runs. No workflow file is changed.

## Reversible historical-body maintenance

The179 repeated historical records retain their old paths as relative Git links to111 byte-identical canonical regular files inside this directory. Every original/target Git object, byte count and target SHA256 was checked; all111 whole bodies were read. The exact plan `parameters/exact_repeated_historical_frames_and_search_diagnostics_4f20805d.json` has40394 bytes and SHA-256 `411a6a5c39fbfa7b1e2594cc4d9280f9b740fcf44893d338d98a76fee4f33214`. Gross old size917501 bytes becomes26833 link bytes plus the plan, a net850274-byte reduction.

Separately57 old top-level cache-layout/count records (717198 bytes) are registered at immutable commit `2ea3c93a587d50987caa5c93d6968a8c0f0f85cf` in `results/source_receipts/archived_prior_cache_and_closed_point_diagnostics_4f20805d.json`. Each whole body and original/current regular Git identity was checked. Its previous154 entries are unchanged. The new catalog plus the9 additional accepted cache filenames yields a694407-byte net reduction relative to the diagnostic-enabled restorer. The restore command above recovers every original path and verifies bytes, SHA256 and Git blob. No state array or numerical matrix is deleted by this maintenance.

## Execute the three registered jobs

`parameters/extension_jobs_4f20805d.json` contains all three exact script/argument pairs; its SHA-256 is `21027e1ba1642a7fb52384da1398c05f77b274207a92ab276a83de1a47692b43`. The standalone job registrations and all immutable producer/parameter identities are listed in `results/source_receipts/public_batch_197_inputs_4f20805d.json`. Invoke the existing Actions workflow, or substitute local task, cache, grid and output directories into those arguments. The authoritative completion status is the resulting manifest, not the requested runtime budget.

Q0–Q4 remain unfinished. This batch does not assert a completed refined hand cycle, an accepted critical thickness, a full fatigue assessment or a proof from finite numerical precision.

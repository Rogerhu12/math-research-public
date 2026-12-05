# Extension 203: original archive readbacks and two explicit bending references

Session: Mech-q151-4f20805d-20261202. Preceding publication: d67ffc632b4a14f833d80e755c8ddc01958814ad, workflow 47522775808.

## Purpose and execution

All sixteen fine chronological held histories were running at the recorded API observation. This batch requests three archive-only jobs in a separate workflow because the four numerical jobs in extension 202 occupy its four simultaneous slots. Its two queued archive readers may later read the same immutable archives; neither execution repeats a shell solve. The independently running histories and source refinements are retained.

The request is [extension_jobs_4f20805d.json](../parameters/extension_jobs_4f20805d.json), SHA-256 `9593fa371a0501add3863bbed91efad53edcf5b4c5d341dc5ef92e8f9df3357e`. Exact job names, commands, registrations and source identities are bound by [public_batch_203_inputs_4f20805d.json](../results/source_receipts/public_batch_203_inputs_4f20805d.json). Run each registered command from this engineering directory, substituting the existing source cache, temporary grid directory and a separate output directory for the workflow placeholders. The archive readers use the existing authenticated GitHub artifact retrieval mechanism. Credentials are supplied by the execution environment and are never written to the source tree.

| Reader | Original runs and cases | Scope |
|---|---|---|
| M11 continuation stops | 47520434089, jobs 145675398411 and 145675398430 | Read original failures, identity records, restored matrix/source indexes and saved cursors. The two new roots are not yet measured. |
| 30-degree connected branches | 47494052375/145593060932 and 47498768423/145607815044 | Read the original saddle and minimum archives sequentially, removing the first ZIP before downloading the second. Root labels and the energy difference are conditioned on the original signed-source, continuation and stationarity checks. |
| H010 first step, H010 low30 and H020 half fields | 47501539093/145616514929, 47501539093/145616514899 and 47515027741/145658561539 | Copy the completed first-step readback bytes; inspect the actual joint low30 field or current iterate; then read the two pending half-amplitude fields. The previously accepted 30/60/90-degree half fields are checked by their existing hashes and reused. |

The last reader first recovers the 7529-byte original archive containing the completed 225th-iterate first-phase readback. It then invokes the registered H010-low30/H020-half reader even if that first recovery fails. That existing wrapper similarly attempts H020 after H010. Each result retains its own producer and source state. Reading these files adds no equilibrium iterations, source integration blocks or stability calculations.

## Measured energy barriers and the normalization

The receiver [receive_two_measured_barriers_relative_to_prescribed_family_peak_4f20805d.mjs](../scripts/receive_two_measured_barriers_relative_to_prescribed_family_peak_4f20805d.mjs) reads the three exact inputs registered in [the parameter file](../parameters/two_measured_barriers_relative_to_prescribed_family_peak_4f20805d.json). From the engineering directory:

```sh
node scripts/receive_two_measured_barriers_relative_to_prescribed_family_peak_4f20805d.mjs parameters/two_measured_barriers_relative_to_prescribed_family_peak_4f20805d.json /tmp/q151-two-barriers.json
```

The generated JSON exactly matches [the committed result](../results/source_receipts/two_measured_barriers_relative_to_prescribed_family_peak_4f20805d.json). The root independently replayed the complete receiver and checked all three source bodies, sizes and SHA-256 identities.

The accepted prescribed-family reference has its maximum at 90 degrees: 168.7451212421929 N mm for H150, h=0.6 mm. At the same reference thickness, the 45-degree bending energy is 94.7819041302563 N mm. Scaling either fixed isometric field by h cubed gives two different valid denominators. The report now labels them separately.

| Angle | h/mm | G5 saddle minus well/J | Fraction of whole-family maximum | Fraction of that angle's prescribed bending energy |
|---|---:|---:|---:|---:|
| 45 degrees | .00285 | 1.3554214463115693e-10 | .007494838840934681 | .013343448841945094 |
| 90 degrees | .00218 | 4.44863308328345e-11 | .00549641646898489 | .00549641646898489 |

The fixed-angle stationary-envelope identity is dU/dln(h)=Um+3Ub. Consequently, for R=(Usaddle-Uwell)/B and B proportional to h cubed, dR/dln(h)=-2(Um,saddle-Um,well)/B. With the whole-family denominator, the measured G5 local derivatives are -.1714878533883847 and -.2228709170604761 respectively. Each belongs to its own finite displacement space, angle and thickness; combining these two different angles does not establish a thickness trend. The receiver also retains the G3 values, original local position and energy resolution, and source-space descriptions. The higher-space M11 comparison and converged critical thicknesses remain pending.

## Held-history status and a scoped search helper

[The API status snapshot](../results/source_receipts/held_sixteen_active_original_histories_203_4f20805d.json) is an operational record, not a new equilibrium result. It records sixteen running histories and zero completed fine first-return cycles at 2026-12-05 13:05:17 UTC; newly computed states are counted only after their source records are received. The accepted-angle column refers to the separately received physical records. The lower-angle appearance in a job name is not substituted for a measured accepted point.

The original H080 fixed/free 40-degree detail is preserved verbatim at its original path after the earlier publication failure. [Its compact search record](../results/contact_H080_fixed_free_40deg_measured_tangent_search_4f20805d.json) reproduces six accepted low-rule search steps and four separately assembled G5 full steps. The original low-rule matrix event took 108.69242208499963 seconds; no speedup for the new helper has yet been measured.

[contact_H080_fixed_gap_local_material_relax_4f20805d.py](../scripts/contact_H080_fixed_gap_local_material_relax_4f20805d.py) is an unused, explicitly scoped continuation helper. It can reuse a measured G5 material matrix only within one H080 fixed/free control, rebuilds and probes the current contact matrix, and accepts trials only through the original complete G5 objective, projected gradient, pose and Armijo criteria. A rejected carried full step retries with a fresh material matrix at the same field. Its search eigenvalues are not a stability classification. No currently running job installs this helper. The other soft-contact continuation owners already retain their own material-matrix reuse policy.

## Rules and document preservation

Run 47435091859, actual attempt 24, job 145683157637 completed the public and private main pulls at 2026-12-05T13:04:51.499192+00:00 and 2026-12-05T13:04:54.519411+00:00. Both root README identities and the public topic README identity are unchanged. The preceding actual-pull intervals are 1804.011290 and 1802.962577 seconds. [Original rules result](../results/source_receipts/rules_run150_attempt24_original_4f20805d.json) and [job/archive identity](../results/source_receipts/rules_run150_attempt24_artifact_4f20805d.json) retain the actual timestamps; old rows listed under the rerun are not treated as new executions.

REPORT changes only the two denominator labels and associated derived ratios. Its first 81212 bytes, final 17026 bytes and all twenty existing image references are preserved. GAPS also corrects the stale H060 fixed/free 30-degree independent-source sentence to the already received results. Accepted numerical fields, topic rules, topic queues and research-session files are unchanged. Q0–Q4 still require their remaining individual convergence checks.

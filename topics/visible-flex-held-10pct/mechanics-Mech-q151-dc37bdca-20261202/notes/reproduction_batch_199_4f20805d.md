# Extension199 — recover the original M11 space comparison

Session: Mech-q151-4f20805d-20261202. This batch reads an existing numerical archive. It does not start a new equilibrium calculation or recompute accepted natural matrices.

## Actual producer and scope

The original run is47498768423, job145607815051, case `a90-h00218-M9-M11-linked-well-and-saddle-actual-material-sections`, source commit `a401e240c8df2316cc9ea8902ca8b57e98620a81`. Its actual numerical step and array-upload step completed successfully; the small-result publication step failed. That job status alone does not establish a solved branch or convergence.

Artifact15930078665 is2104549463 bytes and has SHA-256 `939fba1cd33392a22b36b57d9144dd51b55d82922dc3f30aa6c22b4ba7513a98`. The recovery checks the official producer, archive size and digest before reading it. It retains the original90-degree controls and h=.00218 mm.

The M11 space has4524 physical coordinates, retaining3744 original coordinates and adding780. Fixed amplitude, phase and rigid-body gauges leave4516 directions. These dimensions do not by themselves imply that the new equilibrium is close to M9. The original calculation supplies actual new virtual work, relaxed sections and source matrices.

## What the reader verifies

The original request/entry identify the physical contract. The signature uses the same original Python `json.dumps(...,sort_keys=True)` serialization. Original natural matrix shards, the physical coordinate arrays, each source-block accumulator and each actual x are checked against their own registered hashes. The matrix index format is the original `retain_metric` output; full and partial numerical source accumulators live under the separate point directories.

For the embedded old saddle, middle and minimum, the reader retains the original3744 force entries,780 actually measured extra virtual works,seven force witnesses and their G3/G5 source coverage. It does not replace missing work by a prediction or assume an embedded field remains stationary.

For every measured M11 section, the G3 predecessor and G3-to-G5 handoff must match the actual stored state. The original328/556 full-section blocks, energy, force, amplitude stiffness and physical frame must identify that field. Each accepted branch point must retain the original orientation and predictor-correction criterion. Only two qualified roots descended from the same M11 middle field permit the paired-barrier comparison. A partial field or cursor is returned as partial, and the critical thickness remains unassigned by this reader.

The root verified the original job and artifact metadata,23 bound source/operator files and the exact signature implementation. Both engineering reviewers checked the proposed reader against the original producer and source-block structures. Python execution of this reader is not claimed before its actual Actions result returns.

## Execute

The single registered script is `scripts/receive_a90_M11_original_material_work_and_connected_sections_4f20805d.py`. Its parameter file is `parameters/read_a90_M11_original_pair_and_source_checkpoints_4f20805d.json`, SHA-256 `5ac3d3001433319b7aa62806f82c8fb8ed317507b0bcd7f270a7a24c4252745c`.

```sh
python scripts/restore_completed_optimizer_diagnostics_4f20805d.py
python scripts/restore_archived_run_manifests_4f20805d.py
python scripts/receive_a90_M11_original_material_work_and_connected_sections_4f20805d.py --grid-dir /tmp/q151-M11-readback-grid --out /tmp/q151-M11-readback-output --registration parameters/read_a90_M11_original_pair_and_source_checkpoints_4f20805d.json --sha256 5ac3d3001433319b7aa62806f82c8fb8ed317507b0bcd7f270a7a24c4252745c
```

The output is `M11_original_pair_and_checkpoint_readback.json`. The request SHA-256 is `8cf24c9d03ed4ff1d132030d40bf051991dd72a6c27be4380902b5f32580673a`; `results/source_receipts/public_batch_199_inputs_4f20805d.json` records all immutable input identities and source limitations. The original multi-gigabyte arrays stay in the artifact; no large array is committed.

## Preserve prior records

The six complete RUN_LOG sections192 through197 are moved verbatim to `RUN_LOG_192_197_held_histories_and_measured_fold_branches_4f20805d.md` in this same engineering directory. The11301-byte text has SHA-256 `7fc84b11e33aa02644225ff9f43833971e09b52f3696d0ed2e7a0450777492e4`. All12 original relative source/reproduction links remain valid. Substituting the original text for the new index reproduces the complete198 RUN_LOG byte-for-byte, including its95681-byte length and SHA-256 `1ceb24538924fd7c2bc2e5bdb91c8211c066ce38f9914d01b20a45fec8fddff5`.


Sixteen repeated H060 historical JSON bodies also retain their original paths as relative links to byte-identical regular canonical files. The6848-byte plan `parameters/exact_h060_held_40_summary_faces_and_predecessor_objects_4f20805d.json` has SHA-256 `351e2d61c5f160f0250cf81af0d8cddb60082ceb8ba0bf95e15094e5f3d74935`. The14 small canonical bodies were read whole; the168079-byte and138629-byte bodies were checked only by their identical regular Git objects and the independent original producer manifests, with no large text-body download. The16 old copies total470304 bytes, the links1530 bytes and the plan6848 bytes, giving a461926-byte reduction. Canonical targets remain regular and are outside the replacement set; every link resolves inside this engineering directory. No numerical array or unique result is removed.

The local terminal was retried at11:48:07 UTC and the selected environment was still unavailable. Original numerical work continues through Actions. Q0–Q4 remain open; no new M11 root, accepted critical thickness or completed refined grip circle is asserted by this input batch.

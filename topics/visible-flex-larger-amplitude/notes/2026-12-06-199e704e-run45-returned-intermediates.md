# Two completed nonwinning ratio reports from Run45

In this directory use stem `run45-coframe-phase-46163490136-1` and suffix `-stage-NN-return.json`. Source `21586d44617651b61888018d65bd5a888ad967b4`, run 46163490136/1, job 141035792653. The run ended cancelled after returning stages 00–05. The initial three ratio designs scored 3.57644e17, 3.59304e17 and 3.14128e17. Only the first two are retired. Keep 02–05, the run's status and summary and every source/parameter. The returned scalar history and later unreturned fields remain distinguished.

Use the full pinned environment and original command in the preserved stem's `.json`. From the topic, with D=scripts/resume_20261128 and G=scripts/resume_20261126, run

```sh
python -u "$D/bent_coframe_phase.py" --params computations/bent-coframe-phase-design-v1.json --geometry-source "$G/r765_signed_ratio_closed_two_jets.py" --export-source "$D/closed_body_mesh_terminal.py" --out field
python scripts/encode_recursive_result_tables.py field/stage-NN-return.json compact.json --table /global_shape_history --table /projected_rotation_checks
```

For the original recorded reports, `717050bed599a41aa43579c8682448a1cc4a0c52` has the original form and `aa788665d10ca0112171f31e44d114a5b7932327` the compact form, each at the stated stem/suffix. Both compact reports were decoded to their original full SHA-256, then encoded again to identical bytes. The retained seventeen-table restoration and before/after identity receipts and the full run launch note also identify them. No solver reads either retired path.

|NN|Compact bytes|Compact Git blob|Compact SHA-256|Original bytes|Original Git blob|Original SHA-256|
|---|---:|---|---|---:|---|---|
|0|12039|d454b6f34957609a312d89290679073b3f4c567c|6b86f8a02d060728f900aa8b2069f87fe653f05f72449b06e240a6c9309b7e4a|14069|22f971565eafaca47184ea1c48c9fcca31b7f16d|e090d5fbadb45cacccc4df0b3e98728a264fed01cedeb4fb98b828fed1e1b1d0|
|1|12041|59b175f4c6d74e8f407d87a26635982794fc9120|827b574222ccff4db44a940489d4c5be74098ed085366ad0bf9d00f788fbbc68|14080|94e304b25a2ee5b359278e396e91c58bf21afbef|451a56bd6577abed38040f1ac23fd326f3ede8927a3812e7aa4c5976ccb9bad5|

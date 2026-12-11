# Byte-exact sharing of historical Python sources

Each listed historical source is reconstructed from its unchanged local base and explicit line edits before execution. The full original bytes are checked by SHA256. The helper and wrappers contain plain Python text. The original source can be emitted by running its wrapper with --restore-original-source. Existing historical Git versions retain the original files as well.

All selected sources were screened against tracked executable and serialized source files and all small workflow files for original-source hashes. Exact basename references were checked individually. Selected references are direct command-line invocations or workflow path triggers with the complete topic available, and there are no source-text loaders or serialized executable filename consumers. The shared helper and unchanged bases remain within that same topic. Historical hashes in prose identify the reconstructed original source bytes. The reconstructed sources were compared byte for byte and syntax checked. This change executes no scientific iteration and changes no registered result, completed budget or unfinished budget.

| Original path | Base path | Original bytes | Wrapper bytes | Original SHA256 |
|---|---|---|---|---|
| scripts/r1609/annulus.py | scripts/r1619/rim.py | 9985 | 7637 | 3c91e035063601394551b37efb0bb8b9010d00a5a18539c82385658f1290a14d |
| scripts/read_closed_local_extremum_20261120.py | scripts/resume_20261120_curvature_qp_v4a.py | 5880 | 4608 | f376c058fd9d931ee4df6dabf68cbabc93e8e6c0b61cb15a1b2c20fd9f135456 |
| computations/199e704e_normal_shoulder_gram.py | computations/199e704e_normal_replay_check.py | 6976 | 5758 | b8e553d7a09fc56dd06865847cc9eb647ffb15b16ef4d2599385b5ab9135ca16 |
| scripts/r1838-free-intermediate-film.py | scripts/r1834-actual-common-metric-film.py | 5731 | 4747 | 82baea58bfe5121f8c5b0396cec4ec58d38150e0029b97417121d1560a85f044 |
| scripts/parallel_20261117_implicit_full_spectrum.py | scripts/parallel_20261117_direct_gram_matrix_free.py | 9186 | 8339 | 36b979e5c7a825c870addf128c6e39272ff7ebd0ae05284fb4d7780c692ca016 |
| scripts/r1589/vertical_moment.py | scripts/r1585/inverse_radius_balls.py | 4320 | 3590 | 81bb8b6a06751cbbdcda17dbccfa503ae408498f3f7b26c68ffa361c8d4436dd |

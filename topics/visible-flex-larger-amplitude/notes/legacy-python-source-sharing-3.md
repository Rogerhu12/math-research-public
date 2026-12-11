# Byte-exact sharing of historical Python sources

Each listed historical source is reconstructed from its unchanged local base and explicit line edits before execution. The full original bytes are checked by SHA256. The helper and wrappers contain plain Python text. The original source can be emitted by running its wrapper with --restore-original-source. Existing historical Git versions retain the original files as well.

All selected sources were screened against tracked executable and serialized source files and all small workflow files for original-source hashes and code-loader references. Historical hashes in prose identify the reconstructed original source bytes. The reconstructed sources were compared byte for byte and syntax checked. This change executes no scientific iteration and changes no registered result, completed budget or unfinished budget.

| Original path | Base path | Original bytes | Wrapper bytes | Original SHA256 |
|---|---|---|---|---|
| scripts/r1589/three_control_tube.py | scripts/r1585/inverse_radius_balls.py | 7341 | 5339 | 63ddc91276b98b6639bd0a1ee9346a4c1f30cbedff2bb8fa40c486062a80874f |
| scripts/r1592/companion.py | scripts/r1592/initial_chords.py | 3760 | 1392 | 4c160ff500282d9eb3ff0b2ca666852044e646d3cdca7e90b3ec44b7961e11e7 |
| scripts/r1511-explicit-outer/fixed_generator_centroid_moment.py | scripts/r1511-explicit-outer/ruled_cone_mean_acceleration.py | 4328 | 3167 | 5dfb083b401fbc7bf1e39d4cf7f0272ab2bda0571d4a9972c0591b8787343b9a |
| scripts/r1511-explicit-outer/mean_pole_speed_envelope.py | scripts/r1511-explicit-outer/ruled_cone_mean_acceleration.py | 2649 | 1455 | 10980ba34ab10d8df2e7abd80bcca82d5a9677a89d6156c27820ea64ab5480fd |
| scripts/r1846-closed-variation-calibration.py | scripts/r1846-whole-integrals-and-balls.py | 5888 | 4706 | 6d88ae70f10b48dbb66cd31d787e69f34922d999ec687e221edb3f407f6c4c0d |

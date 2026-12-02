# Actual whole normal projection of the returned native material mesh

The first directed run [46988275672](https://github.com/Rogerhu12/math-research-public/actions/runs/46988275672), job 143847903130, completed the full test on the original saved native mesh. The mesh is an embedded closed torus and its closest normal projection onto the corrected analytic entropy torus is a homeomorphism of degree one. This is the independent whole-mesh proof required by the [earlier contact-scope correction](2026-12-02-native-contact-scope-correction.md). The old floating contact loop is not retroactively promoted to a directed proof.

## Actual input and complete certificate

The checkout was 89d2735ed582f40bc1164fdca67bbe1340bed5d2. The executed source is scripts/torsion_helix_entropy_native_normal_degree.py, git blob b6e92d6b20cde62951e7ddc303bc41a2fe7bffdb, actual SHA256 cd1fcbbaefef7ebaef655f21f1f87ceb92bcca276c22067385ed09b83548e232.

| Input | SHA256 |
|---|---|
| True graft summary | 8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8 |
| Corrected regular-state arrays | 4807f06b0eaa938c264ebba95f75776b66cfd30c7a47562384fa3c04ff93abce |
| Original finite-state arrays | b1da22b8cc8747063059ee777dc1387c3908cb785eaa23c1fdc400abe695556f |
| Original native summary | c68a6bcd985b7607ea8318d72a4ac08beeadae111267c864340d70ddc3c56134 |
| Original native mesh arrays | 63fb66a6ddd80c87c0278410c06f50479080c3b4a83658ce23691d270733a805 |

All 7,324 groups and all 44,456 triangles passed. There are no held faces, no remaining rescue cells and no positive-site fallback calls. The computation used 6,930 newly located rational anchors. The abstract complex has one connected component and Euler characteristic zero.

The maximum certified normal fiber radius is 3196430562109/70368744177664. The minimum certified dot product of the oriented face normal with the true gradient at its closest foot is 21877597176887/140737488355328, strictly positive. At site 0 the squared core radius is 1399445637082309/18014398509481984. The exact integer ray (1,2,3) has one face hit and signed winding +1. These are all gates of the [whole normal-degree theorem](../results/one-physical-winding-and-positive-face-projections-give-the-true-entropy-torus-chart.md), including edge and vertex branching. Positive local degrees and total degree one rule out multiplicity without assuming beforehand that the source spatial mesh is embedded.

## Reproducibility and cost

The actual summary is 1,671 bytes, SHA256 cdea18d05fc83f36fc88a6fac2ff43c45a0b46ec37e90a2fa4bc75e653da187a. Artifact 15662804570 has 3,482 bytes and ZIP SHA256 aa9853258623dfca42ec2b249ac62ded2413f5f94e00760ba069b7615452b956. The complete saved frontier has SHA256 629455f24f8b32b8a32e478ab4188a6aed308d07f8b94286654ace940205cf17. The retained source/configuration and five parent inputs reconstruct the check; artifact expiry is not a permanence claim.

The actual scientific entry, imports and output took 18,061,613,714 ns. Its contained script measurement was 17,906,372,153 ns; these are not additive. No older Gibbs solve, meshing run or phase fit was repeated.

This certificate gives the actual analytic parent a global material chart. It does not give the grafted carrier a post-graft reach bound or a common metric along phase. The next exact registration must use the true shoulder's outer seams and the actual cut-material correspondence, rather than identifying a different proxy cut with the protected ribbon.

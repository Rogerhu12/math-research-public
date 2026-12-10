# Close the propagation loop inside the actual physical iteration

Use the [identified loss](2026-12-10-the-redeveloped-joint-waist-fails-beside-the-circular-sector-before-either-of-its-two-end-waves-reaches-the-center.md) with [this whole update](../scripts/r940_recompute_the_entire_cauchy_wave_inside_the_signed_shoulder_update_with_all_six_real_jets.py) and [these settings](../computations/20261210-true-whole-saddle-inside-the-physical-iteration.json). In every physical trial re-integrate the periodic Cauchy problem through **both** actual metric cells, not just the center cone. Price the new field's focal demand and compare all six world derivatives with the global position map. The 16 scalar directions of the two-cell evolution are real centered developments, using a fixed number of RK substeps per normalized cell segment. The spatial derivatives and changes in the rest of the radius are included separately.

|accepted steps|independent spectral peak|independent map focus|2048-angle wave focus|max two first-jet errors|
|--:|--:|--:|--:|--:|
|22|.049382|.961238|.970595|.046808, .024785|
|22+25|.044779|.968515|.967516|.037144, .023252|

The last $C=.93785213481$, $L=2.23823316286$ and weak curvature .18532484732 differ from the starting physical waist. The mark discrepancy .88499680565 is at the actual waist, radius peak 1.462068, weighted flow .11012488. The position gap .005247 is smaller than the first-jet gaps; normalized second derivatives still differ by 1.263054, .220455, .316746. The target saddle continues much further than the tested two cells, to approximately .58547709 from the clamped quintic. This requires a fresh full growth calculation. None of the finite focal margins certifies reach or equality of the two maps. Reuse recomputed-full-wave-1.npz in artifact 16427054470, SHA256 f95c1e0750d3e422aecae02bef13a87b73faf4af493855d28eb4f3b9f04670a8.

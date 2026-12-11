# The physical four-constraint branch after restoring the material chart

**Numerical evidence.** Start from the [repaired physical fields](./R940-the-actual-dense-caps-and-the-two-disk-energy-price-of-the-physical-repair.md). The [strict full-disk bound](../results/R940-the-two-disk-dirichlet-test-and-its-physical-derivative-under-the-quarter-waist-shift.md#directed-energy-upper-bounds-on-the-physical-mirror-repair) applies to these starting endpoints for the chosen material disk and waist pairing.

First minimize the three actual metric components over the potential and angular coefficients at the three real control clocks, holding the common comparison and physical coefficients fixed. The maximum relative spectral errors on the working grid fall from .871634, .864124 and .885477 to .112822, .111830 and .111633. This changes only the initialization of the **physical** optimization that follows. To penalize curvature and initial radius before a violation, use a smooth positive part
$$
 p_\sigma(d)=(d+\sqrt{d^2+\sigma^2})/2,\qquad
 p_\sigma'(d)=p_\sigma(d)/\sqrt{d^2+\sigma^2}.
$$
Evaluate with the conjugate form for negative $d$. Keep the physical root correction and its full derivative on all four integral constraints. Carry all free supports and both scalar fields through the quadratic time controls. Zero rows of the sparse physical derivative are discarded during normal assembly. The implicit relative derivative audit reaches $2.65\cdot10^{-8}$.

The [script](https://github.com/Rogerhu12/math-research-public/blob/bef6ae27d7e7406e97517aaabe6aa22af5d3b1c5/topics/visible-flex-new-mechanism/scripts/r940_solve_the_complete_registered_metric_on_the_four_integral_physical_branch.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bef6ae27d7e7406e97517aaabe6aa22af5d3b1c5/topics/visible-flex-new-mechanism/computations/20261211-actual-registered-gram-on-the-four-integral-physical-branch.json) in run 48751365806 returned 63 accepted steps. Archive 16504591846 has SHA-256 ece1ed73e64da19c3d3a1ee6bf89c3606d7234f80c424f3a9fa6c7914146b2f7.

| Output | Independent clocks | Max spectral error | Max focal ratio | Initial radius | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| four-angle-0.npz | 9 | 0.075850105 | 0.974925415 | 1.460572969 | 1b302ea8c85dbddfb04b632d1f81e01f351e67a57f06c5f567012eacd1cc2816 |
| four-angle-1.npz | 9 | 0.044060471 | 0.967021768 | 1.482531176 | 2f7d2375e167756b76c989587ce159794f1b8d4b3d05871ace7d535ac8c92ea5 |


The stage-1 comparison has targets $(1.8909054672062249,2.862777424183024,2.285732426255858,2.285732426255858)$. The inputs had area target 1.8254453253356426. In particular the terminal and initial physical supports have changed. The stage-1 spectral error is .04406047 at the initial time and .04265815 at the terminal time. The minimum sampled chart Jacobian exceeds .9738 and the minimum sampled singular value of the four-root correction exceeds .8379. The radius and focal values are sampled on these actual new fields. Earlier rigorous tube certificates and energy obstructions cannot be transferred automatically. This is a change of comparison and physical problem during search, not a frozen-profile convergence test.

## Spatial refinement of the earlier two-constraint input

The [script](https://github.com/Rogerhu12/math-research-public/blob/c84dd8239003d01016ae0cb44fa9e0d640c7b7f0/topics/visible-flex-new-mechanism/scripts/r940_free_the_actual_material_angle_with_its_necessary_waist_jet_and_optimize_three_relative_gram_components.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c84dd8239003d01016ae0cb44fa9e0d640c7b7f0/topics/visible-flex-new-mechanism/computations/20261211-free-regular-waist-angle-and-implicit-physical-cap.json) in run 48748039367 returned 53 accepted steps. Archive 16505040273 has SHA-256 1e3446d47ab808296d6d260c80eb68fc1580fffa29f1e72b4bef52392f7cc32c.

| Output | Independent clocks | Max spectral error | Max focal ratio | Initial radius | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| free-angle-0.npz | 9 | 0.049604567 | 0.998432250 | 1.482960340 | 6328c39b496a45680513b58fec7197476d41ab2f86e2fdf6a7eea0771d344c18 |
| free-angle-1.npz | 9 | 0.057485704 | 0.985438699 | 1.482959873 | 267fa39fca0e3ac84516771cd40b0c2299bf08d2d08c13806e5766060a49feb8 |


The actual two-root support, comparison, potential, free angle and correction columns were included in the enlarged spline and angular bases. The improvement in spectral peak at the first stage did not persist at the second. The second stage reduced the peak focal ratio instead. The succession of different physical profiles does not certify refinement at a fixed metric.

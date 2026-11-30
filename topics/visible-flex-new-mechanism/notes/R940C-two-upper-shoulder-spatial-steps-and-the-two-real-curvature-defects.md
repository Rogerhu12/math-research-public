# R940C upper-shoulder replay and two physical updates

The run at [46437125506](https://github.com/Rogerhu12/math-research-public/actions/runs/46437125506) continued the six accepted spatial updates and three material updates of the inverse-radius branch on the same C metric. Job 141911981383 accepted two new spatial changes and zero material maps. First it moved 58 percent of the way towards the exact reference upper shoulder, joining to the existing central surface over width 0.45. It then accepted field 1 of the distributed Cartesian solve at gain 0.39. The resulting branch has eight spatial updates and three material maps. Its lineage is separate from the circular-tilt seed experiment.

| Actual read | Value |
|---|---:|
| Largest training error in the three Gram components, measured by the relative spectral norm | 0.4072176448917597 |
| Independent 67 by 173 material grid | 0.40639731873270635 |
| Sampled whole initial diameter | 10.20295532274056 |
| Sampled opposite-phase support displacement | 3.1926738818118383 |
| Displacement divided by the sampled diameter | 0.31291657964001274 |
| Opposite-phase inner ball center margin | 0.27586685221391605 |
| Maximum signed finite ball defect, both orders over the full yaw | 4.440892098500626e-16 |
| Largest sampled principal curvature times one tenth of the sampled diameter | 1.0351871497940315 |

On the upper shoulder at material coordinate $(7/16,0)$ the measured principal curvatures were $0.3438480433408976$ and $1.014595396185637$. The central sleeve also exceeded the curvature allowance at $(4.671875,3.618601823849141)$, where the larger principal curvature was $0.9838073914882064$. The independently shifted metric grid reached its own maximum error on the central sleeve at $(3.742424242424242,0.8927207794825099)$. The two physical curvature witnesses explain the failed finite reach check even where the retained ball comparisons have only a roundoff-sized defect. A continuous reach certificate and the required fixed-metric precision remain open.

The new scientific calls consumed 93,051,587,286 exclusive nanoseconds. The restart state is in official artifact 15388875601, 21,533 bytes, SHA-256 `443ee8cfd67d3c0aed992505c3010d835d864818b67608fc9aac8b832eeeb901`.

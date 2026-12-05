# Fixed-label restrictions on spatial corrections for the angular spindle

[Run 47538921081](https://github.com/Rogerhu12/math-research-public/actions/runs/47538921081), job 145732532364, used only eight retained tensor datasets from 47537600200 and their 3498-byte motion definition. It evaluated zero new surface points, solved zero boundary-potential systems, and took no shape or label steps. Runtime was 8.692 seconds.

At a material point a single-direction displacement leaves the projected differential perpendicular to its direction exactly fixed. A plane-valued displacement leaves one projection fixed. The [finite spatial bounds](../results/R939-one-fixed-spatial-direction-gives-affine-finite-curvature-and-two-sided-ball-cones-for-an-entire-changing-surface.md) permit arbitrary derivatives in the other components. The program searched for nonnegative weights, converted their stored binary values to exact rationals, normalized them exactly, formed the weighted three-dimensional matrix from rational tangents, reference Gram entries and material rays, and certified positive definiteness after subtracting the reported rational threshold. At most six points enter each tabulated certificate. No final eigenvalue approximation enters these bounds.

| Fine retained time fraction | All single fixed spatial directions | All fixed spatial planes |
| --- | ---: | ---: |
| 4/16 | >0.21515 | >0.03600 |
| 8/16 | >0.59488 | >0.16730 |
| 12/16 | >0.92665 | >0.15281 |
| 16/16 | >0.91886 | >0.08454 |
| One common subspace at all four times | >0.97697 | >0.17988 |

The bounds are on the largest relative Gram error. Independently at the endpoint the coarse templates give >0.91897 and >0.08693. For the fine endpoint the certified lower squared stretches are 2109808989673/1099511627776 for every single direction and 1192466026117/1099511627776 for every spatial plane. The non-directed angular cover of the direction sphere gave a stronger numerical lower value 1.69956 for single directions. For the particular horizontal direction actually used by 47537600200, the maximum of the pointwise optimal errors is 2.37915 versus the actual 2.38072.

The exact claims concern the retained binary tensors treated as rational numbers, at the original fixed material correspondence. Transferring them to the smooth input requires enclosures on the true tangent and reference tensor at the listed sites. The perturbation inequality in the cited proof states a sufficient tolerance. Free two-dimensional re-registration, different directions in different spatial regions, and successive physical steps in distinct subspaces are outside this obstruction.

[Artifact 15940766034](https://github.com/Rogerhu12/math-research-public/actions/runs/47538921081/artifacts/15940766034), 422,505 bytes, SHA-256 `0ad34c1c61cba0719cb50e21340444f447c0c881cc1410eb50f173af27837733`, contains each witness and its exact matrix. Entry blob `a27da9ca70e78f64ccd1f4ab8c70a1c589de6c91`, trigger `06f630a1999a427af7570637b82d8e435e453286`.

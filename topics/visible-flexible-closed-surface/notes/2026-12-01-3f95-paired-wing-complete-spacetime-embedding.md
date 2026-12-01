# An embedded closed path on all material points and all times

The coefficient field is `061c92e8d4c76e2b232286ef8358998d5b382b025ede4a300d65b41cd1c73058` with the donor identities of the complete terminal volume report. Its actual time dependence is the degree-eight Chebyshev interpolation of the two finite donor coefficient arrays together with a degree-three world correction. The meridian correction uses the true arclength coordinate. In particular, the following check concerns the positions at every real time between the two endpoints; it does not interpolate separately observed bounds.

We use the toroidal projection and the two positive homotopy products proved for the endpoints in `5bb139fa14848d5c7fe827f5d6459f5db4652bcf`. The support calculation is linear in each time coefficient of the position and its two tangent vectors before forming a cross product. Each modal reconstruction keeps the ambient axisymmetric reference only in time mode zero. Positive time modes have zero constant reference geometry. This ensures that summing the modal positions gives exactly the original physical field. The angular/radial term at the common equator is converted in each actual coefficient, with first derivatives of opposite sign and the genuine native second-derivative conversion.

For a true time bin, the degree-eight polynomial is evaluated at its rational center and enlarged for the full bin using $|T'_h(z)|\le h^2$ on $[-1,1]$. The image, both tangent vectors and all angular Fourier coefficients are enclosed as true ranges. Each retained angular harmonic is evaluated at the sector center and enlarged by the first derivative bound. The remaining coefficients contribute their complete absolute sum. Every radial chart uses 800 closed cells. The first temporal cover uses eight bins and the first angular cover uses 64 sectors. The optional finer levels retain the exact partition mass when a parent is divided.

| Chart | Original-size cells accepted | Angular half-cells accepted | Unresolved finest units |
| --- | ---: | ---: | ---: |
| 0 | 407956 | 3288 | 0 |
| 1 | 409600 | 0 | 0 |
| 2 | 409600 | 0 | 0 |
| 3 | 409600 | 0 | 0 |
| 4 | 409600 | 0 | 0 |
| 5 | 408046 | 3108 | 0 |

All 39,321,600 finest-size mass units are accounted for by 2,460,798 actual accepted closed cells. The complete Jacobian numerator was greater than 0.00002126572. The full cylindrical radius was greater than 0.28428231. The longitude and meridian homotopy dot products were greater than 0.26451276 and 0.18557915 respectively. Consequently the toroidal projection is a degree-one local diffeomorphism at every time. Each full surface is embedded. The two endpoint images have strictly positive optimized Hausdorff distance by the independent volume separation.

The consumer is `scripts/3f95_strong_waist_paired_wing_all_time_graph.cjs` at `e093452eb58f6920724b5f245748f4eba9268be8`, with the exact coefficient extraction at `8a7c89975ddb5e8a33a588168a12ec324dc60edd`. Reproduce the matching parent with the four-step replay in the endpoint volume note. For each chart $j=0,\ldots,5$, call `whole(field, donors, beta, {N:800, first:800*j, last:800*(j+1), angular:64, levels:[3,4,5], asplit:2, keep:23})`. No binary field is used as an external input.

This compact $C^2$ path has a positive uniform tubular radius by embeddedness, a uniform Hessian bound and compactness. Its separate directed two-point certificate gives $\mathrm{reach}/D<0.0834$ for the required all-time infimum. Neither the ten-percent tube nor the fixed-metric convergence condition is satisfied by this position.

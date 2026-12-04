# Thirty-one complete Cartesian updates and two multi-origin shoulder tests

Official run 47442249791, job 145422699570, continued the same frozen metric, material labels and spatial basis as [run 47440832335](2026-12-04-47440832335-parallel-tangent-frames-and-finite-tolerance-triples-on-the-entire-lowered-polar-surface.md). Both saved transport nets were read directly. Coefficient trust radii used measured covariant second derivatives and physical tangent responses. Each new direction used the current full-grid contact witnesses with derivatives at both endpoints. A rejected complete proposal contributed newly exposed stations to the following solve.

Thirty-one of 32 distinct directions passed a new complete read on both layouts. Index 17 was the only rejection. The final five directions all passed; the outer iteration budget ended this run. The measured score mixes strains, physical curvature, both ball contacts, covariant acceleration and endpoint-frame constraints. A score improvement can increase an individual component.

| Complete read | 56,277 stations | 69,715 stations |
|---|---:|---:|
| Relative metric eigenvalue error, initial to final | .165918 to .183857 | .165918 to .185252 |
| Final relative eigenvalues | .832101 to 1.183857 | .831985 to 1.185252 |
| Maximum absolute principal curvature, initial to final | 4.190832 to 3.518468 | 4.190122 to 3.519152 |
| Maximum tangent-frame excess, initial to final | .632148 to .153094 | .652365 to .153776 |
| Maximum three-point excess at one part per million, in tube radii | −.00001173 | −.00002576 |
| Final inward / outward ball penetration | .0343774 / .00740584 | .0343774 / .00739704 |
| Maximum free covariant acceleration upper reading | 17.78395 | 16.59283 |
| Minimum actual horizontal support margin | .0236058 | .0236074 |

At the initial position the maximum inward and outward penetrations were .0520232 and .0113994 across both layouts. Releasing the former material cutoff moved the curvature peak away from radius .125. The final observed curvature peaks are at $(.20105,2.09333)$ and $(.43796,.96730)$. The maximum sampled radius is 1.796604. Physical displacements reach .01883. The sufficient horizontal margin formed with the old fixed reference tangent plane became negative at −.07955, while the actual horizontal support remained positive at the measured stations. The measured negative maxima for the two position-only three-point families describe these 9,316 and 12,168 triples. Ordered balls, curvature, strain and continuous material coverage still require improvement.

## An end frame shared by all paths from the hard shoulder

The actual saved shoulder ends at normalized radius .10974807498618781. The near-meridian witnesses from .11538 or .11667 to .125 in run 474408 have both endpoints outside that true boundary. Here each trial free endpoint receives several paths from the true shoulder at its boundary and .004 inside it. For each mixture of squared transported frame and position residuals, weighted centering eliminates the free position. An orthonormal $3\times2$ Procrustes fit then minimizes the remaining weighted residual over the common frame. The numerical square root of this minimum, after curvature normalization, is a lower bound for the worst residual in the corresponding finite fan. Any physical frame and position must meet the bound.

| Fixed-shoulder measurement | First layout | Second layout |
|---|---:|---:|
| Distinct free vertices | 140 | 146 |
| Largest lower excess from the selected mixtures | −.134712 | −.134723 |
| Largest individual excess at explicit fitted frames and positions | −.134694 | −.134707 |
| Maximum hard-frame singular value discrepancy | 1.38e-7 | 2.34e-7 |

Thus every evaluated fan has an explicit joint endpoint position and orthonormal frame satisfying its finite transported moments. The separately chosen frames do not supply a global immersed surface. The quadratures and hard data are numerical; the latent-vertex test by itself supplies no exclusion of this metric. The actual developing surface now passes this particular hard-origin test with excesses −.04757 and −.04771. The more general full-grid frame tests in the preceding table remain positive.

## Runtime and recoverable definitions

Trigger f9b6cc22b4d421e648873ca394771235e5610e23 ran shared-endpoint operator 247c96ee78586a5f2fa3105f896a4498bc32a7d9, entry b7c25ffa0c47fa2fd93fd7c109f4fd2a32afb802 and configuration 2e439698a3379bd5ab295fd86b50bc5e85b2f49a. Archive 15899491498 has 45,818,981 bytes and SHA-256 62ff49dc887c6a63e9c51b6eee3ea0dc2b0f5a9247cce0012334568a32de7d91. The summary has 138,357 bytes and SHA-256 8f110e2a38eb10819eda3976b447aaec340f01bdab0dd374c6a6b463c216f933. Inner and outer times were 898.695176 and 906.802208 s. The archive includes the individual objectives and physical readings for each full proposal.

| Object | Bytes | SHA-256 |
|---|---:|---|
| continued-full-material-polar-position-after-constraint-exchange.npz | 4873 | f97d10a438fe42df8e3ebccafe68ff61a89bd03543c30ed04b1059b49d5c156a |
| continued-polar-material-position-and-physical-curvature-0.npz | 19046983 | 6d195c9cdcc20d5048b0b00d226fb8721558737e3971c25fe2681f7851ed34b4 |
| continued-polar-material-position-and-physical-curvature-1.npz | 24403095 | 8a625820583c33ed46aebd579cdaea76558e62f16fb81aa46c3fd98e2e6ac08c |
| parallel-frame-links-and-material-triples-0.npz | 796536 | 34ccf302947f5d697e087df2af6117139810cc63f3e0469338caa77778a08ad6 |
| parallel-frame-links-and-material-triples-1.npz | 1031584 | 530cd630c8008c89309db70054109ac100a5ac078360613c9cdb885134fa6887 |
| multi-origin-shoulder-endpoint-constraints-0.npz | 276628 | 4ad399427474e9c4aaecf81b1ad5db41b5eb7c3c6306dd5724aaf44820d3b920 |
| multi-origin-shoulder-endpoint-constraints-1.npz | 288126 | 88b86c975eb403160018b770fd183b648cc68eddecf9b70f3365998e901aafaa |

The full position definition stores the parent layout hashes, the frozen clock hash, knots, physical height gate and all new Cartesian coefficients. Both position objects contain the six actual derivatives in both coordinate systems, their normals and principal curvatures. The transport and hard-shoulder arrays contain the actual endpoint data, rotations, quadratures, residuals and the fitted common frames and positions needed to reproduce the reported bounds.

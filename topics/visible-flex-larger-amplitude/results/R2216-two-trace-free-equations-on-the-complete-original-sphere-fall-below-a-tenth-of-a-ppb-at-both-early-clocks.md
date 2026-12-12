# R2216. Two trace-free equations on the complete original sphere fall below a tenth of a ppb at both early clocks

On the original R2151 physical sphere, the finest marked material registration gave trace-free relative metric error $0.081733$ and $0.067366$ ppb at the two difficult early clocks. Its independent full relative Gram error still exceeded $3$ ppb. The trace then attained its largest magnitude on the true shoulder. On the fourth R2200 position fit, the same coordinate spaces gave much larger early trace-free residuals and placed the largest full residual farther out on the shoulder. These are direct evaluations of actual positions at the new material coordinates, across the waist, native shoulder, entire polar disk and both mirror edges of the octant.

## Both parts of the actual tensor

In the initial orthonormal frame with first direction angular, write the pulled-back relative Gram discrepancy as $\bigl(\begin{smallmatrix}p&b\\b&h\end{smallmatrix}\bigr)$. The scalar part is $(p+h)/2$ and the trace-free operator norm is $\operatorname{hypot}((p-h)/2,b)$. The pointwise full operator norm is the sum of the absolute scalar part and the trace-free norm. Their separate maxima need not occur at the same label. All entries in the table are in ppb. The four numbers in the middle column are the successive independent trace-free maxima.

| Actual spatial image | Fixed time | Trace-free at four resolutions | Finest maximum absolute scalar part |
|---|---:|---:|---:|
| Original R2151 | .015225383132953851 | 1.54021, 1.19836, .234889, .0817323 | 3.383334 |
| Original R2151 | 5/256 | 1.51295, 1.08966, .227519, .0673656 | 3.174548 |
| Original R2151 | 1/2 | .530988, .426760, .261372, .158679 | 1.104797 |
| Original R2151 | 1 | .598060, .555856, .421228, .213275 | 1.350074 |
| Fourth R2200 | .015225383132953851 | 1.25714, 1.17098, .930102, .787699 | 3.741853 |
| Fourth R2200 | 5/256 | 1.20416, 1.11784, .929740, .793139 | 3.515400 |
| Fourth R2200 | 1/2 | .462017, .360282, .391683, .243526 | 1.101147 |
| Fourth R2200 | 1 | .635150, .468346, .455106, .454486 | 1.905948 |

The original early full-error maxima had meridian coordinates $1.3076078061$ and $1.2951893934$, both at longitude $.5755188302$. For the fourth position fit both moved to meridian $1.8631554063$, at longitudes $1.0083604847$ and $1.0153418017$. At $5/256$ on the original sphere the measured material-coordinate shift was below $3.04\,10^{-10}$ in both coordinates, with minimum sampled map Jacobian determinant exceeding $.9999999981$.

## Coordinates and independent evaluation

Use the actual [R2151 sphere](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md), or the archived fourth [R2200 position correction](R2200-physical-position-refinements-move-two-strict-all-direction-wave-witnesses-to-the-outer-shoulder.md) at that clock. The target in every solve is the same original $F_0^*e$. The coordinate variation has two material components. Use cubic radial B-splines through the physical shoulder--cap join and angular orders $0,2,\dots,2m$ for the even radial coefficient and $2,\dots,2m$ for the odd angular coefficient. The four $(n,m)$ are $(47,13),(85,22),(139,32),(205,44)$. At the waist the radial component vanishes with its required second reflection jet, and the angular component has zero first radial derivative. At the pole the radial first derivatives of the coefficients vanish and the constant and paired order-two terms give a regular Cartesian linear map. These relations are imposed in the linear solve.

Differentiate both trace-free components of the pulled-back Gram using the physical two-jet. At each level fit them on three offset radius probes per radial knot interval together with knot radii and the truncated polar radius, and $3m+23$ angular labels across the full material octant. The fit uses a radially banded normal system with diagonal regularization $10^{-11}$ and a Schur correction for the endpoint jets. The audit reconstructs genuine material coordinates, interpolating the signed waist coordinate and the Cartesian polar displacement through a fixed collar of the join. It evaluates the original or corrected physical immersion at those paired coordinates and pulls its true tangents back by the coordinate Jacobian. The independently shifted common 331-function radial grid, the level-specific radial grid, 29 near-waist radii and 227 quarter-longitudes include the waist and seam and approach the pole within $.00018$ of the joined meridian coordinate. The exact polar relations are imposed in the trial space.

The marked conformal representative exists for each entire sphere by [R2196](R2196-the-marked-conformal-reduction-on-the-complete-fixed-sphere-preserves-both-displacements-and-the-physical-tube.md). The finite maxima above measure the specified approximants, including their remaining trace-free error. They do not give an enclosure of the limiting conformal scalar or a lower bound against a change of spatial image. Full fixed-input convergence remains open.

## Reproduction

[Immutable program at bdb70c12](https://github.com/Rogerhu12/math-research-public/blob/bdb70c12ccfe9e8536a7a58ad6de18ff7c4c2b91/.github/workflows/larger-6b811939-osc-frozen-metric.yml). [Public run 48932545456](https://github.com/Rogerhu12/math-research-public/actions/runs/48932545456). It uses the unchanged native reconstruction from run 48899753979, the four actual position archives from run 48925013981, Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and python-flint 0.8.0. In the order of the table, the following pairs identify the exact archived output and the final four-level JSON.

| Job | Artifact ID | ZIP SHA-256 | JSON SHA-256 |
|---:|---:|---|---|
| 150498072326 | 16601571081 | c8338eaaa00c982339dbbb68ef07b2db60172ebd10dec367186378bc7033c6f8 | d3aea059d5a3b460eec6930535eefe60e1452ff5f397a610ee729678f0458b7c |
| 150498072131 | 16600869319 | 320b3d5368b60bf12606e8fdb4e9b95dbbdcef6f4d451ef5e681f5661c5cea12 | e95e92a816fd065844a24bd63597139dbc68fa99d63b9e0cdfd483c0958a3bea |
| 150498072324 | 16600843069 | 68fd4ed28217d18cf9717f87a8b37d08b767893287f74fa94cb8e9cbdc404748 | af68ebef903184d3c99b533690ff480f47174b41e786e5117d5ec961f5900745 |
| 150498072382 | 16601284038 | 3ff60f2c3676a84e5793da3af88c9dae56b4bc99cd09e622aedd01554d67cfc0 | 1be6a31ddce89894260edd6d89678e632ca3a5d6ea572f3bce88434150a0ea57 |
| 150498072352 | 16600914791 | 2893df5a7e51e3b6aa41ba8585d16d4953fd600976501ae37eb01e7a047fd23a | 39ff7abea4257aaf5033f4a704247769794f424709bd786b5997f072099b8770 |
| 150498072451 | 16601436746 | 8ec3afaf779a05dbaa7a166e8fb71bfeeaeed8f919bef880bd11401ee81730b9 | 5e99312ff437233b116f3b5c07c09f0c6076e1db8500067915eb110701f646f0 |
| 150498072419 | 16600658509 | 98f8240249d7253bcfc9f54be379f2a1bd215f81e7ffe09e1d34a8053b04fca1 | 60f09cb488bf9db6706c3ca24d7003694996475348d21b24af6db6aa55d2c27e |
| 150498072309 | 16601355790 | 69977f640a28609dcfac47a8892dc0c8b6a96b10f0b8450962ac3fbb998fc4ec | 587c5f9275509241ed9a81ca03e0a2a3086b749ab44d150706c67af472df4e9d |

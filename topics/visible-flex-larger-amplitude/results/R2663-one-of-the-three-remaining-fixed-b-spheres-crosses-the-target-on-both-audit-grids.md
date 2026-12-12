# R2663. One of the three remaining original B spheres crosses the numerical target on both new audit grids

Use the unmodified B initial surface and metric of R2530, the common three physical B layers, the $(434,284,83)$ correction and the full R2634 threefold-native-knot position at each positive clock. The missing clocks on the two R2634 audit grids were .916, .972 and 1. The new Cartesian correction is zero at time zero. These are fixed positive-clock tests.

The original positive-clock solve enforces $b^Tz=0$, where $b^Tz$ is the actual first world-coordinate displacement of the waist point $x=q=0$. In the mirror-restricted space fixing this distance is an additional physical constraint. On the same threefold radial breaks choose 54 angular mode pairs and factor the unprojected damped Gram normal operator $H=J^TW^2J+\mu\,\mathrm{diag}$. For a signed response $v$ the missing component is $H^{-1}b(b^Tv)/(b^TH^{-1}b)$. Use the anchored Newton step, this one missing response, and three more unrestricted responses supported in the forcing on the shoulder, disk, or initial peak cells. The displacement solve in each case acts on the entire sphere. Three optional actual world-axis stretch fields act on all six Cartesian jets.

Choose coefficients of nested sets of directions by a linearized all-direction spectral minimax fit on the original seven radial probes, adding independent worst eigendirections in each of $8\times5$ material bins for 18 sweeps. Inspect the genuine **quadratic** Gram including both shoulder and disk, actual curvature and world displacement, on the original independent nine-probe grids with angular/radial offsets .317 and .863. The four reported tests retain respectively zero correction, the anchored Newton direction, all five physical spline directions (candidate 3), or all eight including the affine fields (candidate 4). Entries are the larger peak in ppb over the two independent grids for each named physical position.

| Clock | Original R2634 | Anchored direction | Five spline directions | Five and three stretches | Candidate 4 maximum sampled absolute curvature |
|---:|---:|---:|---:|---:|---:|
| 0.916 | 0.0114284 | 0.0093649 | 0.0086648 | 0.0086575 | 2.9513141 |
| 0.972 | 0.0229513 | 0.0191434 | 0.0182159 | 0.0179641 | 2.9762624 |
| 1 | 0.0189567 | 0.0155629 | 0.0149884 | 0.0148816 | 3.0199769 |

At .916 the anchored direction alone crosses the target on both grids. The unmarked five-direction field already has peaks .00866484 and .00865496 ppb. It has the original target, original clock and original initial surface. With all eight directions the true waist coordinate changes by $3.82\,10^{-9}$ or less here. At .972 and 1 the best sampled values remain above .01 ppb. At .972 the all-direction peak decreases while the larger Frobenius RMS increases from .010877 to .012067 ppb. A peak improvement alone does not establish a complete refinement. R2671 separately tests the five-direction fields against continuous exact-polynomial bounds. No whole-time conclusion follows from these three positive clocks.

[Complete reconstruction and public run 48967945292](https://github.com/Rogerhu12/math-research-public/actions/runs/48967945292), commit `97be87736d0d90f9e59722f0295789f8fd951365`. Source R2634 was at efb352828529bdd7b284df2c529ab2d27a0fe1b9. SHA-256 of coupled-state.npz and coupled-report.json, by actual time:

- 0.916 `24f7d9204b16a4823c27f89914f787e2ba98e7dcde7953654ca0282b79e7abd5` `0a42e2b89b732308b6cc13ff76e6d1dff8c851eff8446e79f6ff0a2581334335`
- 0.972 `3563052a9ba44c02da036f28886a5f95709b5242bd9ca83e9068ed91c3c87ddf` `58a9788fe78eefc907842931275d0a11fcd708b015d3f8443612926de59f5a1a`
- 1 `a2d01964c956ca08c9b1b28e45ea5681ec4b7bb590bf70aceecdd896d3334a25` `fc83b0e525846e2bb545f6974afddcb4d45847e69031de5e7d189e34102d4414`

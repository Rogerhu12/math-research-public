# Actual moving spheres with fixed targets and whole spatial collars

[Previous spectral, collar and interposed-surface tests](./R940-getting-an-entire-closed-motion-in-one-conformal-class-from-the-five-control-disk-data.md).

## Reoptimizing all nineteen controls and their weighted tensor

**Numerical evidence.** Start with the actual arrow-1.npz from the [118-chord calculation](../results/R940-a-complete-thick-sphere-motion-on-118-affine-intervals-at-914-ppm.md). Use the same nineteen-control parametrization and the same weights $.69G_9+(.31/18)\sum d_jG_j$, updating the controls and hence the metric during fitting. The trial curve is the degree-18 polynomial in the physical maps. This is distinct from refinement with the old mixture held fixed. See [the native contractions and optimizer](https://github.com/Rogerhu12/math-research-public/blob/015c9ed9b357d90d37de47a650f76bea16e89893/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/015c9ed9b357d90d37de47a650f76bea16e89893/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48947193270, archive 16614777247 SHA-256 f9c3331cb5892810df7c8d9144b4904f874ade4984d375e2532122bedc94eb9c. Both native versus vectorized relative gradient discrepancies were below $3\cdot10^{-13}$. The packed position variables number 17475. Two fitting phases each use two L-BFGS runs with a newly chosen preconditioner for each phase.

All reported peaks are on a separate grid of 240 first-half times, 213 angles and 420 radial positions. The comparison uses the actual current metric at every evaluation.

| phase | spectral peak in ppm | maximum focus | SHA-256 |
|:--|--:|--:|:--|
| input | 814.8870 | .99216257 | d42e47d6f1adba6dd8cfc9d06b4b595509417b6bf1fabe0e03ceaf07a2a23544 |
| arrow-0.npz | 568.6207 | .99774376 | b0c2ee1576c7e900eb12c8ffd39c9d7e050ebca0be3e73f6932d203285f8d399 |
| arrow-1.npz | 520.3196 | .98963788 | 9f21c3441e6174a1c6d46c9ae5f32be4f1de24abe23c791445a54b2edb08e0b8 |

The last output has sampled initial radius 1.49333605, initial axis gap .89711524 and its worst tensor sample is at the initial time, $v=.20355221$, $\phi=.41685905$. This is a useful new source for comparing a full time polynomial, Hermite segments and physical chords at fixed controls. An all-time and all-material enclosure is needed even for the current error.

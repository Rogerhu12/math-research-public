# Reconnecting the five true interval centers by physical position and waist controls

The five original [sixteen-layer spheres](../results/R940-six-true-moving-intervals-at-all-five-spheres-share-one-ppm-and-the-entire-tube.md) share one comparison at one ppm on the entire surface. Their [common collar](../results/R940-a-tenth-diameter-normal-tube-on-a-common-collar-joining-all-six-actual-intervals-at-one-ppm.md) joins the motions at that same metric and with the required normal tube. The following calculations investigate the two missing cap interiors. They do not establish global one ppm.

## Transferring the earlier positions

Use the thirteen-layer geometry in the [seventeen-position trajectory](../results/R940-six-cardinal-corrections-give-the-whole-tenth-diameter-tube-and-preserve-the-central-metric-on-the-physical-quartics.md) before the temporal and local corrections. The independent labels are $0,2,4,6,9,11,14,16,18$. The program sorts by this label. Run 49267280512 used the array insertion order by mistake, so its transfer results are discarded. In the independent half the sixteen-layer centers have labels $0,9,18$. The following maximum component differences of the positions on the chosen material grid illustrate the mismatch.

| Label | Thirteen-layer intercept gap | Sixteen-layer gap | Maximum component change |
|---|---:|---:|---:|
| 0 | .8964881 | .8964517 | .053562 |
| 9 | .5146837 | .5336862 | .045616 |
| 18 | 0 | 0 | .044993 |

[Corrected source](https://github.com/Rogerhu12/math-research-public/blob/21b69990c51e5c8997313f2427fad32a0507c5b1/topics/visible-flex-new-mechanism/scripts/r940_the_same_material_quarter_nodes_at_the_sixteen_level_endpoints_from_the_thirteen_level_history.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/21b69990c51e5c8997313f2427fad32a0507c5b1/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49267567980](https://github.com/Rogerhu12/math-research-public/actions/runs/49267567980). The common physical evaluator is pinned at 7d10aa45a61f4cafab77267db5e03f5d0b8532a3, with the actual five-position parameters at 2aa86456a8550fcd16de4db25cee884a2bc29048. The workflow pins all four input files and checks their digests. Output archive 16741133041 SHA-256 c1c6bd21d61b165aabc6e340fa597a9336939934db301a11ae7e021a3ff742a8, transfer.json SHA-256 416258a07b3c16a683d9fb83995014b2cb74580dc9052f49fd2db94e59b25747.

Here a diagnostic target is the arithmetic mean of the five exact center first forms. This choice alone already misses one ppm on the original endpoint maps, with peaks 1.43424, 1.44538 and 1.24757 ppm. Those peaks do not apply to the comparison established by strict joint feasibility. We test three initializations of a physical quartic with five cardinal times per gap. All have the true sixteen-layer endpoint fields. The middle three nodes are as follows.

- Mode 0 takes the corresponding old positions plus the linear interpolation of both endpoint discrepancies.
- Mode 1 takes mode 0 and retunes the full waist curve. It uses the equal-speed quartic at the arithmetic mean of the two actual angular speeds, restoring the small endpoint speed differences linearly. A composite Hermite integration gives the centered primitive on the sampled angular grid. The position change is extended with $1-10v^3+15v^4-6v^5$.
- Mode 2 uses the straight endpoint interpolation with that same retuning. This also keeps the vertical transverse velocity interpolated between the actual endpoint values.

At 256 angular divisions, the specified radial knots and 33 check times per gap we obtain the following samples. Focus denotes $.298654$ times the larger principal curvature magnitude.

| Gap | Mode | Whole peak ppm | Waist peak ppm | RMS ppm | Focus |
|---|---:|---:|---:|---:|---:|
| 0 to 9 | 0 | 54051.36 | 34075.135 | 7680.36 | 1.862980 |
| 0 to 9 | 1 | 141277.10 | 44.958 | 18535.13 | 2.993487 |
| 0 to 9 | 2 | 104778.19 | 1.444 | 18457.92 | 0.996054 |
| 9 to 18 | 0 | 58020.64 | 49548.329 | 7236.77 | 2.091356 |
| 9 to 18 | 1 | 139533.32 | 40.830 | 24816.78 | 2.087340 |
| 9 to 18 | 2 | 159798.11 | 1.444 | 27796.09 | 0.995328 |

Transferring the old positions directly gives a lower strain peak but violates the tube in this test. Starting from the straight endpoint chord with the retuned waist lowers the focal cost. It leaves substantial strains on the disks.

## Interior pressure starting from mode 2

[Source](https://github.com/Rogerhu12/math-research-public/blob/c2d9cf898bc35f952a16224e02ee8092e8f12fca/topics/visible-flex-new-mechanism/scripts/r940_prescribed_sixteen_level_angular_changes_and_the_full_interior_pressure_on_two_gaps.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/c2d9cf898bc35f952a16224e02ee8092e8f12fca/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49267756491](https://github.com/Rogerhu12/math-research-public/actions/runs/49267756491). The input reconstructions and diagnostic target are unchanged. Three independent physical spline controls per gap, with 28 angular spans and eleven additional radial knots, are constrained to have zero value and zero first transverse derivative on the entire waist. The polar corrections retain the prescribed parity. The nonlinear fit alternates regularized linearizations at seven internal times with a separate grid check at 17 times. Each gap uses 16 iterations. The focus penalty is activated at sites above .992.

Archive 16741278420 SHA-256 de18b5defb6488f7e36e20a5e7843624e8c772e2ef2870b420c94811665080b1, transfer.npz SHA-256 d30369c21c1a1bdbd7b287e44a4b5eeef6f3282784713f9d1aa19e4779e5f432. On the independent grid of 232 angular divisions, the union of the true sixteen-layer radial knots with the fit knots and 33 times per gap, the sampled values were

| Gap | Initial ppm | Final ppm | RMS ppm | Waist ppm | Focus |
|---|---:|---:|---:|---:|---:|
| 0 to 9 | 104784.69 | 12533.95 | 1916.33 | 1.4478 | 1.098142 |
| 9 to 18 | 159749.36 | 8479.60 | 2484.82 | 1.4478 | 1.485371 |

The sampled interior errors decreased but both focal costs cross one. The finer inspection gave a higher peak on the second gap than the step-selection grid, which had reported 1.13554. There is no full-domain assertion from this fit. In particular this diagnostic mean, the straight speed corrections at the waist and the sampled integration should be distinguished from the strict common comparison and exact waist construction.

## Two fixed-center midpoint fits

Freeze all five actual maps and fit one independent midpoint for each gap. This uses the same arithmetic-mean diagnostic. The initial positions use the endpoint chord plus the waist correction, with the two endpoint speed discrepancies multiplied by the **squares** of their respective linear weights. The reference speed is still the mean of just the two endpoint speeds. Each update adds three layers sequentially with 24, 40 and 64 angular spans. Trial steps use a sampled Gram linearization and an active-set penalty on principal curvatures. In the trace job the entire equatorial position and transverse derivative of every change are zero. In the intercept job only the two intercepts are fixed.

[Source](https://github.com/Rogerhu12/math-research-public/blob/d54831630282aa63934f34cb99a49e673a8fbc66/topics/visible-flex-new-mechanism/scripts/r940_real_midpoint_fits_at_the_two_prescribed_waist_changes_with_the_original_five_centers_held_fixed.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/d54831630282aa63934f34cb99a49e673a8fbc66/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49269572544](https://github.com/Rogerhu12/math-research-public/actions/runs/49269572544). The two jobs use the same four geometry inputs as above. The common last check uses all the true sixteen-layer radial knots and 317 angular divisions. It gives

| Boundary held | Gap | Peak ppm | RMS ppm | Waist ppm | Focus |
|---|---|---:|---:|---:|---:|
| trace | 0 to 9 | 11312.38 | 1300.17 | 1.017 | 1.23289 |
| trace | 9 to 18 | 8615.67 | 2213.95 | 1.087 | 1.18085 |
| intercepts | 0 to 9 | 7167.89 | 894.46 | 2012.209 | 1.26809 |
| intercepts | 9 to 18 | 2476.06 | 416.78 | 883.256 | 1.28102 |

- [rolling_disk (trace)](https://github.com/Rogerhu12/math-research-public/actions/runs/49269572544/job/151584047124), archive 16742481444 SHA-256 62d8746f2bb0af27d824f2b2c0f7488e8b1d2ab3fedce5d0231f242087be48ee, transfer.npz SHA-256 80cb50bfa0da4bb12922c047c2e1c40e3a5b62f29cecd887b448ba9106441f77.
- [rolling_disk (intercepts)](https://github.com/Rogerhu12/math-research-public/actions/runs/49269572544/job/151584046338), archive 16742662390 SHA-256 4bc1574f7c4a6f4c5ca63765a3235223d93a0caab27433ce0fcaa35ad18e59ae, transfer.npz SHA-256 6977e38357c41bbd7f1132ce5d5525c70b3f2584c4c280845556e18176d2cb2f.

These fits fail at a single intermediate position in each gap. With the intercepts alone constrained, the first gap's worst sampled curvature occurs at $v=.0087$, longitude $.019821$, and the second's at $v=.0117$, longitude $.044597$. Neither result provides a lower bound against other fits.

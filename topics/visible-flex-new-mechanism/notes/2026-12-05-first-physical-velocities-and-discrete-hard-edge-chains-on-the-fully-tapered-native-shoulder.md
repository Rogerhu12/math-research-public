# A released cap passes the sampled turning chains, while the first physical free-annulus velocity still gives large strain

The four moving shoulders use the same repaired initial metric and material labels. They have spectral factor $(1,2,3,4,3,2,1)$. The upper spherical caps have fixed material radius $S=1.10$ and cut $.83$. The new eleven-parameter cap schedule is defined by run 47568801944. The shoulder-only maximum relative metric error on its independent layout is below $.578$ ppm at four times.

## Actual chain tests

There were 5,760 admissible marked chains on one layout and 11,520 on the other for each cap schedule. Initial data are physical positions on the repaired sphere. The last shoulder and first cap chords lie entirely within known terminal hardware. The chains use 12, 18 or 24 requested interior edges and five angular increments. The previous and new cap schedules were tested on identical initial chains. The table reports the maximum signed excess of projected endpoint displacement over the finite-turn upper bound. A positive value is a numerical violation.

| Cap pose and layout | $t=1/4$ | $t=1/2$ | $t=3/4$ | $t=1$ |
|---|---:|---:|---:|---:|
| Previous, first layout | −.07279 | −.05789 | −.01305 | +.04594 |
| Previous, second layout | −.06649 | −.05348 | −.01047 | +.04298 |
| New, first layout | −.05218 | −.05333 | −.02812 | −.00719 |
| New, second layout | −.05126 | −.05038 | −.04197 | −.00910 |

These finite calculations use sampled point coordinates with numerical padding. An exclusion certificate for an actual endpoint pair would also require directed bounds on its original and terminal positions. The result supplies a specific new cap pose for a physical bridge. The chain test on its own supplies no bridge.

Run 47571660007/J145835656245 took 7.730 seconds and saved the maximizing chain at each time and for each angular increment and size in artifact 15954696872, 32,168 bytes, SHA-256 `0014b7dc467afdbe57bdc1143f25f66af5f3a84fa63583e68d2e9efd3bc9992d`. Its predecessor 47571484145 stopped before completing any chains because a command-line field name replaced its metric factor. [Turning bound](../results/R939-discrete-turns-propagate-the-directions-of-two-hard-chords-through-an-arbitrary-material-chain-at-finite-metric-tolerance.md) · [Calculation](../scripts/r939_propagate_two_known_chord_directions_through_both_sampled_material_layouts_of_the_tapered_shoulder_spindle.py)

## A first genuine deformation of the free annulus

A nonzero waist shape-amplitude parameter drives the lower shoulder. Four new shoulder fields at $t=1/8192,2/8192,1/64,1/32$ give an extrapolated initial velocity and two actual finite configurations. The cap has eleven independent velocity parameters. Quintic splines in all three Cartesian coordinates change the open bridge, with a lower reflected extension $6D(-x)-8D(-2x)+3D(-3x)$ and the true upper cap in its collar. For each trial space the Cartesian coefficients were eliminated before fitting the cap velocity against the normalized strain, including curvature-active terms. In the table the selected cap is compared with the scheduled new hardware velocity in the same space.

| Radial and angular counts | Selected RMS strain, work / held | Scheduled RMS strain, work / held | Selected peak strain, work / held |
|---|---:|---:|---:|
| 10 × 20 | .2190 / .3409 | .3856 / .4884 | 2.007 / 7.011 |
| 18 × 32 | .1825 / .3155 | .3546 / .4720 | 1.511 / 6.985 |
| 28 × 48 | .2879 / 569.2 | .3528 / 561.1 | 1.767 / 4670.3 |

The best of these RMS fits at 18 × 32 still has relative Gram spectrum $[.96865,1.13767]$ and principal curvatures $[-13.927,7.363]$ on the held finite configuration at $t=1/64$. At $t=1/32$ the corresponding spectrum spans $[.94557,1.36146]$ and the curvature ranges from $-11.394$ to $14.236$. Increasing the number of radial coefficients on the same work grid produced a severely ill-conditioned 28 × 48 reconstruction. This trial space and fit fail the stated strain and curvature conditions. These figures do not exclude other infinitesimal motions of the closed surface.

The physical strain operator agreed with its direct directional evaluation within $1.4\times10^{-15}$. Simple principal-curvature directional finite differences agreed to relative error below $3.5\times10^{-8}$. Run 47571445517/J145835001978 took 28.684 scientific seconds. Artifact 15954113850 contains all three coefficient fields and twelve finite Cartesian two-jets (17,405,583 bytes, SHA-256 `8fdda1f88db8841ac7aacaf9536398493b051e3b50865aad9129cc5fa2d8d693`). [Physical velocity and finite reconstruction](../scripts/r939_eliminate_the_free_cartesian_velocity_of_the_whole_repaired_annulus_before_choosing_each_true_polar_disk_velocity_and_taking_a_finite_step.py)

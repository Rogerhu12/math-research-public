# Measured whole-sphere twofold and threefold constrained reconstructions

All numbers below describe sampled runtime evaluations. Each reconstruction has its own metric and spatial coordinates. The material movie, thickness, and the requested original tolerance remain open.

## Threefold sector curve and two pole disks

In a fundamental sector the angular Gauss–Weingarten equations reconstruct a unit tangent from the prescribed meridian radius, hoop curvature, and mixed curvature. A single positive scale multiplies the frame connection and sets the inner product between the tangents at the two mirror lines to one half. The azimuth is fixed by a single frame rotation. One transverse displacement sets the endpoint on the second mirror; one axial primitive has derivative equal to the appropriately scaled axial meridian velocity. The implementation propagates zeroth, first, and second derivatives of this same construction, including both implicit radial derivatives of the angular closure scalar. It computes physical curvature by the generalized eigenvalues of the second fundamental form of the resulting actual position.

The early quintic position splice at the poles had actual whole Gram defect 11.3487 and curvature 11953.5. On the new construction the information for both caps enters before integrating any angular frame. The north uses a round radius-one cap and the south a Euclidean planar disk. The two positive-width cores have meridian width .13. The transition ends at meridian distance .86 in the north and .88 in the south. The clamped polynomial is 126t^5−420t^6+540t^7−315t^8+70t^9. No world-space position blend is applied afterwards. The exploratory degree-five fit used five nonzero modes, twelve base angles per 60-degree sector, twenty-three requested radial knots plus the explicit interior transition knots in the source, and twenty-eight actual updates. The final audit used 610 meridian samples plus the witness and cap checks, thirty-two angles per sector, and four Runge–Kutta substeps per angular cell.

| Actual observation | Value |
| --- | ---: |
| Normalized whole Gram defect | .1064949816 |
| Absolute Cartesian principal curvature | 3.43572849 |
| Sampled diameter | 3.98689856 |
| Curvature times sampled diameter | 13.69790098 |
| Material-mark distance | .75377394 |
| Mark divided by sampled diameter | .18906273 |
| Minimum material area ratio | .94967986 |
| Largest sampled angular-closure error | 9.89e−14 |
| North / south core Gram error | 8.01e−13 / 8.00e−13 |

The two core curvatures are 1 and 0 analytically. An artificial square-root floor in the diagnostic returns 1e−8 on the flat core. The common metric is selected during this fit, and no frozen-metric convergence was established.

## Twofold physical mean curvature and a new intrinsic metric

The authenticated R1377 archive from run 47752715523, artifact 16030906875, has SHA256 01c470f825dd43a9bd8afaa94fc602c2ca8495553efcb56c80a16d92f15ac12a. The body packet is d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1, and the material packet is 03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e. The original point ABI supplies the actual spatial and material six-jets. Newton iteration inverts both material coordinates. Its final maximum coordinate residual was 1.65e−13 on 399 latitudes times 65 first-quadrant angles. In computing the physical mean curvature the shape operator is formed from the actual first and second fundamental forms. The open polar disk is appended using its physical developable roll, which is exactly flat inside radius .017. The signed mean curvature at the attached circle agreed to 5.6e−17.

For a half-sphere native material point X(v,q), write L=|X_q|, T=X_q/L and average over angle. The new radius is the average of L, and the square of meridian speed A is the L-weighted mean of E−F²/G. The arclength angle is the integral of L/R in q, held fixed when recomputing physical Gram. With radial derivatives taken in v, integration by parts yields R'' equal to the average of (|X_vq|²−L_v²)/L−T_q·X_vv. This uses only genuine second jets. Integration by parts has vanishing boundary terms on each pair of actual mirror lines. Their sampled absolute maximum was 6.92e−13.

| Input or observation | Archived radial metric | Angular arclength design |
| --- | ---: | ---: |
| Normalized Gram defect of original physical surface | .00382056 | .01598424 |
| K at v=.025 | +10.49206569 | −2.77920847 |
| Full Gauss maximum after two-pole Codazzi projection at J=24 | 15.92691 | 7.55587 |
| Same area-weighted RMS | 1.65703 | .58538 |
| Projected waist R times mean n | −1.00401467 | −1.00139593 |
| Half-sphere integral of r p times the mean of m²−l_perp n_perp | −.00216907 | −.00192712 |

The new metric had sampled K between −3.09040 and 3.31916 and largest absolute radius derivative 1.00000946. A radial metric restricted to radius speed at most one would miss this input. The original waist has axis radii 1.11260912664531 and .59420442193033. Independent one- and two-ended shape developments are still needed after changing the second form.

A second new design uses a constrained degree-five radial spline, a flat measured waist jet, and a genuine flat disk at each pole. The finite waist design retained eighteen nonzero modes (frequency 36), with eight nonzero modes plus the mean active in the angular fit. A twenty-three-control radial basis was used to fit full Gauss rows on 216 base radial samples and forty-four base angular samples per quadrant for seventeen updates. Each retained harmonic used two frequency-dependent test functions to pay the planar waist and the flat-pole return. These are constraints on the measured finite problem. This design only fixed the retained waist frequencies. It does not preserve the original analytic waist in full.

The final Gauss maximum was 4.08210 and area-weighted RMS .48595. The half-sphere Gauss moment was .00054573, R times mean waist curvature was −1, and sampled prescribed curvature was 4.66584. True Cartesian positions were developed from the waist and from the polar disk, with a common axial translation of 1.04905858 and one C² symmetric overlap spanning proper s=.08 through 1.15. At 440 meridian intervals and 144 angles the resulting closed position had full normalized Gram .10653773, actual curvature 4.68025893, diameter 2.57561722, curvature times diameter 12.05456, and an orbit witness .51844455 or .20128944 of that sampled diameter. The actual minimum area ratio was .95224308 and the open polar disk had Gram error 1.22e−13. This receiver has a useful finite material ratio; its curvature and metric errors fail the requested bounds. The strict certified geometry of the input does not transfer through the new development.

## Source recovery status

The original implementation's ten main sources, `whole_quintic.py`, and three C3 auxiliary modules have now been read back from the persistent workspace and retained as individual Git blobs. Publication of that complete source closure is still pending. The original C3 `D3direct6Word` and its runtime sampling indices have not yet been recovered after the two host/V8 resets. The old execution values above are retained as actual historical observations and have not been reproduced from a replacement word. A new control word, if used, will define a separate input. The new full-waist successor and its independent two-ended development are also retained separately; they are not substitutes for the missing original C3 word.

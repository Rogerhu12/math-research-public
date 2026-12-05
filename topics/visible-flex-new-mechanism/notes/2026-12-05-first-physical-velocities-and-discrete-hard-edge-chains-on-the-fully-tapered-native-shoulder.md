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

## Finite physical adjustments on six surfaces

The two early surfaces were restored from saved 18 × 32 fields. The four later surfaces use the fitted cap and their own saved lower shoulder. A second fit changed all three coordinates in a new 12 × 24 space and recomputed the actual Gram matrix, both principal curvatures, and the two ordered rolling-ball penetrations. A closed-form nearest orthonormal tangent frame gave the gradient target. Relative to the initial connection, the covariant Hessian target retained the current physical normal with its principal curvatures clipped inside the target interval. Both source and target move in the contact derivatives. Free coefficients have zero radial jets through order two at both rims.

| Time | Accepted steps | Full second-layout relative Gram range | Principal curvature range | Negative / positive penetration |
|---:|---:|---:|---:|---:|
| 0.015625 | 7 | 0.9672 … 1.1018 | -14.374 … 6.246 | 0.00455 / 0.00219 |
| 0.03125 | 7 | 0.9192 … 1.3062 | -11.254 … 12.841 | 0.02084 / 0.01628 |
| 0.25 | 7 | 0.5725 … 1.7523 | -105.168 … 63.137 | 0.07655 / 0.03852 |
| 0.5 | 7 | 0.3929 … 1.4693 | -131.067 … 107.986 | 0.04766 / 0.02607 |
| 0.75 | 7 | 0.2791 … 1.6323 | -130.485 … 135.318 | 0.05791 / 0.03571 |
| 1 | 4 | 0.2295 … 1.6757 | -126.383 … 149.992 | 0.14349 / 0.08640 |

At the final time the largest measured negative-ball penetration joins $(.88268,5.19322)$ to $(.14074,5.65137)$ in material coordinates. The associated positive-ball pair is $(.173,3.32790)$ to $(.23752,3.32790)$. These occupied interior material locations supply concrete inputs for subsequent position and normal constraints. The full early held-layout maximum Gram eigenvalue at $1/64$ decreased from $1.13766$ to $1.10178$, while its curvature still violated the required bound. Each full layout includes points outside the two subsets used for fitting.

Run 47572352212/J145837829058 took 28.091 scientific seconds. Artifact 15954603369 contains six new coefficient fields and twelve complete physical two-jets (17,931,429 bytes, SHA-256 `bf699b433c79d854445e5fd423d6d6388869fe394bd0dc4ede47bfd8ce354dfe`). The previous trigger 47572164276 stopped at a missing transitive disk import, before any finite fit. [Finite physical fit](../scripts/r939_fit_the_actual_free_cartesian_annulus_to_the_tapered_full_shoulder_and_spinning_cap_by_a_covariant_second_derivative_projection.py)

## Closing every material meridian with a three-component direction change

For each fixed angular material label, let $v(x)>0$ be a proposed material speed and $q(x)$ a smooth vector matching the two hard endpoint unit tangents and their first derivatives. A scalar $B(x)$ is positive in the interior and has a double zero at each endpoint. For a constant three-vector $c$, use unit tangent $T=(q+Bc)/|q+Bc|$. Given the hard endpoint displacement $D$, the regularized potential
\[
 \int v(x)\frac{|q(x)+B(x)c|-|q(x)|}{B(x)}\,dx-D\cdot c
\]
is convex. Its integrand extends across the two endpoints by a limit when $q$ is nonzero there. When $|D|<\int v$, this potential is coercive. Indeed its quotient by $|c|$ has lower limit at least $\int v-|D|$ by dominated convergence along every convergent subsequence of unit directions. At a minimizer for which $q+Bc$ stays nonzero, the equation is $\int vT=D$. Its Jacobian is $\int vB(I-TT^\top)/|q+Bc|$, positive definite unless the directions are collinear almost everywhere. This conclusion gives a regular local family of roots when all inputs are smooth in their remaining parameters and the regularity hypotheses hold uniformly. Neither coercivity alone nor a positive grid test proves the required continuum nonvanishing.

Three different direction proposals at four actual cap times, each at 256 angular material labels, closed all three discrete displacement components to at most $8.27\times10^{-13}$. The smallest quadrature Hessian eigenvalue was above $.0296$. The smallest sampled normalization denominator was only $.00172$. The fixed-speed input used a single quintic interpolation of the true held initial field. The true cap and lower donor six-jets were replayed before the experiment, with absolute component differences below $3.2\times10^{-15}$ at time zero. Each meridian was integrated and represented by a common Cartesian quintic mesh with periodic angular interpolation. A compact correction of only the Fourier remainder, using the true hard continuations at both boundaries, preserves the original hard open sheets.

At time $1/4$ with negative added transverse component, the full second layout gave a maximum radial relative Gram error $.00039349$, full spectrum $[.09382,2.1367]$ and curvature $[-104.8,92.87]$. At terminal time the zero-bulge branch gave radial error $.00086942$ and full spectrum $[.00160,2.6464]$. The numerical three-vector length moments are solved, but the other two metric components and the physical bend remain too large. The interpolated speed agreed with its source at its own held sites to $9.3\times10^{-13}$; the other actual layout is checked separately in the receipt.

Run 47573200639/J145840528648 took 33.346 scientific seconds. Artifact 15955052109 contains twelve complete meridian polynomials and 24 physical two-jets (103,826,022 bytes, SHA-256 `4a6e577e4fb612cc427f87f2b0d837f96a7b673d1440b0c2eb43ca049d5d9845`). [Finite three-component closures and actual coordinates](../scripts/r939_close_the_full_cartesian_meridians_at_both_real_tapered_rims_by_one_convex_tangent_translation_and_recover_all_six_material_derivatives.py)

## Positive longitudinal speed and the independent physical metric

Run 47573894632, job 145842721721, constructed four transverse choices at each of the same four actual cap poses. All sixteen use the complete stored tapered shoulder and the spinning disk on their original material circles. For each angular label, the physical curve is $A+\xi D+U(\xi)$, with $U\perp e$. Its component along $e$ has the constant positive derivative $e\cdot D$. The two true end velocities and accelerations determine the end values and first derivatives of the transverse velocity by the chain rule. The constant part of that velocity closes the two ends. A zero-integral oscillatory transverse velocity gives a scalar parameter that closes total arclength. Inverting cumulative arclength defines the radial material coordinate. The terminal frame had minimum observed axial cosine 0.79160 over the chord direction and the two unit end tangents, with axial advance at least 0.50671. Positive speed on each meridian leaves embeddedness across distinct meridians to be verified.

The original reconstruction combined two prior physical layouts. At equal radial coordinates their interpolated radial derivatives disagreed by up to 2.6454172 across the three retained jets. A new 41-by-109 layout augmented with donor bands, 94 radial stations total, evaluated the repaired initial position and all material derivatives directly. Comparing those six true fields with interpolation gave component maxima 0.0001028, 0.0184793, 0.0051119, 9.3122463, 0.8490376, 0.3535035 in the order X, Xx, Xu, Xxx, Xxu, Xuu. The following are actual spectral and ordered-ball results on the new layout for the candidate selected on the previous two layouts.

| Time | Relative squared stretches | Signed principal curvatures | Maximum radial coefficient error | Negative / positive ball penetration |
| --- | --- | --- | --- | --- |
| 0.25 | 0.6464095 to 5.0378633 | -16.9619195 to 4.6202513 | 5.5785e-3 | 0.2198147 / 0.0056966 |
| 0.5 | 0.5546609 to 4.3693552 | -23.5599573 to 6.8703350 | 5.5780e-3 | 0.2928829 / 0.0386845 |
| 0.75 | 0.5349921 to 3.6106352 | -40.9680500 to 7.4116087 | 5.5807e-3 | 0.2942289 / 0.0451295 |
| 1 | 0.4826149 to 2.6860963 | -58.7190293 to 11.7013358 | 5.5770e-3 | 0.2951072 / 0.1490417 |

The lengths and inverse-length solves closed on the working quadrature to approximately 1e-14. The separate physical reference evaluation puts the radial coefficient error around 0.00558. The measured transverse stretch, principal curvatures and explicit ball contacts violate the target on each selected bridge. This experiment does not constrain other transverse functions. It supplies an independent initial field for subsequent spatial and material solves. The independent initial member was `new-independent-initial-physical-field.npz`, 1367383 bytes, SHA-256 `bdcf0b823e9d77a9d0a6ee33b07314900710a0b64840271b24f6e1457f83f876`. The full archive was 15955048707, 87100498 bytes, SHA-256 `7adbf36c7c34519468d6eb80eb8f2f2aa165b222932c7a7b5a2d7660331ea25b`. [Complete physical graph calculation](../scripts/r939_preserve_positive_speed_on_every_full_tapered_meridian_by_a_transverse_graph_with_exact_two_end_jets_and_one_scalar_physical_length_root.py)

## Transport of the complete initial positions by both actual rim frames

Run 47574358006, job 145844194646, constructed seven radial frame and centering choices at each of the four times. A periodic quaternion lift represented each target-to-source rim rotation. The normalized interpolation acted on every initial position in the annulus. Additional radial first and second derivatives at each edge restored its prescribed material jets. The interpolation parameters were selected on two prior layouts and the complete result was evaluated separately on the direct 94-by-109 layout. The following rows refer to that third physical layout.

| Time | Relative squared stretches | Signed principal curvatures | Negative / positive ball penetration |
| --- | --- | --- | --- |
| 0.25 | 0.423663 to 1.426224 | -6.866283 to 7.163522 | 0.040197 / 0.022269 |
| 0.5 | 0.312321 to 1.357540 | -16.018829 to 10.819707 | 0.127179 / 0.051351 |
| 0.75 | 0.206617 to 1.366362 | -21.016639 to 12.689276 | 0.181048 / 0.063816 |
| 1 | 0.106592 to 1.614415 | -22.648679 to 13.201718 | 0.260486 / 0.137668 |

The earliest of the four states already exceeds the curvature ceiling on the independent layout and contains explicit contacts inside both ordered rolling balls. At terminal time the minimum squared stretch is 0.106592. All twelve selected spatial fields, including their two derivatives in each material coordinate, are in artifact 15955871509 (17648084 bytes, SHA-256 `60c7b5412038698eca8d2ac2ce516da6079b346698eb000fe6736fc834bf2a02`). They supply the boundary-value solver with actual interior geometries and contact locations. The 28-case calculation took 14.253 seconds. [Two-rim frame transport and exact boundary correction](../scripts/r939_transport_the_entire_true_spindle_by_a_nonzero_quaternion_blend_of_both_actual_rim_frames_and_correct_its_cartesian_boundary_jets.py)

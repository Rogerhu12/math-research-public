# The actual normal coordinates of two helicoidal caps lower the spindle metric, bending and ball defects on five observed layouts

The selected amplitudes in this experiment and its [parent](R939-two-spatially-varying-helicoidal-cap-frames-improve-the-five-measured-spindle-metric-and-curvature-peaks.md) use the same frozen induced metric of the initial sphere. Run 47562719643 restored the five selected parents and computed new spatial changes in the true normal coordinates of their complete cap donors. No cap was changed in this run.

## Normal coordinates and full material metric

For each end, use the frame of its initial, zero-pitch donor. Write \(a\) for the axial coordinate of a physical point and \(R\) for its cylindrical radius about the donor axis. The meridian at latitude \(x\) has axial coordinate \(Z(x)\), radial coordinate \(Sh\cos x\), and \(Z'=SD(x)\), where \(D=(1-h^2\sin^2x)^{1/2}\). Its normal foot solves
\[
 (a-Z)D-(R-Sh\cos x)h\sin x=0 .
\]
Differentiating this scalar equation twice in both actual material variables, and reading the physical azimuth, gives the common material foot map \(\phi\) on the donor. With \(d=\langle X_0-H_0(\phi),N_0(\phi)\rangle\), the new trial is \(Y_t=H_t(\phi)+dN_t(\phi)\) before applying its transition to the saved world.

Let \(P_t=d(H_t\circ\phi)\) and \(Q_t=d(N_t\circ\phi)\). Denote by \(I\) the first fundamental form. On the strip,
\[
 I(Y_t)-I(X_0)=d\,[P_t^TQ_t+Q_t^TP_t-P_0^TQ_0-Q_0^TP_0]
          +d^2[Q_t^TQ_t-Q_0^TQ_0].
\]
The \(dd\otimes dd\) terms agree and the terms involving \(P_t^TN_t\) and \(Q_t^TN_t\) vanish. This identifies the actual metric error with signed distance from the initial donor and its two curvature tensors.

| Requested strip width in the original meridian coordinate | Material sites on the five layouts and both ends | Largest absolute signed distance | Largest measured metric error of the whole unweighted strip | Largest initial two-jet reconstruction error |
| --- | ---: | ---: | ---: | ---: |
| 0.19 | 1,199 | 0.001104244 | 0.000480014 | \(4.30\,10^{-15}\) |
| 0.39 | 1,990 | 0.008224951 | 0.008406880 | \(5.28\,10^{-15}\) |

Each selected root had a single detected bracket. The smallest negative meridian derivative in units of \(S\) was 0.99165014. The six-jet calculation agreed with the displayed metric identity to \(6.63\,10^{-15}\) in the whitened tensors on those layouts. The proposed width 0.62 reached a vanishing axial metric factor of the helical donor and was discarded in full. The two regular widths supplied four independent physical directions. These measurements give a finite test of the normal-coordinate continuation.

## Five complete physical comparisons

The fit included four strip amplitudes and 54 Cartesian coefficients placed at bending, metric and ball extrema. At 5,253 active sites it imposed the finite complete upper metric matrix and affine lower matrix of the previous experiment. The matrix had 97,110 rows and 58 physical variables. It returned in 31 iterations and 3.963 solver seconds. The objective weights for the three sampled maxima were 1, 0.14 and 2.0. All eight trial amplitudes had five full geometry measurements, including the two signed center locations and both principal curvatures. Amplitude 0.095 minimized the tested merit.

| Layout | Relative metric error | Maximum absolute principal curvature | Largest opposed-center defect |
| --- | ---: | ---: | ---: |
| 0 | 0.198819414 | 1.615126592 | +0.020893779 |
| 1 | 0.198693649 | 1.631020530 | +0.019579149 |
| 2 | 0.197512505 | 1.604050675 | +0.020206671 |
| 3 | 0.196969398 | 1.612646690 | +0.020987593 |
| 4 | 0.197552263 | 1.625924573 | +0.020653007 |

The maxima fell from \(0.199162452,\ 1.653100015,\ +0.023273181\) to \(0.198819415,\ 1.631020530,\ +0.020987594\). Amplitude 0.17 gave the lower ball defect +0.020618711 and higher curvature 1.639320277. Both complete material caps already satisfy the ordered radius-0.716 inequalities against each other and themselves at every time. The sampled free-world curvature still exceeds \(1/0.716\), the positive opposed-ball result persists and the common-metric error is much larger than \(10^{-6}\). [Two-cap result](R939-the-two-complete-moving-helicoidal-caps-clear-all-ordered-normal-balls-at-radius-point-seven-one-six-during-all-four-motions.md).

[Run 47562719643](https://github.com/Rogerhu12/math-research-public/actions/runs/47562719643), job 145807477799. [Source](../scripts/r939_transport_the_actual_initial_spindle_in_signed_normal_coordinates_of_its_two_moving_helicoidal_donors_and_fit_the_complete_metric.py), Git blob `a05072c1a3fec08a7eaa89a22b2eec951ede75c2`. [Configuration](../computations/signed-normal-spindle-sleeves-and-five-full-metric-bending-and-contact-layouts-from-the-domain-frame-fit-20261205.json), SHA-256 `5d8f24bb436603bdda3a6374349b972641431d37b1c37d3c488b8c5f7248b3d9`. Trigger `7f7d0c292f19f276c7ee3c4b1cf2cd6ff74afe09`. Artifact 15950427716 has 140,503,381 bytes and SHA-256 `155a85cd63aa530d9c0b66c3788cc2058e502709c0a429f47604987260673eb9`. It contains the true projected labels and signed heights, both derivative orders, complete motion fields for both successful widths, the conic system with its return, the five selected worlds and the comparison summary. The JSON summary SHA-256 is `f65820376e673c40b074fd0a0491f5d8fb971e75f2af538f97b70800089486de`; the executable took 85.157 seconds including imports.

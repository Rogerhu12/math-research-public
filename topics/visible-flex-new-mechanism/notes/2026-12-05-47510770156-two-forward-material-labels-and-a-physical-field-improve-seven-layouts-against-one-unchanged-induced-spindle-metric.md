# Two forward material labels and a physical field improve the six working layouts against one unchanged induced spindle metric

The reference throughout is the exact first fundamental form of the middle surface in [47509175263](../results/R939-two-independent-spherical-vector-fields-improve-six-complete-spindle-layouts-and-preserve-the-initial-body-and-both-endpoint-displacements.md). On the six working layouts the maximum relative metric error decreased from .113767862 to .111707723. A seventh field, evaluated after the controls were selected, gives .111211265. The largest absolute principal curvature recorded on the seven fields is 1.366452. All seven opposed-ball tests at radius .716 have negative penetration.

Let \(X_t(s,u)\) denote the earlier physical surface, \(z=2t-1\), and take three periodic vector-valued controls \(C,f,h\) of dimensions \(3,2,2\). The new source-coordinate surface is \(Y_t=X_t+tz C\). The forward material map is \(\Phi_t=(s,u)+z f+z^2h\). The registered immersion is \(F_t=Y_t\circ\Phi_t^{-1}\). Thus its full relative spectrum can be calculated at the source points by comparing \(dY_t^\top dY_t\) with \(d\Phi_t^\top G(\Phi_t)d\Phi_t\). At \(t=1/2\) both updates vanish. Each polar disk retains its original registration. The initial spatial body is unchanged even though the initial material map may change away from the polar disks.

The maximum absolute row derivatives of each scalar spline are bounded using the cubic control differences and the exact radial cutoff derivative \(1.875/.35\). Summing the two time-block bounds before taking the Frobenius norm gives a uniform derivative bound below .019 for the selected material correction. The lifted map is the identity outside the compact band and has an inverse there and on the cylinder by the contraction estimate for its perturbation of the identity.

## Finite trials and physical checks

Each of four new linear programs had 12179 constraints. Twenty actual amplitudes were proposed. The acceptance test read the full middle surface metric at every new mapped point on each of the six working layouts, with an independent check of the physical curvature and opposed rolling balls. The three accepted amplitudes were all .07. After them the working maxima were .112860323, .112179329 and .111707723. On the fourth step a larger .14 amplitude gave a positive opposed-ball penetration of \(1.19\,10^{-6}\) on the fourth layout and was rejected. The interpolated reference in the direction model was corrected at its baseline points; the table below uses the original defining cap-and-body evaluation.

| Layout | Time slices | Maximum relative Gram error | Maximum absolute principal curvature | Maximum opposed-ball penetration at .716 |
|---|---:|---:|---:|---:|
| 1 | 17 | 0.110798312 | 1.357456929 | -9.61879e-8 |
| 2 | 17 | 0.111143131 | 1.344150962 | -3.80940e-9 |
| 3 | 25 | 0.111232081 | 1.360244247 | -4.18206e-8 |
| 4 | 33 | 0.111419163 | 1.366451663 | -7.44788e-9 |
| 5 | 17 | 0.111373722 | 1.345591063 | -5.54881e-6 |
| 6 | 18 | 0.111707722 | 1.356442666 | -1.59382e-6 |
| 7 (independent) | 18 | 0.111211265 | 1.363676939 | -2.37330e-6 |

The true endpoint displacement of the added spatial field is below .000848704896 by the Euclidean norms of its control vectors and the nonnegative spline partition. The same two material poles continue to witness the registered displacement. For this complete family,
\[
D_0<7.151795023,\quad D_1>8.195375567,\quad
\delta_{\mathrm{mat}}>2.288903162,\quad \delta_E>.521790272 .
\]
The true all-time normal radius and the \(10^{-6}\) common-metric requirement remain open. Each archived physical two-jet uses the source variables \((s,u)\). The mapped material point, its Jacobian, the genuine tensor \(G\) evaluated there, and its pullback are stored separately.

## Records

Run 47510770156, job 145645276365. [Solver](../scripts/r939_move_a_true_cartesian_spindle_field_and_two_forward_labels_against_the_frozen_induced_metric_of_the_six_layout_middle_surface.py), source blob `6c8b663b715ca8692e5ccba09fb1809e77eb9739`, trigger `cfae29d141a3741f3bbf844bd102f7755d1fabf8`, configuration SHA-256 `a3d11b2d40ecbfdad5cc4c634785e74bc99cd293aad4eff759827729ef0e1dce`. Execution took 652.241750467 seconds. The 16398-byte summary has SHA-256 `a1e664e4b2d3fa0c3cf1d1ea58d25f81d2d090e91b8826bcd5c5aebaa465db8b`. Artifact 15929297345 has 431574653 bytes and SHA-256 `5956cf0642cc38c2ef1e4684ab5ae47f9309cbd55e712ae1efa67aa5a4e2c696`.

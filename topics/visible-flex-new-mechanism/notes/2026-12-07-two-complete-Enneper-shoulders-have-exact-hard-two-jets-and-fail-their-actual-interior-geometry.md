# Two complete Enneper shoulders: exact boundary two-jets do not control their interior geometry

**Status: numerical evidence; these two initial fields fail the requested geometric conditions.** No isometric completion or continuous normal-tube certificate is claimed.

## The complete new physical fields

The donor is the full scale-one Enneper disk of radius $q=23/20$. Its outward normal is
$N=(-2r\cos\theta,2r\sin\theta,1-r^2)/(1+r^2)$.
The receiver is the full flat lower disk of radius $a=1/4$ at $z=-5/2$, with outward normal $-e_z$.
Both are included in every finite whole-surface diameter and ordered point-ball comparison.

The six physical columns are
$(F,F_{s_0},F_\theta,F_{s_0s_0},F_{s_0\theta},F_{\theta\theta})$,
where $s_0=L u$ is a parameter, not an assumed arclength.
A degree-five Hermite interpolant in $u$ fixes the full position, first radial derivative, and second radial derivative at both ends. Its angular derivatives are evaluated from the same actual trigonometric field. It is not a cutoff of a bending formula.

Two new fields were evaluated, with $L=5.8$ and $L=6.2$. Each complete shoulder had 21,888 points, and each closed finite point set had 30,080 points including both hard disks.

## What the actual fields show

| Actual quantity | $L=5.8$ | $L=6.2$ |
|---|---:|---:|
| Maximum error of both complete boundary six-traces | $2.23\,10^{-16}$ | $2.23\,10^{-16}$ |
| Minimum actual Gram eigenvalue | $1.2238159\,10^{-5}$ | $9.7207253\,10^{-5}$ |
| Maximum absolute principal curvature | $17294.73895$ | $12491.38572$ |
| Relative angular Gram spectral error | $1.45373478$ | $1.47786353$ |
| Full finite diameter | $5.89699227$ | $6.12690799$ |
| Smallest distance to a point from an inward radius-$0.49$ center | $0.00171881$ | $0.00537898$ |
| Smallest distance to a point from an outward radius-$0.49$ center | $0.00398599$ | $0.00632244$ |
| Minimum actual material-meridian length | $3.28255757$ | $3.51836235$ |
| Maximum actual material-meridian length | $6.09149666$ | $6.29663873$ |

The high curvature, diameters, and large normal-ball intrusions are failures of these actual fields. The ball comparisons include both ordered signs and all three pieces; the worst inward pair connects the shoulder to the hard donor. Exact hard two-jets alone give no control over these interior defects.

The angular-mean metric is not frozen. In particular, the parameter values 5.8 and 6.2 are not the lengths of that metric or of every actual meridian. A later scalar radial metric derived by modifying an angular mean is a different input and must be reported separately.

The next physical solve starts from the retained complete $L=6.2$ field and a different initializer made from actual signed circular turns and straight meridian segments. It adjusts physical XYZ tensor coefficients while preserving both entire boundary two-jets. No original seed computation is repeated.

## Reproduction and retained evidence

- Source: `scripts/r940_construct_complete_actual_enneper_to_lower_pole_shoulders_with_both_full_boundary_two_jets_and_check_the_entire_geometric_seed.py`
- Source commit/blob: `f4b082c5b320c09c640473b7b7869357adf7ac07` / `cecce1160dbd8f964987070045c95607b7bf8c5a`.
- Source SHA-256: `4e9d93cc82f403ab90975279a8facde9f0ba3c647456bc82b688b1c982ced9e9`.
- Configuration: `computations/20261207-large-enneper-to-lower-pole-two-actual-whole-shoulder-seeds.json`
- Unique trigger: `5deed0aeee97e700f8dc8afc9f90f8f475932e32`.
- Original run/job: **47742882742 / 146377929753**, first attempt, success. The two new computations took 0.777525787 seconds; import-inclusive receipt 1,233,014,602 ns.
- Artifact: **16025724217**, 4,344,597 bytes; SHA-256 `a44c70c5296cf975a49dc110b168df71e66a52fbc26ea3c628993badf4b54007`.
- The artifact retains both complete six-jet arrays, actual Grams, normals, principal curvatures, hard donor and receiver arrays, and the full diagnostics. Its regenerable arrays are not committed to the repository.
- Machine summary: `computations/20261207-large-enneper-two-complete-shoulder-seeds-summary.json`.

The reusable tensor module is `scripts/r940_cartesian_tensor_two_jets_and_the_exact_angle_gram_adjoint_of_a_complete_periodic_shoulder.py`, blob `9e91009af970367a7765d3eb4c374f6eef01d11a`. It represents actual XYZ corrections with zero full boundary two-jets and includes the angular-mean projection in the Gram adjoint. Publishing the module alone does not establish convergence of any nonlinear solve.

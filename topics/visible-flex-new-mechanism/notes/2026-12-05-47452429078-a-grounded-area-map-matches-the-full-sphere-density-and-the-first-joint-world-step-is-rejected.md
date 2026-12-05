# A grounded area map matches the full sphere density and the first joint world step is rejected

Official run **47452429078**, job **145457336930**, attempt 1 succeeded on commit `a2431bfa53d63d542b0da160b147b163a7804b7d`. On the fixed analytic bent-sphere family the new two-coordinate change gives the same area form at every material point and every time, and preserves the original registered polar neighborhoods. The maximum relative metric error on the two independent layouts is $.45005/.45009$. The first new direction moved actual Cartesian positions, both material coordinates and one shared candidate metric. Its six trial amplitudes all failed to improve the working score. The stored selected family therefore has the full physical tube and two displacement bounds of its analytic parent. It is still [excluded at one part per million under every registration](../results/R938-intrinsic-ball-areas-exclude-every-registration-of-the-balanced-bent-sphere-movie-at-one-part-per-million.md).

## One common pointwise area form

Use $s\in[0,S]$, angular label $v$, cross-section radius $r(s)$ and $A$ from the [original construction and interval proof](../results/R938-a-closed-bent-sphere-preserves-two-polar-metrics-area-and-the-complete-minimizing-pole-distance-through-a-thick-large-motion.md). Extend the middle bending rate $\beta_s$ by zero across both end assemblies. Let
$$
 z(s)=\int_0^s r(1+A\beta_s)\,ds,\qquad
 Q(s)=-\int_0^s rA\beta_s\,ds,\qquad
 m=Q(S)=-A^2\Theta .
$$
Then $z(S)=C_*$ at every time and the physical area form is $(z_s+Q_s\cos v)\,ds\,dv$. Choose a positive-middle time-independent bump $\psi$ of integral one on $[0,C_*]$, compactly supported past distance $.001C_*$ from both ends, with quintic rise and fall over $.12C_*$ each. Its maximum is $1/(.878C_*)$. Write $P(w)=\int_0^w\psi$. Use the two equations
$$
 w+mP(w)\cos v=z(s)+Q(s)\cos v,\qquad
 u=v+m\psi(w)\sin v .
$$
The right first derivative in $s$ is positive away from the material poles. Both other scalar inversion derivatives equal $1+m\psi(w)\cos v>0$; even using $A<1.004$ and $\Theta\le4.4$ gives $|m|\|\psi\|_\infty<.73$. The two lifts are therefore single-valued circle/interval bijections, with smoothly matching periodic seams. Wedge the first differential with $dv$ and the second with $dw$ to get
$$
 dw\wedge du=(z_s+Q_s\cos v)\,ds\wedge dv .
$$
Take $w=C_*\sin^2(y/2)$ on a single material sphere, $0\le y\le\pi$. Its exact area density is now $(C_*/2)\sin y$ at every time. In the stationary neighborhoods of either pole the changes reduce to a time-independent radial relabeling of the same unit spherical cap. For example $1-\cos s=C_*\sin^2(y/2)$ near the starting pole. This is smooth and nonsingular in material Cartesian pole coordinates. All six derivatives elsewhere follow by twice differentiating the two monotone inverses.

## Actual changes on the common material sphere

The complete new solve used 45 coefficients for compactly supported material Hamiltonians, 144 for ambient Cartesian displacements (three coordinates, 16 real surface-centered functions, three temporal weights) and 33 for the three common metric coefficients. The initial and final times were both free. The area identity above is protected by each Hamiltonian material map, while a true ambient perturbation changes area and is separately evaluated. Both physical polar caps are protected by open cutoffs. The first generalized-eigenvalue minimax linear program was evaluated at these six nonzero amplitudes.

| Amplitude | Working metric error | Largest principal curvature | Largest signed $.68$-ball penetration | Worst relative area-density error |
|---:|---:|---:|---:|---:|
| Input | .45001030 | 1.39942347 | $-1.08\,10^{-7}$ | $6.67\,10^{-16}$ |
| 1 | .55573549 | 2.96537545 | .04179212 | .17564350 |
| .62 | .50872629 | 2.16242054 | .01911926 | .10849910 |
| .36 | .47996441 | 1.70301205 | .00741518 | .06283030 |
| .18 | .46362684 | 1.53469777 | .00099025 | .03135381 |
| .085 | .45511386 | 1.46270932 | $-2.51\,10^{-8}$ | .01479021 |
| .038 | .45103701 | 1.42758533 | $-9.40\,10^{-8}$ | .00660855 |

The preset stop took effect after the first complete rejection. All nine time slices of the selected sphere with its single comparison metric were read on both independent grids, including the original physical swing layers transformed into their actual new material coordinates. The $53\times23$ layout gave metric error $.4500494675$, minimum relative eigenvalue $.5499505325$, curvature $1.3994234682$ and largest trial-ball defect $-2.76\,10^{-9}$. The $74\times31$ layout gave $.4500809794$, $.5499190206$, $1.3994234682$ and $-4.50\,10^{-9}$. Both numerical area-density checks agreed with the analytic form within $6.67\,10^{-16}$. Compare the [old fixed-material read](2026-12-04-47449710055-two-fixed-polar-metrics-survive-the-full-sphere-motion-while-the-common-metric-error-remains-large.md): the true world stayed the same at this step, and the comparison reference changed.

## Receipt

[Equal-area transport](../scripts/r938_transport_every_signed_spine_sphere_to_the_same_pointwise_material_area_form_and_recover_all_six_jets.py), blob `e6656f4fdabf224e64779ca0d52e557aa91920b5`; [physical solve](../scripts/r938_update_both_material_labels_and_all_worlds_of_the_equal_area_bent_sphere_family_together_with_one_common_metric.py), blob `b112039bce1ffd844293b319945c0412db73b05f`; [preregistered configuration](../computations/registered-grounded-equal-area-bent-spheres-and-one-whole-family-metric-20261205.json), SHA-256 `ac95d5a47718f61c9cc034334f2c5f9ade0cc2698c99b0c544df536645d2bdaf`. The first wrapper run **47452178973** halted while constructing its first grid because the swing count was read from the wrong module. It completed zero frame assessments and zero scientific directions.

The successful computation took 9,004,648,713 ns including imports. Artifact **15902976322**, 3,302 bytes, SHA-256 `c3ae9634027ff87981bb16ae41e6c4184c131a3ec18fdca5be66549acf2466e0`; summary SHA-256 `077f9ec560dcb50c4c5352b7c784401c8ba7edd8ef4272d0daedd3c2bbe817ed`. The summary records the measured trial outcomes; the retained coefficient array records the selected world and metric.

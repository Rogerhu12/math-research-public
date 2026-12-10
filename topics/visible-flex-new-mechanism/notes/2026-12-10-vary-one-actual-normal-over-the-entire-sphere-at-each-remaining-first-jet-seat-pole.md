# Vary one unit polar normal at each survivor

Run 48632700818, [spherical subdivision](../scripts/r940_cover_the_sphere_of_polar_normals_for_every_survivor_on_both_actual_single_seat_boundaries.py) and [settings](../computations/20261210-first-jet-unit-normal-boxes-on-the-two-measured-sets-of-surviving-poles.json). Use the two fine [first-jet lists](2026-12-10-first-jet-degree-and-energy-at-both-real-one-seat-mouths-including-the-eighteen-sheet-centered-rotation-pole.md). For each remaining $P$, keep the same 64 ball and separation sites. On each cube face normalize $Y$ to $e=Y/|Y|$. In a square of half side $h$ with center $Y_0$, the chord to $e_0$ is bounded by
$$
 \rho=\min\left(\sqrt{2}h,\frac{2\sqrt{2}h}{|Y_0|+\max(1,|Y_0|-\sqrt2 h)}\right).
$$
Indeed the normalization derivative has norm at most one there. Also $|Y-Y_0|^2=(|Y|-|Y_0|)^2+|Y||Y_0||e-e_0|^2$ and the norm difference is at most the unscaled distance. More directly, subtracting $(|Y|-|Y_0|)^2 |e-e_0|^2/4$ rather than the full squared difference gives the second bound. For any coefficient vector $a$, apply
$$
 |a\cdot(e-e_0)|\le\rho\sqrt{|a|^2-(a\cdot e_0)^2}+\rho^2|a\cdot e_0|/2 .
$$
Bound the signed sum in the [critical-point formula](../results/R940-the-conjugate-pole-value-needs-two-sheets-with-no-mirror-and-every-distance-critical-point-gives-an-affine-test-in-the-polar-normal.md) from above by including every possible positive and only forced negative term. Reject if below two, or if any ball inequality fails on the entire square. Results use floating point, with $2\cdot10^{-11}$ inflation in the projected range.

|ring|positions checked on the product grid|rejected|one passing direction found|undecided|
|--|--:|--:|--:|--:|
|original|14|10|2|2|
|centered|81|81|0|0|

The separate displaced position (−.99004,.00393,1.05) fails on both. Both near-axis fitted tips on the second ring fail. A surviving direction on the first ring is $P=(-.99,0,1.465)$, $e=(-.664202818,-.638257395,.389181339)$ with 16 crossings. Its pole degree is 6 and the two rotation/translation counts in the script are 159 and 162. Yet $d_{\min}=.04880371$ and the signed energy is −1.13012421, the maximum energy of the reported directions on which it was evaluated. Thus large winding counts do not select a valid positive lid. No restriction on signed lids is inferred. These results are for affine scaled pairs and a finite set of positions with $r=.2948$ and $D\le2.949$, without continuous error control.

SHA256 of actual-normal-boxes-0.json is ef538d12d3f5759ff1746d6403ab2fe31e061006ec2603c11e28d6023b9b86ea and of actual-normal-boxes-1.json is 7c7d398ce5ac1a5110a2a72cbeb6dae5ba04143bb7cae4ad02a6e2e431174719.

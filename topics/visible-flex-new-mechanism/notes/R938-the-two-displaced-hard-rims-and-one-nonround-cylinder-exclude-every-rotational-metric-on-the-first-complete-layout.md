# The two displaced hard rims and one nonround cylinder exclude every rotational metric on the first complete layout

**Status.** Proved, for the ring-23 lower hard rim and the entire $h=0.82$, offset $+0.22$ receiving rim, retaining the specified separating nonround cylinder. The obstruction is independent of both joining annuli and of the radial functions of the comparison metric.

Any admissible tube has radius at least $r=0.2958$ by the hard poles. Let $L$ be the meridian length in any common rotational reference between the two original material circles. If the actual induced metric has relative error at most $\varepsilon$, every cross-circle path has length at least $\sqrt{1-\varepsilon}\,L$. The closed surface has a global meridian-length coordinate for this inequality. For every constant mark phase and either circle orientation the [separating-band lower estimate](../results/R938-a-separating-nonround-cylindrical-band-controls-all-registered-cap-distances-and-both-orders-of-hard-normal-balls.md) also furnishes a pair whose distance is at least

$$
M=5904823/4194304=1.4078195095062255859375.
$$

These pairs have equal meridian labels after their common phase and orientation are chosen. Consequently $M\le \sqrt{1+\varepsilon}\,L$.

A different cross-circle path has length less than $U=1.236852900$. Its lower and upper endpoints are the true hard-rim marks 332 and 31 on the 384-part partitions. Its two middle points have oval marks 233 and 230 on the 256-part partition at the bottom and top heights. The two Euclidean hard-to-middle chords are at most 0.443183441 and 0.420709413. Both are below $2r$. The metric-distortion bound for sets of reach at least $r$ gives the two contributions $2r\arcsin(d/(2r))$; the remaining arc in the exact product cylinder contributes less than 0.267895556. All three terms in the reported $U$ were evaluated with outward bounds before decimal display. The upper arcs may leave the band.

The two inequalities force

$$
\varepsilon\ \ge\ \frac{M^2-U^2}{M^2+U^2}>0.12875326.
$$

At one part per million, the directed difference $M-\sqrt{(1+\varepsilon)/(1-\varepsilon)}\,U$ exceeds **0.17096537**. The entire cylinder can undergo any rigid motion displacing every point by at most $9248810713/274877906944$ (over 0.03364). Each exterior lower leg then loses at most this displacement, each upper chord increases by at most it, and the middle intrinsic distance is unchanged. The same one-ppm exclusion holds with the two hard rims fixed. Its quantifiers do not require the outer Cartesian interpolant used in the [original physical return](R938-two-nonround-cylindrical-inserts-pay-their-central-metric-and-whole-diameter-and-expose-singular-strain-in-the-curved-joins.md).

The independent polar ball reader also covered 1,728 cells of the true polar disk, both spatial reflections, both signs and 256 angular cells of the entire axial band. Seven of the eight ordered direction/sign/reflection classes had strict complete clearance; the remaining lower bound did not settle its class. None of the eight contained a verified strict intrusion. The metric exclusion above uses only the independently certified distances.

## Official record

The first recovery saved the full distance and normal-ball record before the next new pose encountered a numerical-array serialization error. Only the completed first row is used here. [Run 47476112141, job 145535853096](https://github.com/Rogerhu12/math-research-public/actions/runs/47476112141/job/145535853096), commit `c1191ad7e7f0e6ab2c4a93ae5b10a57e047c382a`. Verified summary 13114 bytes, SHA-256 `fb510fa31ebb32dec3cbd2c721c2adae28e9aa5a8fd6b4dceb745b3c0590b22b`. Artifact 15913803589, 11582 bytes, ZIP SHA-256 `d77697b055b898ce2c0baf537b98372137839c9679a215d77706b57fdeecc9b0`. The independent [short-route reader](../scripts/r938_test_all_rotational_metrics_against_two_direct_short_hard_rim_routes_through_the_prescribed_nonround_cylinder.py) evaluates the actual hard endpoints and rational axial fractions on the analytic cylinder.

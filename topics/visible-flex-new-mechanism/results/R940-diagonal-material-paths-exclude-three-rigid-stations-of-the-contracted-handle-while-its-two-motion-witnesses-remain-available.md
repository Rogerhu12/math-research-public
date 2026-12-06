# Diagonal material paths on the eccentric handle

Consider the three closed bodies in [the diameter and motion certificate](R940-three-closed-rolling-spheres-with-a-clamped-oscillatory-opening-pass-the-whole-diameter-reach-and-both-motion-tests.md). They have the same moving handle. Fix the outside material opening and its original position. Prescribe the terminal positions on the tested upper sections by the true clockwise yaw \(2.38\), vertical change \(-.96\), and zero material phase. A single pair from the entry to the elbow mouth then forces a relative error in any common metric greater than **.02269414**. There are independent obstructions at the start and halfway point of the rounded nose. This conclusion allows arbitrary deformations of the surface away from the tested pair.

For a material path of actual initial length at most \(U\) joining two labels whose prescribed terminal Euclidean chord is at least \(d\), the simultaneous inequalities \((1-\epsilon)g\le I_0,I_1\le(1+\epsilon)g\) imply
\[
 d\le U\sqrt{(1+\epsilon)/(1-\epsilon)},\qquad
 \epsilon\ge (d^2-U^2)/(d^2+U^2).
\]
Here the paths traverse the real oscillatory entrance at constant angle and then follow piecewise linear **material angle in meridional arclength**. There are respectively three angular pieces on the flare, two in the vertical cylinder, eight on the curved elbow, two in the horizontal cylinder, and four on the nose when that part is used. On each piece the integrated speed is \(\sqrt{(1-j(s)\cos u(s))^2+p(s)^2u'(s)^2}\), with \(j=a\kappa\) on the elbow and zero otherwise. This permits simultaneous forward and angular motion on the true surface. The result holds also for the [equal-height collar changes](R940-a-compact-exchange-of-two-slope-masses-changes-the-boundary-operator-without-moving-an-opening-or-changing-the-proved-diameter-and-tube-budgets.md) whenever the same slope bound used in the entrance cost holds. For those cells the reference metric changes, but every chosen path has the same proved upper bound. The exterior shell size and its eccentricity enter neither endpoint nor path.

| Terminal material section | \(U\) upper | \(d\) lower | \(\epsilon\) lower when positive | \(d-\sqrt{(1+10^{-6})/(1-10^{-6})}U\) lower |
|---|---:|---:|---:|---:|
| Final elbow section | 5.328201344 | 5.450524099 | .0226941482 | .1223174279 |
| Beginning of the nose | 6.249642011 | 6.367788084 | .0187257957 | .1181398244 |
| Halfway around the nose meridian | 6.877724659 | 6.919565104 | .0060649677 | .0418335680 |
| Unmarked-distance witness, station \(34/52\), bearing \(72/144\) turns | 8.166038606 | 7.519649516 | — | −.646397256 |
| Marked-distance witness, station \(45/52\), bearing \(123/144\) turns | 7.430089693 | 7.289865256 | — | −.140231867 |
| Pole | 7.572763715 | 7.366406081 | — | −.206365206 |

The last three inequalities give no exclusion at their prescribed points. In particular the marked-distance certificate only requires its indicated material point of the nose together with the certified stationary exterior marks. The unmarked certificate uses its own indicated nose point. Releasing the remaining material positions of the nose is a different terminal boundary problem. The strict positive entries exclude the original rigid placement even when the intervening elbow and the whole flare are allowed to change.

The optimizing angles only select paths. Their binary64 values were subsequently interpreted as exact dyadics. The last bearing of each specified mark was replaced with the indicated rational multiple of \(2\pi\). The endpoint coordinates were enclosed independently on the true turned generators. The interval computation used 110-bit Arb, 2496 subintervals per traversed section and the directed enclosure of the two full quarter-turn primitives. The saved result includes every angular knot and every individual length upper bound. The table rounds each decimal outward again. The path does not assume that the material curve is a geodesic, and its necessary metric comparison requires no thickness hypothesis.

Run 47608486865, job 145952513007. Artifact 15970423315, 2026 bytes, SHA-256 `d32028e1245062cbc5d718a2a31456ae755bc42496eeb5e8d26f78afab957203`. Source blob `0042e5bc928ce020920f6e8c0d1be8f3495a451f`, configuration `29cec1f0452d125eb07d816a6e68f4479c7bc07a`. The previous 48-by-48 tests used different paths. No earlier path integrations were repeated.

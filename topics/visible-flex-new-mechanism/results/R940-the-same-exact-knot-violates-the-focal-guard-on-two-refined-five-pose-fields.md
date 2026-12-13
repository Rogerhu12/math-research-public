# The same exact knot violates the focal guard on two refined five-pose fields

**Proved.** On the [tenth and eleventh moving-middle fields](./R940-off-grid-tests-on-the-tenth-and-eleventh-moving-middle-positions.md), at time $9/36$, an embedding would have reach strictly below $.296889216$ and $.297592433$ respectively. This holds under arbitrary material reparametrization. The same individual point on each prescribed field violates the $.298654$ radius used in their position solve. This is an absolute radius test, separate from the relative tests with a certified initial diameter.

Use [the directed radial knot evaluation](https://github.com/Rogerhu12/math-research-public/blob/a5752ed2f5cafe576dce55b66d2a9d0e40da6e96/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a5752ed2f5cafe576dce55b66d2a9d0e40da6e96/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49058890528, archive 16656134398 SHA-256 9d9220b6e1fd60924ad775f071b985311f72b0f1ac56818b26d08088c50e2b4c, witnesses.json SHA-256 282bebe37bb41e54ef696663cfb61b15e6583b9b515539062f63cfea068c9d8b. With $q=246$, use
$$
                  v=.0123,\qquad \phi=q\pi/20160 .
$$
Here $v$ equals a knot of the common radial subdivision. Use the leftmost radial Bernstein coefficient of the following span for all spatial jets, with no division by an interval containing zero. Equivalently use the rightmost coefficient of the preceding span by the $C^2$ gluing. The analytic angular panel is 30 out of 1260 and its local variable is $1/2$. Use the physical map at label 9, without an exchange. Add the signed Cartesian spline fields at the point with the same Taylor enclosures as in the linked proof.

In the code let $s$ be the common scale and $U,W,D,H,J$ the first and regularized second fields with that scale removed. Write $a=U^2,b=U\cdot W,c=W^2$, where the squares are squared lengths. For $N=(W\times U)/\sqrt{ac-b^2}$ compute
$$
 (p,t,w)=\frac1s\left(N\cdot D,\frac{N\cdot H}{1-v},N\cdot J\right).
$$
These are the second entries relative to the scaled first form. The added tangent terms have zero normal projection. Thus the two actual signed curvatures are
$$
       m\pm\sqrt{m^2-(pw-t^2)/(ac-b^2)},\qquad
                m=\frac{pc-2tb+wa}{2(ac-b^2)} .
$$
The determinant is positive in both cases. The 184-bit enclosures imply the following open intervals, where $\kappa$ denotes the larger curvature in magnitude.

|Levels|$\kappa$|$.298654\kappa$|
|---:|---:|---:|
|10|$(3.3682597672062,3.3682597672063)$|$(1.00594425251,1.00594425252)$|
|11|$(3.3603005000013,3.3603005000014)$|$(1.00356718552,1.00356718553)$|

The other signed curvature lies between .12 and .15 in both cases. The tangent limit of the reach inequality proves the claims. At another knot of level 11, $v=.00725,\ q=108$, the corresponding ratio is between .99959096995 and .99959096996. It exceeds the internal .99945 acceptance threshold but does not violate the requested absolute radius there. Including that knot alone would therefore miss the essential focal obstruction.

At $v=.111827,\ q=1692$ the same run also gives at level 11 the larger generalized eigenvalue of $(G_9-G_{36},G_9+G_{36})$ between 1.4809528271 and 1.4809528272 in ppm. This is consistent with the stronger off-grid obstruction at $q=1689$. The two regions to correct on the physical maps are separated in both material coordinates.

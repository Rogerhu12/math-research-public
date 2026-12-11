# R1893 The two adjacent marked meridians force a seventeen percent length change on any thick filling of the polar crosses

The normal comparisons of R1889 do not suffice for a common-metric completion. On the R1885 motion with sufficiently small regularization, **any complete filling at the middle phase with reach at least one tenth of the actual initial closed diameter has a path whose length in the initial phase is more than 1.17 times its length in the middle phase.** The argument includes arbitrary registrations of the eight free faces consistent with the material joins. The obstruction uses the marked paths and the middle reach. There is no hypothesis on the shape, symmetry or curvature distribution of the free faces beyond that reach.

In particular if a single metric approximates both metrics with relative spectral error at most \(\epsilon<1\), then
\[
 \epsilon>\frac{1.17^2-1}{1.17^2+1}>.155 .
\]
A new design rule for varying the central flats is given below.

## A complete-surface estimate

If two points on a connected compact \(C^2\) surface without boundary have chord length \(d<2r\) and the reach is at least r, their intrinsic distance is at most
\[
 2r\arcsin(d/(2r)).                                        \tag{1}
\]
Here is a direct argument. Project the straight chord continuously onto the surface by its unique nearest points. This is allowed since each chord point is within \(d/2\) of the surface. Every projected point is at Euclidean distance at most d from the first endpoint: for a chord point at fraction t use \(td+\min(t,1-t)d\). If the intrinsic distance along this continuous family of endpoints ever reached \(\pi r\), a minimizing geodesic to that endpoint would have length \(\pi r\). Its curvature is bounded by \(1/r\). Project its unit tangents on the tangent at its arclength midpoint. Their contributions are bounded below by the cosine of arclength from the midpoint divided by r, giving a chord of at least \(2r\), impossible. Thus the minimizing length l to the second endpoint is below \(\pi r\). The same argument gives \(d\ge2r\sin(l/(2r))\), proving (1).

The normal product of an incomplete collection of patches does not imply this estimate for paths within those patches. The projected chord can pass through a missing region.

## Two labels on different arms

Use one of the two upper long meridians at \(q=.70\) and an adjacent short one. In the material strip coordinates take the two axial labels at arclength \(s=1.40\) **from the upper pole**, namely at arclength \(L-s=4.70\) from the respective mouths. Keep those labels when the inclination evolves to zero. Only these two phases are needed.

Write m for the horizontal length at the end of the long profile in R1885. For the limiting path let
\[
 u=(A-m)/b_l,\qquad v=\sqrt{1-u^2},\qquad \psi=\arccos u .
\]
Starting at the pole, the path first runs horizontally for m, bends down through angle \(\psi\) about the upper interior centre and then has a straight of length \(b_l\). For \(m+\psi\le s\le m+\psi+b_l\) the horizontal radius R and drop Z below the pole are
\[
 R=m+v+(s-m-\psi)u,\qquad
 Z=1-u+(s-m-\psi)v .                                       \tag{2}
\]

Initially \(m=.02\). From the endpoint bounds of R1885 one gets
\[
 .773<u<.775,\quad v>.631,\qquad .68<\psi<.69.
\]
Indeed \(2.90883<A<2.90892\) and \(3.73380<b_l<3.73381\). Formula (2) applies, giving
\(R>.02+.631+.69(.773)>1.184\) and
\(Z>.225+.69(.631)>.660\).
The adjacent label is still on the short arm's terminal flat of length \(M>1.4828\). Its radius is 1.40 and its drop zero. Thus their initial chord exceeds
\[
 \sqrt{1.184^2+1.40^2+.660^2}>1.945 .
\]

At the middle time \(q=0\) the two profiles agree and the horizontal directions are perpendicular. Here \(A=2.34-\pi/4-.0001+\sqrt2 e\) with \(0\le e\le.0001\) and \(b_l=6.10-\pi/2-.02\). Thus
\[
 .340<u<.341,\qquad v<.941,\qquad 1.22<\psi<1.23 .
\]
The radius in (2) is below \(.02+.941+.16(.341)<1.016\). The drops agree, so the middle chord is below \(\sqrt2(1.016)<1.44\).

The spatial regularization and exact endpoint corrections in R1885 converge uniformly in position at the same arclength labels. Use them sufficiently small to retain an initial chord above 1.94 and a middle chord below 1.45. The initial pole separation remains above 9.62, so for (1) it suffices to take \(r=.96\). The middle intrinsic distance is below
\[
 1.92\arcsin(1.45/1.92)<1.92(.86)=1.6512 .
\]
Carry a middle minimizing path back by the material identification. Its initial length exceeds 1.94, giving the assertion.

## A restriction on corrected central flats

For any common-metric completion retaining the initial chord above 1.94 and the same lower bound on middle reach, the middle chord has to be at least
\[
 1.92\sin(1.94/1.92)>1.624 .
\]
This follows immediately from (1) if the chord is below 1.92, and is automatic otherwise. For equal perpendicular profiles at the middle time their common radius at the specified label must therefore exceed 1.148.

For example, keep \(L=6.10\), the prescribed belt and (2) of R1885 at the middle phase, but allow its terminal flat length m to vary. The limiting profiles with \(0\le m\le.22\) still fail. Indeed
\((A-m)/(6.10-\pi/2-m)\) decreases with m and even at zero is below .344, so \(\psi>1.21\). The radius at \(s=1.40\) is bounded by
\[
 m+\int_0^{1.40-m}\cos(\min(t,1.21))\,dt .
\]
This follows by comparing the downward turning angles up to the indicated label, well before the mouth turn. The expression is nondecreasing in m and at .22 is \(.22+\sin(1.18)<1.145\). The strict gap persists under sufficiently small endpoint corrections. The estimate concerns this profile class, leaving longer middle flats, other bend distributions and changes to the initial paths open. The elementary sine and cosine comparisons use the alternating expansions through degrees 13 and 14 with the next term bounds.

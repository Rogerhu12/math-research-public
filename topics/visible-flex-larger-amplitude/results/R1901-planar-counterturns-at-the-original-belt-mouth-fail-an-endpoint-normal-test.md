# R1901 At the original belt mouth any number of planar counterturns still fails a tangent crossing test

## Statement

Keep the two endpoints of the R1885 motion, with sufficiently small regularization. During \(-.70\le k\le0\) consider the first 1.80 from the upper mouth \(X=d,\ Y=w\) along the same material meridian as in R1897. Suppose it stays a unit-speed planar geodesic in the vertical plane through that panel axis. Its departure tangent is the prescribed \(F_Y\). Assume at \(k=0\) the total signed turn over this length is nonnegative, counterclockwise from the outward horizontal in the radius-height plane.

Then no closed completion has one common metric and the required reach. No monotonicity or finite count of intermediate bends is needed and this segment can have moving inflections. In particular one cannot solve the R1897 obstruction just by inserting additional turns, keeping the endpoint profiles and retaining a nonnegative total turn at the middle. At the middle the original positive long departure has that property, as do its admissible variations of the last flat with a first positive turn.

The proof uses a sharp lower chord estimate at one intervening time and an upper distance estimate using a **single endpoint normal** at the last time.

## Two estimates on short curves

First let a planar unit-speed arc have length l, curvature magnitude at most \(1/r\) and zero total signed turning, with \(l<2\pi r\). Then its chord has length at least
\[
 4r\sin(l/(4r)).                                            \tag{1}
\]
Use a continuous angle lift with equal endpoint values, and subtract the midpoint of its range, writing the range as \([-a,a]\). Two traversals between the extreme values are available since the angle is periodic. Thus \(4ra\le l\). On each traversal the integral of the nonnegative \(\cos\theta-\cos a\) is at least \(2r(\sin a-a\cos a)\), by the angular speed bound or integration of its primitive. Project the chord on the direction of the midpoint angle. Its projection is at least \(4r\sin a+(l-4ra)\cos a\), decreasing in a up to \(l/(4r)\). Equality is realized by traversing the range twice at full angular speed.

Second, consider any minimizing geodesic on a compact closed \(C^2\) surface of reach at least r. Scale distances by \(1/r\) in this paragraph, and let its length be \(2x\le\pi\), chord vector W of length D, midpoint unit tangent U and first tangent, normal and tangent perpendicular \(T_0,N_0,B_0\). Let \(\theta\) be the angle of \(T_0\) to U. Then
\[
 \begin{split}
 D-2\sin x &\ge 2\sin((x+\theta)/2)-\sin\theta-\sin x,\\
 |B_0\cdot U|&\le x^2/(2\sqrt2),\\
 |N_0\cdot U|&\le |N_0\cdot W|/D+
                    \sqrt{2(D-2\sin x)/D}.                  \tag{2}
 \end{split}
\]
For the first inequality project the unit tangents on U. Integrating the cosine of distance from the midpoint would give \(2\sin x\). On the initial part from 0 to \((x-\theta)/2\), replace \(\cos(x-s)\) by the stronger \(\cos(\theta+s)\). This gives the stated improvement. The last inequality follows from \(W\cdot U\ge2\sin x\).

For the second, use the moving frame
\[
 T'=kN,\qquad B'=\tau N,\qquad N'=-kT-\tau B .
\]
Here \(k^2+\tau^2\le1\) by the shape operator bound. The pair \((B_0\cdot T,B_0\cdot N)\) starts at zero and satisfies an inhomogeneous skew system with forcing of norm at most \(|\tau|\). Its norm at time s is at most \(\int_0^s|\tau(v)|\,dv\). Hence
\[
 |B_0\cdot U|\le
 \int_0^x |k(s)|\int_0^s|\tau(v)|\,dv\,ds
 \le\frac{x}{\sqrt2}\|k\|_2\|\tau\|_2
 \le\frac{x^2}{2\sqrt2},
\]
by Cauchy-Schwarz over the triangle \(0\le v\le s\le x\). These inequalities do not require data about the intermediate surface along the geodesic.

## Applying the two estimates

Use P at length 1.80 and Q at \(X=d-1.24\) on the upper belt rim, as in R1897. The radius \(r=.99\) is available. Indeed R1897 already gives .985. At the upper flat label of radius 1.48 and its lower J image, take the two interior balls of radius .985. Their centres have height magnitudes above \(4.816-.985\) and transverse radii 1.48 on perpendicular axes. Since the diameter of the enclosed body is the diameter of its boundary, we obtain
\[
 D_0>1.970+\sqrt{2(1.48)^2+4(4.816-.985)^2}>9.90 .
\]

Initially the short first negative bend has length \(a-T>1.83\) in the limiting profile. The total turning to P is strictly negative, also after small regularization. At \(k=0\) it is nonnegative by hypothesis. By continuity there is a time with equal departure and arrival angles. On that interval of phases Q stays in the same flat panel by R1897, so its offset 1.24 from the mouth is perpendicular to the plane of the meridian. Applying (1) at the crossing, the common intrinsic distance would exceed 2.13, since
\[
 \sqrt{1.24^2+[3.96\sin(1.80/3.96)]^2}>2.13 .
\]

At \(k=.70\) use the coordinates of R1897. The chord is below 1.751. In addition, the outward unit normal at Q has absolute projection of the chord below .74. To check this further datum, before the .0001 turn-angle correction the normal at Q is
\[
 (c\sin\gamma,\ s\sin\gamma,\ \cos\gamma)
\]
in the frame \((-F_X,F_Y,n)\) at the mouth. This follows from the same rotation of \(F_u,n\) as in R1897. In the limiting profile and circular turn calculation the three components of \(Q-P\) are in
\[
 (1.11,1.125),\qquad (-1.068,-1.055),\qquad (.79,.806).
\]
These follow by substituting the intervals for \(\lambda,\gamma,c,s,B\) there. For example the magnitude of the middle component exceeds
\(.995-.141(.091)+.573(.820)(.16)\), using
\(\gamma-\sin\gamma>.140>.820(.16)\).
The normal components are respectively in \((.671,.674),(.469,.473),(.569,.573)\). Their scalar product with the chord lies strictly between .68 and .73 before corrections. The true belt angle and position corrections each cost less than .0001 in norm, and the meridian smoothing is arbitrarily small. This proves the asserted .74 bound.

Now take the final minimizing geodesic from Q to P, using (2) in units of .99. By R1893 and the supposed common distance above 2.13,
\[
 1.075<x<1.09,\quad D<1.769,\quad
 0\le D-2\sin x<.011,\quad D>1.758 .
\]
Indeed \(x\le\arcsin(1.751/1.98)\). The first inequality of (2) forces \(\theta>.82\). For \(\theta\le .82\) the improvement is bounded below by
\(2\sin((1.075+.82)/2)-\sin(.82)-\sin(1.075)>.011\),
since it increases with x and decreases with \(\theta\) in these ranges. Then
\[
 |N_0\cdot U|
 \ge\sqrt{\sin^2(.82)-(1.09)^4/8}>.59 .
\]
But the last inequality of (2) gives
\[
 |N_0\cdot U|\le
 \frac{.74}{.99(1.758)}+\sqrt{.022/1.758}<.54 ,
\]
a contradiction. The trigonometric comparisons here use the sine and cosine series through degrees 13 and 14 with next-term bounds.

The crossing hypothesis uses the first marked 1.80 in a plane while Q stays on its flat panel. Removing that planar constraint, moving the tangent crossing into a later phase or changing the original endpoint hardware requires a new test.

# R1853 The aligned raised saddle construction permits terminal height 5.10

## New placement

Use the exact hard data and registered zero-yaw disks of R1879. Replace the upper height by

\[
 H(t)=4.35+.75 S(2t),
\]
\[
 S(v)=\frac{\exp(-1/v)}
             {\exp(-1/v)+\exp(-1/(1-v))}
 \quad(0<v<1)
\]

with the constant extensions 0 and 1. The lower disk is the registered J image. Thus the final height is 5.10. The same argument permits any higher final height on the same schedule.

This family retains the ordinary positive radial completion, every unit rolling inequality based on the hard pieces, the two genuine positive-width common-metric strips and the full prescribed area form supplied by R1879. The initial diameter and the material and image witnesses are unchanged. The lower height reduces one of the large endpoint separations in the later mirror-geodesic tests. The free common metric and the quantitative whole-surface reach remain unresolved. In particular the result does not certify the curvature of the two strips.

## Required mixed-ball inequality

Write U for an upper disk interior unit-ball centre and V for a belt exterior unit-ball centre. It is enough to establish

\[
 |V-\lambda U|>1+\lambda\qquad (0\le\lambda\le1).          \tag{1}
\]

This is the ordinary point-star inequality for the convex hull of zero and an interior unit ball. The stronger requirement of a full unit ball in the star kernel is unavailable by R1825.

Recall the physical constants

\[
 k=\sin\gamma,\quad h=\cos\gamma,\quad
 c=(1+k^2)^{-1/2},\quad s=kc,\quad
 \gamma=-\arcsin(.7)+t[\pi/2+\arcsin(.7)],
\]
\[
 B=\arccos(h/\sqrt2),\qquad S_b=B+.0001.
\]

For absolute k at most .7 every belt exterior centre has horizontal radius greater than 3.51. Since the disk interior centre has horizontal radius below 1.473, the horizontal term alone proves (1). These are the unchanged R1805 bounds.

In the remaining range k>.7 one has t greater than .5, so H is already 5.10. Also h<.715. We use the sharper direction-dependent estimates below.

## A directional disk bound

On the upper disk let a=1/8+(2/9-1/8)t, b=-1/(36a), and write

\[
 I_d(v)=\int_0^v\sqrt{1-(1/36+d^2)w^2}\,dw.
\]

For the true outward unit normal n the graph bound of R1831 gives n_z greater than .96. The physical second horizontal component of U has the sign of y, because the subtracted normal component has magnitude at most

\[
 |b|\,|y|/\sqrt{8/9}<.24|y|,
\]

whereas the physical coordinate has magnitude at least sqrt(8/9) times |y|. The normal component has magnitude at least .96 times |b| times |y|. Since |b| is at least 1/8, integration of sqrt(1-u) at most 1-u/2 gives

\[
 |U_y|
 \le .88|y|-\frac{25}{3456}|y|^3
 \le .88(1.2)-\frac{25}{3456}(1.2)^3
 <1.044.                                                  \tag{2}
\]

The cubic is increasing in the indicated radius range.

For the vertical component the rough bound U_z at least 3.94 follows from H=5.10, the disk height variation at most .16 and n_z at most one. For the high panels a more precise estimate is helpful.

On t at least .5 one has a at least 25/144. Hence the absolute derivative of b with respect to t is below .09. Since b(1)=-1/8,

\[
 U_z\ge5.10-1-.72[1/8+.09(1-t)].
\]

Moreover h=sin((pi/2+arcsin(.7))(1-t)) is at least 1.44(1-t), by the chord lower bound for sine on the first quadrant. Thus

\[
 U_z\ge4.01-.045h.                                        \tag{3}
\]

## The three belt regions

The useful uniform parameter inequality is

\[
 c S_b<1.112.
\]

Indeed c=1/(sqrt(2) sin B), and B/sin B increases on [pi/4,pi/2] because B cot B<1. Consequently cB is at most pi/(2sqrt(2)).

On every plate, the actual horizontal radius in the normal coordinate is bounded from below by

\[
 3.27-h^2cS_b+2h-1.04k\ge2.23+1.20h.                    \tag{4}
\]

The signed component on the two upper plates is the y component. On those plates |V_y| satisfies (4). Their vertical coordinate is at most 2.0001 by R1829.

On the other two plates the outward vertical normal component is -k, and the actual vertical height of the exterior centre is at most

\[
 -2k+s h S_b+1.04h
 \le-1.4+.715(1.112+1.04)<.14.                            \tag{5}
\]

The smoothed endpoint excess enters this upper bound with a nonpositive sign.

On any true turn, use the horizontal diagonal unit vector p of that sector. In the original turn formula the transverse profile a_b(u) is nonnegative and cos(phi(u)) is nonnegative. Therefore

\[
 \begin{split}
 p\cdot V
 &=\frac{b_{\rm plate}+A_{\rm plate}}{\sqrt2}
                         +a_b(u)+\cos\varphi(u)\\
 &\ge\frac{6.54}{\sqrt2}-\sqrt2\,c S_b
 >3.05.                                                   \tag{6}
 \end{split}
\]

Here b_plate=3.27-S_b/c and A_plate=3.27-h squared times cS_b plus sqrt(2)Mch. The identity 1/c+h squared times c=2c gives the displayed bound. The full vertical estimate |V_z| at most 2.0001 remains valid.

## Verification of the cone order

For a high plate and lambda at most .6, use (2) and (4) to obtain

\[
 |V_y-\lambda U_y|\ge2.23-1.044\lambda>1+\lambda.
\]

For the remaining lambda the horizontal and vertical lower bounds are both positive, yielding

\[
 |V-\lambda U|^2
 \ge(2.23+1.20h-1.044\lambda)^2
   +[(4.01-.045h)\lambda-2.0001]^2.
\]

The right side is increasing in h. Half its derivative is bounded below by

\[
 1.20(2.23-1.044)-.045(4.01)>0.
\]

It therefore suffices to use h=0. The resulting quadratic after subtracting (1+lambda) squared is strictly positive.

For either low plate and lambda at most .49 use the horizontal bound 2.23-1.473 lambda. For lambda at least .49 the vertical bound 3.94 lambda minus .14 is already strictly greater than 1+lambda by (5).

For a turn and lambda at most .6 the horizontal bound 3.05-1.473 lambda suffices. For lambda at least .6, (6) and the vertical bound give

\[
 |V-\lambda U|^2
 \ge(3.05-1.473\lambda)^2
                    +(3.94\lambda-2.0001)^2.
\]

This also exceeds (1+lambda) squared.

In both quadratic comparisons the coefficients in

\[
 (a-b\lambda)^2+(d\lambda-c_0)^2-(1+\lambda)^2
   =A\lambda^2-2B_1\lambda+C
\]

are

\[
 A=b^2+d^2-1,\qquad B_1=ab+c_0d+1,\qquad
 C=a^2+c_0^2-1.
\]

The exact certificate below verifies A positive and AC minus B1 squared strictly positive for both sets of physical bounds. This completes the only changed mixed inequality in R1879.

## The resulting closed family and its limits

All other hard-pair arguments of R1879 apply without change. The upper disk is always at least 4.35 high before its shape correction, the two opposite hard disks remain separated, and the same-disk inequalities improve on raising the disk above the original low placement. The lower disk paired with the belt follows by the actual hard J symmetry.

The cross-piece inequalities above are strict on compact parameter sets. They therefore persist on a sufficiently small true extension of each prescribed end collar. The ordinary radial selection of R1819 and R1879 between the last interior-ball point and the first exterior-ball point gives a closed positively radial family retaining all hard unit-ball inequalities. Its initial ceiling remains 4.981, giving D0 at most 9.962.

The relative two-strip construction of R1867 used in R1879 needs an open free radial interval on each mirror and the same actual flat and saddle collars. These are retained. The translated upper disk has the same meridional principal curvature and Fermi metric as before. The area correction and the relative registration on the complementary disks also use those same strict free intervals and collar properties. Hence they furnish the same fixed pointwise area form and two positive-width common-metric strips on the new lower terminal schedule.

The belt gives the same terminal material displacement greater than 2.04. The varying invariant of the saddle centre gives noncongruent images except at finitely many times as before. Disk-to-belt distances throughout exceed 2.1498 by the unchanged lower height and the full belt vertical bound.

The new terminal q=pi/2 marked point has height 5.26. The corresponding initial mirror-geodesic comparison must therefore be recomputed for this input. The previous height-6.05 contradiction cannot be transferred by simply retaining its terminal chord. No numerical shoulder fit, uniform reach proof for free pairs, or full common-metric assertion is included here.

## Native rational verification

For the high plates the complete quadratic has exact minimum

\[
 \frac{872620706621}{101062725000000}>.00863.
\]

For the turns the complete quadratic has exact minimum

\[
 \frac{2653805169509729}{1669332900000000}>1.5897.
\]

The native calculation uses only rational arithmetic and rational radical comparisons. It verifies the directional constants, both complete quadratic discriminant tests and the short- and long-parameter inequalities. The analytic trigonometric estimates are given above.

The immutable trigger is ac0387a103b67f2b36386be23c6e4d32ba3dde1e, run 48748180433, job 149856997607. The pull read main 91f661b982130a3fced7c0b5893fe9df53fb4bb7 at 2026-12-11T08:48:44Z with all three governing README blobs unchanged. Artifact 16501572162, spatial-raised-cones-107, has 2,558 bytes and ZIP SHA256 586226c1bd666d1eaeb538331a6b1eb6f229ad31645ee88e46e61af8e3e9b55f. The complete standard-output SHA256 is 521600b95aac9c4e8e59eb4af23dacc12706ad2c43126fa96001b198c3e52f1d.

The 1,911-byte source raised_bounds.py has Git blob c976dba284c6acaad7bf9629362cb91324148de8. It is recoverable from this trigger through notes/r1853-native-sources.json and scripts/r1813/restore_cpp_workflow_sources.py. No paid optimization was repeated.

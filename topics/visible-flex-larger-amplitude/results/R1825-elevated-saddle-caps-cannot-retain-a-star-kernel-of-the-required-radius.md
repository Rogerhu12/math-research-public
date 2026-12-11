# R1825 Elevated saddle caps cannot retain a star kernel of the required radius

## Scope

Consider the true terminal four-turn belt, with k=1 and h=0, and the radius-6/5 saddle disks of R1799. The upper disk has a=2/9, b=-1/8 and centre height H. The lower disk is its image under

\[
 J(x,y,z)=(-y,x,-z).
\]

Assume

\[
 4.2\le H\le5.6,\qquad .9\le r\le1.
\]

There is no closed C2 completion that simultaneously retains all prescribed hard interior and exterior tangent balls of radius r and has an open ball B_r(C) in its star kernel, for any C.

In particular, a completion of reach at least r cannot also satisfy the global condition

\[
 (F-C)\cdot N>r
\]

for any centre C. Here N is the outward unit normal. This additional support condition is the sufficient mechanism used in R1831. The ordinary reach problem remains a separate feasibility task. An ordinary point-star-shaped completion can still be considered.

The statement allows arbitrary topology and arbitrary free geometry wherever those assumptions make sense. No symmetry of the unknown free surface is used.

## Why a ball in the star kernel gives a necessary inequality

Let Omega be the bounded solid enclosed by the proposed surface. If B_r(C) lies in its star kernel and a prescribed hard interior ball is B_r(U), then

\[
 \operatorname{conv}(B_r(C),B_r(U))\subset\Omega.
\]

Indeed every segment from any point of the first ball to any point of the second ball lies in Omega by the definition of the star kernel. At parameter lambda, this convex hull contains the full ball

\[
 B_r((1-\lambda)C+\lambda U).
\]

Every prescribed hard exterior ball B_r(V) is disjoint from Omega. Consequently

\[
 |(1-\lambda)C+\lambda U-V|\ge2r
 \qquad (0\le\lambda\le1).                              \tag{1}
\]

A global reach bound supplies the required interior and exterior tangent balls. The global support inequality displayed above puts B_r(C) in the star kernel. One can see the latter fact by applying the radial projection about every point of B_r(C). Its differential has positive determinant everywhere, so each connected closed component with that orientation is a degree-one radial graph about that point.

The analogous condition for a single star centre C is weaker. The convex hull of C and B_r(U) has radius lambda r at parameter lambda. Its necessary inequality has right side (1+lambda)r. The proof below uses the full ball-kernel condition (1).

## Hard normals constrain every possible centre

Put epsilon=.0002 and write the terminal belt constant as M=1+m0. Its exact integral definition gives

\[
 .99999998<M<1.00000002.
\]

The two horizontal hard plates have outward normals +e_z and -e_z and heights +M and -M. If B_r(C) is in the star kernel, the tangent-plane inequalities at these plates give

\[
 |C_z|\le M-r<.100001.                                  \tag{2}
\]

At the middle of each of the four true turns, the horizontal unit normal is a diagonal direction p_j. The support value there is independent of j and equals

\[
 R_p=\frac{6.54}{\sqrt2}-S+1-\cos u_0+\epsilon I_s,
 \qquad
 S=\pi/2+\epsilon/2,\quad u_0=\pi/2-\epsilon/2.
\]

Using Is at most one and sin(epsilon/2) at least epsilon/2-(epsilon/2)^3/6 gives R_p<4.054. The four tangent-plane inequalities therefore imply

\[
 |C_x|+|C_y|
 \le\sqrt2(R_p-r)<4.47.                                 \tag{3}
\]

These bounds depend only on actual hard points and normals.

## Four actual pairs of hard balls

Let

\[
 I=\int_0^{6/5}\sqrt{1-\frac{25}{576}s^2}\,ds,\qquad
 n_h=\frac{\sqrt6}{16},\qquad n_z=\frac{5\sqrt{10}}{16}.
\]

At the upper disk points with original coordinates x=0, y=+-6/5, the outward normals have horizontal radial component n_h and vertical component n_z. Their hard interior ball centres are

\[
 U_\pm=(0,\ \pm[I-r n_h],\ H-.09-rn_z).
\]

The corresponding upper hard belt points have horizontal radius 2.23 and height M, with upward outward normal. Their exterior ball centres are

\[
 V_\pm=(0,\ \pm2.23,\ M+r).
\]

Applying J supplies two more actual pairs on the horizontal x axis at negative height.

The elementary bounds

\[
 1.16<I\le1.2,\qquad 0<n_h<.154,\qquad .988<n_z<.989
\]

follow directly from the displayed integral and radicals. Define

\[
 a=2.23-\frac{I-rn_h}{2}.
\]

Then

\[
 1.63<a<1.727.                                          \tag{4}
\]

Choose the coordinate axis on which C has the larger absolute horizontal component, and choose the sign of the corresponding pair to agree with that component. Write t for that larger component and s for the smaller one. At lambda=1/2, the squared horizontal distance between (C+U)/2 and V is

\[
 (a-t/2)^2+s^2/4
 =a^2-at+(t^2+s^2)/4.
\]

Since s at most t, (3) and (4) give

\[
 t^2+s^2\le t(t+s)<4.47t<4at.
\]

The horizontal distance is therefore at most a, and hence less than 1.727.

For either the upper pair or its J image, the absolute vertical distance is bounded by

\[
 \frac{|C_z|}{2}
 +\left|\frac{H-.09}{2}-M-r(1+n_z/2)\right|.
\]

Over the full stated ranges, the second term is less than .44. Together with (2), the vertical distance is less than .5. Thus this actual hard pair satisfies

\[
 |(C+U)/2-V|^2
 <1.727^2+.5^2
 =3.232529
 <3.24
 \le4r^2.
\]

This contradicts (1).

## The normalized target for the proposed elevated family

Suppose the initial disk centre height is 4.35, as in the elevated inputs under consideration. Initially a=1/8, so the upper disk point with original coordinates x=6/5, y=0 has height 4.44. Its image under J lies at height -4.44 and on the perpendicular horizontal axis.

For this initial positive axis the same primitive I above satisfies

\[
 I\ge\frac{3\sqrt{15}}{10}.
\]

The two actual hard points therefore have squared distance at least

\[
 2I^2+8.88^2
 \ge2.7+78.8544
 =81.5544>81.
\]

Consequently D0>9 and the required reach .1D0 is greater than .9. The hard unit-cylinder part also forces every possible global reach to be at most one. Hence every candidate meeting the original normalized requirement falls within the r range of this theorem.

The geometric conclusion is specific. The elevated family cannot retain an entire radius-r ball as a star kernel while also retaining the hard radius-r tangent balls. Future construction of its free shoulders must use the weaker permissible geometry, followed by an actual full normal-tube check. The present argument supplies no obstruction to that more general completion or to its common-metric problem.

## Relation to the ongoing computation

The low-height shoulder is separately excluded by the cross-time short-chord obstruction. The frozen R1847 words and native world-jet diagnostics remain reproducible records. Their derivatives can be reused after the hard input changes.

No optimization or numerical parameter search is used in this result. The inequalities above use the exact hard formulas, elementary radical bounds and rational comparisons. In particular, .997 is not imposed as a necessary radius in the original problem.

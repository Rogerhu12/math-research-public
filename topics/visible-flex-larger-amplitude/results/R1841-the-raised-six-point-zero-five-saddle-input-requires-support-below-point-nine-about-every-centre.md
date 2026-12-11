# R1841 The raised 6.05 saddle input requires support below .9 about every centre

## Statement

Consider the terminal physical data of R1879. The upper radius-6/5 saddle disk has a=2/9, b=-1/8 and centre height H=6.05. The lower disk is its image under

\[
 J(x,y,z)=(-y,x,-z).
\]

The belt is the original R1777 terminal belt, with its actual smooth angular transitions.

Every closed C2 completion with the prescribed outward hard normals and the required reach satisfies

\[
 \forall C\in\mathbb R^3,\qquad
 \min_{P\in\Sigma}(P-C)\cdot N(P)<.9.                   \tag{1}
\]

In fact the argument works for every H between 5.6 and 6.05, provided the hard tangent balls of radius .9 are retained and the initial hard data are unchanged.

R1825 already excluded a ball star kernel on a lower elevated range. Its half-segment estimate alone does not settle the raised height 6.05. The present proof uses a different segment parameter and both horizontal axes together. It still permits ordinary positive support, as used by the point-star construction of R1879.

## The fixed radius and the four pairs

The initial hard saddle points used in R1825 give

\[
 D_0^2\ge81.5544>9.03^2,
\]

so the required reach is greater than .903. It is enough to use the fixed smaller radius r=.9 at every hard point. Hard interior and exterior tangent balls of this smaller radius are contained in the corresponding guaranteed balls.

Suppose that for some C the minimum support is at least r. Then the open ball B_r(C) lies in the star kernel. Indeed every point inside that ball has strictly positive support at every boundary point. Radial projection about each such point is a local diffeomorphism from the connected compact boundary to the sphere, hence a covering of the simply connected sphere and therefore a diffeomorphism. The bounded side is the enclosed radial solid.

For every hard interior ball B_r(U), the solid consequently contains the open ball of radius r centred at

\[
 (1-\lambda)C+\lambda U,\qquad0\le\lambda\le1.
\]

It must avoid every hard exterior ball B_r(V). Thus their centre distance must be at least 2r=1.8.

Use the actual constants

\[
 I=\int_0^{6/5}\sqrt{1-\frac{25}{576}s^2}\,ds,\qquad
 n_h=\frac{\sqrt6}{16},\qquad
 n_z=\frac{5\sqrt{10}}{16},
\]
\[
 .99999998<M<1.00000002.
\]

The two upper hard interior centres and the corresponding belt exterior centres are

\[
 U_\pm=(0,\ \pm[I-.9n_h],\ H-.09-.9n_z),
\]
\[
 V_\pm=(0,\ \pm2.23,\ M+.9).
\]

The other two pairs are their J images. These are the same physical hard points as in R1825, with the new fixed radius. The two horizontal plates and the four true turn midpoints give the same tangent-plane bounds

\[
 |C_z|<.100001,\qquad
 |C_x|+|C_y|<4.47.                                     \tag{2}
\]

## A simultaneous two-axis estimate

Take

\[
 \lambda=.45,\qquad p=1-\lambda=.55,
\]
\[
 a=2.23-.45(I-.9n_h),\qquad
 b=.45(H-.09-.9n_z)-M-.9.
\]

We will use

\[
 1.69<a<1.758,\qquad 0<b<.382.                         \tag{3}
\]

For the integral, its argument u=(25/576)s squared lies in [0,1/16]. The elementary identity

\[
 \sqrt{1-u}=1-\frac{u}{1+\sqrt{1-u}}
 \ge1-.509u
\]

gives

\[
 I\ge1.2-.509\left(\frac{25}{576}\right)
                   \frac{(6/5)^3}{3}
   =1.2-.509(.025)>1.187.
\]

The estimates I at most 1.2, n_h less than .1531 and .988 less than n_z less than .989 now give (3) directly throughout the specified height interval.

Put x=|C_x|, y=|C_y| and z=C_z. For the upper pair choose the sign agreeing with C_y. For the lower pair choose the sign agreeing with C_x. The two squared distances that must both be at least 3.24 become

\[
 D_y^2=(a-py)^2+p^2x^2+(b+pz)^2,
\]
\[
 D_x^2=(a-px)^2+p^2y^2+(b-pz)^2.                       \tag{4}
\]

The opposite vertical signs are essential. They eliminate the unknown vertical shift in the average.

If t=x+y is at most 3, then

\[
 \frac{D_x^2+D_y^2}{2}
 =a^2+b^2+p^2z^2+p^2(x^2+y^2)-pa t.
\]

Because x squared plus y squared is at most t squared and pt at most 1.65 is less than a, the last two terms have nonpositive sum. Consequently

\[
 \frac{D_x^2+D_y^2}{2}
 <1.758^2+.382^2+(.55\cdot.100001)^2
 <3.24.
\]

At least one of the two required inequalities has failed.

If t is greater than 3, choose the axis with larger component T=max(x,y). Then T is greater than 1.5 and x squared plus y squared is at most Tt. For its corresponding pair in (4) the horizontal contribution is bounded by

\[
 a^2-pT(2a-pt)
 <1.758^2-.55(1.5)[2(1.69)-.55(4.47)].
\]

Its vertical contribution is less than

\[
 (.382+.55\cdot.100001)^2.
\]

The sum is less than 3.24, again impossible. This finishes the proof of (1).

## Consequence for the complete physical problem

This estimate applies to every centre, including a centre chosen after the free shoulder has been constructed. Any completion satisfying the normalized reach requirement must have some support below .9. A test imposing support at least .9 everywhere cannot leave a feasible completion of this raised input.

A positive point-star completion remains available. Its true free normals must be tested by the complete ordered normal-ball inequalities or another admissible full-reach argument. The common-metric problem on the two free shoulders remains open.

All hard data and the tangent-plane estimates are those of R1777, R1799, R1825 and R1879. This proof uses only explicit rational comparisons and the displayed radical bounds. It performs no numerical search and consumes none of the reserved latitude iterations.

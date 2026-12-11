# R1845 An initial mirror meridian of the raised saddle body is too short for any isometric terminal image

## Statement

Use the exact material belt and the two radius-6/5 saddle disks of R1879. In particular the upper disk has zero yaw, the initial and terminal centre heights are 4.35 and 6.05, and the initial and terminal positive principal parameters a are 1/8 and 2/9.

Assume that the initial closed body has the following geometry.

* It is strictly star-shaped about the origin.
* It is invariant under reflection in the xz plane and under the registered map
  \[
     J(x,y,z)=(-y,x,-z).
  \]
* The positive-x mirror arc of the upper shoulder joins the actual upper belt mouth at q=pi/2 to the actual upper saddle rim at q=pi/2.

These hypotheses hold for the symmetric initial point-star construction under consideration. It is enough to assume them on the indicated arc and its J image, with the stated positive radial ordering and outward normals.

Then no spatially C2 completion can retain one exact material metric and reach at least D0/10 at the initial and terminal times. The terminal shoulder may be entirely asymmetric. It need not be star-shaped, and the intervening surfaces need not preserve any mirror symmetry.

The result does not assume that a mirror curve continues as a mirror curve in material labels. It uses the terminal material image of an initial geodesic. This argument concerns exact equality of the two intrinsic metrics.

## The intrinsic curve and the physical scale

Set

\[
 r=D_0/10.
\]

The initial hard points from R1825 give D0 squared at least 81.5544, hence r greater than .903. The actual belt has an open unit-curvature cylindrical region, even with the prescribed smooth transitions. Its normal focal radius gives r at most 1 under the required reach assumption.

The initial positive-x mirror arc has unit tangent T in the xz plane. Its outward surface normal N is also in that plane because reflection preserves the solid. Consequently T prime is parallel to N, and the arc is an intrinsic geodesic. The same material curve in any terminal isometric embedding is an intrinsic geodesic of the same length L. This follows from invariance of the first variation of length on every interior subarc. No shortest-path property of the full mirror arc is required.

The two endpoint tangents of the material curve are fixed by the actual hard pieces. At the belt mouth the tangent follows increasing Y. At the saddle rim it follows the inward radial arclength coordinate. This remains true in the terminal image because the material differential is already prescribed on the hard sides and matches continuously across the mouths.

At either time the ambient curvature of this unit-speed geodesic is bounded by 1/r by the reach bound. At the terminal time this assertion uses no planar-symmetry assumption.

## The initial physical endpoints

Use planar coordinates (x,z) in the positive-x half of the mirror plane, and let T point from belt to disk.

At the initial belt mouth use k=.7 in the second sector, h=sqrt(.51), c=1/sqrt(1.49), s=.7c, B=acos(h/sqrt(2)), S=B+.0001 and M=sin(B)+m0 with 0 at most m0 at most .0001. The exact endpoint and tangent are

\[
 P=(x_0,z_0),\qquad T_0=(-.7,h),\qquad N_0=(h,.7),
\]
\[
 x_0=3.27-h^2 cS+\sqrt2\,Mch-.728,
\]
\[
 z_0=-s h S+\sqrt2\,Ms+1.04h.
\]

The elementary bounds

\[
 .714<h<.715,\quad .819<c<.820,\quad
 1.04<B<1.043,\quad 1\le\sqrt2\,Mc<1.00012
\]

give

\[
 2.81<x_0<2.83,\qquad 1.01<z_0<1.03,\qquad |P|<3.03.
                                                               \tag{1}
\]

Here sqrt(2)c sin(B)=1 exactly. The interval for B follows by comparing cosines at 1.04 and 1.043.

At the initial disk rim put

\[
 I=\int_0^{6/5}\sqrt{1-\tfrac{25}{576}v^2}\,dv.
\]

The bounds 1.187<I<1.2 follow from R1841. The actual endpoint and tangent are

\[
 Q=(I,4.44),\qquad
 T_1=(-5\sqrt{10}/16,-\sqrt6/16).
\]

In particular 4.59<|Q|<4.61. Let phi be the ordinary polar angle measured from the positive x axis towards positive z. The positive star ordering gives an increasing phi along the whole initial arc. Its endpoint angles satisfy

\[
 .34<\phi_0<\phi_1<1.31,\qquad
 \Delta\phi<.97.                                          \tag{2}
\]

For example tan(.34)<1.01/2.83 and tan(1.31)>4.44/1.187. All trigonometric endpoint comparisons here and below follow by the alternating sine and cosine series through degrees 11 and 12 with the first omitted term as remainder.

## A radial cap using the actual interior and exterior balls

We claim that on the whole initial arc

\[
 R=|F|\le5.61r.                                            \tag{3}
\]

The endpoint bounds already imply this there. Otherwise an interior maximum has R>5.61r. Positive star ordering forces the outward normal at that maximum to be the outward radial unit vector e(phi). Its interior tangent-ball centre is

\[
 U=(R-r)e(\phi).
\]

The J image of this actual interior ball is another interior ball. Since the diameter of the closure of the solid equals the diameter of its boundary,

\[
 |U-JU|+2r\le D_0=10r.
\]

The inequality follows by taking the opposite extremal points of the two closed balls in the closure of the solid. Thus, with u=(R-r)/r,

\[
 4.61<u\le\frac8{\sqrt{2+2\sin^2\phi}}.                   \tag{4}
\]

For phi at least .8 the right side is less than 4.61, using sin(.8)>.717. It remains to consider .34<phi<.8.

The actual exterior tangent-ball centre at the initial belt endpoint is V=P+rN0. Write V/r=v e(psi). Equations (1) and .903<r at most 1 give

\[
 3.90<v<4.30,\qquad .43<\psi<.46.                        \tag{5}
\]

For the angular comparisons use

\[
 \tan\psi=\frac{z_0+.7r}{x_0+hr}.
\]

The fraction increases with r since .7x0-hz0 is positive. Therefore its lower bound follows from r=.903 with z0>1.01, x0<2.83 and h<.715. Its upper bound follows from r=1 with z0<1.03, x0>2.81 and h>.714. The norm bounds in (5) follow componentwise from V/r=P/r+N0.

An interior and an exterior open ball must be disjoint, so |U-V| squared divided by r squared must be at least 4. On the other hand

\[
 |U-V|^2/r^2=(u-v)^2+2uv[1-\cos(\phi-\psi)]
 \le(u-v)^2+uv(\phi-\psi)^2.
\]

For .34<phi at most .64, equation (4) gives u<5.38 by sin(.34)>.333. The angular difference is at most .21. Consequently the right side is less than

\[
 (5.38-3.90)^2+5.38(4.30)(.21)^2<4.
\]

For .64<phi<.8, equation (4) instead gives u<4.87 by sin(.64)>.597. The right side is less than

\[
 (4.87-3.90)^2+4.87(4.30)(.37)^2<4.
\]

Both ranges contradict the hard exterior ball. This proves (3).

## An upper bound on the initial geodesic length

Let alpha be the continuously lifted tangent angle in the xz plane and set delta=alpha-phi. The polar identities are

\[
 R'=\cos\delta,\qquad
 \phi'=\sin\delta/R>0,\qquad
 \delta'=\kappa-\phi',
\]

where prime denotes arclength differentiation and kappa is signed curvature. Define

\[
 B_*=(R-4.66r)\cos\delta.
\]

Direct differentiation gives the exact identity

\[
 B_*'=1-[4.66r\sin\delta+\kappa R(R-4.66r)]\phi'.          \tag{6}
\]

For 0 at most z at most 5.61,

\[
 z|z-4.66|
 \le\max\{4.66^2/4,\ 5.61(5.61-4.66)\}
 =4.66^2/4.
\]

Using (3) and the curvature bound, the bracket in (6) is less than 10.1r. Hence

\[
 L\le10.1r\,\Delta\phi+B_*(Q)-B_*(P).                    \tag{7}
\]

The endpoint signs matter. Equation (1) gives

\[
 \cos\delta(P)=\frac{-.7x_0+h z_0}{|P|}<-.4,
\]
\[
 B_*(P)>.4(4.66r-3.03).
\]

At Q the exact tangent gives negative cos(delta) with absolute value below .42. Since |Q|>4.59 and r at most 1, we have

\[
 B_*(Q)<.04.
\]

Equations (2) and (7) now give

\[
 L<10.1r(.97)+.04-.4(4.66r-3.03)
   =7.933r+1.252.                                         \tag{8}
\]

This estimate bounds the actual material geodesic. It does not use an intrinsic-distance upper bound for a potentially nonminimizing arc.

## A terminal lower bound without terminal symmetry

The same marked endpoints at the terminal time are

\[
 P_f=(4.31,0,-M_f),\qquad
 Q_f=(I_f,0,6.21),
\]

where .99999998<M_f<1.00000002 and

\[
 I_f=\int_0^{6/5}\sqrt{1-\tfrac{25}{324}v^2}\,dv<1.2.
\]

Thus their chord length D satisfies

\[
 D>\sqrt{3.11^2+7.2099^2}>7.85.                           \tag{9}
\]

The initial tangent at P_f is the positive x direction. The final tangent at Q_f points to the left and down, making angle pi+eta from the positive x direction in the xz plane, where

\[
 \sin\eta=2/(3\sqrt6)>.27,\qquad 0<\eta<\pi/2.
\]

Let d be the directed unit chord from P_f to Q_f. It has planar angle beta strictly between pi/2 and pi. The two spherical angles from the endpoint tangents to d are

\[
 \beta_0=\beta,\qquad
 \beta_1=\pi+\eta-\beta.
\]

Both are in (0,pi), and their sum is greater than 3.41.

Along the terminal geodesic, its tangent T moves on the unit sphere with speed at most 1/r. During the first r beta0 units of arclength, its angle to d is at least beta0-s/r. The corresponding backwards estimate holds for the last r beta1 units. The two intervals are disjoint because L is at least D, while r(beta0+beta1) is less than 3pi/2.

Projecting the actual terminal displacement onto d gives

\[
 \begin{split}
 L-D&=\int_0^L(1-T\cdot d)\,ds\\
 &\ge r[\beta_0-\sin\beta_0+\beta_1-\sin\beta_1]\\
 &>1.41r.
 \end{split}
\]

Together with (9) this yields

\[
 L>7.85+1.41r.                                           \tag{10}
\]

For r at most 1, the right side of (10) exceeds the upper bound in (8), since

\[
 7.85-1.252=6.598>6.523=7.933-1.41.
\]

This contradiction proves the statement.

## What this rules out

The complete hard set can have reach at least one as a closed subset, consistently with R1891. The obstruction arises from the free initial mirror arc, the diameter available to its inner balls and its intrinsic geodesic continuation into the terminal placement.

The proof leaves open initial geometries without that mirror arc, without positive radial ordering, or without the required J image of its interior balls. In particular an initial asymmetric free shoulder and a genuinely rotated disk registration require their own tests. No approximate-metric claim is inferred from the exact-geodesic argument.

This is an analytic result. The two carried latitude iteration stages and their independent validation remain separately accounted for.

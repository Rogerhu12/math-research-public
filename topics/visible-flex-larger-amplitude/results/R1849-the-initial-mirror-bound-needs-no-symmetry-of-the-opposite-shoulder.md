# R1849 The initial mirror bound needs no symmetry of the opposite shoulder

## Statement

Use the same exact hard data, zero disk yaw and marked positive-x mouth points as R1845. Write r=D0/10, so .903<r at most 1 for a proposed completion meeting the required reach.

Assume only that the actual initial upper shoulder has the positive-x mirror geodesic of R1845, with its positive polar-angle ordering. In particular this follows from reflection symmetry in the xz plane and strict star-shapedness about the origin, with the indicated ordered ports. The argument uses no J symmetry of either free shoulder. The opposite free shoulder can be arbitrary.

The length L of this initial geodesic satisfies the stronger bound

\[
 \boxed{L<7.86+1.349r.}                                   \tag{1}
\]

Its exact material image at the prescribed terminal pose would be a geodesic of length greater than 7.86+1.49r, without any terminal symmetry assumption. Thus no exact common-metric completion has the indicated initial mirror geodesic with positive radial ordering. The more precise upper bound (1) also leaves room for an independent small metric-distortion estimate.

## The actual initial endpoints

Use the same positive-x mirror plane (x,z) and the arclength orientation from belt to disk. At the initial belt mouth write

\[
 h=\sqrt{.51},\quad c=1/\sqrt{1.49},\quad
 B=\arccos(h/\sqrt2),\quad S=B+.0001,
\]
\[
 G=\sqrt2\,Mc,\qquad 1\le G<1.00012.
\]

Here M is the actual smoothed belt constant. The belt point P and its initial tangent are

\[
 P=(x_0,z_0),\quad
 x_0=2.542-.51cS+Gh,\quad
 z_0=.7(G-chS)+1.04h,
\]
\[
 T_0=(-.7,h).
\]

The following checked intervals will be used throughout.

\[
 .71414<h<.71415,\quad .81923<c<.81924,
 \quad 1.041<B<1.042,
\]
\[
 2.8206<x_0<2.8214,\qquad 1.0158<z_0<1.0167.
\]

The initial disk point Q and tangent are

\[
 Q=(I,4.44),\qquad
 I=\int_0^{6/5}\sqrt{1-\tfrac{25}{576}v^2}\,dv,
\]
\[
 T_1=(-5\sqrt{10}/16,-\sqrt6/16).
\]

With phi denoting the position angle and delta denoting the tangent angle minus phi, the endpoint data imply

\[
 .345<\phi(P)<\phi(Q)<1.31,\qquad\Delta\phi<.965,
\]
\[
 |P|<3.001,\qquad 4.595<|Q|<4.61,
\]
\[
 \cos\delta(P)<-.415,\qquad
 -.408<\cos\delta(Q)<0.                                  \tag{2}
\]

The estimate I greater than 1.187 is the elementary integral bound used in R1841.

## A radial bound from two known hard interior balls

Let R be the distance to the origin of a point on the initial mirror arc. We prove

\[
 R\le5.72r.                                               \tag{3}
\]

Assume the contrary. By (2) the maximum is attained in the interior. The surface normal there is the outward radial vector e(phi)=(cos(phi),0,sin(phi)), by the positive ordering and the mirror normal condition. The actual interior tangent-ball centre is

\[
 U=(R-r)e(\phi),\qquad u=|U|/r>4.72.
\]

For every other actual interior tangent-ball centre W, the two closed radius-r balls lie in the closure of the solid. Opposite extremal points in their centre direction give

\[
 |U-W|\le D_0-2r=8r.                                      \tag{4}
\]

Two fixed hard witnesses will violate (4). Their existence does not use a symmetry of the unknown free shoulders.

### The opposite plate witness

On sector j=3 take the initial material Y=-1.04 and local X=1.26. This is on the actual flat plate since its available extent is

\[
 2.542-S/c>1.26.
\]

The inward radius-r offset W has component magnitudes

\[
 -W_x/r=(x_0+1.456)/r-h>3.56,
\]
\[
 |W_y|/r=1.26/r\ge1.26,
\]
\[
 -W_z/r=(2.08h-z_0)/r+.7>1.167.
\]

Keeping the off-axis y coordinate is important. This component contributes positively to the squared centre separation even though the unknown arc lies in the mirror plane.

### The lower saddle witness

Choose the actual initial lower disk point on the negative x axis corresponding to the initial upper disk negative-curvature axis. Its horizontal radius and inward-offset normal components use

\[
 I_f=\int_0^{6/5}\sqrt{1-\tfrac{25}{324}v^2}\,dv,\qquad
 n_h=\sqrt{2/27},\qquad n_z=\sqrt{25/27}.
\]

The inequalities 1.177<I_f<1.178 follow by integrating

\[
 1-\frac{u}{1+.942}\le\sqrt{1-u}\le1-\frac u2
 \qquad(0\le u\le1/9).
\]

For this lower disk witness W,

\[
 -W_x/r=I_f/r-n_h>.904,\qquad
 W_y=0,\qquad
 -W_z/r=4.19/r-n_z>3.227.
\]

Only the prescribed placement of the hard lower disk is used.

### The two angular ranges

For positive lower bounds a,b on -W_x/r and -W_z/r, and a nonnegative lower bound w on |W_y|/r,

\[
 |U-W|^2/r^2
 \ge u^2+a^2+b^2+w^2+2u(a\cos\phi+b\sin\phi).
\]

This is increasing in u over the present range. The angular factor is concave throughout the first quadrant, so a lower bound is obtained at the endpoints of each angular subinterval.

For phi between .345 and 1.05 use the plate triple

\[
 (a,b,w)=(3.56,1.167,1.26).
\]

For phi between 1.05 and 1.31 use the disk triple

\[
 (a,b,w)=(.904,3.227,0).
\]

At u=4.72 both lower bounds already exceed 64, by the rational comparisons recorded below. This contradicts (4) and proves (3).

## The length estimate and a strict gain near the disk

Retain the exact polar calibration identity of R1845, now with

\[
 B_*=(R-4.74r)\cos\delta,
\]
\[
 B_*'=1-[4.74r\sin\delta+\kappa R(R-4.74r)]\phi'.
                                                               \tag{5}
\]

Here the prime means derivative in unit arclength and kappa is the signed planar curvature of the geodesic. Its absolute value is at most 1/r.

Put z=R/r. On [0,5.72],

\[
 z|z-4.74|
 \le\max\{4.74^2/4,5.72(5.72-4.74)\}=4.74^2/4.
\]

Consequently the bracket in (5) is at most 10.3569r. The endpoint corrections satisfy

\[
 B_*(P)>.415(4.74r-3.001),\qquad
 B_*(Q)<.06.
\]

Integrating (5) with the positive polar ordering gives

\[
 L<10.3569r(.965)+.06-.415(4.74r-3.001)
   =8.0273085r+1.305415.                                 \tag{6}
\]

For r at most .975 this already gives (1), since

\[
 (8.0273085-1.349)(.975)+1.305415<7.86.
\]

Suppose now that .975 at most r at most 1. On the last .28r units of arclength the radial coordinate is 1-Lipschitz, so

\[
 4.315\le R/r\le4.61/.975+.28<5.02.
\]

The endpoint radius gap alone ensures that this whole last segment exists. On this interval

\[
 z|z-4.74|<1.84.
\]

The bracket in (5) is therefore smaller than the preceding uniform upper bound by more than 3.77r.

It remains to quantify the polar angle occupied by the last segment. At Q the angle delta belongs to (pi/2,2), by (2) and positive polar ordering. On this segment

\[
 |\delta'|\le\frac{1+1/4.315}{r}.
\]

It follows that 1.22<delta<2.346 there. In particular sin(delta)>.70. Thus the segment occupies polar angle greater than

\[
 \frac{.28(.70)}{5.02}>.039.
\]

The strict gain in (6) exceeds

\[
 3.77r(.039)>.147r.
\]

For this second radius range we obtain

\[
 L<(8.0273085-.147)r+1.305415
   <7.86+1.349r.
\]

Indeed the last comparison is weakest at r=1, where the left side after subtracting 1.349r is 7.8367235. This proves (1) throughout the required radius interval.

## The terminal deficit

The terminal marked points and tangents are those of R1845. The sharper integral upper bound I_f<1.178 gives the chord bound

\[
 D>\sqrt{(4.31-1.178)^2+7.2099^2}>7.86.
\]

The initial terminal tangent is the positive x direction. The other tangent points to the left and down with tilt eta satisfying sin(eta)=sqrt(2/27)>.27. The angles beta0 and beta1 of these two tangents to the directed chord have sum pi+eta greater than 3.41. Moreover

\[
 \sin\beta_0<7.2101/7.86<.92,\qquad \sin\beta_1\le1.
\]

The terminal projection argument of R1845 then gives

\[
 L\ge D+r(\beta_0+\beta_1-\sin\beta_0-\sin\beta_1)
    >7.86+1.49r.
\]

This contradicts the initial upper bound. The terminal geodesic need not be planar, shortest or reflection-invariant.

## Exact rational certificate

The native certificate uses rational arithmetic, rational radical comparisons and alternating Taylor enclosures for sine and cosine. Both hard-centre squared-distance lower bounds are verified explicitly.

\[
 \begin{array}{ll}
 \text{plate}&
 120292620534912155351655982167/1874329600000000000000000000
 >64.1790,\\
 \text{disk}&
 601467743984396292341872207039/9371648000000000000000000000
 >64.1795.
 \end{array}
\]

The exact comparison of (6) alone with the terminal bound already leaves a worst-case gap of 34553/2000000=.0172765. The separate last-segment estimate above supplies the additional margin in (1). Its elementary comparisons follow from the displayed constants, sin(1.22)>.70 and sin(2.346)>.70. The latter two bounds follow directly from the same alternating sine expansion through degree eleven as a lower bound. The native script certifies the original endpoint, diameter and unrefined length comparisons. It does not claim a separate numerical run of the last-segment argument.

The successful native trigger is 712bb2b1d6ec82c2d7b572ce15c67ba4572686a9, run 48746996746, job 149853024527. The pull read main 5d68e1a300685881e5f007ff6d1a7aa96199e21b at 2026-12-11T08:40:56Z with the three governing README blobs unchanged.

The 3,629-byte source single_mirror_bounds.py has Git blob 1d3e1f6529997dfc81a342bc4a0e1edc0cbf694d. It is recoverable from the immutable trigger using notes/r1849-native-sources.json and scripts/r1813/restore_cpp_workflow_sources.py. Artifact 16502076190, spatial-one-mirror-106, has 4,168 bytes and ZIP SHA256 19ceadde45f45638507470cd60641c50c825fc64fa9a84782da0fa2f151fc6b0. The complete standard-output SHA256 is d1b4fc8715000cf904d08139fc5c9ea2bcb4e020a84fd67bb6256e3fe19a7a68.

No optimization was used. This certificate is independent of the two completed R1833 latitude stages.


## Scope of the obstruction

The bound uses the actual initial upper mirror geodesic and its monotone polar angle. The lower free shoulder, the opposite upper free shoulder and the terminal free geometry remain arbitrary. Only the two explicitly identified opposite hard balls enter the diameter argument.

This does not exclude initial non-mirror placements or a mirror arc whose polar angle reverses. It supplies an upper bound for the actual initial marked geodesic, so a separate argument comparing nearly isometric metrics can use the stronger right side of (1) without restoring any symmetry on the opposite free shoulder.

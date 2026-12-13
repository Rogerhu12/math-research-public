# A common triangulation of the three-oval shell and a quantitative limit on the widths retained in an isometric replacement

**Proved.** Each of the eight auxiliary disks of the [three-oval shell](R940-a-closed-thick-sphere-carrying-three-full-moving-ovals-and-more-than-sixty-seven-units-of-common-metric.md) is a strict radial graph from a specified point. This gives a common labeling and a direct mesh construction of the entire unit offset. A separate two-time comparison shows what must change in a replacement of these disks. Write $W$ for the half width of the central band and $w$ for the half width of each transverse one. In the range
$$
                 0\le W\le .79,\qquad 0\le w\le .33 ,
$$
retaining the three prescribed bands, with their indicated material coordinates, in a closed motion with reach at least $.1D_0$ and relative metric error at most $.001$ requires
$$
                               W+w<.80.                                   \tag{1}
$$
For $W=.79,\ w=.33$ the required error exceeds $.17$, no matter how the disks themselves are changed. Both conclusions hold for sufficiently small smoothings in the shell proof. In particular the broad common-metric bands of area over $67.29$ there must be reduced or changed to obtain an admissible closed solution. The smaller choice $W=.25,\ w=.10$ is outside this exclusion. Its completion remains open.

## A radial chart on a true complementary disk

Use the unit offset $\Sigma=\partial(\mathcal K+\overline B_1)$ before the relative smoothing. In the positive octant put $H=(w,W,w)$ and take the part with $x\ge w,y\ge W,z\ge w$. It is exactly the remaining closed patch bordered by the three band edges. We prove it is a graph along rays from $H$ with nonnegative direction coordinates.

The point $H$ is interior to $\mathcal K$. At a surface point $P+n$ in this portion, the nearest center $P$ is in the first octant, by the coordinate reflections and uniqueness. The unit outward normal $n$ is in the cone of the shell proof. For a convex center solid the support estimate gives $(P+n-H)\cdot n\ge1$. In the other case take the order of axes used there, with the increasing width $f$ in the first coordinate, $F=f'(P_y)$ and the decreasing width $g$ in the third coordinate. In
$$
             n=(\lambda,-\lambda F+\mu G+\tau,\mu)
$$
we have $0\le\lambda\le1$. The term with $\tau$ in $(P-H)\cdot n$ is nonnegative since it uses the upper face. The term with $\mu$ is nonnegative since $g>w$ and $G=0$ below $e=.80>W$. The remaining term when active is
$$
       \lambda\big(f(P_y)-w-(P_y-W)F\big).
$$
It is bounded below by $1.70-.33-3.20(.72)>-.94$ from the same monotonicity and endpoint estimates as in the shell proof. We obtain a strict outward scalar product greater than $.06$. Thus each such ray exits once, by compactness and transversality. This argument applies at the sides of the octant by taking the indicated outward cone; a zero coordinate of $P+n$ has zero normal component in that direction by reflection. The radial graph depends continuously on time.

Use the simplex of nonnegative directions with coordinate sum one. Each boundary edge corresponds to one of the three material arcs with its end intervals removed. For example, at $z=w$ one has the $xy$ quarter with its arclength parameter running from $W$ to $L-w$. The other transverse quarter runs in reverse on the next edge, and the central quarter runs in reverse from $L_0-w$ to $w$. Radial projection carries each of these arcs bijectively onto the corresponding simplex edge. Extend this edge correspondence linearly in the direction simplex from its barycenter: for boundary direction $d$ use $(1-s)(1,1,1)/3+sd$ for $s\in[0,1]$. Lifting by the radial graph gives a disk parametrization, consistent at the three corners and along the fixed material edges of each band. This homeomorphism specifies the auxiliary meshes. Smoothness of the material parametrization used for the separate relative smoothing was obtained in the previous proof.

## Reproduction of the unit offset

The [mesh generator](../scripts/r940_mesh_the_closed_unit_offset_of_the_two_intersecting_oval_center_solids.js) uses $W=.79,w=.33$. With no arguments it prints mesh diagnostics. For example, the following writes the middle pose.

```sh
node scripts/r940_mesh_the_closed_unit_offset_of_the_two_intersecting_oval_center_solids.js 0.5 24 20 > three-ovals-middle.obj
```

The two integers are the edge subdivision count and the number of rings in the radial chart. Use the same pair in all poses. The script shares the actual boundary vertices between each patch and the three surrounding strips. For a single octant interiors are found by a scalar bisection along each ray. Membership in the offset is evaluated by minimizing
$$
 \Phi(s)=(s-Y)^2+(X-f_a(s))_+^2+(Z-f_c(s))_+^2,\qquad 0\le s\le3.20,
$$
at a first-octant query $(X,Y,Z)$. This expression uses the two horizontal interval projections at each fixed height. It suffices to test $\Phi\le1$ where all three absolute or positive-part terms are at most one. These restrictions give one closed interval or the empty set by monotonicity. On that interval the function is strictly convex. Indeed a decreasing width gives a convex squared positive-part term. For the only possible increasing width $f$, the curved part has $f''=(1+f'^2)^{3/2}/2$ and $0\le f'<.72$. Where its term is active, the second derivative of half the sum of this term and $(s-Y)^2$ is
$$
              1+f'^2-(X-f)f''>0
$$
because $X-f\le1$. The other pieces are affine in the widths and have nonnegative derivative jumps in $\Phi$. Thus the derivative bisection in the script solves the required one-dimensional minimization. The outer ray bisection uses an upper parameter of $18$, sufficient since a direction coordinate is at least $1/3$ and all three positive coordinate extents are less than six.

The resulting triangulations sample one continuous family on a fixed compact source. When one increases both counts and reduces numerical errors, the maximal spatial diameter of the image of any one parameter triangle in a radial disk tends uniformly to zero. This follows from the uniform continuity of the charts, including at the center. On each strip the width direction is exactly affine and additive, and the central arclength subdivision alone suffices. The two possible extra end intervals in the strip construction lie on the straight stations. Thus the piecewise linear interpolants converge in position. The mesh areas and volumes below are **numerical diagnostics**, separate from the proof of the tube in the previous result. With $24,20$ the meshes have $11834$ vertices and $23664$ faces, with the same indices, all edges paired with opposite orientation and Euler characteristic two.

| Time | Triangle area sum | Oriented volume |
|---|---:|---:|
| $0$ | $199.5553$ | $189.8695$ |
| $1/4$ | $238.6425$ | $278.8195$ |
| $1/2$ | $245.2977$ | $300.8500$ |
| $295/324$ | $221.5295$ | $234.5892$ |
| $1$ | $199.3919$ | $189.8807$ |

These are meshes of the closed $C^{1,1}$ model. The relative $C^2$ smoothing and the missing common-metric condition on its eight disks are distinct matters.

## The width exclusion

For any completion as in the statement use $R=.94$, forced by the two marked $x$ stations at initial distance $9.40$. Write $d_0,d_1$ for the chord lengths of any one material pair at times $0,1/2$. If $d_0<2R$ then the intrinsic distance in the initial induced metric is at most $2R\arcsin(d_0/(2R))$. Indeed the straight segment projects continuously, since its nearest-foot distances are at most $d_0/2$. All projected points are within $d_0$ of the initial foot, by the nearer-end bound. A first intrinsic distance $\pi R$ on this path would give chord at least $2R$ by projection of a unit-speed minimizing geodesic on its middle tangent. Below that length the same comparison gives the stated bound. For relative metric error $\epsilon<1$ the ratio of the two induced distances is at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$, by applying the pointwise quadratic form bounds to lengths in the same material. Therefore, writing $k=\sqrt{(1-\epsilon)/(1+\epsilon)}$, we need
$$
        d_0\ge 2R\sin\!\left(\frac{\min(kd_1,\pi R)}{2R}\right).          \tag{2}
$$

If $W+w\ge.80$, retain the pair of smaller half widths $W'=.80-w,\ w'=w$. Here $.01\le w\le.33$. Use the central quarter in $xz$ at arclength $2.10$ with $y=W'$, and the $xy$ quarter at arclength $2.00$ with $z=w$. Both arclengths start at the positive $x$ station. Denote the central coordinates by $(x_i,z_i)$ and the transverse ones by $(X_i,Y_i)$. Then
$$
     d_i^2=(x_i-X_i)^2+(Y_i-.80+w)^2+(z_i-w)^2 .
$$
The following values have error less than $.0001$ in each coordinate, also after sufficiently small rounding.

| Time | $x_i$ | $z_i$ | $X_i$ | $Y_i$ |
|---|---:|---:|---:|---:|
| $0$ | $3.63080$ | $1.46000$ | $4.07826$ | $1.75874$ |
| $1/2$ | $3.07980$ | $2.10000$ | $3.07460$ | $1.99999$ |

For reproduction use the unrounded formulas. The initial central arc has reached its last straight and the middle one is $.02$ into its turn. For the transverse quarter at either time, after the first turn of magnitude $-u$ the straight contribution has length $s-.80+u$ at arclength $s$. The coordinates there are
$$
              (p-1+\cos u,\ .80-\sin u)
                       +(s-.80+u)(\sin u,\cos u).
$$
In (1) of the three-oval proof the roots lie in $(-.950482,-.950480)$ and $(-.004510,-.004507)$ by substitution. The stated coordinate bounds follow, for example with the trigonometric series used there.

On the whole width interval the difference
$$
                 1.88\sin(d_1/1.88)-d_0
$$
is strictly concave in $w$. In detail, $1.76<d_0<1.81$, $2.33<d_1<2.42$, and $|d_0'|<.31$. These bounds follow from the table and the affine coordinates. Each distance satisfies $d_i''=(2-d_i'^2)/d_i$, so $d_0''>1.05$ whereas the second derivative of the sine term is at most $.34\cdot 2/2.33$. At $.01$ and $.33$ the difference exceeds $.0026$ and $.0087$, respectively, by the same coordinate intervals. The middle-time distance is below $\pi R$. For $\epsilon=.001$, replacing $d_1$ in the sine by $kd_1$ costs less than $.001\cdot2.42\cdot.34<.00083$. Thus (2) fails for all these widths. This proves (1).

For the broad choice use the same two arcs at arclength $2.25$ on each, with $y=.78,z=.32$, respectively. The same formulas, with the middle central turn now $.17$ past its start, give $d_0<1.66,\ d_1>2.42$. The intrinsic distance at the first time is at most $1.88\arcsin(1.66/1.88)<2.035$, so necessarily
$$
         \epsilon>\frac{2.42^2-2.035^2}{2.42^2+2.035^2}>.17 .
$$
The exclusions use only the two prescribed positions with the same marks. They apply to any filling of the remainder at the indicated reach, regardless of the radial correspondence used in the auxiliary meshes.

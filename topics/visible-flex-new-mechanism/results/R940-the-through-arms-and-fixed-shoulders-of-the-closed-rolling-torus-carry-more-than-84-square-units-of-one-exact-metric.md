# More than 84 square units of one exact metric on the closed rolling torus

**Proved by a width calculation and whole-motion clearance bounds.** The [closed rolling torus](R940-a-smooth-closed-rolling-torus-keeps-the-inner-shoulders-both-waists-and-four-complete-through-arms-exactly-isometric.md) admits much larger exact parts in the same units. In particular the arms now start across widths $3.170$ and $2.416$ at the fixed shoulders. The transverse arms have a second broad region reaching width $1.88$ during their moving bend. The waist and all these arms with the stationary inner wall and enlarged shoulders carry one metric on area greater than **$84.10$**, including over $24.01$ on the extruded arms alone. The smooth closed movie retains $D_0<9.996$, reach at least $1.0005$ at all times and the marked and unmarked bounds $3.003$ and $1.046$.

This is an enlargement **on the same solid** before smoothing. We choose the exact smoothing neighborhoods and material charts on the enlarged parts. There are still eight smooth disks outside this metric prescription.

## Material region

Use the entire notation of the preceding construction, including
$$
 s=1.001,\quad C=2.012,\quad H=2.12,\quad A=2.0142,\quad B=2.0141,
 \qquad L_x=4.04,\quad L_y=2.90.
$$
For each upper arm, measure $u$ in true meridian arclength from the outer waist, and put
$$
 T_i=L_i+\pi s/2,\qquad j=T_i-u,\qquad i=x,y.
$$
In the unsmoothed product the station $u=T_i$ is the start of the final horizontal segment from the corner of axial radius $A$ toward the join at $B$. Use $0\le u\le T_i$ and also continue $A-B$ more units to the join, retaining the same end width there. Reflect below and on the two horizontal axes.

Use these transverse half-widths
$$
 W_x(u)=\max\{.009,\min(1.585,1.772-.48j,3.92-2.49j)\},
$$
$$
 W_y(u)=\max\{.012,\min(1.208,1.252-1.91j),w(u)\}.
$$
The function $w$ interpolates the following table linearly and stays at $.012$ thereafter.
$$
\begin{array}{c|rrrrrrrr}
 u&0&.806&.965&1&1.2&1.34&1.445&1.46\\ \hline
 w&.315&.315&.93&.94&.624&.31&.043&.012
\end{array}
$$
Keep the outer waist belt of heights $|z|\le .006$. For the two fixed horizontal shoulders take the convex polygon $V$ with vertices
$$
 (\pm B,\pm1.585),\qquad (\pm1.208,\pm B),
$$
omitting the inner hole $D_i$ of the preceding construction. In formulas for the hole the subscript $i$ retains its meaning of inner, independent of the axis. Include the entire rounded inner shoulders and wall. In particular the original positive-width closed meridians through the flat inner tips are retained.

## A bound from the prescribed perimeter

As before use $a,b$ for the $x,y$ intercepts of the core waist, $X,Y$ for the maximum axial radii at the corners, and $p=X-.006,\ q=Y-.006$. Write the moving diagonal as
$$
 m x+y\le c_*,\qquad m=q/p
$$
in absolute horizontal coordinates. Since the quarter perimeter $P=5.5515$ is less than $a+b$, we have the following usable lower bound without numerical inversion for the diagonal adjustment,
$$
 c_*\ge\max\left\{.007(1+m)+q,\
 ma+b-\frac{1+m+\sqrt{1+m^2}}2(a+b-P)\right\}. \tag{1}
$$
The first term is the unadjusted cut. For the second, if $c_*\ge ma+b$ the inequality already holds. Otherwise, intersect the axial rectangle with this cut alone. The two tips are inside the cut. The reduction in quarter perimeter from $a+b$ is
$$
 (ma+b-c_*)\,\frac{1+m-\sqrt{1+m^2}}{m}
 =\frac{2(ma+b-c_*)}{1+m+\sqrt{1+m^2}}.
$$
The actual waist lies inside this polygon, so that reduction cannot exceed $a+b-P$. This proves (1).

## Centers belonging to the actual solid

At a meridian label $u$ let $r,z$ be the axial radius and nonnegative height of the **interior** radius-$s$ center before smoothing. It suffices to put that center at all transverse distances up to the proposed half-width in the original solid, with every constraint apart from the axial profile and its top strictly inactive. This is because its axial direction, including the whole corner cone, then gives the exterior normal inequality proved for the solid. Offsetting by $s$ in this direction gives the exact extruded meridian at the prescribed station.

With the row's profile angle $\phi_i$ and station $Q_i=L_i+s\phi_i$, we have throughout
$$
 r\le\min\{X_i,A+\max(0,Q_i-u)\sin\phi_i\},\qquad
 z\le\max\{Z_i,H-\max(0,Q_i-u)\cos\phi_i\}. \tag{2}
$$
Indeed $Q_i$ is the end of the sloped segment, starting the radius-$s$ turn about $(A,H)$. On the sloped part the linear expressions are exact, while before it both coordinates are bounded by those of the first core corner. On the last turn the center is $(A,H)$. We also use
$$
 r\le a_i+C\left(1-\cos\left(\min\{1.4,\max(0,(u-h_i)/(C-s))\}\right)\right). \tag{3}
$$
This holds by following the outward bend and then using the fact that its final radius is maximal and $\beta_i<1.4$.

For a tested upper width $W$, the diagonal gives the tests $c_*-mr>W$ on $x$ and $(c_*-r)/m>W$ on $y$. In both cases check
$$
 \sqrt{r^2+W^2}<R,\qquad \sqrt{r^2+W^2+z^2}<S.
$$
The fixed-direction plane requires $r+.4W<X+.005$ on $x$ or $W+.4r<X+.005$ on $y$. In the former test $X-r$ is automatically nonnegative. The perpendicular axial inequality holds since all transverse distances are at most $1.585<A$, and the hole is strictly separated since $r\ge A$. These bounds also prove the flat extension through $B$ by decreasing $r$ on $[B,A]$ with height $H$ and the same width. At the top and bottom they give the entire polygon $V$ by convexity of the section before cutting out the hole. The polygon contains $D_i$ and its collar of outward width $B-2.014$ by the four axial bounds and the distance of the four oblique sides from the origin, exceeding $2.2$.

## Finite cover

Run [the width checker](../scripts/r940_widen_each_through_arm_into_the_eight_actual_disks_of_the_rolling_torus.js) at commit `9565aba0425d0e210d4ba57fb5f04b02dbe35cb1` under Node without arguments. The V8 single JSON line, including LF, had SHA-256 `195dc58a27780efc5f4d1e99622f8064802dd65ae4c5588035ed5e83a3151e67`. This uses the preceding 4096 time intervals and the same padded extrema and root signs. In every interval use the lower and upper bounds $l,m_+$ on $q/p$ from padded corner radii. In (1) take lower values for positive terms and upper values for factors of the subtracted product. This gives the lower bound called $b$ in the code. The two diagonal tests use $m_+$ in the product or denominator. The latter test is only accepted when the numerator is positive.

Use the smallest and largest slope angles from the monotone coordinate bounds on $X_i-A,H-Z_i$. After bisection, only signs of
$$
 (X_i-A)\cos v-(H-Z_i)\sin v
$$
at the two padded angle arguments are used. The smallest angle is used for the lower bound $q_0$ on $Q_i$, and the largest for an upper bound $q_1$. The upper sine and lower cosine in (2) can use the same corner coordinates normalized by the slope length.

Partition $[0,T_i]$ from zero by steps of $1/1024$, shortening the last interval. The shoulder width increases with $u$, and the extra transverse width $w$ has its only peak at $u=1$, so endpoints and that peak suffice. Over a closed station interval use (2) with the smaller $u$ for the radial bound, the larger $u$ for the height, and the corresponding upper and lower choices for $Q_i$. Use (3) also on $y$ for intervals starting below $1.5$, using the larger $u$ and lower $h_i$. Each computed radial and height bound can be used directly in all the above monotone tests. For the fixed-direction $x$ test use zero as an additional lower bound for $X-r$.

The two station counts are 5748 and 4580. On the resulting $42\,303\,488$ space and time cells the minimum slope angle sign residual exceeded $6.289\cdot10^{-7}$. The minimum clearance over the remaining tests on the $x$ arm exceeded $.00007885$ and on the $y$ arm exceeded $.00064839$.

For the arithmetic use the binary64 bounds of the original solid checker. The same 12-step Taylor bounds hold up to the new bisection arguments below $1.59$ with error less than $10^{-13}$ by the absolute term sum $\exp(1.59)$ and the omitted terms. The angular sign residuals cost less than $10^{-11}$ in arithmetic, with the padded corner enclosures themselves taken as exact inputs. In the normalized slope components the denominator exceeds $.1$ since $X_i-A>.62$. The ratios for $l,m_+$ have denominators above $2.6$, and $m_+>.4$. All operations here are on bounded coordinates, with the longest affine width interpolation having inverse interval length less than 67. The errors in $T_i$, the endpoint choices and the width bounds are less than $10^{-11}$ using $1.5707963267948965<\pi/2<1.5707963267948967$. The last station and width bounds have explicit $10^{-8}$ outward padding. The remaining evaluations of (1) through (3) and the clearance tests cost less than $10^{-9}$ by at most 100 operations on inputs below 20, the stated denominator bounds and the norm inequality. The explicit $10^{-8}$ pads and sign guards suffice.

## Simultaneous smoothing and area

All strict clearances persist on slightly larger relative neighborhoods by compactness. In particular the entire added transverse width at the waist lies on a straight waist tip with room to spare, constant in height until past the waist belt. At the other end the extra widths are constant on positive intervals extending past the axial join with the planar polygon. The interior centers make the extrusions actual open level charts, so distinct strips cannot meet away from their indicated overlaps. For the perpendicular arms one can also use that an outer strip has axial coordinate at least $B$ and transverse coordinate below $1.59$. Thus the smooth replacements and distance blending of the closed construction work on the enlarged charts. The planar polygon can lose arbitrarily little width to smoothing at its inner edge. At the axial joins flat neighborhoods on both sides are preserved. The time-independent widths in the arclength charts give the prescribed exact metric after the length adjustment, with a common material extension over the remaining disks by the previous argument.

Let $P_i$ be the perimeter of the fixed hole. Its small convex summand contains the convex hull of $(\pm.006,\pm.005)$ and $(\pm.005,\pm.006)$, so
$$
 P_i\ge 2\pi(2.008)+.040+.004\sqrt2 .
$$
The area of the fixed wall and both rounded shoulders before smoothing equals
$$
 2H(P_i-2\pi s)+2s\big((\pi/2)P_i-2\pi s\big)>54.2488.
$$
This integrates the parallel perimeters on the quarter-circle rounds. The two planar parts add at least
$$
 2\left(4B^2-2(B-1.585)(B-1.208)-\pi(2.017)^2\right)>5.50738.
$$
Direct integration of the piecewise linear functions gives
$$
 \int_0^{T_x} W_x>1.93781,\qquad
 \int_0^{T_y} W_y>1.06447.
$$
For example the three shoulder breakpoints for $x$ in the variable $j$ are $.187/.48,\ 2.148/2.01,\ 3.911/2.49$ and the two for $y$ are $.044/1.91,\ 1.240/1.91$. The eight exits including both signs of transverse coordinate contribute eight times the sum of the integrals. The waist belt outside these arms contributes
$$
 8(.006)(P+s\pi/2-.009-.315)>.32639 .
$$
The sum exceeds $84.1008$. The smooth charts converge with first derivatives, so for sufficiently small fixed smoothing widths the exact part has area greater than $84.10$. Its complement still has eight disk interiors, as the widened arms and the common collars have the same cyclic attachments.

# A fixed developed valley and its two-sided thickening through four moving cells

**Proved.** Replace the initial cross sections as well as the motion of the [four equal sleeves](./R940-four-independent-copies-of-one-translating-radian-sleeve-with-only-local-normal-tests.md). There are smooth closed sphere movies with four independent clocks and
$$
           D_0<9.89,\qquad {\rm reach}>1,\qquad
           \delta_{\rm mat}>3.002,\qquad \delta_{\rm E}>1.39.
$$
Here and below use the all-zero and all-one clocks for the displacements. The films preserve the material area form, volume and total signed mean curvature. Both full caps, three full intermediate rings of positive width, and two side walls of width $.14$ along the entire system have a common metric. These walls are flat. One remaining upper patch can be repeated by reflection and copying. Its common metric is still open.

The material **core** now also has one fixed metric over its entire area, with a middle valley in each of the eight upper or lower boundary arcs. Each such arc gains more than $.37$ over a straight development, at the same fixed axial arclength. The core is an auxiliary sheet inside the sphere. Its tubular boundary has a different metric. The construction changes the input responsible for the [constant-section shortcut](./R940-each-one-radian-cell-needs-a-different-roof-even-with-arbitrary-turn-distribution-and-a-new-fixed-cross-section.md). No sufficiency of the extra length for all endpoint tests is asserted.

## Developing the auxiliary sheet

Use the notation of the four sleeves, changing the constants to
$$
 B=2.34,\quad L=2.12,\quad p=.017,\quad b=1.01,\qquad H=.87.
$$
Each axis has length $S=B+L+2p=4.494$. Realize the same formula for $P(q)$ exactly as there, with $0\le\kappa<.4285$ and total turn one. In particular the end germs are straight, identical and of positive length. In coordinates $s$ along the local axis $C(s)$, and height along the perpendicular unit $W$, use the sheet
$$
             C(s)+yW,\qquad 0\le s\le S,\quad |y|\le h(s).
$$
Its intrinsic metric is $ds^2+dy^2$ on a fixed domain. Put $m=S/2$, $u=2.229$, $c=.246$, $\mu=.528$. Use the odd slope variable about the middle
$$
 w_0(s)=\begin{cases}
     (c/\mu)\sinh(\mu(s-m))& |s-m|\le u,\\
     0&\text{otherwise}.
 \end{cases}
$$
To make $w$ smooth, multiply the hyperbolic sine by an even cutoff equal to one until just short of $u$, decreasing to zero by $u$. The transition width can be arbitrarily small and fixed. Set
$$
                  h(0)=H,\qquad h'=w/\sqrt{1-w^2}.
$$
Thus $h(S)=H$ as well. The two steep resets have **nonpositive** derivative contribution to $w'$. This sign matters in proving the rolling radius. The sheet is a rectangle near its ends.

The [integer calculation](../scripts/r940_four_narrow_waists_diameter_and_height.js) gives $|w_0|<.685$ and
$$
 \int_m^{m+u}\frac{w_0}{\sqrt{1-w_0^2}}\,ds<.782,\qquad
 2\int_m^{m+u}\left(\frac1{\sqrt{1-w_0^2}}-1\right)\,ds>.374 .
$$
It uses 4096 monotone subintervals with right and left sums respectively. The unit is $10^{-24}$, the arguments of sinh are below 1.18, and the Taylor recurrence is truncated after degree 40. Even allowing the initial argument truncation, the propagated error is below $10^{-18}$ by summing the factorial tails and bounding products of subsequent recurrence ratios by $\exp(2)$. All terms have positive sign so rounding down gives a lower bound, and $10^{-16}$ added after the slope calculation covers the upper error. Integer square roots round down, with one unit added for the upper direction. The same final guard covers the remaining divisions. In particular $.088<h\le H$, and by taking the cutoff sufficiently narrow the gain in edge length still exceeds $.37$.

## A one-sided curvature rule for a sheet with variable height

Set $\rho=2.015$. We show that the **closed sheet of a single cell**, including its four boundary corners, has reach at least $\rho$. The following conditions suffice:
$$
 S+2H<\pi\rho,\quad
 \kappa<1/\rho,\quad
 \kappa^2(1-w^2)^2+\max(w',0)^2<1/\rho^2 .                    \tag{1}
$$
For the given data $S+2H=6.234$. Away from the resets the last left side is bounded by
$$
      .4285^2(1-z)^2+c^2+\mu^2 z,\qquad z=w^2.
$$
On a reset $w'\le\chi c\cosh(\mu(s-m))$ where $\chi$ is the cutoff, so the same upper bound holds for $z$ formed with the actual slope. This convex polynomial is less than $.495^2$ at both ends of $[0,.685^2]$.

Here are details of the local and distant argument. Two sheet points can be joined by a constrained shortest path in the development. Its length is at most $S+2H$ by going via the axis. A shortest path can be taken monotone in the longitudinal variable since a piece returning to the same station can be replaced by the vertical chord. For equal stations just take this chord. For distinct stations there is a $C^{1,1}$ minimizing graph, straight off the obstacles $y=\pm h(s)$. At almost every upper contact its second derivative in the graph variable agrees with $h''$ and is nonnegative, and at almost every lower contact it agrees with $-h''$ and is nonpositive.

For a proof take a uniform partition between the two given stations. Choose heights on it minimizing the sum of the segment lengths, subject to the two constraints at each vertex. The slopes across a free vertex agree. At upper contact the left slope is no larger than the right by downward variation, while the left slope is at least the preceding secant slope of $h$ and the right one is at most the following secant slope. This bounds their difference by $\|h''\|_\infty$ times the mesh. At lower contact the signs reverse. Slopes are uniformly bounded by the mean slope and these difference bounds. Linear interpolation of the slopes through cell midpoints has a uniformly Lipschitz limit along a subsequence, giving the claimed minimizing graph. Indeed the limiting graph is feasible and every feasible monotone competitor bounds the polygonal minima from above by sampling. Off contact it is straight, and on a neighborhood disjoint from lower contact it is convex, with the reverse conclusion away from upper contact. The derivative identifications follow at density points of the contact sets by differentiating equality.

In space the straight developed parts have curvature at most $\kappa$. Along a contacting edge the tangent makes an angle $\alpha$ with the axis direction, with $\sin\alpha=w$ at the upper edge. Its two orthogonal curvature components have magnitudes $\kappa\cos^2\alpha$ and $|w'|$. Only $w'\ge0$ can be active on contact sets of positive measure. The same holds for the reflected edge. Thus the spatial unit tangent has speed at most $1/\rho$ almost everywhere. No upper bound on $-w'$ is needed.

For any unit outward normal-cone vector $n$ at the starting point $X$, including any perpendicular to the sheet in its interior, let $Z=X+\rho n$ and let $\gamma$ be the unit-speed path just found to any other point. With $f=|\gamma-Z|^2-\rho^2$ one has
$$
 f(0)=0,\quad f'(0)\ge0,\qquad
 f''\ge2-2|\gamma-Z|/\rho\ge-f/\rho^2.
$$
The sine kernel is nonnegative through length $\pi\rho$, so $f\ge0$ to the endpoint. Equivalently all the outward balls are empty. By strictness at every smaller radius this proves uniqueness of the foot there, including for normals at corners. This proves (1).

## Global rolling and the smooth outer surface

The same empty-ball conclusion applies to the **assembled** sheet. To see this, consider all points obtained by moving a distance less than $\rho$ along a normal of the assembled sheet from a station within a cell. At interior joining sections the admissible normals have zero longitudinal component. At a terminal end they may additionally point forward, including at its two corners.

Write $\theta$ for the local axis angle. At interior stations normal vectors are combinations of $N_\theta$ and, only on the upper or lower rim, a nonnegative multiple of
$$
                 -w T_\theta\ \pm\sqrt{1-w^2}W .
$$
Before station $m$, the latter has nonnegative projection on $T_0$. Moreover $C_x(s)>\rho\sin\theta$ for $s>0$, by differentiating the difference. On $[m,2.50]$ we have $|w|<.064$, $C_x>1.91$, and $\rho(\sin1+.064)<1.83$. Beyond $2.50$ one has $C_x>2.05$. The axis bounds follow in the limiting motion from the earliest turn at $q=0$, which minimizes $C_x$ at each station, then by uniform convergence. Hence all these offsets lie strictly forward of the entrance plane for positive stations. Reversal of station and reflection of the coordinates give the same separation at the exit for the interior normals, using the symmetric height. At the exit itself the optional end cone stays on or beyond its plane.

As in the four-cell proof, the first joint has $P_x>3.14$. The second cell's base in the rotated coordinates has first component bounded below by the lesser of its entrance and exit values, since $\cos(1+\theta)$ changes sign at most once from positive to negative. Even subtracting $\rho$ at this minimum gives more than $-2.74$ by
$$
 B(\sin2-\sin1)+p(\cos1+\cos2)+L\cos2-\rho>-2.74 .
$$
Thus the two cells lie on opposite sides of their common normal section and their offsets stay on the correct side of $x=0$. This includes the free terminal cones. Across mirror halves the only intersection is the identified section. Applying the single-cell uniqueness argument within each cell proves injectivity of all these normal vectors of length below $\rho$. A nearest foot always gives such a vector by the first variation, so this also proves that the distance to the sheet along any of these vectors equals its length.

Take the boundary of the $b$ neighborhood of the entire sheet. Interior normal intervals of lengths below $b$ and exterior ones of lengths below $\rho-b$ are injective. This level is a closed embedded sphere. For example in the single-sheet coordinates its pieces are the two normal faces over the interior, semicircles over boundary arcs, and spherical sectors over the four corners. They form the boundary of a disk thickening and are identified only along their common edges. Its unit normal is the radial vector from the sheet divided by $b$. One can see the $C^{1,1}$ regularity directly: on any closed subinterval of distances in $(0,\rho)$ the nearest projection is Lipschitz by adding the two empty-ball inequalities, and the distance is continuously differentiable with gradient equal to the unit radial vector by the unique minimum. All estimates are uniform in the independent clocks.

To obtain spatial smoothness convolve the distance to the sheet near level $b$ with a smooth nonnegative radial kernel of small support, integral one, and take the same level. On a fixed neighborhood the functions converge in $C^1$ uniformly. One has a strict second derivative margin even across the joins. At a point of distance $d$ the distance function is supported from above by distance to its foot and from below by $\rho$ minus distance to the corresponding empty-ball center. Consequently its Hessian where defined lies between $-I/(\rho-d)$ and $I/d$. The inequalities hold almost everywhere and persist in convolution with the bounds on the support. Since $\rho-b=1.005$ and $b=1.01$, all absolute surface curvatures are strictly below $.999$ with room to spare. Distant normal collisions at radius $1.001$ are excluded by compactness and injectivity before smoothing. For nearby points the normal chord bound follows from this curvature margin on short geodesics, exactly as in the four-cell construction. The same proof allows further uniformly small smooth corrections. Convolution is continuous in the clocks in every fixed spatial norm. It acts on identical straight joining germs identically, and on the terminal neighborhoods up to the prescribed translations.

The common vertical walls may be kept exactly. In a fixed neighborhood of $|y|\le .07$ on each face away from the end caps, the unsmoothed level has the smooth formula $C\pm bN+yW$, since $\min h>.088$. Retain that formula in the moving part of each cell, returning to the convolved surface within the common straight end germs and outside the selected height range. Use normal graphs on this smooth region with fixed cutoffs. The change is uniformly small in $C^2$ there. The common lengths along the two moving walls use station $s\mp b\theta$, and match the end coordinates since the terminal angles are fixed. The transition at a rigid end is identical in its local frame for all clocks. This proves the assertion on the connected exact portion.

## Integral identities and their preservation

Before smoothing, over the two interior faces of a cell the area contribution at level $r$ is twice the area of the developed sheet, by cancellation of the factors $1\mp r\kappa$. On the upper edge put $\sin\alpha=w$, $V=-w T_\theta+\cos\alpha\, W$. The remaining semicircular surface on that side has parametrization
$$
 C+hW+r(-\cos\beta\,N_\theta+\sin\beta\,V),\qquad 0\le\beta\le\pi .
$$
Its metric is
$$
 (\sec\alpha+r\kappa\cos\alpha\cos\beta-r\alpha'\sin\beta)^2ds^2
       +r^2(d\beta-\kappa w\,ds)^2 .                                  \tag{2}
$$
This follows by resolving the two derivatives in the orthonormal frame of the edge tangent and circular tangent. The factor in parentheses is positive by (1) for $0<r<\rho$. Integration over $\beta$ leaves $\pi r\sec\alpha-2r^2\alpha'$. The last term integrates to zero over the cell. The lower copy gives the same result. Thus the whole cell area is independent of clock for **every** such $r$. Integration from zero to $b$ gives the volume with the end sections closed by plane disks. Half the derivative at $b$ gives the signed total mean curvature of the curved side, taking the sphere-positive convention. These operations follow by the radial parametrization, which sweeps each part once. Edge sets have area zero and matching tangent planes on the regular level. All end cap contributions are constant.

Smoothing and the wall cutoffs change each integral by a uniformly vanishing amount. For the mean curvature use smooth convergence off the finite joining curves, the uniform curvature bound and the uniform local graph area bound on shrinking neighborhoods of those curves. Equivalently one may take a converging subsequence of clocks for the same argument. One can correct the three integrals on each cell. Place two upper controls in the circular part in a fixed end-frame region where $\kappa$ is common and positive, $h=H$ and $w=0$, at different angles. The two curvature pairs have one entry $1/b$ and distinct other entries. Place a third on a face away from the wall and away from the joins, with one zero curvature and the other different from $1/b$, choosing the outer face. These choices are available between the prescribed germ and station $.017$ by the positive common end density, with the germ trimmed sufficiently. The rows $(1,2\mathcal H,K)$ are independent, because only the first two lie on $K=(2\mathcal H-1/b)/b$. The same holds after averaging over suitably small smooth supports and after smoothing. Use reflected pairs of controls. The three first variations for volume, area and total mean curvature are integrals against exactly these three entries. The implicit function theorem restores the unsmoothed values by uniformly small coefficients, preserving the strict geometric margins.

Finally choose material labels on one cell extending the prescribed walls and collars. For example, for a sufficiently small clock increment use normal projection between the smooth levels. On the smaller prescribed parts use the specified identification, interpolating the small difference in a collar inside the corresponding coordinate charts. This can be done by interpolating the tangent vector of the short exponential displacement on the target with a cutoff, so the resulting map stays a diffeomorphism by $C^1$ closeness. A finite subdivision and composition gives continuous labels in spatial $C^2$, respecting the height reflection. The area difference in each unpaid upper patch has integral zero since the two patches are mirrors and the prescribed part is isometric. Apply the compactly supported rectangular divergence correction of the [tall U](./R940-two-isometric-corridors-join-both-complete-caps-of-a-tall-closed-moving-U-through-one-negative-and-one-flat-side.md) and reflect it below. Use that cell with each independent clock.

## Quantitative marks

The diameter part of the integer calculation above uses the 64 chords per unit arc and the same bounds as in the four-cell proof. The maximum vertex distance is below $7.661$, hence the initial limiting axis diameter is below $7.662$. Thus
$$
 D_0\le\sqrt{7.662^2+1.74^2}+2.02+o(1)<9.89.
$$
The two rigidly marked cap equators give an increase of half separation $L(1-\cos2)>3.002$. The last right terminal center has first coordinate greater than $2.419+3.002$ and its outer equator adds $b\sin2+o(1)$. Subtracting half the initial diameter proves the image bound. All choices can now be fixed at strict margins.

Formula (2) displays the unpaid part of the metric explicitly. Despite fixed area and fixed developed boundary length, it still contains the moving curvature in two components. Replacing this portion or its initial design is necessary for a full solution.

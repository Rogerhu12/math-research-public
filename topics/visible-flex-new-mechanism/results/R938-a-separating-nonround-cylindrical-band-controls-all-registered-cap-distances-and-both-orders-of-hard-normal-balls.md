# An exact nonround cylindrical band gives all-phase distance and two-sided normal-ball constraints for two registered caps

**Status.** Proved for any embedded separating band with the material coordinates specified below. The two annuli joining the band to the caps have independent metric, curvature and normal-ball conditions.

## The physical cylinder and its three shape components

Fix $0<e<1/3$, a material radius $P>0$, an axial length $b>0$, and a proper orthogonal frame $R$. In the horizontal plane use $w=\exp(iu)$ and set

$$
g_e(u)=e/w+(1-e^2)\operatorname{atanh}(\sqrt e\,w)/\sqrt e,
\qquad X(u,z)=c+R(P\Re g_e(u),P\Im g_e(u),z),\quad |z|\le b/2.
$$

The analytic branch of $\operatorname{atanh}$ is its power series on the unit disk. Direct differentiation gives

$$
g'_e=i w(1-e/w^2)/(1-ew^2),\qquad
|g'_e|=1,\qquad
\theta'=1+4\Re\frac{e w^2}{1-e w^2}.
$$

Here $\theta$ is the tangent angle. Its derivative lies between $(1-3e)/(1+e)$ and $(1+3e)/(1-e)$ and has mean one. The tangent therefore makes one positive turn. The tangent lines are supporting lines of a simple strictly convex oval, as follows also by integrating the signed transverse derivative on either arc between its parallel supports. The interval of tangent angles, with the same orientation, gives all its supporting directions. Writing $n=-i g'_e$, the quadratic form for $N=R(n,0)$ and $II_{ij}=N\cdot X_{ij}$ has values $0,0,-P\theta'$ in the order $zz,zu,uu$. In particular $P\langle II_{uu}/P^2\rangle=-1$, while the mixed shape vanishes. The two parallel offsets of the oval have positive curvature-radius functions $P/\theta'\pm r$ whenever $r<P(1-e)/(1+3e)$. Their disjoint normal fibers through every intermediate offset give this two-sided tube radius for the section and its full straight cylinder. For instance, the smaller parallel bounds a convex set and the original body is its parallel body at distance $r$; outward normals at fixed positive distance are unique by convex projection. This also controls pairs at different heights, since the height difference adds its square. The product metric is exactly $dz^2+P^2du^2$ on the whole band.

## All relative phases at once

Let a closed embedded two-sphere contain this annulus between disjoint marked boundary circles $A$ and $B$ on opposite sides. For arbitrary labels $a,d$ let $Z_-(u)=X(u,-b/2)$ and $Z_+(v)=X(v,b/2)$. Every surface path from $A(a)$ to $B(d)$ has length at least

$$
M(a,d)=\min_{u,v}\{|A(a)-Z_-(u)|+
     \sqrt{b^2+P^2d_{S^1}(u,v)^2}+|B(d)-Z_+(v)|\}.
$$

Take its first arrival at the upper boundary of the separating band, then its last visit to the lower boundary before that arrival. The intervening subarc lies in the product cylinder. Lifting its angular coordinate proves the middle bound, including arbitrary windings. The other two pieces pay their Euclidean chords independently. This argument also applies to paths that first enter the opposite hard region and return.

For any rotational comparison having meridian length $L$ between those two circles and relative metric upper factor $1+\varepsilon$, its registered meridians give

$$
\min_{\sigma=\pm1,\ \gamma\in S^1}\max_{a\in S^1}M(a,\sigma a+\gamma)
\le \sqrt{1+\varepsilon}\,L .
$$

The two circle labels here are the original material labels. A phase bin and an individual label cell play distinct roles. It suffices for a rigorous lower bound to sample the first material label at the center of each cell, cover the second by the appropriate whole angular cell for the common phase bin, then minimize over all choices of the two whole intermediate cells. For middle cells of half-width $h$, replace the angular distance of their centers by $(d-2h)_+$. For representative points within certified Euclidean radii $e_x,e_y$ subtract both radii from each physical chord before taking integer lower bounds. Exact finite minimization and maximization in this order preserve the bound.

## A whole axial interval in each ordered normal-ball test

For any protected point $Y$ with unit normal $N_Y$, write $(Y_h,Y_z)=R^T(Y-c)$ and $(V_h,V_z)=R^TN_Y$. Set $I=[-b/2,b/2]$, $D_I(t)=\max(0,|t|-b/2)$. For each $u$ and sign $j=\pm1$, the two exact minima of squared distances from the appropriate radius-$r$ tangent-ball centers are

$$
|Y_h-Pg_e(u)-jr n(u)|^2+D_I(Y_z)^2,\qquad
|Y_h+jrV_h-Pg_e(u)|^2+D_I(Y_z+jrV_z)^2 .
$$

Indeed projection onto $I$ minimizes the squared axial distance. Testing both expressions against $r^2$ for every $Y,u$ pays both orders and both normal signs between the whole hard piece and the entire band. The same proof handles reflected caps, with their actual world positions and reflected normals. A fixed hard patch of intrinsic cell radius $h$ and normal Lipschitz bound $K$ costs $h$ for positions and $(1+rK)h$ for its ball centers. A cylinder angular cell of half-width $k$ costs $Pk$ for its position and $(P+r(1+3e)/(1-e))k$ for its ball centers. These are costs on distance before squaring.

For fixed $R,e,r$ this pair calculation also gives a convex inner design for the *finite changes* in cylinder center $c$, section scale $P$ and length $b$. At a certified hard cell center take $y$ to be the hard position or the hard ball center. Write $q=R(g_e(u),0)$ and $n_w=R(n(u),0)$. Set $o=jr n_w$ for a cylinder source and $o=0$ for a hard source. For any fixed unit witness $d$ the affine inequality

$$
d\cdot(y-c-Pq-o)-(b/2)|d\cdot R e_z|\ \ge\ r+E
$$

suffices on both entire cells with the corresponding preceding distance cost $E$, affine in $P$. Different pairs can use different directions. At the center of a cell a nonzero closest-point difference furnishes the optimum direction by projection onto the closed axial segment. In addition, support against every plane of a prescribed diameter polytope is convex in $(c,P,b)$, and $P>r(1+3e)/(1-e)$ secures the cylinder's own tube. These joint conditions preserve the complete hard positions and leave curvature and nonlocal pairs in each connecting annulus to be established from its own spatial map.

The implementation of the circular interval cover and its exact integer min-plus calculation is [the all-phase reader](../scripts/r938_bound_the_distances_between_all_marked_hard_rim_pairs_through_an_exact_nonround_cylindrical_band.py). The two curved radial segments and their hard and middle shape-mean anchors are implemented in [the registered clock](../scripts/r938_select_two_positive_radial_metric_segments_with_an_exact_prismatic_middle_latitude_and_three_shape_mean_anchors.py).

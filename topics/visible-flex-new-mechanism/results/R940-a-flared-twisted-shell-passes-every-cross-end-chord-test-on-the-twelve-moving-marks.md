# A flared twisted shell passes every cross-end chord test on the twelve moving marks

**Proved.** There is a continuous family of smooth embedded spheres with
$$
 D_0<9.946,\qquad {\rm reach}>1,\qquad
                   \delta_{\rm mat}>.303D_0,\qquad \delta_{\rm E}>.006 .
$$
Both changes occur at the last pose. It has the two moving rigid end patches of the [travelling twist](R940-a-travelling-twist-on-a-fixed-box-preserves-every-parallel-volume-and-keeps-the-twelve-end-marks.md), up to arbitrarily small common rounding of the patches. For each of the 36 pairs $P,Q$ with one of the twelve marks on each end, we obtain for **every two poses** $t,u$
$$
       d_{S_t}(P_t,Q_t)>|P_u-Q_u|+.05.                                     \tag{1}
$$
Here $d_{S_t}$ is the shortest path distance on the entire surface. Thus in particular there is no shortcut between the two lower corners in any pose. The conclusion also holds on positive-size neighborhoods of the marks with a slightly smaller margin. These spheres have a common metric on the two marked caps. A common metric on the free annulus is open.

## 1. Cross sections with a fixed middle

Write $\xi=(x,z)$ transverse to the $y$ axis and $Q_q$ for the positive planar rotation through $q$. Use
$$
 a=1.74,\quad H=2.9,\quad b=1.01,\quad B=2.26,\quad
              T=.318(2H)/\pi,\quad -T\le q\le T-.01 .
$$
The end rectangles and larger fixed disk are
$$
 K_\sigma=Q_{\sigma q}([-a,a]\times[-B,-b]),\quad
 C=(0,-2.15),\qquad M=\overline B_{3.85}(C),\quad \sigma=\pm1 .
$$
In fact $|\xi-C|<3.04$ throughout the rectangles. It suffices to check their corners. For depth $Z=b$ or $B$ the maximum square is bounded above by
$$
     a^2+Z^2+2.15^2+4.3(a\sin(.588)-Z\cos(.588)).
$$
At $|y|\le H$ set $v=H-|y|$, $\lambda=1.28$, $p=.094$ and
$$
 w(v)=\min(1,p(e^{\lambda v}-1)/\lambda),\qquad
 h=H-\log(1+\lambda/p)/\lambda\in(.804,.805).
$$
Use the closed solid $K$ whose horizontal section at $y$ is the Minkowski sum
$$
        K(y)=(1-w(v))K_{\operatorname{sign} y}+w(v)M .
$$
Thus $K(y)=M$ for $|y|\le h$. Put $S=\partial(K+\overline B_b)$, with the ball in three dimensions. The core contains a full cylinder. The parallel body contains the cylinder $|\xi-C|\le4.86$, $|y|\le h$.

## 2. An exterior ball estimate from planar supports

For each transverse unit $n$, let $f(y)$ be the support of $K(y)$ in direction $n$. On each sloping part $f''=\lambda |f'|$ by the support formula and $K_\sigma\subset M$. Consequently
$$
 \left(\frac{f'}{\sqrt{1+f'^2}}\right)'
        \le\frac{2\lambda}{3\sqrt3}<.495=\kappa .
$$
At the two corners of the plateau the left side before differentiation has only downward jumps.

At a point $P=(\xi,y)$ a unit nearest-point direction of $K$ with transverse part nonzero must be of the form
$$
       N=\frac{(n,-m)}{\sqrt{1+m^2}},\qquad
       n\cdot\xi=f(y),\qquad f'_+(y)\le m\le f'_-(y),                       \tag{2}
$$
where only existing derivatives are used. Indeed the nearest-point inequality differentiated along all planar segments in the section gives support there. Write $\xi$ as the indicated weighted sum of points of the rectangle and disk. Each summand of positive weight must support its own section in direction $n$, and for zero weight we can choose a supporting point as well. Continue these two points with the varying weights to test the two axial tangents and obtain (2). At the plateau ends this works on both sides. A purely axial nearest-point direction is possible only at a corresponding axial end and supports all of $K$.

Every direction in (2) has an exterior ball of radius $R=1/\kappa$. In the plane of support coordinates the ball centered at $P+RN$ has lower semicircle
$$
 g(Y)=f(y)+R/\sqrt{1+m^2}-\sqrt{R^2-(Y-Y_c)^2},
 \qquad Y_c=y-Rm/\sqrt{1+m^2}.
$$
We have $g(y)=f(y)$, $g'(y)=m$ and $g'/\sqrt{1+g'^2}=(Y-Y_c)/R$. The derivative and jump bounds show $f\le g$ on either side throughout the common interval. This excludes every point of $K$ from the open ball. It proves
$$
       N\cdot(P'-P)\le\kappa |P'-P|^2/2,\qquad P'\in K .
$$
The [distance function argument](R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md) now gives unique projection to the core out to distance $R$, a $C^{1,1}$ level $S$ at distance $b$, and reach at least $\min(b,R-b)=1.01$ for $S$. To see the topology one may deform both $K_\sigma$ to $M$ by Minkowski interpolation. The same bounds hold. Distance to the core varies continuously in $C^1$ near the levels, by compactness and uniqueness of nearest points. Small successive changes thus give homeomorphic levels by following old normal fibers. The final rounded solid cylinder has spherical boundary.

## 3. Rigid neighborhoods and full diameters

A mark on end $\sigma$ and side $s=\pm1$ has horizontal and axial coordinates
$$
   \xi=Q_{\sigma q}\big(s(a+u l),-Z+v l\big),\qquad
    y=\sigma(H+\tau l),\qquad l=b/\sqrt{1+\tau^2}
$$
with $(Z,u,v,\tau)$ given by
$$
             (b,1,0,.325),\quad (b,0,1,.56),\quad (B,0,-1,.56)
$$
for rows I, II, III. In end coordinates the axial slope condition for the corresponding normal to satisfy (2) strictly is $\tau>p(h_M(n)-h_{K_\sigma}(n))$, where $n=Q_{\sigma q}(su,v)$. The right hand side is at most
$$
 p(3.85+2.15\sin(.588)-a),\quad
 p(3.85-2.15\cos(.588)+b),\quad
 p(3.85+2.15-B)
$$
respectively, less than $.311,.289,.352$. These strict conditions persist all the way to the planar cap by increasing the axial slope. On a neighborhood of these arcs and of the planar cap the distance to $K$ equals distance to the single rectangle at the axial end. Indeed the nearest projection to this rectangle varies continuously, and the direction test just proved applies to that projection on a whole neighborhood. Near the axial direction the support difference is uniformly bounded. The same neighborhoods can be used in the end frame throughout the motion, by compactness.

The core lies in the convex hull of the two end rectangles at their axial stations and the middle cylinder of half-height $h$. This follows from convexity of $w$ before the plateau, since $w(v)\le v/(H-h)$ there and both rectangles lie in $M$. Diameters entirely within the middle cylinder are bounded by $2\sqrt{3.85^2+.805^2}<7.867$. Diameters between it and one end are bounded by $\sqrt{(3.85+3.04)^2+(H+.805)^2}<7.824$. A single rectangle has smaller diameter. Thus at the first and last poses the maximum occurs between the opposite end rectangles as in Section 3 of the travelling twist proof. Adding $2b$ gives
$$
   9.94539<D_0<9.94541,\qquad 9.93271<D_1<9.93273 .
$$
The same twelve marks give $\delta_{\rm mat}>3.020$ by Section 4 there. The elementary numerical bounds in Sections 1 to 3 follow by Taylor series of sine and cosine to degree twelve and exponentials to degree twenty at arguments at most three, with their usual remainder bounds.

## 4. A global check of shortcuts

Write two mark coordinates relative to the transverse center as $P=(A,Y)$ and $Q=(B',-Y')$, with $Y,Y'>0$. Both transverse distances $|A|,|B'|$ are less than $3.04+b<r=4.86$. Set $h_*=.80$. For every connecting path there are two independent lower bounds for its length,
$$
 \begin{split}
 L_1&=2h_*+\sqrt{(Y-h_*)^2+(r-|A|)^2}
                     +\sqrt{(Y'-h_*)^2+(r-|B'|)^2},\\
 L_2&=\min_{|n|=1}
          \left(\sqrt{Y^2+|A-rn|^2}+\sqrt{Y'^2+|B'-rn|^2}\right).
 \end{split}                                                              \tag{3}
$$
For $L_1$ use two crossings of the levels $y=h_*,-h_*$ in order. For $L_2$ use any crossing of $y=0$. A crossing must have transverse radius at least $r$ because of the full cylinder. Moving that point radially down to radius $r$ shortens both chords.

Here is the exact integer [grid check](../scripts/r940_compare_all_cross_end_paths_with_all_marked_chords_on_a_flared_twist.js). Run it with Node. It uses $q=k/250$ for $-147\le k\le147$ and directions
$$
        n=\pm\left(\frac{1-u^2}{1+u^2},\frac{2u}{1+u^2}\right),
                         \qquad u=i/32,\quad -32\le i\le32.
$$
For each pair take the minimum over grid poses of the larger of $L_1$ and the grid version of $L_2$. Subtract the **maximum** over grid poses of $|P-Q|$. The smallest of these 36 results in billionths is $93113034$.

The grid algorithm truncates arithmetic at scale $10^9$. Each of the two $l$ values is within $10^{-9}$ by squaring. The successive Taylor monomials of degree through fifteen have absolute error less than $3\cdot 10^{-9}$ each by the factor at most $.588$ in the recurrence. The series remainders are below $10^{-12}$. Thus each trigonometric value errs by less than $3\cdot10^{-8}$, each mark by less than $4\cdot10^{-7}$ in norm and each disk point by less than $2\cdot10^{-9}$. Integer square roots are floored. By the distance triangle inequality the overall gap error from these operations is less than $.00001$.

The angle spacing is at most $1/16$ since the angular derivative with respect to $u$ is $2/(1+u^2)$. Each angular second derivative of the sum in (3) has absolute value at most $2(r+r^2/3.2)<25$, by differentiating the two lengths, both at least $3.2$. Thus the angular grid overestimates the true minimum by at most $25/(8\cdot16^2)$. As functions of $q$, both lower bounds and the mark chord are $7.2$-Lipschitz, since the marks have transverse radii about the origin less than $3.6$. The two independent pose grid errors cost at most $2\cdot7.2/500$. The remaining gap exceeds $.051$. This proves (1) with room to smooth.

## 5. Smoothing while retaining the estimates

Convolve distance to $K$ with a smooth radial mollifier of small radius $\eta$ and use the level $b$. The distances converge in $C^1$ in a fixed annulus about the level, uniformly over the family. Each new level is a normal graph over the old one with height $O(\eta)$, since the directional derivative along the old normal fibers converges uniformly to one. Every point of the convolution level lies within this annulus by the distance Lipschitz bound. These surfaces vary continuously in every fixed spatial $C^j$ locally in graph charts.

Here are details for the reach margin. Write $d$ for distance to $K$. At an annular point of distance $s$ the distance to its foot bounds $d$ from above. The function $R$ minus distance to its exterior ball center at radius $R$ bounds it from below. Both agree in value and gradient there. On a short chord of length at most $\rho$ from the point, Taylor remainders of these two bounds are bounded in magnitude by the squared chord divided by $2(\min(s,R-s)-\rho)$. Integrating the inequalities for the translated points gives the same estimate for the smoothed distance from a point of its level with denominator at least $2(1.01-2\eta-\rho)$. Its gradient length tends uniformly to one. For fixed sufficiently small $\rho$ this gives the two normal ball inequalities for the level with common radius greater than one on all such chords. On longer chords they follow from the old radius $1.01$ and uniform convergence of points and normals. Hence the new shells have reach greater than one.

Radial convolution preserves the rigid-neighborhood description on slightly smaller patches. Move the marks to the nearby level on their old normals. The caps then have exactly the same local metric throughout, each moved rigidly. These motions can be included in a continuous family of smooth registrations. For nearby poses project from a fixed reference level to the new levels along its normal fibers. On a neighborhood of the caps the desired rigid maps pulled back by these projections are smooth maps near the identity. A cutoff in the reference tangent charts, or in the reference exponential map, extends these displacements to small diffeomorphisms equal to the identity off a larger neighborhood. Use finitely many successive pose intervals. Diameters and marked-pair bounds change by $o(1)$. In (3) replace $r$ by $r-2\eta$, since all points at transverse distance below that and $|y|\le h_*$ have a ball of radius $2\eta$ inside the original solid and hence cannot lie on the new level. Equivalently, the smaller cylinder there is contained in the sum of $K$ with a ball of radius $b-2\eta$. Thus (1) persists. This proves the stated assertions on smooth spheres.

The path test uses disjoint end patches. It does not constrain the material registration on the broad flared walls or on the middle cylinder.

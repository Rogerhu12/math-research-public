# Two deeply rounded rotating caps with over two thirds of the area and strict slack in every end tangent chord test

**Proved.** There are smooth paths of embedded spheres with
$$
 D_0<9.99,\qquad \operatorname{reach}>1,\qquad
 \delta_{\rm mat}>3.036,\qquad \delta_{\rm E}>0,
$$
with both changes at the same final time. Two rigid disks with exactly common metric cover more than $67\%$ of the area. Each includes the broad polar face and more than a quarter turn of the outer rounding. The true area form and both principal curvatures are constant at each label over the entire sphere, and all parallel volumes within radius one are constant.

They have the following property for **every two poses**, in either order. Take any shortest curve from one closed disk to the other in the first pose, of length $L$. Transport its endpoints and its initial and terminal unit tangents by the respective rigid poses of the disks, giving the new chord $C$ (a vector) and tangents $T_0,T_1$ in the direction of traversal. Then simultaneously for all unit vectors $u$,
$$
 u\cdot C+f(\angle(T_0,u))+f(\angle(T_1,u))<L-.03,\qquad
                   f(x)=x-\sin x .                                      \tag{1}
$$
Indeed the same numeric comparison works for every two poses with the original labels fixed on these disks, irrespective of the choice of new labels in the intervening annulus. This addresses the long shortcuts through the opposite wall in designs with rigid turning ends. For points on the same rigid disk all mutual chords are constant.

To see the relevance, a unit speed curve of curvature at most one and length at least $2\pi$ with these end tangents must obey the non-strict version with right side $L$. On the initial interval of length $\beta=\angle(T_0,u)$ its tangent makes angle at least $\beta-s$ with $u$, costing at least $f(\beta)$ in the projection, and likewise at the other end. All cross lengths below exceed $2\pi$. A shortest geodesic of a common metric would have this curvature bound after the move. In (1) even the **entire family** of these tests leaves a common positive margin.

The surface between the disks still needs a common metric. In the explicit path below it undergoes shear. The comparison does not cover an extra marked circle at the center of that annulus, and no complete flexible shell is claimed.

## 1. The body and its labels

Use axial coordinate $z$ and distance $r$ from the axis. Set
$$
 A=3.455,\quad h=3.15,\quad b=1.002,\quad B=1.010,\qquad
 c=A-b,\quad \phi=1.10,\quad \alpha=.91 .
$$
On the upper half of the profile use the following pieces, in order from the pole.

* The flat face at $h+b$ out to $c$.
* The right semicircle of radius $b$ about $(c,h)$, through $(A,h)$ down to $(c,h-b)$.
* The horizontal interval to $(B+b,h-b)$.
* The upper left quarter circle of radius $b$ about $(B+b,h-2b)$ down to $(B,h-2b)$.
* The straight waist at $B$ to height zero.

Reflect for the lower half. Terminate each rigid disk on the semicircle, an angle $\phi$ **past** the widest latitude. Its boundary radius and unsigned height are
$$
                 a=c+b\cos\phi,\qquad H=h-b\sin\phi .                     \tag{2}
$$
Keep the normal pointing out of the body. For every $|\lambda|<b$ the normal translate of this profile has the same centers for the arcs and radii $b+\lambda,b-\lambda$ respectively. The waist radius is $B+\lambda$. These profiles are simple and pairwise disjoint. In detail their horizontal shelves are at $h-b-\lambda>0$ on the upper half. At a given height the radius strictly increases with $\lambda$ on the waist, the inside arc and the outside arc, by the circle formulas. When the shelf passes that height there is an upward jump from $B+b$ to $c$. The flat top first appears at $h+b+\lambda$ with all radii up to $c$, followed by larger radii as $\lambda$ increases. Rotation adds no collisions since the waist stays positive. Every nearest point within distance $b$ uses one of these normal segments. This proves reach at least $b$. The diameter is
$$
                 2b+2\sqrt{c^2+h^2}<9.989 .                             \tag{3}
$$
The outer arc and planar regions satisfy the corresponding ball bound, with equality at opposite points of the outer arcs. On the inside arc and waist use $r\le B+b,\ |z|\le h-b$.

Smooth the finitely many joins with arbitrarily small first jet error, keeping the angular window between the widest latitude and (2), with extra width on both sides, untouched. For example convolve the continuous piecewise affine tangent angle as a function of arclength with a smooth even kernel of small support at each join, then integrate. Use the exact position on the unchanged main arc as origin, extend the planar and cylindrical segments to the axis and the reflection plane, and reflect. The angular speed is bounded by $1/b$. The circular curvature remains strictly below one in absolute value as well. Indeed on the neck one uses $B>1$, on the other nonplanar portions there is still more room, and near the axis the surface stays flat.

On the flat top and bottom add congruent small outward smooth bumps supported near the same noncentral horizontal location, disjoint from the rounding. Use positive radial bump functions about that location. Rotate the upper disk by $\alpha t$ and the lower by $-\alpha t$, $0\le t\le1$. Interpolate the angle by any smooth function of the meridian station, constant on a collar of each disk, with the same endpoint values. Off the bumps the image stays rotational. This defines actual material coordinates on a smooth sphere. On the round part the longitude shear has Jacobian one, carries each point around its own latitude and preserves the two principal curvature values there. On the disks one has rigid motions. Enclosed volume is constant by addition of the two fixed bump volumes to the body of revolution, and integration in normal coordinates gives the assertion about parallel volumes.

The strict reach and diameter claims hold for sufficiently small fixed smoothing and bumps. For reach, a failure as both sizes tend to zero would either involve separated points or points coalescing in the limiting profile. In the first case the limiting tangent ball inequalities at radius $b$ are strict at radius one for distinct points. In the second case use small tangent graphs with slopes tending to zero and second forms bounded uniformly strictly below one. Taylor's inequality gives the radius-one normal ball inequalities with a strict uniform margin. This argument works uniformly over the whole clock. For (3) choose the perturbations sufficiently small.

To check the area fraction, before smoothing and adding bumps the upper rigid disk and the rest of the upper half, divided by $2\pi$, respectively have areas
$$
\begin{aligned}
 I&=c^2/2+b[c(\pi/2+\phi)+b(1+\sin\phi)]>11.47,\\
 J_0&=b[c(\pi/2-\phi)+b(1-\sin\phi)]
      +[c^2-(B+b)^2]/2+b[(B+b)\pi/2-b]+B(h-2b)<5.572 .
\end{aligned}
$$
The required fraction persists.

For the marked comparison take the four cardinal points of the widest latitude on each disk. Both sets of eight have mean zero. The final-times-initial cross moment, with uniform weights, is diagonal with entries $A^2\cos\alpha/2,A^2\cos\alpha/2,h^2$. All are positive, so the identity alignment minimizes the mean squared distance over **all** rigid motions, including improper ones. Its root mean square is $2A\sin(\alpha/2)>3.036$. For the unmarked comparison, the raw second moment $\int |X|^2\,dV$ of the body is constant. The horizontal first moment of the two bumps together changes from a nonzero vector to that vector times $\cos\alpha$, and the vertical first moment is zero. The second moment about the body's centroid therefore changes. The two endpoint images cannot be congruent. Their distance modulo rigid motions is positive by compactness after bounding the translations.

## 2. Shortest curves at any phase

Write $s$ for arclength down the annulus between (2) and its reflection, $r(s)$ for the radius, $l$ for the meridian length and $m$ for the waist radius after smoothing. In the ordinary world longitude the metric is $ds^2+r(s)^2\,d\theta^2$ on this annulus. We use
$$
 l>7.265,\qquad 1.009<m<1.011,\qquad
               4.46<J=\int_0^l r(s)^{-2}\,ds<4.49 .                   \tag{4}
$$
Indeed before smoothing $l=2[b(\pi-\phi)+c-(B+b)+h-2b]$, giving $7.26535<l<7.26536$. To check $J$, the straight pieces on one half give $1/(B+b)-1/c+(h-2b)/B^2$. The arc integrals on that half are
$$
 \int_\phi^{\pi/2}\frac{b\,dt}{(c+b\cos t)^2}
 +\int_0^{\pi/2}\frac{b\,dt}{(B+b-b\cos t)^2}.
$$
Together with the straight terms and doubling, these give $4.473<J<4.474$. For a direct evaluation a primitive for $b/(d+e\cos t)^2$, with $P=d+e$, $Q=d-e$, $x=\tan(t/2)$, is
$$
 b\left[\left(\frac1P-\frac1Q\right)\frac{x}{P+Qx^2}
 +\left(\frac1P+\frac1Q\right)
       \frac{\arctan(x\sqrt{Q/P})}{\sqrt{PQ}}\right].
$$
One can reduce the arctangent arguments to absolute value at most $.42$ by the addition formulas with $\pi/4$ and $\pi/2$, then use the alternating series through degree 17. Smoothing preserves (4) and leaves a segment of constant minimum radius.

Consider a pair of points on opposite boundary circles. Let $v\in[0,\pi]$ be their smaller longitude gap in the first pose. Their **whole surface** distance is
$$
       L(v)=\sup_{0\le p<m}\left\{
       \int_0^l\sqrt{1-p^2/r(s)^2}\,ds+p v\right\}.                     \tag{5}
$$
For any full crossing, integrate the pointwise Cauchy inequality with coefficients $\sqrt{1-p^2/r^2},p/r$ in the meridian and angular directions, using absolute angular travel. This gives a lower bound by (5) for the crossing with its own boundary gap. Equality follows by advancing monotonically down the meridian with
$$
 |\theta'(s)|=\frac{p}{r(s)^2\sqrt{1-p^2/r(s)^2}} .
$$
The angular travel increases continuously from zero to infinity as $p$ approaches $m$ because of the constant waist segment. Choose $p$ giving $v$, and either shortest longitude direction when $v=\pi$.

Any extra arcs before or after a full crossing between these boundary points cost at least their boundary endpoint chords. A change $w\in[0,\pi]$ along either boundary costs at least $2a\sin(w/2)\ge 2aw/\pi>m w$ for $w>0$. The function (5) is $m$-Lipschitz, so such changes cannot save length. A nonconstant extra loop cannot save length either. Thus a shortest curve between boundary circles stays in the annulus, and all such minimizers have the stated form by equality in the pointwise inequality. For points farther inside the respective rigid disks, the portion between first departure from the initial disk and last arrival in the final disk is again a shortest boundary-to-boundary curve. The other two portions stay on the rigid disks.

At $p=.24$ in (5), (4) gives
$$
 L(v)\ge l-\frac{.24^2 J}{1+\sqrt{1-(.24/m)^2}}+.24v>7.133+.24v .      \tag{6}
$$
For the actual minimizing direction, $v\ge pJ$, so the angle $\psi$ of the tangent away from the meridian at either boundary obeys
$$
              \psi=\arcsin(p/a)\le .08 v,                             \tag{7}
$$
by convexity of arcsine and $\arcsin(\pi/(4.46a))/\pi<.08$.

## 3. A bound including both end tangents in every spatial direction

Work first with the crossing of the annulus. Put $S=\sin(v'/2)$ where $v'$ is the smaller gap of the same boundary points after their rigid moves. Write $d=|C|$ for the new chord length, $e=C/d$. Then
$$
 d=2\sqrt{H^2+a^2 S^2},\qquad
 v\ge v_0=\big(2\arcsin S-2\alpha\big)_+ .                              \tag{8}
$$
The two moved meridian tangents in traversal order both have scalar product
$$
                   c_S=\frac{2(H\cos\phi+aS^2\sin\phi)}d
$$
with $e$. For the upper to lower traversal the two horizontal parts are inward at the upper end and outward at the lower one. This gives the same expression when traversed backwards. By (7) both moved end tangents of the actual geodesic make angle at most
$$
                    \beta=\arccos c_S+.08v
$$
with $e$. Both $d$ and $c_S$ increase in $S$. For the latter, after differentiation in $S^2$ it suffices that $2H\sin\phi>a\cos\phi$.

For $\omega=\angle(e,u)\ge\pi/2$ the left side of (1) is at most $2\pi$, which suffices. Otherwise $d\cos\omega\le d-4d\omega^2/\pi^2$ by the sine chord bound on $[0,\pi/4]$. Each end term is bounded by
$$
      f(\beta)+(1-\cos\beta)\omega+\omega^2/2
$$
by the triangle inequality, monotonicity of $f$ and $f''\le1$. Maximizing the resulting quadratic bounds the left side by
$$
              d+P(\beta,d),\qquad
 P(x,d)=2(x-\sin x)+\frac{(1-\cos x)^2}{4d/\pi^2-1}.                   \tag{9}
$$
Here $d>4.514$, and $P$ increases in $x$ in the range used and decreases in $d$.

We give the numerical details to show strict slack. The constants (2) give $2.90750<a<2.90751$ and $2.25701<H<2.25702$. On $0\le S\le .45$ we have $d<5.218$, $\beta<1.352$, $P<1.492$. On $.45\le S\le .70$ use $5.217<d<6.079$, $\beta<1.19$, $P<.879$. In both cases (6) beats (9) by more than $.03$.

For $S\ge .70$ use $d>6.078$, $\beta<.97$. Differentiation gives $.08P_x<.12$ in this range. Thus for comparison against $7.133+.24v$ we may set $v=v_0$ in both expressions. Write $w=\arccos S$, so $0\le w<.80$, $v_0=(\pi-1.82-2w)_+$. From (8),
$$
 d\le 7.362-\frac{2a^2}{7.362}\sin^2w,\qquad
             7.133+.24v_0>7.450-.48w .
$$
The following table uses $d\le7.362-k w^2$ and $\beta_0=\arccos c_S+.08v_0$.

| $w$ | $d$ lower bound | $k$ | $\beta_0$ upper bound | $P(\beta_0,d)$ upper bound |
| --- | ---: | ---: | ---: | ---: |
| $[0,.25]$ | $7.21$ | $2.24$ | $.400$ | $.025$ |
| $[.25,.40]$ | $7.00$ | $2.17$ | $.470$ | $.042$ |
| $[.40,.55]$ | $6.69$ | $2.07$ | $.570$ | $.077$ |
| $[.55,.80]$ with $S\ge .70$ | $6.078$ | $1.84$ | $.740$ | $.180$ |

Use the right endpoint for $\sin w/w$ and for $\arccos c_S$, truncating $S$ at $.70$. For $.08v_0$ use the left endpoint. All trigonometric bounds here and above can use $3.14159265358<\pi<3.14159265360$ and the alternating series through degree 14 with first omitted term, testing angles by their cosines. In each row minimize
$$
             .088-.48w+k w^2-\text{last column}
$$
on its interval. The first minimum is at $.24/k$, the other three at their left endpoints. All exceed $.03$. This proves (1) for the crossing.

Finally extend through either or both rigid disks along the remaining pieces of the original shortest geodesic. On such a moved unit speed piece denote its tangent by $T$. The angle $\gamma=\angle(T,u)$ is $1$-Lipschitz since the normal curvature is at most one. The full change in $f(\gamma)$ in absolute value is bounded by $\int (1-u\cdot T)\,ds$. Thus the length minus projected chord on each added piece pays for the change of its end penalty. The two rigid poses preserve the actual tangents at the crossings, giving (1) with the same margin for arbitrary endpoints.

This construction separates the length available in a deep return from the problem of realizing an isometric material annulus. The initial metric of this particular rotational return serves in the length comparison only. The shear in its explicit motion does not approximate the requested metric tolerance.

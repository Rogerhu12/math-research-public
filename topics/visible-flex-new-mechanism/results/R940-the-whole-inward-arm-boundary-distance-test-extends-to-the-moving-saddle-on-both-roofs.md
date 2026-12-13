# The full boundary chord test extends onto the interior of the moving saddle

**Proved.** In the [inward arm](./R940-a-rotating-rigid-saddle-on-both-roofs-of-an-inward-turning-U.md) prescribe both inner tongues
$$
              1.84\le\phi\le1.90,\qquad |v|\le H+.026 ,
$$
where $\phi$ is the initial axis angle and $v$ is inner transverse arclength. Each reaches strictly past the change from the vertical wall to the curved roof. The following extension property holds in the limiting geometry. In a single arm use the two complete transverse end sections and the two longitudinal wall strips of heights $|y|\le .10$. From a tongue to any of these four sides, or to itself, the initial path length **within the arm** dominates the endpoint chord at every clock. The estimates include opposite height signs. They also hold with either transverse end moved inward by a sufficiently small amount within its straight germ.

Thus adding both tongues costs **no new loss** in a whole-surface chord test on the previously prescribed parts. Precisely, if the initial whole-surface distance dominates all cross-time chords from the initial pose on the old prescribed set, the same assertion holds after adding the tongues. The comparison here is with the initial metric, without requiring the new roof to share the metric of any intermediate physical filler. In passing to smooth carriers the new tests can lose an arbitrarily small relative amount, as explained at the end. This is a necessary-distance test. It supplies no implication from a chord comparison to a filling.

## Coordinates

Use $b=1.01$, $B=2.24$, $r=B-b=1.23$, $R=B+b=3.25$, $P=1.29$, $L=2.2$, $E=1.24$, $\beta=1.95$, $H=1.30$. Denote the clock displacement along the first straight by $h=Lq$. Use inner station $x=s-b\theta$ and transverse arclength $v$ modulo the full perimeter of the stadium, measured from the inner vertical midpoint. An angular parameter $V$ from the inner side on either rounded half increases from 0 to $\pi$. Extend it constantly on the inner and outer straight sides respectively. The radial excess over the inner equator is
$$
                     f(v)=b(1-\cos V).
$$
The arbitrary clock side metric in $(x,v)$ is
$$
  dv^2+J^2dx^2,\qquad
  J=1+\frac{f(v)}r\,{\bf1}_{P+h<x<P+h+r\beta}.
$$
This coordinate choice need not agree with the physical label on the **outer** wall. There the invariant longitudinal label is instead $\sigma=s+b\theta$. For the tongue, $x=P+r\phi$ stays in the moving circular interval. Its current angle is $\psi=\phi-h/r$, with $.051<\psi\le1.90$. Its current plane radius is $p=r+f(v)$ with
$$
                  r\le p\le p_* =r+b(1-\cos(.026/b)).
$$

For any initial path within this arm a first lower bound is the flat product distance
$$
                  \sqrt{\Delta x^2+\delta v^2},                     \tag{1}
$$
where $\delta v$ is the shorter perimeter distance. This follows from $J\ge1$. It also holds for paths meeting an end section. If a path leaves the arm, split it at its first exit; only the part before exit is needed for the one-arm estimate. For two new endpoints in different arms use the first and last such hits and the old boundary inequality for the intervening path. For two on the same tongue use its rigid motion directly, even if the path goes outside.

## Entrance, inner wall and exit

For an endpoint behind the tongue in $x$ and having fixed $x,v$, clamp any initial path to the interval between the two $x$ coordinates. This does not increase length: where the path was outside, only transverse speed remains. On this interval $J_h\le J_0$ since the right end of the initial bend is beyond the tongue. The same coordinates give a competitor in the target. This covers the entrance section and the earlier part of the inner wall.

For an endpoint ahead, let $a$ be its current additional angle beyond $\psi$, $\ell$ its inner longitudinal distance ahead and $D=\ell-ra\ge0$ the current terminal straight component. Write $m=r+f(v')$ for the endpoint radius. In the final tangent and radial frame the two plane displacements have components
$$
                    D+p\sin a,\qquad m-p\cos a.
$$
For an inner-wall point with fixed $x$ ahead, $m=r$, and $a=\min(\ell/r,\beta-\psi)$ is nondecreasing with the clock. The derivative of the squared plane distance with respect to $a$ at fixed $\ell$ is
$$
                     2D(p\cos a-r)+2p(m-r)\sin a .
$$
While $a$ changes it is at least $\beta-1.90=.05$, with $p_*\cos(.05)<r$. Thus the plane chord does not increase. The height difference is constant, proving the inner-wall comparison.

At the exit ring $a\in[.05,\beta]$, and $\ell\ge3.50$ since $L+E+r(\beta-1.90)=3.5015$. This allows a small trim. In the squared chord subtract $\ell^2$ and the squared transverse profile chord. The result is
$$
 Q=2(\ell-ra)(p\sin a-ra)+2pm(1-\cos a)-r^2a^2.
$$
The first factor $p\sin a-ra$ is negative because $p_*\sin(.05)<.05r$ and it decreases. So $Q$ is bounded above by setting $\ell=3.50$ and $p=p_*$. To use (1) we can spend the difference of the squared transverse arclength and squared transverse chord. A lower bound for it is
$$
             G=b^2(u^2-2(1-\cos u)),\qquad u=(V-.026/b)_+ ,
$$
where $V$ is the folded angle of the exit point. Indeed the shorter profile arc must contain at least this much circular turning on a single rounded half. If the two heights have opposite signs, a route through the inner side contains the exit rounded span, and a route through the outer side contains the complementary initial span through angle $\pi$. With equal signs the direct route along that half gives the bound. Adding arclength at either end of a subarc cannot decrease the difference of squared length and squared chord by the triangle inequality. We verify $G>Q$ below.

## Outer wall

For $\sigma\in[0,P+L+R\beta+E]$ let
$$
 \gamma=\operatorname{clip}((\sigma-P-h)/R,0,\beta),\qquad
 D_o=\sigma-P-h-R\gamma .
$$
The plane difference from the tongue to the outer wall is
$$
       Z= R(\sin\gamma,-\cos\gamma)-p(\sin\psi,-\cos\psi)+D_o T_\gamma .
$$
The outer point's **initial** inner coordinate is
$$
       x_o=\sigma-2b\operatorname{clip}((\sigma-P)/R,0,\beta).
$$
For either height sign, $\delta v\ge \pi b+1.20-.026$ and the absolute height difference is at most $1.426$. The difference of their squares exceeds $16.7$. Therefore it suffices that $|Z|^2<(x_o-x)^2+16.7$.

Use 64 equal subintervals of $[0,L]$ for $h$ and 128 of the indicated range for $\sigma$. Use the nearest endpoints, $\phi=1.87$ and $p=r$ in computing $Z_0$ on the grid. In $h$, the two point derivatives have a common translation, leaving a difference of norm bounded by $1+p_*/r$; on the outer straights use the constant limiting tangent. The outer position is unit speed in $\sigma$ and $x_o$ is 1-Lipschitz there. Thus
$$
 |Z-Z_0|\le (1+p_*/r)L/128+(P+L+R\beta+E)/256+.03p_*+(p_*-r)<.14 .
$$
The variation of $x_o-x$ is at most $(P+L+R\beta+E)/256+.03r<.09$.

## Integer inequalities and smoothing

Run the [fixed-point calculation](../scripts/r940_end_and_outer_cost_for_the_real_saddle.js) with no arguments. It returns 43655 nodes, 21828 leaves, maximum depth 26 for the exit and 8385 grid points for the outer wall. In an exit rectangle use the lower $a$ for the decreasing negative factor, the upper $a$ for $3.50-ra$ and $1-\cos a$, the upper $V$ for $m$, and lower arguments for $r^2a^2,G$. The last upper endpoint of $V$ exceeds $\pi$ by less than $10^{-20}$, accounted for in the error allowance. The smallest returned lower bound for $G-Q$ exceeds $10^{-6}$ before rounding allowances. On the outer grid set $d=(|(x_o-x)_0|-.09)_+$, $z=d^2+16.7-|Z_0|^2-.14^2$. The script verifies $z>.1$ and $z^2-4(.14)^2|Z_0|^2>.1$.

Arithmetic uses units of $10^{-20}$ and truncates division toward zero. On arguments through $3.142$, the order-40 Taylor tail is at most $3.142^{41}/41!$. Each recurrence division loses at most a unit, propagated by products bounded by $\exp(3.142)$. Even summing over all terms costs below $10^{-14}$ per function including argument rounding. Subdivision midpoints are shared exact grid values. In the exit expressions the trigonometric errors are multiplied by factors of absolute value below 100, with fewer than 20 terms. In the outer check the components have error below $10^{-11}$ since all coefficients and straight lengths are below 12. Squaring at most twice with $|Z_0|<20$ and $|z|<600$ leaves errors less than $10^{-5}$ in the outer tests, and $10^{-9}$ suffices for the exit. These allowances leave strict inequalities.

For the smooth inward arms, the conclusion transfers with arbitrarily small relative loss in the same limiting sense as the four-side test. To detail this, endpoints, their physical positions and motion on the prescribed pieces converge uniformly in natural station and profile arclength. The small wall splices, rounding, height stretch and integral controls may all be taken to have vanishing position error. The initial surfaces including the cap tips tend to the rounded rectangular-core boundary. Any sequence of short paths with bounded length gives by compactness and lower semicontinuity a limiting path with length no greater than the lower limit of their lengths. In particular this is enough on pairs with nonvanishing separation. If a violating pair involving a tongue coalesces, both points belong to the same open rigid portion for sufficiently small perturbations. Indeed the tongue can be reserved in a larger rigid interval in both angle and transverse profile, with strict uniform room by the construction. Other arms, the end rings and the outer wall are separated from this smaller closed tongue. Its rigid motion preserves the ambient chord exactly. This accounts also for the possible vanishing margins of the inner wall comparison.

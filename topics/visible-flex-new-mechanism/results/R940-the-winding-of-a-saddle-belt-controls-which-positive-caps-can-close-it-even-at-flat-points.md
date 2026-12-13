# The winding of a saddle belt controls which positive caps can close it, even at flat points

**Proved.** Consider a $C^2$ isometric immersion in three-space. In a two-sided collar of a circle take geodesic normal coordinates
$$
             g=ds^2+R(s,\theta)^2 d\theta^2,\qquad R>0 ,
$$
with $\theta$ periodic, and let the intrinsic curvature $K$ be strictly negative on $s<0$, zero on $s=0$ and strictly positive on $s>0$. We allow angular dependence of the metric. Take $R$ of class $C^2$, with $K$ differentiable in $s$ at the seam uniformly in angle and $K_s(0,\theta)>0$ continuous. Write $k,m,n$ for the two diagonal entries, in meridian and angular order, with the mixed entry $m$ between them, of $dN$ in the frame
$$
                     T=X_s,\qquad E=X_\theta/R .
$$
Use either continuous unit normal $N$. On any negative parallel circle let
$$
                       d=\operatorname{wind}_\theta(n+i m).
$$
The vector does not vanish by Gauss and $d$ is constant throughout the negative collar.

If $d>0$, some point on the transition circle satisfies
$$
                n=m=0,\qquad R_s k^2\ \ge\ R K_s .                         \tag{1}
$$
In particular $R_s>0$ is necessary somewhere, and a surface of reach at least $r$ requires $R_s/R\ge r^2 K_s$ at such a point. No differentiability of the second fundamental form, discreteness of its zeros, or exclusion of flat points on the seam is needed.

This obstructs closing the [moving radial saddle sectors from a flat circular inlet](R940-an-inward-saddle-annulus-can-change-image-under-a-fixed-flat-circular-rim-by-moving-straight-radial-lines.md) with a single negative annulus followed by an ordinary positive cap. With $2j$ moving stations their winding toward the cap is $j>0$. For a rotational metric the radius must already be increasing at the turn, even though it starts with derivative $-1$. For a general metric the same restriction (1) holds in normal coordinates at the receiving circle. It rules out a strictly shrinking turn and does not rule out a sufficiently expanding one.

## A gradient count on a rectangle

We give the topological part first. Let $u$ be $C^1$ on a closed rectangle in coordinates $(x,y)$, with $u$ constant on each vertical edge, the left value smaller than the right. Suppose

- $u_x>0$ on both vertical edges,
- the top trace is nondecreasing from left to right,
- $(u_x,u_y)$ has no zero except possibly on the top edge.

The bottom path $(u_x,u_y)$ traversed from left to right has endpoints on the positive horizontal ray. Its winding about zero is **nonpositive**.

For the proof we may assume the bottom trace has finitely many critical points, all nondegenerate with distinct critical values different from the two side values. In fact the gradient has a positive minimum norm on a thin closed strip at the bottom and $u_x>0$ near the two lower corners. Approximate the trace in $C^1$ by a polynomial with simple critical points and distinct critical values avoiding the two side values, interpolating to the original trace by smooth cutoffs within those two end neighborhoods. Such polynomials are obtained by polynomial approximation of the derivative and integration, then arbitrarily small perturbations of the linear and constant terms. For example a generic small linear tilt gives only simple critical points, and any coinciding critical values then separate under a further tilt since their derivatives in the tilt are distinct. Extend the trace change by multiplying with a fixed smooth vertical cutoff supported in the strip. This preserves the hypotheses and the bottom winding.

Count crossings of the upward ray. The winding is the number of bottom maxima with $u_y>0$ minus the number of bottom minima with $u_y>0$. We will use the left edge and each of the latter minima as vertices.

Every connected component of $\{u<c\}$ in the rectangle contains a vertex. Indeed a minimum on its closure is strictly below $c$ and lies in the component by local path connectedness. It cannot be interior or on the open right edge. A bottom minimum away from the sides must have $u_y>0$. Any point of the top edge in the component can be joined within the set to the upper left corner by monotonicity.

For a counted maximum of value $c$, the two immediately adjacent bottom portions of $\{u<c\}$ belong to distinct components. Otherwise connect points on them by a simple arc in the strict sublevel with its interior in the open rectangle. This is possible by using polygonal paths and pushing off the edges within the relatively open set. The arc and the short bottom interval would bound a disk. Its boundary values are at most $c$ but it has an interior point with value greater than $c$, since the upward derivative is positive at the maximum. This contradicts the absence of interior critical points.

Join a vertex of each of these two components by a graph edge for the maximum. In increasing order of the maximum values these edges form a forest. Indeed each previous edge already connects vertices joined by a path in the current strict sublevel, using the previous short bottom interval. Hence the new edge connects distinct graph components. There are at most as many edges as vertices minus one, proving the count.

## A potential that retains the winding

Choose the sign of $N$ so that $n,k>0$ on the positive side. Simultaneously reversing all three entries does not affect the winding. The weak Codazzi equation in the given frame is
$$
                   (Rn)_s=m_\theta+R_s k .
$$
Indeed $\nabla_T E=0$ and $\nabla_E T=(R_s/R)E$, including when $R$ depends on $\theta$. The distributional identity also follows directly by commuting the mixed derivatives of $N$ and taking the $E$ component. Define
$$
         H=-\int_0^s R_s(v,\theta)k(v,\theta)\,dv,\qquad
         B=Rn+H .
$$
Then $B_s=m_\theta$. On the universal cover there is a $C^1$ potential with
$$
           \Psi_\theta=B,\qquad \Psi_s=m .
$$
For continuous coefficients the weak identity gives path independence on rectangles by mollification. The period increment of $\Psi$ is constant. The key determinant is
$$
                Bk-m^2=RK+Hk
                   =s(RK_s-R_s k^2)|_{s=0}+o(|s|) .                       \tag{2}
$$
The expansion is uniform.

Suppose (1) fails. Where $n=0$ at the seam, $m=0$ there by Gauss, so the linear coefficient in (2) is strictly positive. On a neighborhood of this compact zero set it is uniformly positive. Consequently for small $s<0$, the vector $(Rn+\lambda H,m)$ never vanishes for $0\le\lambda\le1$. On the neighborhood this follows by taking the convex combination of (2) and $RK<0$. Off the neighborhood $n$ is bounded below by a positive constant at the seam. Thus the path $(B,m)$ has winding $d$ below the seam, where shrinking the collar is understood. Likewise $B>0$ just above the seam, using (2) and $k>0$. The period increment $L$ of $\Psi$ is therefore strictly positive. At the seam $B=Rn\ge0$ with positive integral, so $B>0$ at some station $\theta_0$.

Cut the lower half collar between the level $\Psi=\Psi(0,\theta_0)$ near that station and its translate with level larger by $L$. These two graphs in $s$ exist by $B>0$ there. Straighten the cut by putting $\theta=x+\theta_0(s)$ where $\theta_0(s)$ is the first graph. The rectangle in $(x,s)$ has constant vertical side values, positive horizontal derivative at the sides, nondecreasing top trace and no critical points below the top. Its bottom gradient
$$
                        (B,m+\theta_0'(s) B)
$$
has winding $d$, since at fixed $s$ this is an orientation-preserving linear shear of the original closed path. The rectangle count gives $d\le0$, a contradiction. This proves (1). The reach consequence uses $|k|\le1/r$, also obtained by applying the two tangent ball inequalities to short meridian arcs.

## Transport across a general saddle region

On any compact oriented region of strictly negative curvature with smooth boundary, take the outward conormal and then the positively oriented tangent as the frame at each boundary component. The boundary windings $d_i$ in these frames obey
$$
                             \sum_i d_i=2\chi .                             \tag{3}
$$
Here $\chi$ is the Euler characteristic of the region. Indeed $n+i m$ has the same winding as $n-k+2i m$, by linear interpolation since $n$ and $-k$ have the same strict sign at $m=0$. Rotating the frame by angle $\alpha$ adds $2\alpha$ to the argument of the second expression. For clarity one can approximate the continuous trace-free shape tensor uniformly by a smooth nonvanishing trace-free tensor for this calculation. If $\beta$ is its local argument in that convention and $\omega=\langle\nabla T,E\rangle$, then $d\beta-2\omega$ is a global form with exterior derivative $2K\,dA$. On the boundary $\omega(E)$ is the signed geodesic curvature in the Gauss–Bonnet convention. Stokes and Gauss–Bonnet give (3). This computation needs only a $C^2$ metric, with the approximating tensor chosen at least $C^1$ and Stokes applied locally to the exact argument differential, or by taking the tensor $C^2$.

In the moving radial construction take the frame directed into the filling. One can replace $n+i m$ by $-k+i m$ throughout the negative side by the same sign argument. The meridian rate $k$ vanishes exactly at the $2j$ stations. At each station with $m>0$ the meridian rate changes from negative to positive as $\theta$ increases, by formula (2) and the positivity of $U$ in the linked construction. Thus each of these $j$ stations contributes $+1$ through the upward ray and the others do not meet that ray. The inlet contributes $-j$ to the boundary formula for the remaining negative annulus, since both frame vectors reverse there and the boundary traversal reverses. Applying (3) to the annulus truncated in the two open negative collars gives $d=j$ at the receiving circle, as claimed.

The determinant proof also works without a first derivative of $K$ if $RK+Hk$ has the strict sign of $s$ near the seam zeros of $n$ on both sides. For instance if $R_s<0$ there and no such zero is flat, continuity gives this directly for an arbitrarily degenerate sign change. At flat points the simple positive turn in (1) already suffices.

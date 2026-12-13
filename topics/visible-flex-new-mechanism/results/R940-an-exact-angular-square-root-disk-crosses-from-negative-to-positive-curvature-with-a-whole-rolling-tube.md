# An exact angular square-root disk crosses from negative to positive curvature with a whole rolling tube

**Proved by construction.** There is a real analytic embedded disk with the following simultaneous properties.

* The intrinsic polar angle gives a genuine isometric circle action. It does not act by ambient motions. The full shape has infinitely many angular modes on each sufficiently small noncentral orbit.
* The metric is $dr^2/W(r^2)^2+r^2d\theta^2$ for $0\le r\le1/2$. At the central point the two signed principal curvatures are $1,-1/20$. There is a single transverse zero of Gaussian curvature. An entire outer annulus has strictly positive curvature. The same formulas are regular through the transition, including the four angular marks where a meridian or a parallel is asymptotic.
* Everywhere the shape norm is below $1.46$, and the **reach of the closed disk including its edge** is at least $1/1.46$. This is a real moving patch for arbitrary angular phases. Its image alone does not supply unmarked displacement.

The construction uses a square root with moving complex branch points. In particular neither a finite angular spectrum nor meromorphic angular shape entries are imposed. The mean curvature is nonconstant already on one complete latitude. The solution gives a new polar building block with an exact full metric. At the end we describe a restriction on continuing the same formula directly through a second regular pole.

## A family given by scalar differential equations

Use the signed normal acceleration convention of the [variable-speed binormal equations](R940-spatial-rigid-sweeps-and-sliding-closed-geodesics-force-ambient-motion-but-flexing-meridians-give-a-binormal-flow.md). In meridian arclength $s$ and angle $\theta$ write $w=r$, $W=w_s$, $t=w^2$. Use $k,m,n$ for the entries in the ordered orthonormal meridian and parallel frame. Let $\lambda$ be a real constant. Use unknown functions $S,D,U,W$ of $t$ and define
$$
 \tau=\sqrt{1+\lambda t},\qquad Z=S\tau+tU,\qquad
 K=\frac{U^2-D^2\tau^2}{2\tau Z},\qquad
 M=\frac{SU+t D^2\tau}{\tau Z}.
$$
The equations are
$$
 \begin{aligned}
 (W^2)_t&=-K,&\qquad S_t&=M/W,\\
 D_t&=D\big(1/(W\tau)-1\big)/t,&
 U_t&=K/W+\frac{-\lambda SU+\tau(D^2-U^2)}{2\tau Z}.                    \tag{1}
 \end{aligned}
$$
Take
$$
 W(0)=1,\quad S(0)=2a^2,\quad D(0)=a(p-q),\quad U(0)=a(p+q)
$$
with $a>0$. Use $W>0$ near zero. To remove the quotient in $D_t$ put $Q(t)=\int_0^1 K(ut)\,du$. Then $W^2=1-tQ$ and
$$
                    D_t=\frac{D(Q\tau^2-\lambda)}{W\tau(1+W\tau)} .
$$
This also gives local analytic existence and uniqueness through zero. In the integral equations for $S,D,U$ substitute the displayed expression for $W$, with $Q$ computed from these same three continuous functions. On a small ball of such triples all denominators remain away from zero and the averaged composition for $Q$ has bounded Lipschitz constant. Integration from zero supplies the small contraction factor. The identical argument on a small complex disk in holomorphic functions continuous up to its boundary gives analyticity. It also gives continuous analytic dependence on the data near each real choice, using the branches through the given positive roots. For example $K(0)=pq$, and when $a=p=1,\ q=0$, differentiation gives $K_t(0)=-\lambda/4$.

Let $c=\cos(2\theta)$, $b=\sin(2\theta)$. The angular potential and second form are
$$
 P=\sqrt{(S+tD c)/2},\qquad
 k=\frac{M+D c/\tau}{2P},\qquad
 m=-\frac{D b}{2P},\qquad
 n=\frac{U-D\tau c}{2P}.                                                \tag{2}
$$
Use these formulas wherever the roots and denominators stay regular. The first integral
$$
                       (tD)_s=\frac{2tD}{w\tau}                            \tag{3}
$$
shows $wk=P_s$, $w^2 m=P_\theta$. Thus one of the two Codazzi equations is immediate.

## The other two equations, including at the zero of curvature

The two scalar identities
$$
                MU-D^2=2KS,\qquad U/\tau-M\tau=2tK
$$
give
$$
            (M+D c/\tau)(U-D\tau c)=4KP^2+D^2 b^2 .
$$
This is Gauss, since $-w_{ss}/w=K$. For the second Codazzi equation put $L=wn$. It remains to prove
$$
                  P_{\theta\theta}=w^2 L_s-w W P_s .
$$
The left side is $-tD c/P-t^2D^2 b^2/(4P^3)$. On differentiating $L$ the term from $1/P$ is
$$
 -\frac{t^2}{4P^3}(M+D c/\tau)(U-D\tau c).
$$
Using the Gauss identity, the two remaining coefficient comparisons are exactly
$$
 W(U-M)+2tW U_t-2tK=0,\qquad
 W(\tau+1/\tau)D+2tW(D\tau)_t=2D.
$$
They follow from (1), without division by any component of shape. Thus the immersion equations continue also through a whole parabolic orbit.

## A regular analytic pole

Put $x=r\cos\theta$, $y=r\sin\theta$. The polar metric is the Euclidean one plus
$$
 \frac{Q}{1-tQ}(x\,dx+y\,dy)^2 .
$$
The unit polar frame rotated back by $\theta$ is an analytic orthonormal frame across zero. Indeed its change from the coordinate frame uses $(W-1)/t$ times the matrix $(x,y)^T(x,y)$. The function $P$ itself is analytic with positive central value $a$. The trace of (2) is analytic because $1/\tau-\tau=O(t)$. The traceless part in the frame just described is represented by
$$
 (k-n+2i m)e^{2i\theta}
 =\frac{1}{2P}\left[
 (M-U)e^{2i\theta}
 +\frac{D}{2}(\tau+1/\tau-2)e^{4i\theta}
 +\frac{D}{2}(\tau+1/\tau+2)
 \right].
$$
Here $M-U=O(t)$ and $\tau+1/\tau-2=O(t^2)$. This proves analytic extension of the tensor with central eigenvalues $p,q$.

Consequently the frame equations integrate on the simply connected Cartesian disk wherever (1) stays regular with the positive roots. The metric and shape already satisfy the flatness conditions, and integration of the two ambient tangent columns then gives the position, unique up to an initial frame and translation. There is no angular closing equation left. One can generate the immersion just by integrating radially from the pole. With $T,P_1,N$ the meridian tangent, parallel tangent and normal, start at each angle with $X=0$, $T=(\cos\theta,\sin\theta,0)$, $P_1=(-\sin\theta,\cos\theta,0)$ and $N=e_3$. Integrate
$$
       X_s=T,\quad T_s=kN,\quad (P_1)_s=mN,\quad N_s=-kT-mP_1
$$
using $ds=dr/W$. The angular compatibility is precisely what was proved above.

## One complete disk at explicit scale

Take $a=p=1$, $q=-1/20$, $\lambda=-1$, $0\le t\le1/4$. Run the [enclosure script](../scripts/r940_enclose_the_exact_square_root_disk_through_its_entire_change_of_curvature_sign.js) with no arguments. Here are strict bounds, including every angle.

| Quantity | Enclosure |
| --- | --- |
| $K$ | $(-.0511,.0330)$ |
| $K_t$ | $(.234,.451)$ |
| $K(1/4)$ | $(.02766,.03298)$ |
| $W$ | $(.9958,1.0025)$ |
| $S_t$ | $(.948,1.458)$ |
| $D_t$ | $(.497,.770)$ |
| $U_t$ | $(.471,.735)$ |
| $k+n$ | $(.948,1.458)$ |
| shape norm | below $1.458$ |

Here are details of the directed verification. There are 4096 steps of width $2^{-14}$. Enlarge each incoming interval for $S,D,U$ by $.001$ on both sides. Assume temporarily that $Q$ lies in $[-.07,.06]$. On this slab the bounds give $K$ strictly in that same interval and each derivative times the step less than $.0009$ in magnitude. Starting with $Q(0)=K(0)$, the averaging formula and a first-exit argument prove the slab. All positive denominators and roots are checked there. The same compactness bounds permit continuation through all the steps.

For the outgoing update sharpen $Q$ by the hull of the accumulated average over preceding steps and the current whole-step curvature interval, using just the latter at the first step. Compute the three derivative intervals again, and multiply by the step for the endpoint increments. The integral for $K$ uses the same whole-step bounds. Differentiate the quotient for $K$ using $S_t,D_t,U_t$, so no derivative of the moving average is required. Use $[-1,1]$ for $c$ in the trace. A positive trace $T$ gives the shape norm bound $T+\max(0,-K)/T$. The interval primitives enlarge their results by $10^{-12}$ after each elementary operation on endpoints, with binary64 arithmetic and square roots. This covers the rounding costs here. All operands and intermediate results have magnitudes below 100, including the average quotient, whose division uses one reciprocal and a product. The reciprocal at the first nonzero averaging step is larger, but all those divisors are exact positive integer multiples of $2^{-14}$, the largest reciprocal is $16384$, and at and below that value its rounding error is at most $2^{-40}$. The endpoint loop counters and step locations are exact.

These bounds put the single transverse zero in the open interval, with an entire positive annulus after it. In (2) at that zero $U=D\tau>0$, and the scalar identities give $M=D/\tau$. Thus the diagonal entries become proportional to $1+c$ and $1-c$. Each vanishes at its own two marks. There is no jump of either signed normal derivative across the zero.

For $t>0$ the trace has a nonconstant affine numerator in $c$ divided by a square root of a nonconstant affine function of $c$. In fact $D>0$ and $\tau\ne1$. Its square cannot be the square of a rational function of $e^{i\theta}$, since the two roots in $e^{2i\theta}$ of $S+tD c$ are distinct and nonzero ($S>|tD|$). At each such root the order is odd even if the numerator vanishes. Thus the trace has infinitely many angular harmonics and the intrinsic rotation cannot be an ambient action. The half turn and the two axial reflections do preserve the metric and the shape tensor, so the integrated disk has the corresponding physical symmetries.

## Full tube and injectivity

Any two material points can be joined by a minimizing unit speed geodesic of length $l\le 1/.9958$ by comparison with the route through the pole. The boundary causes no extra straight pieces. The metric extends over a neighborhood, and in a sufficiently small convex normal neighborhood near the edge a geodesic between disk points stays in the disk by $s''=ww_s(\theta')^2\ge0$. Thus a minimizer on the compact disk is also locally an ordinary geodesic, including one-sided statements at its ends.

Set $b_0=1.46$. The physical curve on that geodesic has curvature at most $b_0$, with $b_0 l<\pi/2$. Its chord $V$ has length at least $2\sin(b_0 l/2)/b_0$ by projecting tangents onto the midpoint tangent and integrating. This proves injectivity. For every unit direction $\xi$ in the initial normal cone, including the outward conormal combinations at the edge, its scalar product with the initial tangent is nonpositive. Hence along the geodesic the tangent's scalar product with $\xi$ is at most $\sin(b_0 t')$ at distance $t'$ from the start. It follows that
$$
                 \xi\cdot V\le (1-\cos(b_0 l))/b_0
                               \le b_0|V|^2/2 .
$$
This proves the reach assertion directly. If a point at distance $r<1/b_0$ had two distinct nearest points, its displacement direction at the first would lie in this normal cone by the one-sided first variation, with $\xi\cdot V=|V|^2/(2r)$, impossible.

## What must change before closing

The arclength equations extend the moving branch through an ordinary turning point of the orbit radius whenever the other denominators stay away from zero. They are obtained from (1) by
$$
 w_s=W,\quad W_s=-wK,\quad S_s=2wM,\quad
 D_s=2D(1/\tau-W)/w,\quad
 U_s=2wK+wW\frac{-\lambda SU+\tau(D^2-U^2)}{\tau Z}.
$$
Equation (3) continues to hold. Thus $|tD|$ strictly increases with $s$ on a nonconstant branch with positive $\tau$. The angular primitive $P$ cannot return to a constant at a second regular pole on that branch. Indeed the tensor identity $P_\theta=w^2m$ forces the angular oscillation to vanish there for bounded shape, and $P_s=wk$ keeps $P$ bounded on a finite interval of meridian length. The oscillation of $P^2$ is $|tD|$. Simply reversing the regular branch at a large latitude also reverses the derivative of this oscillation before any match of the two-jets.

The disk therefore solves the exact mixed-curvature polar problem on a whole new family of first patches. The formula alone does not close the two polar regions into a single surface or give the required global motion.

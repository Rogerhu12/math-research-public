# A local quadratic metric test and a Jacobi clock on the original 142-piece motion

**Proved conditional correction theorem.** Let $X_t$ be the [actual unscaled 142-piece motion](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md), $X=X_{1/2}$, $g=X^*e$ the **original fixed middle metric**. Seek one physical increment $H_t:M\to\mathbb R^3$ and one material tangent field $v_t$ on the same closed sphere $M$. Use the three original reflections for both, continuity in spatial $C^2$ for $H$ and in spatial $C^1$ for $v$. Set
$$
     Y=X_t+H,\qquad A=I+\nabla^g v,\qquad W=A^\top g A,\qquad G=Y^*e.
$$
Here $A^\top g A$ denotes the pullback of the inner product under the endomorphism $A$. Test the following inequalities at **each individual material point and time**, with the original physical length units:
$$
 \begin{aligned}
    &|H|\le .000107,\quad Y\text{ immersed},\quad
               \|S_Y\|\le 1/.2986651,\\
    &|v|_g\le .0001,\qquad \|\nabla^g v\|_{\rm op}\le .1,\\
    &(1-.87\cdot10^{-6}) W\le G\le(1+.87\cdot10^{-6}) W .                 \tag{1}
 \end{aligned}
$$
Then a $C^2$ material registration gives $C^2$ embeddings on the unchanged physical images of $Y$, continuous in spatial $C^2$, with
$$
       (1-10^{-6})g< F_t^*e <(1+10^{-6})g,
       \quad D(F_0)<2.986650,\quad \operatorname{reach}(F_t)\ge .2986651,
       \quad \delta_{\rm mat}>.30008D(F_0),\quad\delta_{\rm E}>0.
$$
The two displacements hold at the same time. One can replace the bound on $H$ by the one-sided image distance bound in [the displacement test](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md). We give a sharper curvature-dependent version below, including refinement at fixed nonzero material displacement.

The last line of (1) involves only the original first derivatives of $X_t$, first derivatives of $H,v$, and at most **second** derivatives of $X$, all at the original sites. In particular, in local coordinates
$$
         W_{ij}=\langle \partial_i X +\Pi_X\partial_i(dX\,v),
                              \partial_j X+\Pi_X\partial_j(dX\,v)\rangle
$$
where $\Pi_X$ projects to the tangent plane. Thus (1) keeps the full quadratic terms of both changes. No interpolation at displaced labels or third derivatives of the original physical splines are needed. This theorem does not assert that fields passing (1) have been found.

## Exact differential of the registration

First suppose the reference metric and fields are smooth. Set $\Psi(x)=\exp_x^g v(x)$, on the **target** of the material coordinate change. We take $F=Y\circ\Psi^{-1}$. Write $l=|v(x)|$, $D=\nabla^g v(x)$, and $P$ the orthogonal projection to $v(x)^\perp$ for $v(x)\ne0$. On $0\le s\le1$ let $\gamma(s)=\exp_x^g(sv(x))$. Solve the two scalar equations
$$
 \begin{gathered}
    u''+l^2 K_g(\gamma(s))u=0,\qquad
    (u_1(0),u_1'(0))=(1,0),\qquad (u_2(0),u_2'(0))=(0,1),\\
    a=u_1(1),\qquad b=u_2(1).
 \end{gathered}
$$
Transferring $d\Psi$ back along $\gamma$ by parallel transport gives exactly
$$
                   B=A+P\big((a-1)I+(b-1)D\big).                           \tag{2}
$$
At $l=0$ use $B=A$. Indeed varying the initial point with velocity $w$ gives a Jacobi field with initial data $w,Dw$. This follows by differentiating the geodesic equation and commuting the two covariant derivatives. In a parallel frame the longitudinal component is affine in $s$ and the other solves the displayed scalar equation. This proves (2). In particular $G$ should be compared with $B^\top gB$ at $x$.

Here and below the reference in the application has $|K_g|\le 1/.298773^2<11.21$ by the tube bound. More generally for $|K_g|\le k$ put $z=\sqrt{k}l$. The integral equation for $u$ gives
$$
   |a-1|\le\cosh z-1,\qquad |b-1|\le\frac{\sinh z}z-1 .
$$
The bounds follow by iteration using the kernel $(s-t)l^2 K(\gamma(t))$ and the initial functions $1,s$, with the usual continuous values at $z=0$. Consequently
$$
        \|(B-A)A^{-1}\|\le
           d=\frac{\cosh z-1+\|D\|(\sinh z/z-1)}{1-\|D\|}.                   \tag{3}
$$
Under (1), $d<6.44\cdot10^{-8}$ by summing the first nonconstant term of each series and bounding the rest by a geometric series with ratio at most $11.21\cdot10^{-8}/12$. Thus
$$
                        (1-d)^2 W \le B^\top g B \le (1+d)^2 W .
$$
The lower ratio $(1-.87\cdot10^{-6})/(1+d)^2$ is above $1-10^{-6}$, the upper ratio $(1+.87\cdot10^{-6})/(1-d)^2$ below $1+10^{-6}$. In particular $\Psi$ is locally invertible and a diffeomorphism by compactness and simple connectivity. It commutes with the reflections. The displacement test therefore applies before and after re-registration.

## Variable curvature and refinement

If $k_-\le K\le k_+$ on the geodesic, the two coefficients in (2) lie in the respective intervals
$$
                 [C(k_+),C(k_-)],\qquad [S(k_+),S(k_-)] ,
$$
where
$$
   C(q)=\sum_{j\ge0}\frac{(-ql^2)^j}{(2j)!},\qquad
   S(q)=\sum_{j\ge0}\frac{(-ql^2)^j}{(2j+1)!}.
$$
We still assume the small $z$ above, so all solutions with either set of initial data are positive for $0<s\le1$ by the same estimates. For a constant reference $q$ subtract its solution from the actual one. The difference has zero initial data and constant-coefficient forcing $l^2(q-K)u$. Its integral kernel is $(s-t)S(q)$ with the series evaluated at $(s-t)l$ instead of $l$, positive for $s>t$. This proves the stated enclosure. It suffices to bound curvature on any material neighborhood containing the geodesic, for instance the portion where $|X(x')-X(x)|\le l$.

Replace $a,b$ in (2) by the midpoints of these intervals to get $B_0$, and write $\delta_a,\delta_b$ for their half-widths. In (1) one can use $W_0=B_0^\top g B_0$ in the last row and replace $.87\cdot10^{-6}$ by any $e_0$ satisfying
$$
       \frac{1-e_0}{(1+d_0)^2}>1-\epsilon,\qquad
       \frac{1+e_0}{(1-d_0)^2}<1+\epsilon,\qquad
       d_0=(\delta_a+\|D\|\delta_b)\|B_0^{-1}\|<1 .                         \tag{4}
$$
This gives final tolerance $\epsilon$. The same proof works with any tighter interval bounds for $a,b$. In particular (3) does not impose a nonzero floor for a fixed clock. On the fixed geodesic subdivide $[0,1]$ and propagate the scalar solutions with the piecewise constant lower and upper curvature bounds in place of $K$. The comparison still holds since the zero-initial-data Green kernel on each entire forward interval is positive by the estimate for $u_2$ with the new initial time. The intervals converge to points as the mesh tends to zero, by uniform continuity of $K$ and the integral equation. This concerns the clock evaluation only. An actual refinement of shape and material fields still needs a sequence satisfying the Gram inequalities with tolerances decreasing to the required scale.

## Regularity of the original input

The [142-piece middle](./R940-the-actual-142-piece-sphere-has-exact-area-registration-and-integrated-half-trace-under-0562-ppm.md) is $C^{2,1}$ in its smooth material charts. In particular $g$ has locally Lipschitz Christoffel symbols and its curvature is continuous by Gauss. For precision in using (2), approximate $X$ in spatial $C^2$ and $v$ in $C^1$ by smooth fields on the fixed sphere, uniformly in time, preserving reflections by averaging. Such approximations follow by mollification in charts and a smooth partition of unity. The resulting smooth metrics converge in $C^1$, with curvatures converging uniformly by the second fundamental form formula. Their geodesics with the specified initial data converge uniformly in position and velocity to those of $g$, by local uniqueness and continuous dependence for the limiting Lipschitz geodesic system. This also follows by compactness in the tangent bundle from the uniform energy bounds and uniqueness of every subsequential limit. The parallel transports and the two scalar propagators converge uniformly by their integral equations. Thus the maps and their differentials converge uniformly, the latter by (2) including at $l=0$. In particular (2) also computes the derivative of the limiting $C^1$ map. This argument needs no classical second derivatives of $g$ at the spline knots.

All transfer inequalities have strict slack after (3) or (4). Use a sufficiently close smooth reference and field to define $\Psi$, keeping the actual $Y$ unchanged. By uniform convergence the comparison is strict with the pullback of the **original** $g$ under this smooth-coordinate $\Psi$. This gives the required $C^2$ registration, continuous in spatial $C^2$ by smooth geodesic dependence for the fixed smoothed metric and inversion on the compact sphere. The smoothing accuracy can be chosen separately for each positive tolerance. It does not change the metric being tested.

## Entire time intervals

For polynomial time dependence in local fields and their first spatial derivatives, (1) is a finite-degree polynomial comparison in time. For example, write
$$
 \begin{aligned}
      Y(t)&=(1-t)Y_0+tY_1+4t(1-t)U,\\
      v(t)&=(1-t)v_0+t v_1+4t(1-t)V,\qquad 0\le t\le1.
 \end{aligned}
$$
Use paired matrices $D_i=(dY_i,I+\nabla v_i)$ and $J=(dU,\nabla V)$. For any such matrices define the symmetric bilinear expression
$$
    [B,C]=\operatorname{sym}\big(B_1^\top C_1-B_2^\top g C_2\big).
$$
Putting $\Delta=D_1-D_0$, $D_*=(D_0+D_1)/2$, $u=4t(1-t)$ gives the exact identity
$$
 G-W=(1-t)[D_0,D_0]+t[D_1,D_1]+u\left(
        -\tfrac14[\Delta,\Delta]+2[D_*,J]+(2t-1)[\Delta,J]+u[J,J]\right).
$$
In particular the leading interior correction is a **linear** solve against one quarter of the paired squared difference. The skew term has weight at most $2/(3\sqrt3)$ and the final quadratic term has weight at most one. Alternatively one can test both signs of the last row of (1) by positive semidefiniteness of their degree-four Bernstein coefficients on subdivided time intervals. The same holds with degree twice the maximum time degree for general polynomial controls. This step accounts for time between samples and is independent of the separate spatial enclosure and focal tests.

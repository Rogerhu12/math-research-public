# A curved arc of zero mean curvature with an attached orthogonally ruled strip at a stalled peak

**Proved.** Assume the [two-sign set has empty interior](./R940-the-support-hull-at-zero-mean-curvature-in-the-absence-of-two-sign-interior.md) on a $C^2$ pose with nonzero obstructing equilibrium at a smooth fixed comparison metric $g$. There is a nonconstant spatial arc $C(x)$, parametrized by arclength, with continuously varying curvature $\kappa>0$. The image contains the whole one-sided strip
$$
     X(x,s)=C(x)+c\,s V(x),\qquad
     0\le s<\delta,\qquad U=C',\quad V=C''/\kappa,\quad c=\sqrt{\lambda_{-\sigma}}.       \tag{1}
$$
Here $\sigma=\pm1$ is the sign saturated in direction $U$ **on the arc**, and the opposite sign in direction $V$ remains saturated on the strip. The arc lies in the common support of the two signs. Both its normal curvatures in these directions vanish and $H=0$ there. The rulings go to the side toward which the curve bends. This is stronger than existence of separate straight and curved pieces. Such arcs and strips occur in every neighborhood of any farthest point of the support.

Set $N$ to the spatial surface normal and $\tau=V'\cdot N$. The material metric in these coordinates and the exact constraints on the whole strip are
$$
 \begin{split}
   g&=ds^2+J(x,s)^2\,dx^2,\qquad J_{ss}+K_g J=0,\\
   J(x,0)&=1/\sqrt{\lambda_\sigma},\qquad J_s(x,0)=-c\kappa J(x,0),\\
   \lambda_-J^2&\le(1-c\kappa s)^2+c^2\tau^2s^2\le\lambda_+J^2.        \tag{2}
 \end{split}
$$
In particular at every point of the arc,
$$
                    \sigma(K_g+c^2\tau^2)\le0 .                         \tag{3}
$$
Thus, for example, it suffices for strict descent that simultaneous saturation have empty interior and the zero mean curvature set contain no such curved asymptotic arc. This allows a continuum of zero mean curvature points. It does not require star-shapedness.

## One sign becomes constant along its lines

Take arbitrarily small transverse eigenline coordinates at a farthest support point as in the [open patch proof](./R940-an-equilibrium-of-the-maximal-strain-forces-an-open-patch-of-saturated-directions.md). Recall that
$$
   \partial_x(U\mu)=\partial_y(V\nu),\qquad
      \partial_y\nu=\alpha\mu,\quad \partial_x\mu=\beta\nu,\qquad
           \alpha=U_x\cdot V,\quad\beta=V_y\cdot U .
$$
On these rectangles the common vector measure cannot vanish. By the separate normal cancellations of the support hull theorem, at least one of $\alpha\mu,\beta\nu$ must be nonzero. Interchanging the lines and their signs if necessary, then reversing the $y$ direction if necessary, take a smaller rectangle with $\mu$ mass and $\alpha\ge c_0>0$. This interchange preserves the displayed equations and $\sigma$ now refers to the horizontal sign.

Here $\beta\nu=0$. Indeed if nonzero on a subrectangle, shrink there to fix its coefficient strictly away from zero in one sign. The open patch argument in the $x$ direction then gives an open rectangle in the support of $\mu$. On a still smaller rectangle there, $\alpha\mu$ gives an open rectangle in the support of $\nu$. This contradicts empty two-sign interior. Hence $\mu=dx\,d\eta(y)$ throughout, and the normal cancellation gives $V_y\nu=0$ as a vector measure since also $\beta\nu=0$ and $V$ has constant length.

Take $y_0$ in the interior of the coordinate range belonging to the support of $\eta$. The entire horizontal interval at $y_0$ belongs to the support of $\mu$. The upper open subrectangle $y>y_0$ belongs to the support of $\nu$. Indeed $\partial_y\nu\ge c_0\,dx\,d\eta$ gives positive density there, by integrating first against nonnegative $x$ tests and using positive $\eta$ mass in every neighborhood of $y_0$. This works even for an atom of $\eta$. By closedness the horizontal interval at $y_0$ belongs to both supports. By continuity $V_y=0$ throughout the upper subrectangle. Hence its vertical lines go straight in the actual image, with spatial direction $V$ at the common arc.

By the two normal cancellations, along the arc $U_x=\alpha V$ before arclength normalization. Passing to arclength multiplies $\alpha$ by a continuous positive factor. Thus the arc is $C^2$, $V$ is its principal normal, and $V$ is $C^1$ along it. Choose a compactly contained nontrivial subarc. The constant stretch along each vertical line and the first variation argument for a straight saturated segment give (1) with $s$ the unit $g$-geodesic parameter, uniformly on that subarc.

## The actual normal Jacobi field

The unit $g$ geodesics vary with $C^1$ initial point and direction. Initially the transverse derivative is $g$-orthogonal to their velocities by the distinct eigenlines. By the geodesic first variation it stays orthogonal. Its length $J$ solves the normal Jacobi equation while positive. Since $V'=-\kappa U+\tau N$, the middle expression in (2) is exactly $|X_x|^2$. At $s=0$ equality holds on the side of sign $\sigma$. The first $s$ derivative of $|X_x|^2-\lambda_\sigma J^2$ vanishes there. To see this at the one-sided endpoint, extend the material geodesic coordinates through zero by the same initial data, without requiring (1) on that extension. The variation field is differentiable in $s$ across zero by the Jacobi equation. The metric inequality holds on both sides. This gives the prescribed derivative of $J$. The second derivative on the strip of $|X_x|^2-\lambda_\sigma J^2$ at zero is $2(K_g+c^2\tau^2)$, proving (3).

The conclusion applies also to $C^2$ limits of the single near-maximizing poses in the strict-slack fixed-metric alternative. It gives a test on a single such limit. Uniform control of its applicability along refining sequences remains to be proved.

# The two endpoint cubic terms on the signed shoulder

Take the [actual long shoulder after both smooth corrections](../notes/2026-12-10-smooth-two-sided-penalties-on-the-complete-long-shoulder-improve-the-area-but-miss-a-second-waist-focus.md). The **literal** radial target used there cannot be exact with the retained waist, even for a new $C^2$ filling. This does not estimate the minimum Gram defect, and an endpoint mismatch alone is not a numerical convergence test.

The metric is $L^2dy^2+J(y)^2d\phi^2$ on $0<y\le1$ with pole at zero. Put $u=1-y$, $C=J(1)$. The radial controls are $m_0,\ldots,m_{15}$ on clamped quintic splines of 17 equal intervals with the first and last three coefficients omitted. In the script,
$$
 J=CA+L(y-A-B)+\sum m_i B_{i+3},\quad
 A=1-10u^3+15u^4-6u^5,\quad B=-u+6u^3-8u^4+3u^5.
$$
The first retained spline has leading term $D y^3$ at zero, $D=10\cdot17^3/(1\cdot2\cdot3)$, by the clamped basis recursion; reflection gives the last one. Thus
$$
 [u^3]J=4L-10C+Dm_{15},\qquad [y^3]J=10C-6L+Dm_0 .
$$

With $L=2.2170916917620276$, $C=1.0900378754761053$, $m_{15}=-.01069530327674486$, $m_0=.00020397026131046625$, the two numbers are respectively $-89.6087203$ and $-.7319949$ (rounded). In particular $K=-J_{yy}/(L^2J)$ is strictly positive just off the waist. The weak arc curvature is $-.1304326587$ but the mirror tip has positive curvature. By continuity this is impossible, since on every sufficiently close circle $c$ vanishes somewhere and $K=-b^2$ there. At the pole the two physical second derivatives of the downward height are $C_x=1.3617506218622495,C_y=8.850218970232827$. Exact Gauss at the pole requires $-6[y^3]J/L^3=C_xC_y/L^4$, i.e. $[y^3]J=-.9059760$. Both differences are insensitive to rounding by $10^{-12}$ in the printed inputs.

## The regularity distinction matters

Assume a planar geodesic waist, the same constant vertical conormal, and a sign-changing $c(0,\cdot)$ with zeros of empty interior. For a smooth exact realization all one-sided meridian jets of $K$ vanish at that waist. Indeed $K(0)=0$, $b(0)=0$, $a(0)c(0)=0$ so $a(0)=0$ by density. In arclength $s$, if all derivatives of $a,b$ of orders below $n$ vanish there as functions of $u$, then $b_s=a_u/J-2jb$ kills the $n$th derivative of $b$. Differentiating Gauss $n$ times yields $K^{(n)}=c\,\partial_s^n a$ there. Evaluation at a zero of $c$ kills the left side, then density kills the right factor everywhere. This induction uses only the indicated finite regularity at each order.

In particular an analytic radial profile leaving a sign-changing waist at finite order would need a corresponding loss of regularity of the immersion there. At mere $C^2$ this induction cannot be used, but the sign test above still applies. One can eliminate the two controls algebraically, setting $m_{15}=(10C-4L+\tau)/D$ and $m_0=(6L-10C-C_xC_y/(6L))/D$. A positive $\tau$ buys a saddle entrance, **not** a smooth realization through a sign change. The same elimination is available with strictly positive waist curvature, where a finite-order entrance carries no such forced flatness.

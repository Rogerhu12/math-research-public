# R3214. An intrinsic steering law at the first bend, valid at spatial C²

**Proved.** In the exact limiting immersion of R3186 let $k$ denote intrinsic Gaussian curvature. Work in a regular chart where the initial metric is smooth. On any curved arc of R3210 with $k<0$ let $u$ be its unit tangent and $v$ the other orthonormal direction for $g$. Then
$$
 \langle\nabla_u u,v\rangle=\tfrac14\,d\log(-k)(v).
 \tag{1}
$$
Equivalently the arc is an unparametrized geodesic of $\sqrt{-k}\,g$. This law involves the fixed initial metric alone. It uses no third derivatives of the isometric embedding.

At the first bend point $p$ in such a chart there are only the following possibilities.

* $k(p)<0$ and $d k_p(v)=0$. Where the gradient is nonzero the incoming straight segment therefore follows the unique initial-metric geodesic through $p$ tangent there to the curvature gradient.
* $k(p)=0$ and $dk_p=0$.

In particular a regular zero of curvature cannot be the first bend. No assertion is made here at a seam lacking the indicated smoothness. To use this criterion for descent one must still exclude the remaining cases and check the other hypotheses of R3186 and R3210.

## A transverse estimate without derivatives of the second form

Extend the active frame $u,v$ locally as a $C^1$ orthonormal frame in the material metric near the arc. Use simultaneous coordinates $u=a\partial_s$, $v=b\partial_r$ with positive continuous speeds as in R2942. Take the arc on $r=0$. Write $L,M,N$ for the entries of the second form in this orthonormal frame, in that order, and $\omega(w)=\langle\nabla_w u,v\rangle$. On the arc $L=N=0$. In a negative curvature neighborhood let $Q$ be the signed square root of $-k$ agreeing with $M$ on the arc. Gauss gives
$$
 M-Q=\frac{N}{M+Q}L .
$$
The equations of Codazzi in divergence form are
$$
 \begin{split}
 \operatorname{div}(Lv-Mu)&=\omega(v)M-\omega(u)N,\\
 \operatorname{div}(Mv-Nu)&=\omega(u)M-\omega(v)L .
 \end{split} \tag{2}
$$
All equations are valid distributionally. For instance use the orthonormal frame $dX(u),dX(v),n$ of class $C^1$, take exterior derivatives of its connection forms by the product rule $d(e_i\cdot de_j)=\sum_\ell de_i^\ell\wedge de_j^\ell$, and use the intrinsic connection of $g$. The product rule follows by local $C^1$ approximation. This also gives Gauss pointwise by continuity. Testing divergences against $C^1$ functions gives the coordinate versions with area density $1/(ab)$.

Subtract the known $Q$ term from the first equation. The result has the form
$$
 \partial_r P+\partial_s(cP)=f,\qquad
 P=L/a,\quad c=-aN/[b(M+Q)]
$$
with $f$ continuous, $P(s,0)=0$, and merely continuous transport speed $c$. On each compact subinterval $J$ of the arc,
$$
 \int_J|P(s,r)|\,ds=O(|r|).
 \tag{3}
$$
Here is a proof that does not require uniqueness of characteristics. Choose a $C^1$ primitive $A$ with
$$
 A_s=P,\qquad A_r=-cP+\int_{s_*}^s f(x,r)\,dx .
$$
The continuous derivatives specified here are compatible by the distributional equation, so one can integrate on a rectangle, or first convolve and pass to the limit. For a finite ordered partition of $J$ at time $r$, follow solutions of $ds/dz=c(s,z)$ back to zero. They exist by continuity and stay in a fixed larger interval for small $|r|$. Choose them in weak order, merging at meetings. For instance add curves in order, following the preceding one after their first meeting in backward travel. Along each curve the derivative of $A$ is just the displayed integral of $f$. At zero $A$ is constant in $s$. Summing absolute increments of $A$ over the partition now costs at most $|r|\sup|f|$ times the length of the larger interval by the ordering at every intermediate time. The total variation is the left side of (3).

Consequently $\int_J|M-Q|(s,r)\,ds=o(|r|)$ since $N$ tends uniformly to zero there. Subtract $\operatorname{div}(Qv)$ from the second equation in (2). Test in $s$ with an arbitrary compactly supported smooth function and integrate in $r$ from zero to $\epsilon$. The top and bottom flux difference is $o(\epsilon)$ by (3), and the horizontal flux contribution after integration by parts is $o(\epsilon)$ since $N=0$ on the arc. Divide by $\epsilon$ and pass to zero. Since $\operatorname{div}v=-\omega(u)$, continuity gives
$$
 0=2\omega(u)Q-vQ .
$$
This proves (1). The conformal geodesic statement follows from the connection for the length multiplier $(-k)^{1/4}$.

## Approaching the first bend

At a point of negative curvature use the curved subarcs approaching $p$ in R3210. Their geodesic curvature tends to zero. Equation (1) implies $dk_p(v)=0$.

If $k(p)=0$, the whole trajectory is asymptotic on both sides, so $k\le0$ there and $dk_p(u)=0$. Suppose $dk_p(v)\ne0$. No negative-curvature points of the curved subarcs can approach $p$ since $v k=4k\omega(u)$ there. Hence on some nonempty curved subarc near $p$ the entire second form vanishes and $v k$ is bounded away from zero. Take a compact shorter arc. On one side, choosing $r$ increasing toward that side, $k(s,r)\ge c_0 r$ on the corresponding thin strip. Thus the second form is definite with fixed sign there, and $|L|\cdot |N|\ge c_0 r$. But $\int_J|L|\,ds=O(r)$ by the rectangle estimate in R3202: integrate $dX(u)\cdot dn$ around the rectangle, using $L=0$ on the arc and the fixed sign on the opposite side. Since $\sup_J|N(s,r)|\to0$, this contradicts the product lower bound. This proves the second alternative.

# Every short two-point contact is a probability of focal variations on a real circle

**Proved.** Let $X$ be a compact $C^{1,1}$ embedded surface of reach at least $R$, with $C^1$ induced metric $G$ in the chosen material coordinates. Put $k=1/R$. Suppose a signed normal-chord test
$$
        \Gamma=2\epsilon N(p)\cdot (X(q)-X(p))/|X(q)-X(p)|^2
$$
equals $k$ at a distinct pair. Its ball has center $c=X(p)+\epsilon R N(p)$ and no image point inside. If the chord is shorter than $2R$, the **whole shorter circular arc** from $X(p)$ to $X(q)$ about $c$ lies on the image. Its material preimage is a $C^2$ geodesic. For every $C^2$ variation $V$ of the positions, write the arc as
$$
       X(\gamma(t))=c+R n(t),\qquad n(t)=n(0)\cos t+n'(0)\sin t,
                  \quad 0\le t\le\theta<\pi .
$$
Here $n(0),n'(0)$ are orthonormal. With $a(t)=\gamma'(t)/R$, one has
$$
 D\Gamma[V]=\int_0^\theta
       \left[\epsilon N\cdot(\nabla_G^2 V)(a,a)-2k\,dX(a)\cdot dV(a)\right]
                    \frac{\sin(\theta-t)}{1-\cos\theta}\,dt .       \tag{1}
$$
The weight is a probability. For a chord of length exactly $2R$ one has instead
$$
                 D\Gamma[V]=-\frac{(X(q)-X(p))\cdot(V(q)-V(p))}{4R^3}.
                                                                    \tag{2}
$$

## Why the shorter arc belongs to the surface

Put $r(x)=|X(x)-X(p)|$. By the absolute normal-chord inequality **based at $x$**, for $0<r<2R$ the intrinsic gradient satisfies
$$
                       |\nabla r|\ge\sqrt{1-r^2/(4R^2)} .
$$
Follow steepest descent from $q$ at unit speed. On closed subintervals of $0<r<2R$ the field is locally Lipschitz. The length to the unique zero is at most
$$
               \int_0^{r(q)}\frac{du}{\sqrt{1-u^2/(4R^2)}}=R\theta .
$$
Indeed the positive gradient bound prevents any positive stopping value, and the curve has a limiting point by the length bound. Radial projection about $c$ onto the ball boundary cannot increase length anywhere on the exterior, and strictly decreases the length of any nontrivial portion in the strict exterior. Every joining path on that sphere has length at least $R\theta$. Equality therefore holds throughout, proving that the entire minor arc belongs to the surface and is minimizing there. Its preimage is $C^1$ by local inverse charts and has constant speed $R$. In material coordinates the weak Euler equation for energy has continuous right side $G_{ij,\ell}\dot\gamma^i\dot\gamma^j/2$ for the derivative of $G_{\ell j}\dot\gamma^j$, so the preimage is $C^2$ and solves the geodesic equation. At every arc point the supporting sphere is tangent, hence $\epsilon N=-n$ throughout by continuity.

## The derivative along the arc

Write $U(t)=V(\gamma(t))$ and $f(t)=n(t)\cdot U(t)$. Differentiating $\epsilon N(p)\cdot dX(\gamma'(0))=0$ gives
$\epsilon\dot N(p)\cdot R n'(0)=n(0)\cdot U'(0)$. Differentiate the signed quotient at the fixed material pair. Its value $k$ makes the contribution of the denominator combine with that of the displaced chord, yielding
$$
 D\Gamma[V]=
          \frac{f(0)\cos\theta+f'(0)\sin\theta-f(\theta)}
                     {R^2(1-\cos\theta)} .
$$
Indeed the numerator before division is $n(0)\cdot U'(0)\sin\theta-n(\theta)\cdot(U(\theta)-U(0))$. The bracket in (1) equals $-(f''+f)/R^2$ by the geodesic equation and $n''=-n$. Integration by parts proves (1). For a diameter chord the normal variation contributes zero, giving (2) directly.

## Conversion of the equilibrium measure

Apply this to [the limiting balance (2)–(4)](./R940-vanishing-heat-weight-gives-a-nonzero-contact-stress-calibrated-by-the-limiting-immersion.md). Replace every distinct short chord by the probability (1) of signed tangent tests. This defines a Borel kernel since on the short distinct locus the arc, unit direction and inverse map along it vary continuously (rescale the integration interval to $[0,1]$). The resulting decomposition has only a positive focal measure $\rho$ on the resolved diagonal and a positive measure $\sigma$ on diameter pairs. It preserves reflection invariance, total mass and the balance on every smooth test. Its focal measure still has no spatial atoms because the added arcs have atomless time distributions and are injective.

It also preserves the strong calibration
$$
            \int |k-\epsilon N\cdot(\nabla_G^2 X_\delta)(a,a)|\,d\rho
                               \longrightarrow0                    \tag{3}
$$
for the smoothings in the linked proof. For the added terms use (1) with $V=X_\delta$. At every fixed distinct pair the derivative converges to $-k$ by $C^1$ convergence and scaling. The derivatives are uniformly bounded by the $C^{1,1}$ bound and the normalized chord estimates, or directly by (1). The first-derivative term in the bracket tends uniformly to $-2k$. Thus the integral of the signed deficit on the added terms tends to zero. Its negative part is uniformly $o(1)$ by the same positive convolution and normal freezing as in the linked proof, proving (3). The conversion requires no classical second jet of $X$ on the arcs.

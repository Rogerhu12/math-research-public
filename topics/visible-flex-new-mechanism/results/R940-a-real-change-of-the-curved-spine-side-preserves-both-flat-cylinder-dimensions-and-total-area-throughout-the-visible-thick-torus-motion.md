# Keeping the full flat components and the total area of the sheared rolling torus

**Material registration.** The reported two-mark lower bound uses the explicitly chosen material map. The [spatial symmetry and material phase theorem](R940-the-spatial-involutions-of-the-rolling-torus-lock-both-material-phases-in-any-exact-continuous-common-metric.md) shows that the moving meridional phase used for this witness is incompatible with a continuous exact common metric on these symmetric surfaces. The diameter, reach and conformal-class statements retain their original hypotheses. The displacement in the symmetry-compatible registration is a separate physical measurement.


Use the [two-cylinder construction](R940-a-nonconvex-rolling-torus-has-one-exact-marked-conformal-class-one-total-area-and-simultaneous-strict-thickness-and-two-displacement-bounds.md) with $R=1.003$, $B_0=2.148$, initial side $s_0=.36$, initial positive insert $\ell_0=.03$, and $\beta\in[0,.048]$. Let $P_\beta$ be the circumference of an actual raw cylinder, given by $J(1)$ in the preceding calculation. Choose
$$
 b_\beta=L/P_\beta,\qquad \ell_\beta=\ell_0 P_\beta/L .
$$
Every scaled open flat component is then exactly the fixed intrinsic cylinder of circumference $L$ and height $\ell_0$. Keeping the total area becomes the single equation
$$
 A_{\rm base}(\beta,B,s)= A_{\rm base}(0,B_0,s_0)(P_\beta/L)^2 .
$$
The centers remain on a centrally symmetric nonconvex spine. Its side graph is $(s v,\epsilon\sin^6(\pi v))$ with the original reflected translates, $0\le v\le1$. This changes an extended curved part of the physical body.

For fixed $B=B_0$, the raw area of the curved side per unit $v$ is
$$
2\pi R V+\int(\rho-R)\sqrt{(V\sin\theta+q p\cos\theta)^2+(V\cos\beta\cos\theta)^2}\,d\theta,\qquad
p=\frac d{dv}\epsilon\sin^6(\pi v),\quad V=\sqrt{s^2+p^2},\quad q=\sin\beta .
$$
The original arc area stays fixed when $s$ increases since translating a full bend preserves its metric. We have $|p|<4\pi\epsilon$, $s\ge .36$ and $|p|/s<.0011$. For a unit meridian direction, the derivative of the square root with respect to $V$ is
$$
\frac{V(1-q^2\cos^2\theta)+q p\sin\theta\cos\theta}
{\sqrt{(V\sin\theta+q p\cos\theta)^2+(V\cos\beta\cos\theta)^2}}
>\frac{1-.048^2-.024(.0011)}{1+.048(.0011)}>.997 .
$$
Also $\partial_s V> .999999$. Therefore the two-side area derivative is greater than $2(.996)L>37.9$.

At $\beta>0$ the original base area is strictly below the target by the flat-cylinder invariant in the preceding result. To bound the deficit, set $a=1-q^2(1-n^2)\cos^2\theta$ and $y=q n\sin 2\theta/a$. The pair of square roots in $J(n)$ has mean $\sqrt a\,m(y)$. Since $a>.9976$ and $|y|<.0482$, one has
$$
1-\sqrt a\,m(y)\le .501 q^2(1-n^2)\cos^2\theta+.127q^2 n^2\sin^2 2\theta .
$$
The closed-form moments $W<12.73$ and $M<.095$ imply $J(n)>L-6.38q^2$. With $S<14.217$ and $P_\beta\le L$, the missing raw area is below $.21$. Thus the new target has a unique solution $s(\beta)\in[s_0,s_0+.0056)$, continuous including zero; it is smooth by the implicit function theorem. This is an actual nonlinear area root, independent of the marked conformal period.

The convex comparison turns are unchanged. The fixed-height ripple on a longer side has smaller first and second derivative bounds. The full physical core consequently keeps the same exterior radius above $2.01504907$ at every shear. Since $b_\beta\ge1$ the new whole reach is at least $1.003$. Initially $D_0<9.903370+.0001+2(.0001)^2/B_0+.03<9.934$. At the terminal phase the curved-side enlargement increases the rightmost spine coordinate. The unscaled terminal opposite-core lower diameter exceeds the earlier conservative $9.97401131$; the current scale is at least one. The same two section marks can be compared in normalized period coordinates even when the rectangular moduli differ. The estimated $P_\beta\ge L-.126Mq^2$ bounds $b_\beta<1.000002$, so their half-chord change is at least $Y-b_\beta X>3.0842$.

This family matches the circumference and width of every flat component as well as the total area, reach and genuine macroscopic bounds. The marked conformal classes and the complete material metrics still require independent control. Varying the distribution of curvature on the base, with the side length recomputed from its area equation, keeps these cylinder and area conditions available for a new period solve.

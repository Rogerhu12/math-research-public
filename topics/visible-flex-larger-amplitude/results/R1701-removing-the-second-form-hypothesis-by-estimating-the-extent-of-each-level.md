# R1701. Removing the second-form hypothesis by estimating the extent of each level

**Proved.** Keep all the conditions on the metric and the two circular ends in [R1699](R1699-entropy-across-overturned-levels-of-a-negative-annulus.md). If
$$
 1<\gamma\le\sqrt5/2,
$$
the conclusion holds for **every** $C^2$ isometric immersion of this kind. In particular neither a rate assumption on its second form nor a monotonicity assumption on the initial rise of $r^3 r_{ss}$ is needed. The restrictions on decreases at different scales in R1699 still apply.

More generally suppose $|l|=O(s^\lambda),\ |m|=O(s^\mu)$ for
$0\le\lambda,\mu\le(\gamma-1)/2$. Put
$$
 \eta=\frac1{\gamma+1-\mu},\qquad
 b=\frac{\gamma-1-\lambda-\mu}{1+\lambda}.
$$
The same conclusion holds if $\eta>4b$ and $\gamma<2(1+\lambda)$. Equality in the first comparison is allowed when $m=o(s^\mu)$. The first assertion uses $\lambda=\mu=0$ and the flat end. In fact $1/(\gamma+1)\ge4(\gamma-1)$ is precisely $\gamma\le\sqrt5/2$.

## How far can an early level extend?

Use the variables of R1699. Every point of $X=x$ satisfies
$$
 c x^{1/(1+\lambda)}\le s\le C x^\eta .
 \tag{1}
$$
The first bound follows by integrating $X_s=rl$. For the second, follow a path in $X\le x$ to the initial end, for example the decreasing gradient trajectory on the Gauss sphere up to its limiting pole. For every $0<t<s$ there is some angle with $X(t,u)\le x$. Since $|X_u(t,u)|\le C t^\mu$, the set with $X(t,u)\le2x$ has angular width at least $c\min(1,x t^{-\mu})$. Apply this on $s/2<t<s$. By (3) in R1699,
$$
 c s^{\gamma+1}\min(1,x s^{-\mu})\le y(2x)=O(x^2).
$$
This proves the upper bound, since $2/(\gamma+1)\ge \eta$. It holds also throughout $X\le x$ by taking smaller levels.

## The nearly extremal spherical chord

Equations (1) and (3) of R1699 now give $\nu=x/d+O(x^{1+\eta})$ by integrating the bound $[D]_u-D(0)=O(x^\eta)$, using the region formula for the signed average. The estimates along the gradient flow and in the level parameter become
$$
 |E_x|=O(x^{-1-b}),\qquad |D_\theta|=O(x^{-b}).
$$
The second estimate improves to little-oh when $m=o(s^\mu)$.

The chord from the pole has length $x/d+O(x^{1+\eta})$. For the upper bound use the flow speed $1/r=1/d+O(x^\eta)$. For the lower bound use $|\nabla X|=r\le d$ in a small neighbourhood and the spherical distance, then the cubic error in converting to a chord. Write $a$ for the norm of the difference between the unit chord and $-E$ at the endpoint. On the final time interval of length $c a x^{1+b}$ the difference remains at least $a/2$ if the fixed constant $c>0$ is sufficiently small. The difference of speed and velocity projected on the chord is at least a constant times $a^2$ there. Consequently
$$
 a^3 x^{1+b}=O(x^{1+\eta}).
$$

The polar angle argument of R1699 gives
$\|w\|_\infty=O(x^{(\eta-b)/3})$.
Indeed the initial vectors $-e(u),t(u)$ approximate $E,T$ to $O(s)$, so the chord direction agrees with $e(u)$ and the derivative $\psi_\theta$ agrees with one to the claimed precision. Thus
$$
 \|w\|_\infty\|D_\theta\|_\infty=o(1)
$$
under the stated hypotheses. This product is what is needed to bound the term with the primitive $I$ of R1699.

## The other drift term

In the proof of (9) of R1699, replace the lower bound for $s$ on the symmetric difference by $c x^{1/(1+\lambda)}$. This follows from (1) on $X\ge x$ and $Y\ge y$ gives the stronger $c x^{2/(\gamma+1)}$ or the same bound. The factor $\sigma^{-\gamma/2}$ there becomes $x^{-\gamma/(2(1+\lambda))}=o(x^{-1})$. All remaining steps in the entropy inequality and continuation now apply unchanged. This argument concerns a strictly negative annulus with two planar ends. It gives no rigidity result for an annulus with a band of positive curvature in between.

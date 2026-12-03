# Monodromy, the original differential equation, and its translation-invariant part

**已证明的结构限制；不构成无穷研究素数的结论。** 本文只使用已公开的 R4 定义和下列完整计算。

Retain $G,W,B,D,\Phi_s$ of [the all-prime coefficient](../results/R4-all-prime-third-digit-from-the-same-series.md). The exact joint function is a component of a triangular system along a foliation on an algebraic surface. For $s\ge1$ it satisfies no nontrivial scalar linear differential equation over any finite algebraic extension of $\mathbf C(Y)$. Its underlying abelian integral does have a fixed translation-invariant group realization. The restricted Lie powers of that realization can be computed at both types of good primes.

## The algebraic partial connection

Let $C$ be the smooth projective curve $H^2=1-Y^4/16$ with origin $O=(0,1)$. Normalize
$$
 Z(Y)=\int_0^Y\frac{dt}{H(t)},\qquad W=Y/Z,\qquad B=\log(Y/Z).
$$
The identity for $W$ follows from $\bar\lambda^4=-64$ and the definition of the lemniscatic logarithm. Let $\partial$ be the invariant vector field on $C$ dual to $dY/H$. On $A=C\times\mathbf G_a$ let $\delta=\partial+\partial_Z$, a translation-invariant vector field. Its analytic leaf through $(O,0)$ has precisely the above $Z(Y)$. Along the leaf $d/dY=H^{-1}\delta$.

For $0\le j\le s$ set $U_j=B^j/j!$. Set $V_{jk}=YD^{-k}(G U_j)$ when $0\le j<s,\ 1\le k\le s-j$. Then
$$
 dU_0=0,\quad dU_j=U_{j-1}(dY/Y-dZ/Z),\quad
 dV_{j1}=G U_j\,dY,\quad dV_{jk}=V_{j,k-1}\,dY/Y\quad (k>1).
$$
These identities follow from the definition of $D^{-1}$. They define a triangular partial connection along $\delta$ of rank $(s+1)(s+2)/2$ over $L(C)(Z)$. Its output is $-2\Phi_s=GU_s+Y^{-1}\sum_{j<s}V_{j,s-j}$. The differential identities hold along the leaves; no assertion of flatness in two independent directions is used.

## Independence of the analytically continued branches

Uniformize the universal cover of $C$ by $z$, with $z=Z$ on the initial germ. Then $Y(z),H(z)$ are elliptic. Fix a nonzero period $\Omega$. Continuation around a period loop repeated $m$ times replaces $B$ by a determination of
$$B_m(z)=\log\left(Y(z)/(z+m\Omega)\right).$$
An additive integral multiple of $2\pi i$ is allowed. A basepoint near $O$ can be chosen ordinary. Paths for any finite list of the germs avoid the discrete singular sets. The primitive integration constants disappear in
$$
 T_s=D^s\Phi_s=-\tfrac12\sum_{j=0}^s D^j(G B^j/j!).
$$
This equality continues, so $T_{s,m}$ is given on replacing $B$ by $B_m$. Near any $z=-l\Omega$, $Y$ is a coordinate with a simple zero. If $m=l$, $B_m$ is regular there as numerator and denominator have simple zeros. If $m\ne l$, $B_m=\log Y+$ a regular function. The coefficient of $(\log Y)^s$ in $T_{s,m}$ at this point is therefore zero for $m=l$ and $-D^sG/(2s!)$ otherwise. Differentiating a logarithm with $Y\,d/dY$ removes one logarithm, so only the undifferentiated power in the $j=s$ term contributes. The fixed meromorphic germ $D^sG$ is nonzero, since at any nonzero finite simple pole of $G$ its highest differential term has a pole of order $s+1$. The powers of $\log Y$ are independent over single-valued meromorphic germs, by finite differences under continuation around the puncture.

If $\sum_{m\in S}a_mT_{s,m}=0$ is a finite constant relation, choose $l\notin S$. The top logarithm forces $\sum_{m\in S}a_m=0$. For each $l\in S$ it forces $\sum_{m\ne l}a_m=0$. Thus all $a_m=0$. Infinitely many branches of $T_s$ are independent. Solutions to a fixed rational linear differential equation have a finite-dimensional local space of branches. Consequently $T_s$, and hence $\Phi_s$, cannot satisfy such an equation. A finite algebraic enlargement of the base field cannot help: a finite-dimensional span of derivatives over a finite algebraic extension remains finite-dimensional over $\mathbf C(Y)$ by restriction of scalars.

There is a further obstruction to a rational readout on a one-parameter complex algebraic-group trajectory with additive uniformizing parameter $z$. The restriction of a rational function to such a trajectory, when defined generically, is single-valued meromorphic in $z$: the exponential map along a fixed Lie vector is holomorphic on all of $\mathbf C$, and rational functions pull back to meromorphic functions (work on the Zariski closure if necessary). The germ $T_s$ has nontrivial logarithmic monodromy near a nonzero period of the *same* $z$-plane by the calculation above. If $\Phi_s$ were such a meromorphic readout then applying $D=1+(Y/H)d/dz$, whose coefficient is elliptic meromorphic, would keep $T_s$ meromorphic, a contradiction. The exponential of $B$, by contrast, has the explicit rational realization $Y/Z$ on $A$.

## Restricted Lie powers and curvature

At $p>3$ of good reduction, the Hasse coefficient on $C$ is the coefficient of $Y^{p-1}$ in $(1-Y^4/16)^{(p-1)/2}$. It is zero when $p\equiv3\bmod4$ and a nonzero binomial coefficient when $p\equiv1\bmod4$. The Cartier criterion accordingly gives $\partial^{[p]}=0$ in the first case and $\partial^{[p]}=h\partial$ with $h\ne0$ in the second. One can see the criterion directly: an invariant vector field's restricted power is a scalar times itself; this power vanishes precisely when the invariant differential has a rational primitive, equivalently when Cartier kills it. Indeed a primitive has $\partial A=1$, and conversely if $\partial^p=0$, some $f$ satisfies $\partial f\ne0$; stopping at the last nonzero iterated derivative produces a primitive by dividing the penultimate term by the last. The value of Cartier on $dY/H=(1-Y^4/16)^{(p-1)/2}dY/H^p$ is read by the indicated coefficient (its degree is $2p-2<2p-1$).

The two summands defining $\delta$ commute and $\partial_Z^{[p]}=0$. Thus the fixed invariant line $L\delta\subset\operatorname{Lie}A$ is $p$-closed at every good inert prime and at no good split prime: at a split prime its restricted power has nonzero elliptic coordinate and zero additive coordinate. More generally, if a morphism of algebraic groups $\pi:H_0\to A$ projects a fixed Lie subspace onto exactly the line $L\delta$, that subspace is not $p$-closed at any sufficiently large split prime, because the differential of a group morphism respects restricted powers. The primitive is genuinely transcendental: a primitive after finite algebraic cover would, by field trace divided by degree, give a rational primitive of $dY/H$ on $C$; a rational function with everywhere regular differential on a projective curve in characteristic zero is constant.

At any inert good prime $\delta^p=0$. On the surface let $b=H/Y-1/Z=\delta(Y/Z)/(Y/Z)$. The $\{U_0,U_1\}$ subsystem has connection matrix $\delta-bN$ with $N$ an elementary square-zero matrix. Its $p$-curvature is $-(\delta^{p-1}b)N=b^pN\ne0$ at the generic point. Indeed conjugation by multiplication by $Y/Z$ sends $\delta$ to $\delta+b$, whose $p$th power is zero. Evaluating at $1$ gives $b^p+\delta^{p-1}b=0$; every other complete-Bell-polynomial coefficient is a multiple of $p$, since for a partition $(m_j)$ of $p$ the coefficient is $p!/\prod_j (j!)^{m_j}m_j!$. The nonzero curvature persists after setting $Z=A_0$ for any rational primitive $dA_0=dY/H$: if $H/Y=1/A_0$ identically, differentiating $A_0=Y/H$ gives $dH=0$, contrary to the curve equation.

Thus the fixed invariant part has exactly computed $p$-closure, while the remaining original factor $B$ is the logarithm of a non-character rational function. Neither these generic curvature computations nor the monodromy calculation determines the digit at the pointed original section.

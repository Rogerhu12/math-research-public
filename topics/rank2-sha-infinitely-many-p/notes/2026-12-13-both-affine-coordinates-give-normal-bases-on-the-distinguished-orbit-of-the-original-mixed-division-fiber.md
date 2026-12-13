# Both affine coordinates give normal bases on the distinguished orbit of the original mixed division fiber

Let $A:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$. Use the mixed ordinary Stickelberger numerator $Y_N\in A(L_N)$, the ratio field $L_N$, and the full $N$-torsion field $F_N$ at strong split conductors $N$. Let $d=d_N$ be the [actual ordinary denominator](2026-12-13-one-mixed-graph-on-the-original-curve-retains-every-prime-power-denominator-through-all-conductors-on-an-infinite-set.md), including all deletion losses. Assume $d>1$. In the actual $[N]$-division fiber of $Y_N$ there is a unique orbit $\mathcal O_N$ under $G_{L_N}$ which is one translation orbit over $K^{\rm ab}$. It has size $d$. If $Q\in\mathcal O_N$ and $F$ is either $F_N$ or $K^{\rm ab}$, then each of the following conjugate families separately gives a normal basis of the full original splitting field $F(Q)$ over $F$:
$$
                   \{x(Q') : Q'\in\mathcal O_N\},\qquad
                   \{y(Q') : Q'\in\mathcal O_N\}.                     \tag{1}
$$
In particular all $d$ additive Fourier components are nonzero in each coordinate, including every exact mixed order and the trivial component. The group-ring determinant of each coordinate is nonzero before specializing to any auxiliary prime.

## The distinguished fiber over the genuine fields

Write $k_p=v_p(d)$, and let $\pi_p$ denote the connected orientation of the genuine integer numerator at $p$. By the actual [one-sided Kummer identification](2026-12-13-all-original-stickelberger-division-fields-descend-from-one-sided-unramified-strict-kummer-extensions-of-the-two-fixed-rational-points.md) and the mixed deletion calculation, the translation image on this ordinary fiber over $K^{\rm ab}$ is
$$
             H=\prod_{p\mid d} A[\pi_p^{k_p}]=A[\alpha],
                       \qquad \alpha=\prod_{p\mid d}\pi_p^{k_p}.
$$
Indeed the opposite component is zero and the remaining cyclic component has order $p^{k_p}$. Coprime components are independent. This same group is the image over $F_N$ by the one-sided identity there and surjectivity of the rational primitive characters already on $G_{K^{\rm ab}}$.

Over $L_N$ the quotient action on $A[N]$ is the full group of diagonal scalars $C=(\mathbf Z/N)^\times$. This follows by prescribing equal CM unit coordinates at each split study pair while fixing the old ray. Modulo $H$ the affine action on the fiber determines a cocycle of $C$ with coefficients in $A[N]/H$. The central scalar $-1$ makes its first cohomology zero: commuting $g$ and $-1$ gives twice the cocycle at $g$ as a coboundary, and $2$ is invertible. Thus there is a $C$-fixed translation coset. It is unique since $A[N]/H$ has no invariant under $-1$. Its preimage is precisely the orbit $\mathcal O_N=Q+H$. In particular every $g\in G_{L_N}$ sends $Q$ to $Q+h_g$ with $h_g\in H$, and $[\alpha]Q\in A(L_N)$. The nonzero denominator implies that $Y_N$ is nontorsion, since all CM torsion is divisible over $K^{\rm ab}$. Hence $Q$ and all nonzero isogeny multiples of $Q$ are nontorsion.

For a character $\chi$ of $H$ and $f=x$ or $y$, the resolvent is
$$
                        \sum_{h\in H}\chi(h)f(Q+h).
$$
If one resolvent vanishes then so do those obtained under $G_{L_N}$. At each $p\mid d$, an element with diagonal scalar $u_p$ acts on translations by $u_p$ and on the $p$-power roots of unity by $u_p^2$, by the Weil pairing. Reindexing therefore replaces the local character exponent by $u_p$ times that exponent, up to a nonzero common factor from $h_g$. The scalars can be prescribed independently. Hence vanishing or nonvanishing is constant on characters of each exact additive order $m\mid d$.

## Removing imprimitive components by an exact elliptic trace

For every divisor $\xi$ of $\alpha$ in the chosen split orientations and $f=x,y$ one has identities of rational functions on $A$:
$$
    \sum_{h\in A[\xi]}x(Z+h)=\xi^2x([\xi]Z),\qquad
    \sum_{h\in A[\xi]}y(Z+h)=\xi^3y([\xi]Z).                          \tag{2}
$$
Use the CM type in which multiplication by $\xi$ acts on the invariant differential by $\xi$. In a complex uniformizing coordinate the two sides have the same principal parts at every pole, using the Weierstrass functions for this short model. The difference is constant. For $x$, CM by a primitive cube root preserves the kernel and scales $x$ nontrivially, forcing the constant to vanish. For $y$, inversion gives oddness. This proves the identities over the number field as well.

Given $m\mid d$, take $\beta\mid\alpha$ with norm $m$ in the prescribed orientations and set $\xi=\alpha/\beta$, $Q'=[\xi]Q$. The characters of $H$ of order dividing $m$ descend to $A[\beta]$ under $[\xi]$. Their original resolvents equal a nonzero scalar times the corresponding resolvents of $f(Q'+h)$, $h\in A[\beta]$, by (2). For $m=1$ the value is nonzero since $[\alpha]Q$ is nontorsion and points with $x=0$ or $y=0$ are torsion. On this model the $x=0$ points are flexes and the $y=0$ points have order two.

Suppose $m>1$ and the characters of exact order $m$ vanish. They vanish together by the scalar symmetry. For each rational $p\mid m$ choose a nonzero member $T_p$ of the unique order-$p$ subgroup of $A[\beta]$. In the cyclic group of order $m$, every character of smaller order is trivial on at least one of these subgroups. Thus
$$
              V(Z)=\prod_{p\mid m}(\tau_{T_p}-1) f(Z),
                        \qquad \tau_T f(Z)=f(Z+T),
$$
vanishes at every $Q'+h$, $h\in A[\beta]$, by Fourier inversion on that orbit. Its $2^{\omega(m)}$ translated poles are distinct, since the $T_p$ have distinct prime orders and $f$ has a unique pole. Therefore $V$ is nonzero and has pole degree $2^{\omega(m)}\deg f$. The $m$ points in that orbit are distinct and are all away from the poles. Since each study prime is at least $7$, one has $m>3\cdot 2^{\omega(m)}$, contradicting the degree of $V$. This gives a nonzero resolvent at every order.

Over either stated field the translations act regularly, and all the requisite roots of unity lie in the base. The determinant of the conjugate matrix is, up to sign, the product of its resolvents. This proves (1). The same coordinate argument applies to a full one-sided division orbit of a $K$-rational nonzero point with surjective Kummer image, using the two independent CM scalars in place of the diagonal subgroup. In particular it applies after removing common isogeny factors from the integral CM combination of the original rational basis and taking its full one-sided division orbit. The normal bases here recover every additive component of a nontrivial native division fiber. Existence of such fibers at infinitely many different study primes remains open.

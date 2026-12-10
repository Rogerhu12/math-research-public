# Nontorsion of every original Cartan trace in a growing quadratic discriminant window

**Proved.** Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $\psi=\psi_E$. Suppose $q$ is a sufficiently large good inert prime in $K$, $p\mid q+1$ is prime and $g=(q+1)/p\le q^{.331}$. On the original nonsplit Cartan curve of [R1626](2026-12-10-the-prime-degree-dihedral-trace-of-the-rational-heegner-residue-on-the-original-curve.md), take the optimal quotient of the order-$p$ orbit. For **every** imaginary quadratic $F$ of discriminant $\Delta$ split at $2,3,5$, inert at $q$, with $|\Delta|\le q^{1/3}$, the actual point
$$
                            \pi_\chi Z_F
$$
has infinite order. In particular all entries of the [simultaneous families](2026-12-10-many-small-quadratic-fields-and-many-independent-conductors-reading-the-same-heegner-scalars.md) are reductions of genuinely nontorsion points on their rank-one quotients. The bound on $q$ is independent of the discriminant, with no smoothness, divisibility or rank assumptions on the quadratic twists.

## The varying positive-sign average

Put $\xi=\chi_\Delta\circ N_{K/\mathbf Q}$ and $D=|\Delta|$. The twist $\psi\xi$ has the same infinity type and its conductor is the original conductor times $D\mathcal O_K$: at a prime dividing $D$ the local quadratic character is ramified of exponent one and base change is split or unramified. The associated rational modular form has level $ND^2$ with $N=24300$. Its root number is $\chi_\Delta(-N)=-1$ by quadratic twisting, since the original sign is positive.

For every nontrivial character $\theta$ of the cyclic order-$p$ quotient of the conductor-$q$ ring class group, $\psi\xi\theta$ has sign $+1$. At $q$ the same local computation as in [R1582, *A shifted prime average*, (1)](2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md) gives the factor $-1$, since $\xi((q))=1$. At primes over $D$ the unramified twisting factors of $\theta$ multiply to one as they are evaluated on a rational ideal. The other old places are unchanged.

We give the uniform version of the positive average in that proof. Use $P=\log q$, $a=1/1000$, $W=q^a$, $y=P^{100}$. In its notation replace the mollifier cutoff $X$ by $W$, remove also all primes over $D$ from the sums, and replace $\psi$ by $\psi\xi$. For the average over the $p-1$ nontrivial powers we claim
$$
 \frac{1}{2(p-1)}\sum_{\theta\ne1}
    M(\theta)L(1,\psi\xi\theta)
   = L(1,\chi_K)\prod_{r\in S}(1-\chi_K(r)/r)+o(1/\log y),       \tag{1}
$$
where $S$ comprises $2,3,5,q$, the prime factors of $D$ and the rational primes below prime ideals of norm at most $y$. The main term is $\gg1/\log y$: prime factors of $D$ above $y$ have total reciprocal sum $O(P/y)$.

We record all changes to the estimates of R1582, (3)–(6). Folding gives the exponential weight $\exp(-c_\psi N\mathfrak a/(qD))$. Truncate $\mathfrak b=\mathfrak a\mathfrak d$ at $N\mathfrak b\le qDWP^2\le q^{1.335}$, with superpolynomial saving. Orthogonality is especially simple: weight $p/(p-1)$ on the kernel of $p$-th order characters, minus $1/(p-1)$ everywhere. The second term costs at most
$$
                      q^{1.335/2+o(1)}/p=o(q^{-.001})
$$
by the divisor bound, since $p\ge q^{.669}$. The first term uses at most $g$ projective lines. On primitive norms $T=q^t$ with $a/2\le t\le1.335$, apply the product argument there with $\beta=.331$, $l=\lceil(2\beta+.001)/t\rceil$. For $l\ge2$ we have $.663\le lt<1.326$, and for $l=1$ the upper bound is $1.335$. On both intervals
$$
             lt/2-\beta-\max(0,lt-1)\ge .0005 .
$$
Hence the bound (4) saves a fixed power on this whole range, uniformly also with the altered finite character of modulus one on the remaining support. The rough primitive estimate (5) is unchanged since $a$ only decreased; it works for translates, and removal of extra primes cannot increase its absolute sum.

The only new issue at small primitive norms is scalar cancellation. For $\mathfrak b=(k)\alpha$ with $\alpha$ primitive, $\xi((k))=1$ on the allowed support. Thus the scalar weight is still $\chi_K(k)/k$ with the additional restriction $(k,D)=1$. Let $s=1/\log y$. The full cost in the inclusion-exclusion with this restriction is controlled by
$$
 \prod_{r\mid 30qD\ \text{or}\ r\le y}(1+4r^{-1+s})
                    \ll(\log y)^C.                               \tag{2}
$$
For $r\le y$ use $r^s\le e$ and Mertens; above $y$ use $r^{-1+s}\le e/y$ and $O(P)$ factors. In detail, a squarefree condition $k_0\mid k$ and a tail $k>K_0$ cost $O(\min(1/k_0,1/K_0))$ by bounded interval sums of $\chi_K$ and partial summation, also with a decreasing weight at most one. Bound this minimum by $K_0^{-s}k_0^{-1+s}$. The divisor $k_0$ from the mollifier is supported away from $30qD$ with at most $3^{\omega(k_0)}$ choices, so the extra squarefree conditions on $D$ give (2), without any factor $2^{\omega(D)}$.

For $N\mathfrak b\le W$, replacing the exponential by one costs $O(W^{5/2+o(1)}/q)$ or less. Möbius cancellation leaves the rough ideals. On $\alpha=1$ (2) bounds the omitted scalar tail by $O(W^{-s/2}(\log y)^C)$, giving the Euler product in (1). For the other rough primitive ideals the scalar sum is $O((\log y)^C)$ by (2) without the tail saving, so (5) of R1582 gives $O(P^{-9}(\log y)^C)$.

For $N\mathfrak b>W$ only $N\alpha\le\sqrt W$ remains after the product bound. Now $K_0=\sqrt{W/N\alpha}\ge W^{1/4}$. Take $w=b_0P^2$; factoring off the $w$-smooth part of $\alpha$ gives, exactly as in R1582, (5)–(6), a total
$$
 \ll W^{-s/4}(\log y)^C
              \exp(C_K\sqrt w/\log w+O(Pw^{-1/10}/\log w)).
$$
This tends to zero faster than every power of $1/P$ for a sufficiently small fixed $b_0>0$. The main scalar term still has the factor $p/(p-1)$, absorbed into the error. This proves (1).

## From the average to the individual algebraic points

By (1) for each $F$ at least one $\theta$ has $L(1,\psi\xi\theta)\ne0$. All $\theta\ne1$ have $L'(1,\psi\theta)\ne0$: the negative shifted-prime average of R1582 gives one simple zero, then the rank-one theorem for the entire Galois orbit as applied in R1626 gives the assertion for all. Hence for this $F$ the quadratic base change of at least one member has simple zero. The toric local tests, rational trace and Gross–Zagier comparison of R1626 apply to the very same $Z_F$. This proves nontorsion in the common optimal quotient. No assertion of Galois equivariance of transcendental derivatives is required.

In the simultaneous tests this proves that each coefficient $a_F$ in the actual rank-one local lattice is nonzero, so each has a **finite** uniformizer valuation. A nonzero original residual obstruction would force every one of these finite valuations to be positive. The argument does not yet rule out this simultaneous divisibility.

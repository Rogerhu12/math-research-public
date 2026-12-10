# R1630 — Simultaneous small quadratic fields and many conductors at each study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-many-small-quadratic-fields-and-many-independent-conductors-reading-the-same-heegner-scalars.md)。以下保留全部证明正文。

# Many small quadratic fields and many independent conductors reading the same Heegner scalars

**Proved.** Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Take any fixed $d$ divisible by $6\cdot1511$. In the [published large-factor family](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md) retain $\gg_d X/\log X$ pairs $(\ell,p)$ with $\ell\equiv-1\bmod d$ and $X^{0.67}<p\mid\ell+1$. There are $\gg_d X^{0.67}/\log X$ distinct $p$, each with at least $X^{\eta/2}$ different $\ell$ as there. We can impose all the following requirements on the same family.

* Use the fixed field $F_*=\mathbf Q(\sqrt{-1511})$. At **every** retained pair, $\mathcal P_\ell(F_*)\ne0\bmod p$ if and only if the scalar $c_{F_*,p}$ of [R1621](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md) is a unit. A single zero here forces the vanishing modulo $p$ of the one-prime derivative at **all** admissible conductors for this $F_*,p$.
* There is also one set $\mathcal F_X$ of $\gg X^{1/200}/\log X$ distinct imaginary quadratic fields of absolute discriminant $\ll X^{3/200}$ split at $2,3,5$. For each retained $\ell$ the fraction inert at $\ell$ is $1/2+o(1)$, uniformly. The same exact test holds for **every** such inert member. At each retained $p$ one can choose $\gg_d\log X$ common fields in addition to $F_*$ and $\gg_d X^{\eta/4}$ common conductors on which every field is tested. Thus on this rectangle each row is either everywhere zero or everywhere nonzero, according only to the row's scalar. The cyclic extensions over $K$ along the columns are jointly linearly disjoint.

The entries are the actual rational classes of R1620–21, equivalently the reductions of the actual traces of [R1626](../notes/2026-12-10-the-prime-degree-dihedral-trace-of-the-rational-heegner-residue-on-the-original-curve.md) up to units. In a nonzero entry both rational coordinates are nonzero modulo $p$, and any integral representative has maximum absolute coordinate greater than $X^{1/500}$. All the fields are inside the quadratic discriminant window of R1626 for large $X$.

## Explicit negative points

Use
$$
 D(t)=25-24t^3,\qquad R_t=(-6t,3\sqrt{D(t)})\in E(\mathbf Q(\sqrt{D(t)})).
$$
Take $t\ge2$ and $t\equiv 1$ or $4\bmod5$. These fields are imaginary; the values of $D(t)$ are $1$ both modulo $8$ and modulo $3$, and nonzero squares modulo $5$. The case $t=4$ gives $D(4)=-1511$. In each case there is a prime $r>5$ dividing $D(t)$, necessarily prime to $t$. Then $R_t$ reduces to a nonidentity point of order two above $r$, while $2R_t\ne O$ in characteristic zero. The kernel of reduction is torsion-free since the absolute ramification index is at most $2<r-1$ (formal logarithm). Thus these are nontorsion points of negative sign.

Write $Y=X^{1/200}$. For each prime $Y<r\le2Y$, $r\equiv2\bmod3$, solve $24t^3=25\bmod r$ by the bijective cube map. Require also $t\equiv1\bmod5$. Among the first two positive solutions modulo $5r$ (spaced by $5r$) at least one has $v_r(D(t))=1$ by the nonzero derivative. We can take $2\le t\le20Y$ for large $Y$. Each resulting fundamental discriminant is divisible by $r$ and is $O(Y^3)$, so at most three such primes can yield it for large $Y$. This gives $\gg Y/\log Y$ different fields by the prime number theorem in progressions.

One may, and we do, retain only fields with $\omega(D(t))\le(\log\log X)^2$. To justify this even on the selected thin set, if $m=\omega(D(t))$ then the product of the smallest $\lfloor m/4\rfloor$ distinct prime factors is $\le |D(t)|^{1/4}<Y$ for large $Y$. Its divisors give at least $2^{\lfloor m/4\rfloor}$ squarefree divisors below $Y$. The sum of the counts of such divisors over **all** $2\le t\le20Y$ is
$$
 \ll Y\sum_{a\le Y}\mu^2(a)3^{\omega(a)}/a\ll Y(\log Y)^3
$$
by the root bound at each prime and Mertens. Thus the cost is $o(Y/\log Y)$, also counting possible multiplicities from the choice of $r$. Take one $t$ per retained field.

## Simultaneous localization

Let $M=|\mathcal F_X|$ and write $\chi_F$ for the quadratic character. By expanding the square over all integers,
$$
 \sum_{n\le X}\left|\sum_{F\in\mathcal F_X}\chi_F(n)\right|^2
       \ll MX+M^2 Y^6 .
$$
Indeed each off-diagonal character is nonprincipal of period $O(Y^6)$. Thus except on $o(X/\log X)$ integers the absolute character sum is at most $M/\log X$. At our primes $\ell\ge p-1$ there is no ramification, so the required inert count follows. The fixed field is inert by the progression condition on $\ell$.

For $g=(\ell+1)/p\le2X^{.33}$ the group $E(\mathbf F_{\ell^2})$ is killed by $\ell+1$ by the CM Frobenius equation. If $R_t$ reduces to a $p$-multiple there, $gR_t$ reduces to zero. Its rational $x$-coordinate has denominator of log size $O_E(g^2\log X)$, by the canonical height comparison applied to $x(R_t)=-6t$. Summing over all $g$ and all retained $t$, including $4$, eliminates
$$
             O(X^{.99}Y\log X)=o(X/\log X)
$$
primes. Thus every indicated negative point is locally primitive, hence also primitive in the negative Mordell–Weil lattice at $p$. Use its compatible Kummer classes for the negative vector in R1621. The negative coordinate $b_{\ell,1}$ is nonzero by the perfect local pairing. The positive row is nonzero on both basis points and has no short kernel vector by R1625.

There is no moving exceptional-prime issue: R1626 gives the uniform Hilbert-sum descent, irreducibility and local conditions, and the R1621 probe argument uses only the same square Cartan over $FK$, with the same scalar central in the division image at all powers. Alternatively here $p$ is larger even than the class numbers, by the elementary reduced-form bound $h_F\ll |D_F|$; the chosen negative vector needs no saturation factor. Therefore the alternating formula applies. At a given $F,p$ the vector and all markings may be fixed once. Changing the local generators only multiplies entries by units. The formula proves the assertions about vanishing, and zero localization of the derivative gives the coordinate bound.

After these deletions apply the fiber conclusion of the published comparison. At a fixed retained $p$ choose $m=\lfloor\eta\log X/(4\log 4)\rfloor$ different fields uniformly from $\mathcal F_X$. For each retained conductor at least a third of the $M$ fields are inert there; as $m=o(M)$, the probability that the chosen set is all inert there is at least $4^{-m}$. Hence some set has at least $X^{\eta/2}4^{-m}\ge X^{\eta/4}$ common conductors. The stated independence is the inertia argument of that comparison. This proves the simultaneous tests, without establishing a nonzero row modulo $p$.


## 补证：Every Cartan trace is nontorsion up to the cube-root discriminant bound

完整补证原稿见 [来源笔记](../notes/2026-12-10-nontorsion-of-every-original-cartan-trace-in-a-growing-quadratic-discriminant-window.md)。以下保留全部证明正文。

# Nontorsion of every original Cartan trace in a growing quadratic discriminant window

**Proved.** Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $\psi=\psi_E$. Suppose $q$ is a sufficiently large good inert prime in $K$, $p\mid q+1$ is prime and $g=(q+1)/p\le q^{.331}$. On the original nonsplit Cartan curve of [R1626](../notes/2026-12-10-the-prime-degree-dihedral-trace-of-the-rational-heegner-residue-on-the-original-curve.md), take the optimal quotient of the order-$p$ orbit. For **every** imaginary quadratic $F$ of discriminant $\Delta$ split at $2,3,5$, inert at $q$, with $|\Delta|\le q^{1/3}$, the actual point
$$
                            \pi_\chi Z_F
$$
has infinite order. In particular all entries of the [simultaneous families](../notes/2026-12-10-many-small-quadratic-fields-and-many-independent-conductors-reading-the-same-heegner-scalars.md) are reductions of genuinely nontorsion points on their rank-one quotients. The bound on $q$ is independent of the discriminant, with no smoothness, divisibility or rank assumptions on the quadratic twists.

## The varying positive-sign average

Put $\xi=\chi_\Delta\circ N_{K/\mathbf Q}$ and $D=|\Delta|$. The twist $\psi\xi$ has the same infinity type and its conductor is the original conductor times $D\mathcal O_K$: at a prime dividing $D$ the local quadratic character is ramified of exponent one and base change is split or unramified. The associated rational modular form has level $ND^2$ with $N=24300$. Its root number is $\chi_\Delta(-N)=-1$ by quadratic twisting, since the original sign is positive.

For every nontrivial character $\theta$ of the cyclic order-$p$ quotient of the conductor-$q$ ring class group, $\psi\xi\theta$ has sign $+1$. At $q$ the same local computation as in [R1582, *A shifted prime average*, (1)](../notes/2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md) gives the factor $-1$, since $\xi((q))=1$. At primes over $D$ the unramified twisting factors of $\theta$ multiply to one as they are evaluated on a rational ideal. The other old places are unchanged.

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

# Many small primes detecting one and the same middle character

Let $p\equiv3\bmod4$ be a sufficiently large prime. Write
$$
 s=(p-1)/2,\quad r=s+1,\quad K=\mathbf Q(\sqrt{-p}),\quad
 L=\mathbf Q(\zeta_p),\quad F=L^+,\quad C=e_r[C_a]
$$
for $a$ primitive modulo $p$ and the real circular unit of [the local calculation](R2119-one-digit-for-every-irregular-eisenstein-test-on-the-original-color-products.md). Here $K$ denotes the quadratic subfield of $L$, regardless of the Cartan character of any curve. A rational prime $\ell\ne p$ detects $C$ if $C$ has nonzero class in the multiplicative group of the residue field at a prime of $L$ over $\ell$, modulo $p$-th powers. This then holds at every such place by the character law.

**Theorem.** For any fixed $1/4<\alpha\le1/2$ and $\epsilon>0$, at least
$$
                              p^{\alpha-1/4-\epsilon}                     \tag{1}
$$
distinct primes $\ell\le p^\alpha$ detect $C$, for sufficiently large $p$ depending on $\alpha,\epsilon$. In particular the least is $\le p^{1/4+\epsilon}$ and at least $p^{1/4-\epsilon}$ are $\le\sqrt p$. The threshold is ineffective.

On the original curve, for any integral invariant $J$ with exceptional nonsplit normalizer at $p$, **each one** of these primes recovers the same scalar $d'_r$ of the original unit from the marked reduction. This also holds with arbitrary denominator when the divisor of $e_r[V_1]$ is zero modulo $p$, for instance if every pole order of $J$ is divisible by $p^2$. For generic $J\bmod p$ this specifies a polynomial of exact degree $(p+1)/2$ in the lift digit, independently of which of the primes is used. At each such $\ell>3$ the bare $J\bmod\ell$ suffices if it is generic and its Frobenius trace is nonzero. Here generic excludes $0,1728$.

## 1. A principal ideal condition for primes failing to detect

The character $\chi=(\cdot/p)$ cuts out $K$. The quadratic class number formula and the congruence for $b_\chi$ in [the global class calculation, §1](R2119-a-positive-proportion-of-the-original-power-classes-for-every-denominator.md) give
$$
   B_r/r\equiv p^{-1}\sum_{j=1}^{p-1}j\chi(j)
                        =-h(K)\pmod p .
$$
Here $p>3$ and $h(K)\ll\sqrt p\log p$ by the class number formula at one and truncation of the character series. Thus $r$ is regular and the local class of $C$ at $p$ is nonzero. The complementary Hilbert symbol character has exponent $p-r=s$.

Suppose a nonzero integral $\gamma=(u+v\sqrt{-p})/2$ of $K$ is prime to $p$ and every prime in its norm fails to detect $C$. The product formula for $(C,\gamma)$ over $L$ gives trivial local symbol at $p$, as $C$ is a global unit and all relevant reductions are $p$-th powers. By the perfect pairing of [the auxiliary support theorem, §1](R2119-recovering-the-original-local-classes-with-a-small-product-of-auxiliary-primes.md), the local $s$-component of $\gamma$ is zero. In the truncated ring of §2 there, $\sqrt{-p}$ is a nonzero scalar times $T^s$. Since $p\nmid u$ the degree-$s$ coefficient of the logarithm after removal of the constant is that scalar times $v/u$. Therefore $p\mid v$. In particular
$$
        |N_{K/\mathbf Q}\gamma|<p^3/4\quad\Longrightarrow\quad
                           \gamma\in\mathbf Q.                          \tag{2}
$$

Only split primes of $K$ can detect $C$, since $\ell^{r-1}=\ell^s$ must be one modulo $p$. For each split prime failing to detect, choose one of the two prime ideals of $K$ above it, once and for all. Let $B(Y)$ count these primes through $Y$. If $Y^{2k}<p^3/4$ for a positive integer $k$, then
$$
                         \binom{B(Y)+k-1}{k}\le h(K).                    \tag{3}
$$
Indeed any two multisets of $k$ chosen ideals giving the same class have products $I,J$ with $I\bar J$ principal. An integral generator has norm $\le Y^{2k}$, so is rational by (2). Equality of valuations at the conjugate primes forces the multisets equal by the fixed orientations.

For each fixed $\delta>0$ we deduce uniformly
$$
           B(Y)\ll_\delta Y^{3/5},
                 \qquad p^\delta\le Y\le\sqrt p.                         \tag{4}
$$
Take $\theta=\log Y/\log p$, $k=\lfloor 7/(5\theta)\rfloor$. Then $2k\theta\le14/5$, $k\theta\ge 7/5-\theta\ge9/10$, and $k$ is bounded in terms of $\delta$. By (3) the exponent in $Y$ from $h(K)^{1/k}$ is at most $5/9+o(1)$, as needed.

## 2. Counting split primes with nonzero symbol

We give the analytic details because splitting alone would not suffice. Let $A(y)$ count integral nonzero ideals of $K$ of norm at most $y$. Write $L_1=L(1,\chi)$. For any fixed $\eta>0$ in the range in use,
$$
            A(y)=yL_1+O_\eta(y p^{-c_\eta}),
                  \qquad p^{1/4+\eta}\le y\le\sqrt p,                   \tag{5}
$$
for some $c_\eta>0$. Indeed use $A(y)=\sum_{d\le y}\chi(d)\lfloor y/d\rfloor$ and split at $Z=p^{1/4+\eta/2}$. The [Burgess bound for prime modulus](https://arxiv.org/pdf/1412.3062) gives
$|\sum_{d\le t}\chi(d)|\ll_j t^{1-1/j}p^{(j+1)/(4j^2)}\log p$
for any fixed integer $j\ge2$ and $t\le p$. Taking $j$ sufficiently large makes this $O_\eta(tp^{-c})$ for $Z\le t\le p$. Partial summation to $p$, and then the complete-period bound $O(\sqrt p\log p)$ for longer partial sums by Pólya–Vinogradov, give $\sum_{d>Z}\chi(d)/d=O_\eta(p^{-c'})$. The floor errors through $Z$ cost $O(Z)$. On $d>Z$ sum first over the complementary factor $m\le y/Z$ and apply the same Burgess bound to the difference of partial sums at $y/m$ and $Z$. The cost is $O_\eta(yp^{-c}\log p)$, proving (5). For all $y\ge1$ we also have $A(y)\ll y\log(2y)$ by the divisor sum. We use [Siegel's lower bound for real characters](https://arxiv.org/pdf/1802.10278#page=2), $L_1\gg_\xi p^{-\xi}$ for every fixed $\xi>0$, so (5) has relative error tending to zero with a power saving in this range.

Put $X=p^\alpha$ and choose $0<\delta<\alpha-1/4$. Set $Y=p^\delta$. Counting with a logarithmic weight gives
$$
 \begin{split}
 (\alpha+o(1))XL_1\log p
 &=\sum_{N I\le X}\log N I\\
 &=\sum_{\mathfrak l,j\ge1,\ N\mathfrak l^j\le X}
                (\log N\mathfrak l)\,A(X/N\mathfrak l^j),                \tag{6}
 \end{split}
$$
where $\mathfrak l$ ranges over prime ideals. The first line follows by partial summation of (5), using the trivial estimate below a fixed power strictly between $p^{1/4}$ and $X$. The second is unique ideal factorization. For $N\mathfrak l^j\le Y$, (5) applies uniformly and the contribution is at most
$$
  (1+o(1))XL_1\cdot 2\sum_{\ell\le Y}\frac{\log\ell}{\ell-1}
                     =(2\delta+o(1))XL_1\log p
$$
by the ordinary Mertens estimate for primes, since the sum of residue degrees is at most two. We have $2\delta<\alpha$.

For norms above $Y$ the terms with rational-prime exponent at least two (including inert primes) cost $O(X\log^3 p/\sqrt Y)$ by the trivial estimate on $A$ and the sum of reciprocal prime powers. For instance separate primes below $\sqrt Y$, where the first retained power has reciprocal at most $1/Y$, from those above, where summation starts at the square. Among split primes in $(Y,X]$, those failing to detect cost at most $O_\delta(X\log^2 p\,Y^{-2/5})$ by (4) in dyadic intervals. Both errors are negligible by Siegel's bound. If $D(X)$ counts detecting primes through $X$, all remaining terms together are at most
$$
                        O(X\log^2 p\,D(X)/Y).
$$
Thus $D(X)\gg_{\alpha,\delta} L_1 Y/\log p$. Taking $\delta$ arbitrarily close to $\alpha-1/4$ from below proves (1).

## 3. The original character, including the trace test

Because $r$ is regular, the detection argument of §1 of the global class calculation applies as soon as $e_r[V_1]$ has zero divisor modulo $p$. The asserted sufficient pole condition follows from the translated order rows with multiplicities $-v_q(J)/p$. Thus
$$
           e_r[V_1]=\frac{24d'_r}{a^r-1}C
                         \quad\text{in }F^\times/F^{\times p}.
$$
At any detecting prime the reduction of the right-hand basis element is nonzero. There is no pole at such a prime of size at most $\sqrt p$, since true poles have residue $\pm1\bmod p$. The quotient of the two residue exponents therefore recovers the same $d'_r$ at every prime of (1). The lift polynomial has exact degree $s+1$ since $c^0_{p+1}$ never vanishes at a supersingular point by §6 of the local calculation. The frame normalization of [the independent-cover theorem, §3](R2119-independent-covers-of-the-original-curve-and-a-joint-residue-bound-for-all-denominators.md) fixes $\Gamma^r$ at the prescribed generic reduction.

Finally, for $\ell>3$ with generic reduced invariant take any good model up to quadratic twist. Its trace $a_\ell$ satisfies $-p<a_\ell^2-4\ell<0$ by Hasse and $4\sqrt p<p$. Thus the Frobenius is nonscalar modulo $p$. For nonzero trace it is inside the Cartan (the trace is then nonzero also modulo $p$), and its centralizer determines the marked Cartan as in §4 of the auxiliary support theorem. Hence the bare residue suffices in this case. At trace zero the same conclusion holds if one knows that the Frobenius is inside the Cartan. We do not discard the other trace-zero markings.

The argument does not assert that a detecting prime forces a contradiction for every actual point. Nor does it assume that the middle character passes the pole-row test for arbitrary denominators.

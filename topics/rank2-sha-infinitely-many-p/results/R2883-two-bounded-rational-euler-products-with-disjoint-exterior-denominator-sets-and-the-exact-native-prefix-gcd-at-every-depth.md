# R2883 — Two bounded rational Euler products with disjoint exterior denominator sets and the exact native prefix gcd at every depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-bounded-rational-euler-products-with-disjoint-exterior-denominator-sets-and-the-exact-native-prefix-gcd-at-every-depth.md)。以下保留全部证明正文。

# Two bounded rational Euler products with disjoint exterior denominator sets and the exact native prefix gcd at every depth

Take the actual $G_n$ of [the rational exponential at every strong prime](../notes/2026-12-12-one-rational-euler-exponential-with-the-tame-order-removed-at-every-strong-prime-simultaneously.md). Let $\mathcal P$ consist of its sufficiently large strong primes. For each $d=q^r$, $q\in\mathcal P$, $r\ge1$, put
$$
 Z_d=G_d^{q-1},\qquad u_d=(\omega Z_d+\bar\omega Z_d^{-1})/2\in[-1,1]\cap\mathbf Q
$$
with the same fixed primitive cubic unit $\omega$. All the inputs are genuine global norm-one products at the indicated indices. We construct two rational functions of each $u_d$. They use its exact value and integer cyclotomic polynomials. The construction uses no reduction of $u_d$ at $q$ and no information about success at $q$.

Given $\epsilon>0$ there are two fixed formal products, independent of the prefix cutoff,
$$
 H_j(X)=\prod_{d=q^r,\ q\in\mathcal P}(1-X^d)^{-a_{j,d}/d}
                       \quad(j=0,1),
$$
with rational $a_{j,d}$, and disjoint sets of primes $S_0,S_1$ such that $\sum_{l\in S_j}(\log l)/l<\epsilon$. The real coefficients of $H_j$ and $1/H_j$ have absolute value at most one. For the positive least common denominators
$$
 D_j(N)=\operatorname{lcm}_{d\le N}\operatorname{den}(a_{j,d}/d)
$$
the actual answer at all cutoffs simultaneously is
$$
 \boxed{\displaystyle
     \gcd(D_0(N),D_1(N))
       =\prod_{q\in\mathcal P}q^{(\lfloor\log_q N\rfloor-1-\tau_q)_+}},
 \qquad \tau_q=v_q(\Lambda_q^*).                                  \tag{1}
$$
The exponent is zero for $\tau_q=\infty$. In particular this gcd grows faster than every fixed power of $N$ exactly when infinitely many of these ordinary derivatives are nonzero. It only uses two global denominator sequences. The [finite polynomial rotation families](../notes/2026-12-12-polynomial-rotations-with-exact-native-gcd-and-pairwise-disjoint-quadratic-exterior-denominators.md) give different gcds on the additive theta jets using families varying with the cutoff.

There is a corresponding formula on actual analytic germs. Write $r_l^\times(H)$ for the smaller of the $l$-adic radii of $H$ and $1/H$, capped at one. Then
$$
 \max_{j=0,1}r_l^\times(H_j)=
 \begin{cases}
 l^{-1/((l-1)l^{\tau_l+1})} & l\in\mathcal P,\quad \tau_l<\infty,\\
 1 & \text{otherwise}.
 \end{cases}                                                       \tag{2}
$$

## Moving the rational poles and keeping the native derivative

For a squarefree integer $k>2$ define
$$
       R_k(U)=\frac{2U+1}{\Phi_k(4+U)}.
$$
At $-1/2$ the numerator has a simple zero. If $|U|\le1$ on the real interval, $\Phi_k(4+U)$ is a product of $\varphi(k)$ distances to roots of unity, each at least two in absolute value. Thus $|R_k(U)|\le3\cdot2^{-\varphi(k)}$.

Write $U=A/B$ in lowest terms, $B>0$. The denominator before reduction is the positive integer
$$
             P=\prod_{\zeta\ {\rm primitive\ of\ order}\ k}(A+4B-B\zeta).
$$
Its logarithm is at most $\varphi(k)\log(|A|+5B)$. Indeed the unreduced numerator is $(2A+B)B^{\varphi(k)-1}$. No prime dividing $B$ divides $P$. For $l\nmid kB$, divisibility of $P$ by $l$ forces $4+U\bmod l$ to have order exactly $k$, hence $l\equiv1\bmod k$. For $l\mid k$ the roots of $\Phi_k$ in characteristic $l$ have order $k/l$, by squarefreeness. Choose $k>(\max_{l\mid k}l)^2$, so none of these roots is in $\mathbf F_l$. Every denominator prime of $R_k(U)$ therefore exceeds $k$ and is one modulo $k$. The inequalities give
$$
   \sum_{l\mid\operatorname{den}R_k(U)}\frac{\log l}{l}
              \le \frac{\varphi(k)}{k}\log(|A|+5B).              \tag{3}
$$

Process $d=q^r$ in increasing order, at each $d$ processing first $j=0$ and then $j=1$. Set $a_{j,d}=R_{k_{j,d}}(u_d)$. Choose $k_{j,d}$ larger than $d$ and every denominator prime already produced for the other member. Require it squarefree, coprime to $q$, larger than the square of its largest prime factor, and sufficiently large to make
$$
 \frac{\varphi(k_{j,d})}{k_{j,d}}\log(|A_d|+5B_d)<\epsilon\,2^{-d-1},
 \qquad 3\cdot2^{-\varphi(k_{j,d})}<2^{-d-1}.
$$
Products of sufficiently many consecutive primes with $q$ omitted meet all requirements by the divergence of the prime harmonic sum; alternatively take primorials with $q$ removed, using the elementary prime number theorem for their largest prime. One may take the least integer meeting the stated conditions. The finite rational inputs and their factorizations suffice to make the rule definite. By (3) the two sets of denominator primes have the claimed sums. They are disjoint since a later denominator exceeds every already listed denominator prime of the other member. For each $j$ one has $\sum_d|a_{j,d}|<1$. The logarithm of $H_j$ has coefficient $\sum_{d\mid n}a_{j,d}/n$ at $X^n$. Majorizing its exponential and the inverse by $(1-X)^{-1}$ proves the complex coefficient bound.

At $d=q^r$ we have $Z_d\equiv1\bmod q$, and $v_q(Z_d-1)\ge\min(r,1+\tau_q)$ by the true repeated-shell identity. At $r>1+\tau_q$ equality holds because the normalized logarithm is a unit times $\Lambda_q^*$ modulo $q^{r-1}$ and $q-1$ is a unit. In the identity
$$
            2u_d+1=(Z_d-1)(\omega-\bar\omega/Z_d)
$$
the second factor is a unit at $q$. The denominator $\Phi_{k_{j,d}}(4+u_d)$ is a unit there since $u_d$ is $q$-integral and $k_{j,d}>d\ge q$ is prime to $q$. Therefore for either member
$$
     \max(0,-v_q(a_{j,q^r}/q^r))=(r-1-\tau_q)_+.                \tag{4}
$$
For $l\notin S_j$ no denominator of $a_{j,d}/d$ can occur except at the prime under $d$, with (4) its exact exponent after truncation. At any prime $l$ at least one member is clean in this sense. The other still has all the true exponents in (4), and this proves (1). If exactly $b$ primes in $\mathcal P$ have finite $\tau_q$, (1) is bounded above by $N^b$ and bounded below by a positive fixed multiple of $N^b$ for $N$ sufficiently large. If there are infinitely many, apply the same lower bound to each fixed finite subset.

## Isolating the native factors in an analytic disk

For each fixed test prime $l$ let $H_{j,l}$ be the subproduct at $d=l^r$, or one if $l\notin\mathcal P$. In the nontrivial case the unique-extremal-binomial calculation of [the exact ordinary radii](../notes/2026-12-12-an-archimedean-bounded-euler-exponential-with-the-exact-ordinary-radii-of-the-original-norm-one-sequence.md) applies with (4). It gives $r_l^\times(H_{j,l})$ equal to the right side of (2). When $l\notin S_j$, all other factors and their inverses are integral at $l$, so $r_l^\times(H_j)=r_l^\times(H_{j,l})$.

We show for every $l$, including a denominator prime of the other member, that
$$
                      r_l^\times(H_j)\le r_l^\times(H_{j,l}).               \tag{5}
$$
Consider any $H=1+O(X)$ and a closed disk of radius $\rho<r_l^\times(H)$. On a slightly larger disk of radius $\rho'<r_l^\times(H)$ the two reciprocal Gauss norms are one. In a completed algebraic closure form
$$
 \mathcal T_l H(X)=
    \prod_{(b,l)=1}
      \left(\prod_{\zeta^b=1} H(\zeta X)\right)^{\mu(b)/b}.
$$
The inner product is $1+O(X^b)$ by invariance under multiplication of $X$ by $b$th roots of unity, and its Gauss norm at $\rho'$ is at most one. Its nonconstant part at $\rho$ thus has norm at most $(\rho/\rho')^b$. The outer exponents are in $\mathbf Z_l$, so the binomial expansions converge uniformly on this disk, as does the product with either sign. Formally its logarithm retains exactly the coefficients of $\log H$ at powers of $l$ including index one, by divisor Möbius inversion.

For $H=H_j$ it follows that
$$
             H_{j,l}(X)=\prod_{(m,l)=1}
                                 (\mathcal T_l H_j)(X^m)^{1/m}.
$$
Indeed the logarithmic coefficient at $l^r m$ on either side is $(l^rm)^{-1}\sum_{i=1}^r a_{j,l^i}$, taking the sum as zero if $l\notin\mathcal P$. The sum at index one is empty. Again these exponents are in $\mathbf Z_l$, and passage to a slightly smaller disk gives uniform convergence of the product and its reciprocal. This proves (5), including when the left side is zero. Combining the upper bound at both members with equality at the clean one proves (2).

The bound (3) controls the set of extra denominator primes in the harmonic weight. It does not bound the individual logarithmic heights of the two denominators. The original strong-ray question now asks for superpolynomial growth of the common integer in (1); the sparse, disjoint supports by themselves do not give that growth.

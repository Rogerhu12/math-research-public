# R3702 — A fixed full-rank matrix of original Fermat norm-one products with four native divisibility digits per inert row factor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-fixed-full-rank-matrix-of-original-fermat-norm-one-products-with-four-native-divisibility-digits-per-inert-row-factor.md)。以下保留全部证明正文。

# A fixed full-rank matrix of original Fermat norm-one products with four native divisibility digits per inert row factor

Fix $q=19$ or $37$. Use the [fixed norm-one sequence](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md) $W=W_q$ over $K=\mathbf Q(\sqrt{-3})$. Write $i_1<i_2<\cdots$ for the positive integers prime to $3q$. There are fixed positive columns $m_1<m_2<\cdots$, all $1\bmod3$ and prime to $q$, for which every leading determinant of the matrix
$$
 R_i(m)=\prod_{d\mid i}W(d^2m)^{\mu(i/d)},\qquad
 H_{u j}=2-R_{i_u}(m_j)-R_{i_u}(m_j)^{-1}                              \tag{1}
$$
is a nonzero rational number. Every entry is in $[0,4]$. For every sufficiently large inert $p$ where the original Rubin quadratic coefficient vanishes we have
$$
 v_p(H_{u j})\ge4v_p(i_u),\qquad
 v_p(\det H_{[N]})\ge4\sum_{u\le N}v_p(i_u).                            \tag{2}
$$
Here $H_{[N]}$ is the leading square of order $N$. The entries and columns are fixed before imposing any condition on the original Selmer groups. Positive powers of the study prime in a column are allowed. If the whole usual $p$-primary Tate–Shafarevich group were infinite for all sufficiently large inert primes, the numerator and denominator in lowest terms of these same nonzero determinants would therefore satisfy
$$
 \log|\operatorname{num}\det H_{[N]}|\ge(2+o(1))N\log N,\qquad
 \log\operatorname{den}\det H_{[N]}\ge(3/2+o(1))N\log N.                \tag{3}
$$
A strict upper bound smaller than the second constant along an unbounded sequence would prove the desired infinitude for this $q$. Such a denominator bound remains open.

## Every column obeys the original row condition

Recall that $W(m)$ is the raw quaternion product of $v(\beta)=b\bar a/(\bar b a)$ with exponent $2\phi(\beta_3^{-1})e_q(\ker\beta)$, over $Na+Nb=qm$. The integer $e_q=(\nu_q-\bar\nu_q)/\sqrt{-3}$ is the antisymmetric cubic color of the actual nonhorizontal kernel and $\phi$ is the original scalar test at 3. For $k\ge2$ the quotient $W(p^k n_0)/W(p^{k-2}n_0)$ consists of the primitive quaternions when $p^k n_0\equiv1\bmod3$ and $(n_0,3pq)=1$. At each such quaternion, with $p^k$ kernel coordinate $T=x/\bar x$, its base is $-T^2/j^2\bmod p^k$ for fixed $Nj=-1$. For even $k$, the cited all-depth comparison gives congruence of the quotient to $1\bmod p^k$ when the original Rubin quadratic coefficient vanishes.

Odd $k$ also matters for columns. Here necessarily $n_0\equiv2\bmod3$. Factor each primitive quaternion as $l\beta_0$ with $Nl=n_0$ and $N\beta_0=qp^k$, as in the all-depth proof. At each fixed right factor the old scalar summed over the integral norm-$n_0$ left classes is $a_{n_0}(f_0)\phi((\beta_0)_3^{-1})=0$, by the level-$27$ good Hecke action on the scalar vector and the Fourier support of $f_0=\eta(3z)^2\eta(9z)^2$. This identity applies on every translated old component. The two kernel labels are fixed throughout this sum. Hence the product of the $p$-unit bases to the weighted exponents at these labels is exactly one modulo $p^k$. The conclusion for odd $k\ge3$ holds without a vanishing assumption.

Now take $i,m$ as in (1). At $p\mid i$, pair divisors in the Möbius product according to whether their $p$-exponent is $v_p(i)$ or $v_p(i)-1$. Each resulting quotient has full index exponent $k=2v_p(i)+v_p(m)$ at the study prime. By the even and odd cases, $R_i(m)\equiv1\bmod p^k$ whenever the quadratic coefficient vanishes. At all inert primes $R_i(m)$ is a unit since it has norm one. Thus
$$
                    2-R_i(m)-R_i(m)^{-1}=-(R_i(m)-1)^2/R_i(m)
$$
has the valuation in (2). The element on the left is rational, since conjugation inverts each factor. At the complex place it is $|1-R_i(m)|^2$.

## An exclusive split pole makes each actual determinant nonzero

Put $\delta=\sqrt{-3}$, and use the same ordering of the two embeddings at the split prime $q$ as in the definition of $W$. Fix a row $i$ and a finite set of excluded rational primes. There are arbitrarily large split rational primes $\ell=N\pi$, $\pi\in\mathcal O_K$, of the shape
$$                        \ell=q i^2m-3                                  \tag{4}
$$
for integers $m\equiv1\bmod3$ prime to $q$, for which $-\,\delta_1/\pi_1$ is a noncube modulo $q$. Here the subscript denotes the first split coordinate. Indeed prescribe $\pi_1,\pi_2$ modulo $q$ with product $-3$ and with the indicated noncube property. These coordinates are units and can be lifted modulo $q^2$ so their product is $-3+qi^2\bmod q^2$. At every full prime power dividing $i^2$ prescribe a unit with norm $-3$ modulo that power. Such norms exist in a split or unramified quadratic algebra, since $3\nmid i$. CRT combines the conditions in $\mathcal O_K$. The prime ideal theorem in ray classes gives infinitely many principal prime ideals with a generator in the specified class, and degree-two primes over $\mathbf Q$ have density zero among prime ideals. We may take $\ell$ outside the finite exclusion and arbitrarily large. Then $\ell\equiv1\bmod3$ gives $m\equiv1\bmod3$; the lift at $q^2$ ensures $m\equiv1\bmod q$.

Let $\lambda=(\pi)$. On the entire shell $Na+Nb=qi^2m=\ell+3$, a nonzero exponent at a base with nonzero $\lambda$ valuation requires an unordered norm pair $\{\ell,3\}$ once $\ell>3$. There is no other positive multiple of $\ell$ available. For $a=\pi,b=\delta$ the cubic sign is nonzero and $2\phi=-1$. All six independent unit rotations of each coordinate preserve the sign at $q$ and the $\lambda$ valuation of the base. Replacing $\pi$ by $\bar\pi$ reverses both the cubic sign and that valuation: for $b=\delta$ the product of the two slopes is $\delta_1^2/N\pi=1\bmod q$, and unit rotations only add cube factors. Interchanging the roles of the two norms by right multiplication by $J$ again reverses both factors. There are $2\cdot12\cdot6=144$ quaternions of this norm shape, each making the same contribution $+1$ or $-1$ to the valuation in (2)'s defining product for $W$. Consequently
$$                      |v_\lambda W(i^2m)|=144.                         \tag{5}
$$
Every $W(j^2m)$ with $j<i$ is a $\lambda$-unit once $m$ is large enough that $qj^2m<\ell$. This includes the proper divisors of $i$. We have $v_\ell(2-R_i(m)-R_i(m)^{-1})=-144$, while all preceding row values at this same column are integral at $\ell$.

Induct on the number of columns. For row $i=i_s$ take the prime in (4) larger than all $qi^2m_j$ with $j<s$, and outside the prime divisors of the numerator and denominator of the preceding nonzero leading determinant. Then all entries in preceding columns, including the entry in the new row, are integral at $\ell$. The only polar entry in the new square is its bottom right, and its cofactor is an $\ell$-unit. The determinant has valuation exactly $-144$. Start with the empty determinant one and require $m>m_{s-1}$ at each later step. If desired the construction is deterministic by taking the smallest admissible $\ell$ at each step. The proof of (5) concerns just this new prime in this new square; it does not give an upper bound for the other denominator valuations.

## Denominator support throughout the matrix

There is an independent exclusion valid for every index in $W$, without a congruence on $m$. Let $\ell\ne3,q$ split as $\lambda\bar\lambda$ with $\lambda=(\pi)$. If
$$                    \nu_q((\pi/\bar\pi)_1)=1,                         \tag{6}
$$
then $v_\lambda W(m)=0$ identically. The test (6) is invariant under changing the generator, since $\mu_6$ consists of cubes modulo $q$. For each $j\ge1$, replace $a$ by $(\bar\pi/\pi)^j a$ while keeping $b$ fixed. This is a bijection between the full shell under $\pi^j\mid a$ and the shell under $\bar\pi^j\mid a$. It preserves both coordinate norms, hence the old scalar. In the first matrix row at $q$ the kernel slope changes by $(\pi/\bar\pi)_1^j$; the second row gives the same multiplier if the first row is zero. Horizontal kernels and zero reductions stay excluded. Thus the signed cubic weight is unchanged under (6). Summing in $j$ cancels the two valuation contributions from $a$ and $\bar a$. Applying the same argument to $b$ and $\bar b$ proves (6). Inert and ramified primes are already absent from denominators by norm one. As a result the only possible denominator primes of (1) are $q$ and the split primes with nontrivial specified cubic Frobenius. This is a restriction on support, not on the sizes of those valuations.

## The two constants

Write $X=i_N$, so $N=\rho X+O(1)$ with $\rho=(1-1/3)(1-1/q)$. For each inert $p$ covered by (2) one may factor the indicated $p$-power directly from each row of the rational matrix over $\mathbf Z_p$. Assuming usual infinitude at all sufficiently large inert $p$, the signed definite theorem forces quadratic vanishing at every such $p$. Summing (2), and omitting finitely many primes at a cost $O_q(N)$, gives
$$
 \sum_{p\ {\rm inert},\,p\le X}4\log p
     \sum_{\substack{i\le X\\(i,3q)=1}}v_p(i)
                         =(2+o(1))N\log N.
$$
Indeed at $p^a\mid i$ the count is $\rho X/p^a+O_q(1)$, and the error summed over all prime powers is $O_q(X)$ by Chebyshev's bound. The prime number theorem modulo three gives $\sum_{p\le X,\ p\equiv2(3)}(\log p)/(p-1)=(1/2+o(1))\log X$. Finally Hadamard gives $|\det H_{[N]}|\le 4^N N^{N/2}$. This proves (3). Every extra row in (2) uses a norm-one product with the actual finite conductor markings, and every nonzero determinant uses the same entries in both estimates. The remaining height problem is to bound the split denominator of such nonzero minors.

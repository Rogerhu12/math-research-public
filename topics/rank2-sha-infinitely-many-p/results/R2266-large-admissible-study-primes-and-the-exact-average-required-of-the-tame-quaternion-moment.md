# R2266 — Large admissible study primes and the exact average required of the tame quaternion moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-large-admissible-study-primes-and-the-exact-average-required-of-the-tame-quaternion-moment.md)。以下保留全部证明正文。

# Large admissible study primes and the exact average required of the tame quaternion moment

For the fixed curve $E_{34}:y^2=x^3-34^2x$, write $a(q)=\#E_{34}(\mathbf F_q)$ at a good prime $q$. We count primes $q\equiv1\bmod4$ and odd prime divisors $p$ of $q-1$ satisfying $p\nmid a(q)$. The counts in the first two sections are unconditional. They use the classical Bombieri–Vinogradov and Brun–Titchmarsh theorems, the prime number theorem in a fixed arithmetic progression, and complex multiplication over $\mathbf Q(i)$.

The last sections examine a proposed test using one integer $S_q$ per auxiliary prime and an inert-prime interpolation formula. Their implications for $\Sha$ are **conditional** on specified assertions of Manvir Jaswal's 9 December 2026 preprint. No theorem about $\Sha$ from that preprint is used as an established input. Its public deposit records that the text has not been checked and understood by a human. The sieve count also applies wholly independently of the proposed test. [Author's paper and PDF](https://manvirjaswal.github.io/papers/congruent-rank-two/) · [Deposit declaration](https://hexagonmath.org/2612.00903v1)

The rank-two hypothesis on the chosen curve can be checked independently. Under full two-descent use the first two square classes $(x,x-34)$. For the torsion points $(0,0),(34,0)$ and rational points $(-16,120),(-2,48)$ respectively these pairs are $(-1,-34),(34,2),(-1,-2),(-2,-1)$, using the conventional value at a zero factor. In a binary relation, the factor $17$ in the first coordinate kills the coefficient of the second point, then the factor $2$ there kills that of the fourth. The signs leave equal coefficients for the first and third, whose combined second coordinate has square class $17$. Thus the four pairs are independent and the rank is at least two. The upper bound two follows from the usual Monsky matrix for a squarefree congruent-number parameter with just one odd prime divisor: its pure two-Selmer group is a kernel in dimension two. [Published description of the even and odd Monsky matrices](https://www.sciencedirect.com/science/article/abs/pii/S0022314X2100322X)

## Half the logarithmic mass already comes from primes above the square root

For $X\to\infty$ one has
$$
 \sum_{\substack{q\le X\ {\rm prime}\\q\equiv1\bmod4,\ q\nmid 34}}
 \ \sum_{\substack{p\mid q-1,\ p>\sqrt X+1\\p\nmid a(q)}}\log p
                              =\tfrac14X+o(X).                      \tag{1}
$$
There is at most one contributing $p$ for each $q$, and it occurs to the first power in $q-1$. Thus at least $(1/4+o(1))X/\log X$ different $q$ give candidates. Every such $p$ automatically satisfies $p\mid(q-1)/2$.

Indeed the total $\sum_q\log(q-1)$ in this progression is $X/2+o(X)$. In passing to distinct prime factors, the contribution of powers $p^e$, $e\ge2$, is $o(X)$. To check this, for $p^e\le X^{1/4}$ use Brun–Titchmarsh in the progression $1\bmod p^e$. The contribution is $O(X/\log X)$ since $\sum_{p,e\ge2}\log p/\phi(p^e)<\infty$. For $X^{1/4}<p^e\le X$, even discarding primality of $q$ gives at most $X/p^e$ multiples with $q-1$ divisible by $p^e$. The tail of the convergent sum $\sum_{p,e\ge2}\log p/p^e$ tends to zero. The single base prime $2$ in the distinct-factor sum contributes $O(X/\log X)$.

Take $Y=\sqrt X/(\log X)^A$, with $A$ large enough for Bombieri–Vinogradov at moduli $4p$. For odd $p\le Y$, the count is $\pi(X;4p,1)$. The theorem, with the accumulated absolute errors weighted by at most $\log X$, and $\sum_{p\le Y}\log p/(p-1)=\log Y+O(1)$ give
$$
 \sum_{2<p\le Y}\log p\,\pi(X;4p,1)
               =\operatorname{li}(X)\sum_{2<p\le Y}
                    \frac{\log p}{2(p-1)}+o(X)
               =\tfrac14X+o(X).
$$
For $Y<p\le\sqrt X+1$, Brun–Titchmarsh bounds the sum by $O(X\log\log X/\log X)$. Subtracting proves the asserted mass before the $a(q)$ test. This is the logarithmic large-factor argument for shifted primes, restricted here to a fixed splitting progression. [Bombieri](https://doi.org/10.1112/S0025579300005313) · [Montgomery–Vaughan](https://doi.org/10.1112/S0025579300004708) · [Goldfeld](https://doi.org/10.1112/S0025579300004575)

Over $K=\mathbf Q(i)$ the Frobenius of this CM curve at a split good rational prime $q$ is a Gaussian integer $\pi$ of absolute value $\sqrt q$. On $E[p]$ it acts by multiplication by $\pi$ in the étale quadratic algebra $\mathbf Z[i]/p$, with determinant $q\bmod p$. If $p\mid q-1$ and $p\mid a(q)$, its two geometric eigenvalues have product one and one eigenvalue is one. Both are one, and the action is semisimple in this algebra. Consequently $\pi\equiv1\bmod p\mathbf Z[i]$, so $p^2\mid N(1-\pi)=a(q)$. Hasse's bound $a(q)\le(\sqrt q+1)^2$ rules this out in (1).

## Smaller candidates, prescribed splitting classes, and an average gcd threshold

For any $Z=Z(X)\to\infty$ the exceptional mass in the preceding CM test satisfies
$$
 \sum_q\ \sum_{\substack{p\mid(q-1,a(q))\\p>Z}}\log p
                         \ll X/Z+\sqrt X\log X=o(X).               \tag{2}
$$
In fact the Gaussian integers in $1+p\mathbf Z[i]$ with absolute value at most $\sqrt X$ number $O(X/p^2+\sqrt X/p+1)$. For $p>\sqrt X+1$ there are no relevant primes $q$. Sum the box count times $\log p$ using the elementary prime sum estimates. Counting the Gaussian integers costs at most a constant multiplicity when used as an upper bound for rational primes of their norms.

For $0<\eta\le1/2$, the same small-modulus sieve argument gives
$$
 \sum_q\ \sum_{\substack{p\mid q-1,\ p>X^\eta\\p\nmid a(q)}}\log p
                           =\tfrac{1-\eta}{2}X+o(X).               \tag{3}
$$
For any fixed $0<\alpha<\beta\le1/2$, fixed modulus $m$ and invertible $v\bmod m$, the mass restricted to
$X^\alpha<p\le X^\beta$, $p\equiv v\bmod m$ is
$$
                       \frac{\beta-\alpha}{2\phi(m)}X+o(X).        \tag{4}
$$
Apply the fixed-progression prime number theorem to the sum of $\log p/(p-1)$ in the Bombieri–Vinogradov main term. A possible logarithmic transition interval at exponent $1/2$ contributes $o(X)$ as before. Equation (2) removes the inadmissible pairs. In particular one can prescribe splitting or inertia of the study prime in $K$ on these intervals.

For any assignment of integers $S_q$, let $B(X)$ be the sum in (1) further restricted to $p\mid S_q$ (every prime divides zero). If $\liminf B(X)/X<1/4$, then for some $\epsilon>0$ along an unbounded sequence of $X$ there are $\gg_\epsilon\sqrt X$ *distinct* primes $p>\sqrt X+1$ with a witness $q\le X$, $p\mid q-1$ and $p\nmid a(q)S_q$. Indeed a deficit $\epsilon X$ requires at least $\epsilon X/\log X$ pairs. Any fixed $p>\sqrt X$ contributes $O(\sqrt X/\log X)$ primes $q$. Brun–Titchmarsh gives this when $X/p\ge3$, by bounding $(X/p)/\log(X/p)$ on $[3,\sqrt X]$, and the remaining case has at most two possible positive multiples of $p$ below $X$. The same gcd comparison can instead be made on the ranges in (3) or (4) with their corresponding main terms. This statement so far is just about prime factors of specified integers.

## Conditional interpretation for a single fixed rank-two curve

Here the proposed $S_q$ is the integer in Jaswal's Theorem 8.2. If $g$ is the chosen primitive root and $\operatorname{ind}_g$ takes its least nonnegative values, it is the sum over $h\in\mathbf F_q^\times$ of $(\operatorname{ind}_g h)^2s(J_h)w_{17}(J_h\bmod17)$, with the normal-form quaternion $J_h$ of norm $q$ and the signs and weights defined there. It is independent of the study prime. The claimed test has the following precise logical inputs, outside $p=2,3,17$.

* Theorems 1.1 and 8.2 assert that for $q\equiv1\bmod4$, $p\mid(q-1)/2$ and $p\nmid a(q)$, the quadratic coefficient of the tame theta element is $(34/q)S_q/2\bmod p$. They assert it is a scalar depending only on $E_{34},p$, times a $p$-unit and the square of the tame local pairing at $q$. That scalar vanishes exactly when the usual group $\Sha(E_{34}/\mathbf Q)[p]$ is nonzero.
* Theorem 4.2 asserts that among these admissible $q$, the local pairing is nonzero with relative density $1-1/p$. This second assertion plays no role in the one-sided implication from an actual nonzero $S_q\bmod p$.

Assuming the first input, any of the unbounded sets of witnesses above would give trivial $\Sha(E_{34}/\mathbf Q)[p^\infty]$ for infinitely many distinct $p$. In particular the failure of the research target on this fixed curve would force $B(X)\sim X/4$, with the corresponding full masses in (3) and (4). No upper estimate with a deficit for the actual quaternion moment has been established. The elementary bound $|S_q|\ll q^3$ from the bounded weights permits a prime divisor larger than $\sqrt q$.

There is a different inference even for an arbitrarily sparse set of successful $p$. For $p\ge5$, $p\ne17$, put $\chi_p=(-1/p)$ and define the nonnegative statistic
$$
 H(q)=\sum_{\substack{p\mid q-1,\ p\ge5,\ p\ne17\\p\nmid a(q)S_q}}
                   \frac{p}{1-1/(p-\chi_p)}.
$$
Assuming both stated inputs, there is the exact limit, with $+\infty$ allowed,
$$
 \lim_{X\to\infty}\frac1{\pi(X;4,1)}
          \sum_{\substack{q\le X,\ q\equiv1\bmod4\\q\nmid34}}H(q)
          =\#\{p\ge5,\ p\ne17:\Sha(E_{34}/\mathbf Q)[p]=0\}.       \tag{5}
$$
To compute the density for one fixed $p$, the CM residual image over $K$ is the full group $(\mathbf Z[i]/p)^\times$. One can see this directly from the Hecke character. For a Gaussian integer congruent to $1$ modulo the fixed CM conductor, the Hecke character of its principal ideal is that integer (or its conjugate in the opposite convention). By the Chinese remainder theorem any prescribed invertible residue at the good prime $p$ occurs. Chebotarev gives equidistribution. Passing from prime ideals of $K$ to split rational primes preserves the probability of the conjugation-invariant conditions here, since degree-two primes have zero prime-ideal density and each split rational prime contributes twice. Conditional on $q\equiv1\bmod4$, its further determinant condition $q\equiv1\bmod p$ has probability $1/(p-1)$. Within the norm-one group of size $p-\chi_p$, exactly the identity fails the $a(q)$ test. After the two proposed inputs, the fraction with a nonzero quaternion moment is therefore zero if $\Sha[p]\ne0$ and otherwise is
$$
          \frac1{p-1}\left(1-\frac1{p-\chi_p}\right)
                              \left(1-\frac1p\right)
               =\frac1p\left(1-\frac1{p-\chi_p}\right).
$$
For a fixed finite list of study primes the mean of their weighted sum thus tends to the number on the list with trivial $\Sha[p]$. If there are only finitely many such primes, no other term can enter any $H(q)$, giving (5) directly. If there are infinitely many, take arbitrary finite sublists and use nonnegativity for the lower limit. This avoids a uniform Chebotarev error, an exchange of infinite signed sums, and any hypothesis on the density of the desired study primes. An unbounded upper limit of the observable average would suffice. The preprint's finite computations do not give that unboundedness.

## A separate conditional test from all positive inert weights

Fix an inert $p\ge7$ for $E_{34}$, put $a_j=1+v_p(j)$, and use the critical values $V_j$ of (6.2) in that paper. Its Proposition 6.4 is stated for every positive $j$ and the local comparison at precision $p^a$ requires only $p^{a-1}\mid j$. **If** that proposition, its determinant identity and Selmer cokernel identification in Lemma 3.3, and the length formula of Lemma 6.5 are valid, the Smith factor argument of its Theorem 1.2 gives
$$
   v_p(V_j)\ge 2a_j+\log_p\#\Sha(E_{34}/\mathbf Q)[p^{a_j}]
                             \qquad(j\ge1).                        \tag{6}
$$
Indeed the evaluated matrix and its augmentation coincide modulo $p^{a_j}$. The sum of its elementary exponents truncated at $a_j$ is the displayed Selmer length. Its determinant times the integral factor in the identity is congruent to $V_j$ times a unit modulo $p^e$. Taking $e$ arbitrarily large proves the claim. This allows $j$ to have any prime-to-$p$ part.

A formal interpolation explains exactly what these tests require. Write $A_{u,v}$ for the fixed finite Hecke-character weighted sum over conductor-torsion points of the regularized Kronecker coefficients $K^\circ_{u,v}$ of the preprint, and let $\nu$ be its normalizing $p$-unit called $u$ in (6.1). The following calculation holds for *any* array with
$v_p(A_{u,v})\ge-(u+v)/(4(p-1))$. If that local bound and the identities (6.3)–(6.5) and the weighted-torsion identification in the proof of Proposition 6.4 apply to $E_{34}$, then $U_j=4fV_j$ for $j\ge1$, where $f=8\cdot17$, and
$$
 U_j=\sum_{l=0}^j (j)_l C_l,\qquad
 C_l=\sum_{\substack{h\ge0\\pl\ge h,\ l+1\ge ph}}
       \frac{(p/\nu)^{l-h}}{h!}\,A_{pl-h,l-ph+1}.
                                                                    \tag{7}
$$
Here $(X)_l=X(X-1)\cdots(X-l+1)$. For this positive twist the period factor in the last line of the calculation of Proposition 6.4 is one. The identity at $j=0$ just gives $U_0=A_{0,1}$.

The series $U(X)=\sum_{l\ge0}C_l(X)_l$ is analytic on $|X|_p<p^{\kappa_p}$, where
$$
                  \kappa_p=\frac{3p^2-8p+1}{4p(p-1)}>0 .
$$
Indeed each summand of $C_l$ has valuation at least
$$
 \frac{3p-5}{4(p-1)}(l-h)-\frac1{4(p-1)}-\frac{h}{p-1}
                  \ \ge\ \kappa_p l-O_p(1)
$$
by $h\le(l+1)/p$. The integral polynomial $(X)_l$ has Gauss norm at most $R^l$ on any disk of radius $R\ge1$. This proves convergence on every smaller closed disk. If the stated comparisons hold then $U(1)\ne0$, since its defining complex critical value has a nonzero absolutely convergent Euler product. Equation (6) and continuity give $U(0)=0$. Its finite order of vanishing $m_p$ satisfies
$$
      m_p=\lim_{a\to\infty}\frac{v_p(V_{p^{a-1}})}a
            \ \ge\ 2+\operatorname{corank}_{\mathbf Z_p}
                                \Sha(E_{34}/\mathbf Q)[p^\infty].  \tag{8}
$$
For the equality write $U(X)=X^{m_p}W(X)$ with $W(0)\ne0$ and use local constancy of the valuation of $W$ near zero. For the inequality use the divisible subgroup at every finite depth in (6). Thus a nonzero second Taylor coefficient of $U$ would certify finiteness at the indicated prime under the stated inputs. A nonzero third coefficient also suffices when the usual even-corank parity for this positive-sign curve is used. These are actual Taylor coefficients at a fixed $p$, and each can be tested using a finite sum of signed Stirling coefficients from $(X)_l$ whenever the residue of the partial sum has valuation strictly below the lower tail bound $\kappa_p(L+1)-O_p(1)$ after truncation at $L$.

For $1\le l\le p-2$ the sum defining $C_l$ contains only $h=0$. Taking the $l$-th ordinary forward difference at zero gives $\Delta^l U(0)=l!(p/\nu)^l A_{pl,l+1}$. Thus (6) for the integers $1,\ldots,l$ and $U(0)=0$ imply
$$
             v_p(A_{pl,l+1})\ge 2+\dim_{\mathbf F_p}\Sha[p]-l
                                     \quad(1\le l\le p-2).         \tag{9}
$$
In particular positive even corank requires valuations at least $3,2,1$ for the first three such coefficients. The separate low-degree congruences can detect failure of that necessary condition even when one critical value has extra divisibility. No assertion of their independence, or of their nonvanishing at infinitely many primes, follows from interpolation.

The unconditional candidate counts provide the supply of eligible study primes on either splitting side. They leave the arithmetic of the integer $S_q$ untouched. Even accepting all the proposed links to the usual group, the nonexplicit upper bound on its large common prime divisors, the unbounded mean in (5), or a horizontal nonvanishing result for (8) would each require additional input.

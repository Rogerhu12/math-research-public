# R4595 — Simultaneous primitive deletion and archimedean cancellation for the original signed Fermat angular sums

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-simultaneous-primitive-deletion-and-archimedean-cancellation-for-the-original-signed-fermat-angular-sums.md)。以下保留全部证明正文。

# Simultaneous primitive deletion and archimedean cancellation for the original signed Fermat angular sums

Fix either old mark $q=19,37$. Keep all signed old weights, both old $3$ corrections, the same $q$-correspondence, orientation and scalar from the [common quasimodular approximation with the fixed eleven witness](../notes/2026-12-14-one-quasimodular-fourier-series-approximates-the-entire-marked-inert-regulator-at-a-dyadic-family-and-has-subleading-external-denominator.md). Let $S$ be its positive-proportion set of inert primes in $[X,3X/2]$, all congruent to $2\bmod11$, such that every prime power dividing $p+1$ is at most $X^{1-\epsilon_0}$. Put
$$
 R=S\cup\{11\},\quad P=\prod_{r\in R}r,\quad j=h+1,\quad J=8j,\quad
 n=P^{2j},\quad L=\operatorname{lcm}_{r\in R}((r+1)/6).
$$
Here $h\ge1$, $\delta=\sqrt{-3}$, $z=Na\,Nb$ and $\rho=b\bar a/(\bar b a)$ on a marked pair. We prove a square-root archimedean bound for a single genuine rational signed sum that retains the original local regulator readings. Its reduced denominator remains an explicit part of the assertion.

## Simultaneous primitive deletion

Write the previous polynomial radial construction as $\mathcal Q=\sum_s\mathcal Q_s$, grouping all angular degrees with radial factor $z^s$. For $V_bF(Q)=F(Q^b)$ define
$$
 \mathcal Q^{\rm pr}=\sum_s\prod_{r\in R}(1-r^{4s}V_{r^2})\mathcal Q_s. \tag{1}
$$
This restricts each coefficient to pairs with no $r\in R$ dividing both coordinates. Indeed $(a,b)=(ra',rb')$ scales the norm index by $r^2$ and $z$ by $r^4$, while fixing $\rho$, both cubic masks, the marked $q$-line and the residue-one condition at $3$. Apply inclusion and exclusion in each radial degree. The level now divides the previous level times $P^2$; the weight, depth and common Fourier denominator $D_0$ bounds persist. The old denominator bound held on each angular coefficient before the sum over $s$.

At every old norm extraction of $n$, the total norm is divisible by all $r\in R$. Since $r$ is inert, a surviving pair has both coordinates units at $r$. At a selected study place $p$, its own deletion does not change the already $p$-depleted logarithmic input. At another $r$, the actual logarithmic sum has scalar one under simultaneous scaling, because $\rho(ra,rb)=\rho(a,b)$. Its complementary indices have exponents $2j$ and $2j-2$. The factor $r^{4s}$ belongs only to the characteristic-zero radial monomial, and must not be carried over as a logarithmic scalar.

Thus the [full complementary Hecke multiplier](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md) at $p$ is
$$
 K_p=\prod_{r\in R\setminus\{p\}}\{(-r)^j-(-r)^{j-1}\}
     =\prod_{r\ne p}(-r)^{j-1}(-r-1). \tag{2}
$$
It is a unit at $p$. For distinct large $p,r$ in the interval, $r+1$ is even, smaller than $2p$, and cannot equal $p$. The extra factor $12$ is a unit there; at $11$ every large $r$ is $2\bmod11$.

For the original normalization $C_{q,p}=-288\log_p(\gamma_p)B'_{q,p}(0)/(p\delta)$ we obtain
$$
 a_n(\mathcal Q^{\rm pr})\equiv(-p)^jK_p C_{q,p}\pmod {p^{2j}}. \tag{3}
$$
At $11$ the original integral tree recurrence and its nonzero first-layer witness give $v_{11}(a_n(\mathcal Q^{\rm pr}))=j$. Therefore $D_0a_n(\mathcal Q^{\rm pr})/\delta$ is a nonzero integer, with valuation at least $2j+v_pD_0$ at every $p\in S$ where $C_{q,p}=0$. The bound $\log D_0=o(j\sum_{p\in S}\log p)$ persists.

## A genuine angular sum with no radial factor

On the same surviving pairs set
$$
 A_L(T)=\frac1L\sum_{b=1}^{J-1}\frac{(-1)^{b-1}}b(T^L-1)^b,\qquad
 U(\rho)=\frac{A_L(\rho^6)-A_L(\rho^{-6})}{12}. \tag{4}
$$
Let $A_n^{\rm ang}$ be the actual old signed sum with this input and the primitive restriction (1). The integer $L$ is prime to all $p\in R$: the interval excludes $p\mid(r+1)/6$ for distinct large primes, and $r\equiv2\bmod11$ excludes the remaining case. At each place in $R$, $(\rho^{\pm6})^L\equiv1\bmod p$. The logarithm tail has valuation at least $J-\lfloor\log_pJ\rfloor-1$, using $v_p(b)\le\log_pb$ and monotonicity of $b-\log_pb$ for $b\ge J$. Since $J=8j$, (4) equals $\log_p\rho$ modulo $p^{2j+1}$. Hence (2), (3), and the exact eleven-adic valuation $j$ hold for $A_n^{\rm ang}$ as well.

Choose a fixed positive $c_q$ clearing the old constants, the factor $12$ and the coordinate normalization by $\delta$, and put
$$
 D_1=c_q L\operatorname{lcm}(1,\ldots,J-1),\qquad
 I_{\rm ang}=D_1 A_n^{\rm ang}/\delta.
$$
This is a nonzero rational number. Uniformly in $j\ge2$ as $X\to\infty$,
$$
 \log(2+|I_{\rm ang}|)\le (1/2+o(1))\log n. \tag{5}
$$
Unlike the polynomial radial construction, this assertion does not identify $I_{\rm ang}$ as an integer.

### Fixed old tests and the unitary Hecke estimate

Normalize the quaternion at infinity to $(a,b)/\sqrt{Na+Nb}\in\operatorname{SU}(2)=S^3$. Each nonconstant Laurent monomial of (4) is
$$
 e^{ik(\arg b-\arg a)},\qquad 0<|k|\le12L(J-1).
$$
The constant term cancels exactly in the antisymmetrization.

We use the [uniform definite Hecke estimate for the original marked sum](../notes/2026-12-14-a-fixed-rational-norm-sequence-with-all-index-frobenius-congruences-for-the-original-fermat-digits-and-six-independent-shell-checks.md), with its fixed old endpoints. For a positive-degree unitary irreducible $\sigma$ of $\operatorname{SU}(2)$ and unit vectors $v,w$, the full good norm-$m$ sum of $\langle v,\sigma(g)w\rangle$ is
$$
 O_q(d(m)\sqrt m),\qquad (m,3q)=1. \tag{6}
$$
Here the fixed endpoint may include the actual norm-$q$ step, so lattice norms may be $qm$. Refine the old level at $3,q$ to express every signed residue mask as a fixed finite sum of coset indicators. The endpoint vectors on the definite Brandt space have norm bounded independently of $\sigma$: each finite stabilizer projection has norm at most one. Every positive archimedean degree transfers to cuspidal systems, and odd degrees killed by a central stabilizer contribute zero. The good full Hecke recursion and Deligne's bound give operator norm at most $d(m)\sqrt m$ in unitary normalization. This proves (6) for these actual old tests; no moving level or unstated dimension factor is suppressed.

For an arbitrary smooth Haar-mean-zero $f$, write $d_{k'}=k'+1$ and $\lambda_{k'}=k'(k'+2)$. By singular-value decomposition and Plancherel,
$$
 \sum_{k'\ge1}d_{k'}\|\widehat f(k')\|_{\rm tr}
 \le\left(\sum_{k'\ge1}\frac{d_{k'}^2}{(1+\lambda_{k'})^2}\right)^{1/2}
       \|f\|_{H^2}.
$$
The sum converges. Thus (6) applies to the whole matrix-coefficient expansion with bound $O_q(d(m)\sqrt m\|f\|_{H^2})$.

### The rank-one Fourier improvement

Cut off tubes of radius $t$ around each of $a=0,b=0$ by a smooth radial cutoff which is one outside tubes of radius $2t$. Multiply a nonconstant angular monomial by this cutoff. Left multiplication by $e^{i\theta}$ rotates both $a,b$ by the same phase; right multiplication rotates them by opposite phases. The cutoff monomial therefore has left torus weight zero and right torus weight $-2k$. Each torus weight in $\operatorname{Sym}^{k'}$ has multiplicity at most one, so in weight bases its Fourier matrix has at most one entry. Consequently its trace norm equals its Hilbert--Schmidt norm. The finite old color remains in the endpoint of (6), rather than in this archimedean function.

Near either axis the normal complex coordinate has measure $O(s\,ds)$. Derivatives of order $i\le2$ cost $O((1+|k|)^i s^{-i})$ off the cutoff tube, with the same estimate on its transition annulus. Hence
$$
 \|f\|_{H^1}\ll(1+|k|)\sqrt{1+\log(1/t)},\qquad
 \|f\|_{H^2}\ll (1+|k|)^2/t.
$$
The rank-one property replaces $d_{k'}^2$ by $d_{k'}$ in the Fourier counting factor. For $k'\le B$, Cauchy--Schwarz with $H^1$ costs
$\left(\sum_{k'\le B}d_{k'}/(1+\lambda_{k'})\right)^{1/2}\ll\sqrt{\log(2+B)}$.
For $k'>B$, use $H^2$ and
$\sum_{k'>B}d_{k'}/(1+\lambda_{k'})^2\ll B^{-2}$.
Taking $B=\lceil(1+|k|)/t\rceil$ gives
$$
 \sum_{k'\ge1}d_{k'}\|\widehat f(k')\|_{\rm tr}
 \ll(1+|k|)\bigl(1+\log((2+|k|)/t)\bigr).
$$

Choose $t=1/(4\sqrt{C_qn})$ with fixed $C_q$ covering every old extraction. Every nonzero integral coordinate on all shells in question has normalized size at least $1/\sqrt{C_qn}$. This cutoff therefore agrees exactly with the desired angular input on every nonaxis sampled pair and is zero on the exact axes. There is no small-coordinate approximation error.

For the angular input the primitive sieve has scalar one. Its shells have indices $m=n/d^2$, $d\mid P$. Summing (6) over them costs at most $d(n)\sqrt n\prod_{r\in R}(1+1/r)$. Each actual signed monomial sum is accordingly bounded by
$$
 O_q\left(d(n)\sqrt n\prod_{r\in R}(1+1/r)(1+|k|)
       \bigl(1+\log((2+|k|)\sqrt{C_qn})\bigr)\right).
$$
Now $\log L=O(X^{1-\epsilon_0})$, $\log n\gg jX$, and
$\log d(n)=|R|\log(2j+1)=o(\log n)$ uniformly in $j\ge2$.
Expansion of $(T^L-1)^b$ and the lcm bound show that the sum of the absolute Laurent coefficients of $D_1U$ is at most $\exp(O_q(J))$. All factors except $\sqrt n$ are $n^{o(1)}$. This proves (5).

## The actual remaining denominators

After $D_1$, denominators can occur only at split primes where an actual $\rho$ is not a unit. Conjugation fixes valuations at inert and ramified places. For each split rational prime $\ell$, the exponent in the reduced rational denominator is at most
$$
 6L(J-1)\max_{(a,b),\,v\mid\ell}|v(\rho)|
 \le12L(J-1)\left\lfloor\frac{\log(C_qn)}{\log\ell}\right\rfloor. \tag{7}
$$
The maximum is over the same surviving pairs from all fixed old maps, with $v(\ell)=1$. Indeed $|v(\rho)|\le v_\ell(Na\,Nb)$ and $1\le Na,Nb\le C_qn$. No prime greater than $C_qn$ occurs. Summing prime powers gives the elementary upper bound $O_q(LJn)$ for the logarithm of the denominator.

Suppose the original $C_{q,p}$ vanishes for all $p\in S$. Write $I_{\rm ang}=u/v$ in lowest terms. At each such $p$ its valuation is at least $2j+v_pD_1$, while at $11$ it is exactly $j+v_{11}D_1$. Thus
$\log|u|\ge\log n-j\log11$. Equation (5) forces
$$
 \log v\ge(1/2-o(1))\log n. \tag{8}
$$
Here $j\log11=o(\log n)$. An upper bound for this actual reduced denominator with a constant strictly below $1/2$ would contradict simultaneous vanishing. Bound (7) does not supply it. The polynomial radial construction retains its small external denominator but large radial growth; (4) gives a genuine signed square-root archimedean estimate and leaves precisely the split denominator in (8).

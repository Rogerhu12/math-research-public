# R3931 — The two exact zero moments halve the original ordinary interpolation window and determine the compulsory content of its source coefficients

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-two-exact-zero-moments-halve-the-original-ordinary-interpolation-window-and-determine-the-compulsory-content-of-its-source-coefficients.md)。以下保留全部证明正文。

# The two exact zero moments halve the original ordinary interpolation window and determine the compulsory content of its source coefficients

Let $p\notin S$ be an ordinary split prime on the original curve, $a\ge1$, $T=p^a$, and $n=(p-1)T$. The zero mass and first logarithmic moment of the untranslated unit-restricted measure give a rational linear combination of at most
$$
                2a+O(1+\log_p(a+1))
$$
consecutive true sixfold derivatives $K_{j(p-1)}$ which reads $P(n)K_n$ up to a known unit modulo $p^{4a}$. Here $P(x)=(x+1)\cdots(x+6)$, as in the [adjacent-column comparison](../notes/2026-12-14-one-adjacent-pair-of-short-integral-frobenius-sums-approximates-a-fixed-elliptic-period-at-infinity-and-the-genuine-central-weight-at-ordinary-primes.md). The starting label can be taken to be $\lceil4a/(p-1)\rceil$, or any larger integer. All nonconstant source coefficients in the construction have valuation at least $2a-O(1+\log_p(a+1))$. An optional constant column leaves the original numerator unchanged.

## Subtracting the exact null integrands

Write $v$ for the physical period and $\nu$ for the unit-restricted measure before the fixed integral rescaling $K_j=cD^jJ_j$. In the positive-valuation mark of $\pi$ set $Z=(Dvx)^{p-1}/\bar\pi$. This lies in $1+p\mathcal O$ for $x\in\mathbf Z_p^\times$. The [native trivial tame branch](../notes/2026-12-13-one-rational-window-converges-to-the-actual-quadratic-central-coefficient-at-every-ordinary-prime-and-has-an-explicit-real-harmonic-limit.md) vanishes at least twice at zero. Hence $\int d\nu=0$ and $\int\log\langle x\rangle\,d\nu=0$. Since $\log Z$ is a constant plus $(p-1)\log\langle x\rangle$, both $1$ and $\log Z$ integrate to zero in the actual marking.

Put $Y=Z-1$, $f=Z^T-1-T\log Z$. Its constant and linear coefficients vanish. For $2\le j\le T$,
$$
 [Y^j]f=\frac{(-1)^{j-1}T}{j}
                \left(\prod_{i=1}^{j-1}(1-T/i)-1\right),
 \qquad v_p([Y^j]f)\ge2a-v_p(j)-\lfloor\log_p(j-1)\rfloor .
$$
For $j>T$ its valuation is $a-v_p(j)$. In particular one may use $2a-2\log_p j$ as a lower bound for all $j\ge2$, including $j>T$. For every integer $r\ge1$ the coefficients of $Z^{-r}$ in $Y$ are integral, so the same lower bound holds for the coefficients of $Z^{-r}f$.

Take $L=2a+4\lceil\log_p(8a+8)\rceil+12$ and truncate $Z^{-r}f$ through degree $L$ in $Y$. Multiply back by $Z^r$ to get a polynomial $U=\sum_{j=r}^{r+L}c_jZ^j$. Binomial conversion is integral, so
$$
               v_p(c_j)\ge 2a-2\log_p L .
$$
Every omitted term of degree $k>L$, even after up to six formal derivatives, has valuation at least $k-6+2a-2\log_p k\ge4a$ on $Y\in p\mathcal O$. For the last bound the left side is increasing for $k\ge L$, and $L\le 4(8a+8)$ for the allowed $p$. Factors $Z^r$ and their derivatives are integral on that disk.

Write $\mathcal D=(p-1)Z\,d/dZ$. Applying $P(\mathcal D)$ to $f$ gives $P(n)Z^T$ plus a linear combination of $1$ and $\log Z$. We may replace $f$ by $U$ under this differential operator and integrate modulo $p^{4a}$. Its monomials acquire exactly the factors $P(j(p-1))$.

## Actual finite trace weights and denominators

Choose $r\ge\lceil(4a+2\lceil\log_p L\rceil)/(p-1)\rceil$ to drop the genuine positive-weight Euler corrections directly even if a small $a$ makes the displayed coefficient lower bound negative. Equivalently one may use $r=\lceil4a/(p-1)\rceil$ after enlarging $S$ once: for $a\ge1$ and sufficiently large $p$ one has $L<p^a$ and $2a-2\log_pL\ge0$. The same observation holds in all subsequent integral congruences. Put $B=r+L+4a$ and
$$
 m_j=c_j\left(\pi^{B-j}+\bar\pi^{B-j}\right).
$$
Each trace is an ordinary rational integer; its reduction is the unit $\bar\pi^{B-j}$. The rational $c_j$ are integral at $p$. If global integer weights are desired they may either be represented modulo $p^{4a}$, or multiplied by the prime-to-$p$ part of $\operatorname{lcm}(1,\ldots,L)$, since the only nonintegral inputs before conversion are $T/k$ with $k\le L$. In the rational normalization the result is
$$
         \sum_{j=r}^{r+L}m_j P(j(p-1))K_{j(p-1)}
                  \equiv \bar\pi^{B-T}P(n)K_n\pmod {p^{4a}}.          \tag{1}
$$
This reads the original marked moment, including its valuation below $4a$. It does not use vanishing of the third or fourth moment. The fixed zero $K_0$ permits a constant label in the numerator; the corresponding sixth derivative of a reference row can be a unit.

## Gross precision and the termwise common divisor

For a simultaneous positive lift as in the [common ordinary windows](../notes/2026-12-14-a-positive-common-integer-for-all-ordinary-central-windows-with-the-exact-half-factorial-cost-left-after-inert-division.md), the nonconstant source columns retain their $p$-content after multiplication by the earlier inert common factor $L(w)$, which is a $p$-unit. Columns not selected at $p$ have coefficient $0\bmod p^{4a}$. Thus every nonconstant termwise lifted source coefficient is divisible by
$$
                  \prod_p p^{\max(0,\lceil 2a_p-2\log_p L_p\rceil)}.    \tag{2}
$$
Here $L_p$ denotes the truncation length just defined. For example choose a fixed sufficiently large $p$ cutoff and take the largest positive $a_p$ with $(r_p+L_p)(p-1)\le W$, $r_p=\lceil4a_p/(p-1)\rceil$. Then the gross precision $\sum_p4a_p\log p$ is $(1+o(1))W\log W$, and (2) already costs at least $(1/2+o(1))W\log W$. Indeed for retained primes $2a_p=W/p+O(W/p^2+1+\log_p(W+1))$, by the formula for $L_p$ and maximality. All sufficiently large allowed split primes below a fixed small multiple of $W$ occur and none exceeds $W$. The total contribution of the errors after weighting by $\log p$ is $O(W)$ using the prime counting upper bound. Apply the split Mertens estimate. Thus removal of the compulsory termwise divisor leaves at most the previous half-factorial leading budget. This identifies the saving in genuine sample weights separately from the saving in a global primitive integer.

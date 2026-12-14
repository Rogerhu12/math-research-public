# R4023 — A pole-free beta series on the entire weight disc for the original ordinary Mellin transform and exact missing intervals at positive weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-pole-free-beta-series-on-the-entire-weight-disc-for-the-original-ordinary-mellin-transform-and-exact-missing-intervals-at-positive-weights.md)。以下保留全部证明正文。

# A pole-free beta series on the entire weight disc for the original ordinary Mellin transform and exact missing intervals at positive weights

Use $p,e=p-1$, $\theta=1-4/p$, the actual period $\Omega$ with $\log_E(P(T))=\Omega\log(1+T)$, and the complete original source $F(X)=\sum_{n\ge1}A_nX^n$ on the [first tame quotient](../notes/2026-12-14-the-first-tame-quotient-has-an-exact-three-point-euler-kernel-and-one-artin-hasse-coefficient-gives-the-native-central-digit.md). Define
$$
 B_n(d)=\frac{\displaystyle\prod_{\lfloor n/p\rfloor<j<n}(1+d/j)}
                {\displaystyle\prod_{\substack{1\le j\le n\\ p\nmid j}}(1+pd/j)},
 \qquad S_p(d)=\sum_{n\ge1}A_n B_n(d).                                \tag{1}
$$
The series is rigid analytic on the complete closed $d$-unit disc. For every $d\in\mathbf Z_p$ its exact value is
$$
 S_p(d)=\frac{p}{e}\,\Gamma_p(1+pd)
              \int_{\mathbf Z_p^\times}\langle u\rangle^{-ed}\,
                                             d\mu_G^\times(u),          \tag{2}
$$
where $\Gamma_p$ is Morita's $p$-adic gamma function in the convention $\Gamma_p(1)=-1$. In particular $S_p$ has precisely the original central order. For positive integers $k$, $B_n(-k)=0$ at every $k<n<pk$. As a result the positive native weights can be read to precision growing linearly in $pk$ using only the first $k$ actual quotient coefficients, even when $k$ is not small relative to $p$.

## Evaluation at integer weights

First take $d>0$ integral and put $m=ed$. The normalized elliptic logarithm $z=\log_E$ satisfies
$$
 z^m=\Omega^m(-p)^d X^d(1-X)^m .
$$
Let $D_\pi=\sum_{T\in E[\pi]}(T)-p(O)$. For the genuine complete tame source $\widetilde g$, an endpoint primitive in $\int_{D_\pi}z^m\,d\widetilde g$ can be computed in either coordinate. In the quotient it contributes $e$ identical endpoint values. Integrating each monomial on $0\le X\le1$ here means evaluating its polynomial primitive at the two marked points, giving the rational beta identity
$$
 \int_{D_\pi} z^m\,d\widetilde g
    =e\Omega^m(-p)^d m!\sum_{n\ge1}
                               A_n\frac{n(n+d-1)!}{(n+pd)!}.           \tag{3}
$$
The factor $\Omega^m$ in this display is essential when the differential is integrated in the physical coordinate $z$. The same factor occurs on the spectral side. Indeed $d(1+T)^u=u(1+T)^u\,dZ$, $Z=z/\Omega$. Repeated integration by parts at $T=0,\zeta-1$ gives
$$
 \int_0^{\zeta-1}Z^m\,d(1+T)^u
       =(-1)^m m!u^{-m}(\zeta^u-1).
$$
One may integrate this polynomial-exponential primitive against the bounded true measure, since $u$ stays a unit. Summation over the marks gives $-p$; complete tame symmetrization preserves $u^{-m}$. Thus (3) equals $-p\Omega^m m!\int u^{-m}d\mu_G^\times$. In particular the two factors $\Omega^m$ cancel identically. The integer-weight identity resulting from (3) is
$$
 S_p(d)=\frac{p}{e}\,\Gamma_p(1+pd)
                  \int_{\mathbf Z_p^\times}\langle u\rangle^{-ed}\,
                                           d\mu_G^\times(u).           \tag{4}
$$
To see the sign, divide the factorial ratio by $d!/(pd)!$. What remains is $\prod_{j<n}(1+d/j)/\prod_{j\le n}(1+pd/j)$. The $p$-divisible denominator factors cancel exactly with indices $j\le\lfloor n/p\rfloor$ in the numerator, giving (1). Also $(-p)^d d!/(pd)!=-1/\Gamma_p(1+pd)$ for odd $p$.

## Interpolation and the missing terms

For $|d|\le1$ all surviving denominator factors have norm one. The numerator has norm at most $p^{v_p((n-1)!)}\le p^{n/(p-1)}$. Since $v_p(A_n)\ge\theta n$, series (1) converges uniformly in the Tate algebra. The bounded measure is continuous in $d\in\mathbf Z_p$ and Morita's function is continuous and unit-valued there. Consequently (4) holds on all of $\mathbf Z_p$. Local analyticity and nonvanishing of the factor $\Gamma_p(1+pd)$ at zero preserve the entire native order (or use the limit of the quotient along $\mathbf Z_p$ to see equality of orders). No elliptic period factor remains.

For $n>k$ uncancelled numerator index $k$ is present exactly when $n<pk$. At $d=-k$ this proves the asserted missing interval. In particular
$$
 S_p(-k)=\sum_{n=1}^kA_n B_n(-k)
                      +O\!\left(p^{-(\theta-1/(p-1))pk}\right),
$$
in $p$-adic absolute value, with the integral normalization of the original measure. Here the tail starts at $pk$, where the denominator cancellation first removes the vanishing numerator. The kernel controls the complete source and retains its original degree of vanishing. The positive-weight precision by itself supplies no strict upper bound for that degree.

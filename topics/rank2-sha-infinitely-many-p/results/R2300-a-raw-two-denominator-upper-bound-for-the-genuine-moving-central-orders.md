# R2300 — A raw two-denominator upper bound for the genuine moving central orders

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-raw-two-denominator-upper-bound-for-the-genuine-moving-central-orders.md)。以下保留全部证明正文。

# A raw two-denominator upper bound for the genuine moving central orders

Let $S$ be a finite nonempty set of retained primes, $m=\max S$, $M=m^2$, $P=\prod_{p\in S}p$, and $\theta=\sum_{p\in S}\log p$. With the fixed six-divisible $H$ and the genuine positive-weight ratio $q_n$ use
$$
 D_k=\operatorname{den}(q_{H(k+1)}/q_{Hk}),\qquad
 L_j=LP^j,\qquad e'_p=(p-\chi_{-3}(p))/\gcd(p-\chi_{-3}(p),H).
$$
Take any positive $L$ divisible by all $e'_p$. At the retained primes the original angular ratio has order $d_p\ge1$, with $d_p=1$ equivalent to finiteness of the whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$. Its actual first positive weight bounds
$$
 d_p\le b_p=v_p(q_{p-\chi_{-3}(p)})\le p/2+O(p/\log p)<p-1 .
$$
Use the [adjacent denominator formula](../notes/2026-12-12-genuine-adjacent-denominators-their-exact-primewise-slopes-and-a-common-two-window-test.md) and the [disk factorization on the infinite tower](../notes/2026-12-12-short-simultaneous-directions-for-genuine-adjacent-denominators-on-an-infinite-depth-tower.md). Write $[x]_+=\max(x,0)$ and $\operatorname{part}_S(x)=\prod_{p\in S}p^{v_p x}$ for a positive rational $x$. In particular its logarithm is signed.

**Theorem.** As $\theta\to\infty$, there is one positive integer $a\le M$ for which
$$
 \sum_{p\in S}\sum_{j\ge0}
 \left[d_p-v_p\!\left(\frac{D_{aL_{j+1}}}{D_{aL_j}}\right)\right]_+
                    \log p\ \le\ (1/2+o(1))\theta .                      \tag{1}
$$
The error is uniform in $L$. The readings use raw integer valuations, including negative ones. The same direction works at every depth. More generally, simultaneous for every $j\ge0,T\ge1$,
$$
  T\sum_{p\in S}d_p\log p
    \ \le\ \log\operatorname{part}_S(D_{aL_{j+T}}/D_{aL_j})
                        +(1/2+o(1))\theta .                               \tag{2}
$$
The loss can be shared over any collection of intervals with distinct starting depths, by charging each interval's positive deficit at its starting layer.

There is also a finite quantile bound independent of the choice of a direction. For $0<\rho<1$ fixed and any $j,T$, let $Q_{\rho,j,T}$ be the $\lceil\rho M\rceil$th smallest among the $M$ real numbers
$$
      \log\operatorname{part}_S(D_{aL_{j+T}}/D_{aL_j}),\qquad 1\le a\le M .
$$
Uniformly in $j,T,L$ one has
$$
 T\sum_{p\in S}d_p\log p\le Q_{\rho,j,T}+
                             (1/(2\rho)+o_\rho(1))\theta .                 \tag{3}
$$
For example a lower median at most $(2-\delta)T\theta$ would force at least $(\delta-(1+o(1))/T)\theta$ of simple-center prime weight. The earlier upper bound on the frequency of spurious low readings used a clipped two-valued statistic. Here the quantile is taken directly on the logarithm of the smooth part of a quotient of only two true integers.

## The excess beyond the Gauss value at the correct radius

At $p$ let $g_p(X)=F_p(\exp(HL\log(u_p)X)-1)$. For all $a\ge1$,
$$
                         v_p D_{aL_j}=v_p g_p(P^j a).
$$
For $p\in S$ write $\omega=P/p$ and let $\mu_{p,k}$ denote the Gauss valuation on $v_p X\ge k$. Omitting the central zero, the Weierstrass polynomial of $g_p$ on the closed unit disk has a multiset of at most $n_p=b_p-d_p$ roots $\alpha$. An analytic unit has constant valuation there. The Gauss value is a constant plus $kd_p+\sum_\alpha\min(k,v_p\alpha)$, so
$$
                    \mu_{p,k+T}-\mu_{p,k}\ge Td_p.
$$
For $t=v_pa$ put
$$
 E_{p,j}(a)=v_pD_{aL_j}-\mu_{p,j+t}\ge0,\qquad
 \mathcal E(a)=\sum_{p\in S}\sum_{j\ge0}E_{p,j}(a)\log p .
$$
The radius is shifted even for a direction divisible by the target prime. At this radius only roots with $v_p\alpha=j+t$ can contribute to the excess. The contribution of such a root is
$$
     v_p\big((a/p^t)\omega^j-\alpha/p^{j+t}\big).
$$
This valuation is nonnegative, may be fractional over a ramified extension, and is zero unless the residues agree. Actual sampled moments are nonzero. Each fixed $a$ has finite total excess. For every interval
$$
 \left[Td_p-v_p(D_{aL_{j+T}}/D_{aL_j})\right]_+\le E_{p,j}(a).           \tag{4}
$$

## Removing the extreme approximations and counting all remaining digits

Put $s_p=\lfloor\log_p M\rfloor$. For each noncentral root of integer valuation $h\ge0$ and each $0\le t\le\min(h,s_p)$ consider $j=h-t$. Discard a candidate $1\le a\le M$ with $v_pa=t$ if this root contributes more than $s_p-t$ to its excess. At most one candidate is discarded for the given root and $t$. Indeed two such integers would have $v_p(a-a')>s_p$, whereas $p^{s_p+1}>M$. Let $\mathcal G$ be the set left by all these deletions. It satisfies
$$
 M-|\mathcal G|\le\sum_{p\in S}n_p(s_p+1)
                     \ll m^2/\log m=o(M).                                \tag{5}
$$
For this bound, $p>\sqrt m$ has $s_p\le4$ and $\sum_{p\le m}p\ll m^2/\log m$. The contribution of $p\le\sqrt m$ is $O(m\log m)$ already by elementary summation. These bounds do not involve the locations of the zeros.

On $\mathcal G$, a contribution $x$ of the given root is bounded by the sum of the indicators $1_{x>l-1}$ over $1\le l\le s_p-t$. This majorizes nonintegral valuations as well. For each $t,l$, two candidates counted by the indicator are congruent modulo $p^{t+l}$, so their number among all candidates is at most $M/p^{t+l}+1$. For each $t$ there is just one possible $j$ for this root. Thus
$$
 \frac1M\sum_{a\in\mathcal G}\sum_{j\ge0} E_{p,j}(a)
 \le n_p\left(\frac{p}{(p-1)^2}+\frac{s_p(s_p+1)}{2M}\right).            \tag{6}
$$
The first term sums $p^{-t-l}$ for $t\ge0,l\ge1$. For $p>\sqrt m$ the second term times $n_p$ is $O(1/m)$, and for $p\le\sqrt m$ it is $O(m^{-3/2}(\log m)^2)$. After weighting by $\log p$, (5), (6), and the actual $b_p$ bound give
$$
          \frac{1}{|\mathcal G|}\sum_{a\in\mathcal G}\mathcal E(a)
                                 \le (1/2+o(1))\theta .                   \tag{7}
$$
For general growing $S$ first remove finitely many small primes in estimating the leading sum, since $n_pp/(p-1)^2\le1/2+O(1/\log p)$. Equation (4) at a direction attaining the bound (7) proves (1) and (2). Of the lowest $\lceil\rho M\rceil$ readings in (3), at least $(\rho-o(1))M$ belong to $\mathcal G$. Some such candidate has $\mathcal E(a)\le(1/(2\rho)+o_\rho(1))\theta$ by (6). This proves (3) even though identifying $\mathcal G$ would require local root data.

## Several actual ratios and an exponentially smaller one-sided error

Choose $r\ge1$ fixed directions independently from $\mathcal G$. For each $p,j$,
$$
 \Pr(E_{p,j}(a)>0)\le
       \frac{M}{|\mathcal G|}\, n_p(1/p+1/M).
$$
Indeed for each root of valuation $h\ge j$ the only possible $t$ is $h-j$, and the first positive digit fixes at most one class modulo $p^{t+1}$. For different directions independence gives
$$
 \operatorname{\mathbb E}\min_{1\le i\le r}E_{p,j}(a_i)
 \le\operatorname{\mathbb E}E_{p,j}(a_1)
       \min\!\left(1,\frac{M}{|\mathcal G|}n_p(1/p+1/M)\right)^{r-1}.
$$
Using (6) at each prime gives a tuple with
$$
 \sum_{p\in S}\sum_{j\ge0}\min_i E_{p,j}(a_i)\log p
                                  \le(2^{-r}+o_r(1))\theta .              \tag{8}
$$
For positive rationals define their least common multiple by taking the maximum valuation at every prime, allowing negative valuations. Denote the least common multiple of $D_{a_iL_{j+T}}/D_{a_iL_j}$ over this tuple by $V_{j,T}$. From (4), for all $j,T$,
$$
        T\sum_{p\in S}d_p\log p
             \le \log\operatorname{part}_S(V_{j,T})+(2^{-r}+o_r(1))\theta . \tag{9}
$$
The sum of the positive local deficits over intervals with distinct starts again has the same single budget (8). Sampling from all $[1,M]^r$ instead of $\mathcal G^r$, the lower $\rho$ quantile of the logarithm in (9) obeys the same inequality with error $(2^{-r}/\rho+o_{r,\rho}(1))\theta$, by (5) and the argument for (3).

## Two-sided approximation of the unsaturated and saturated integers

There is a separate conclusion with a gcd of at most $r+3$ short directions, for fixed $r\ge0$. Write $J_{\mathcal A,j}=\gcd_{a\in\mathcal A}D_{aL_j}$. One can select $\mathcal A\subset[1,M+1]$ so that
$$
 0\le\sum_{p\in S}\sum_{j\ge0}
       \big(v_pJ_{\mathcal A,j}-\mu_{p,j}\big)\log p
                                    \le(2^{-r-1}+o_r(1))\theta .           \tag{10}
$$
Here the local minimum is at the original radius at every prime. Thus over every interval the signed log of the target part of the gcd quotient differs from the sum of the actual Gauss increments by at most the right side, with either sign.

To verify (10), work on the interval $[1,M+1]$ and delete each exceptional integer from the proof of (5), now using $s_p=\lfloor\log_p(M+1)\rfloor$. Take independent uniform $a,b$ in $[1,M]$ and use $a,b,a+1$. At each $p$ select $a$ if it is a unit, then $b$ if it is a unit, and otherwise $a+1$, which is a unit. Condition on $a,b,a+1$ all avoiding the exceptional integers. This event has probability $1-o(1)$. For clarity, the following expectations bound the numerator of this conditioning: keep a unit contribution only when its selected argument is outside the exceptional set, then drop every other deletion condition. Put $C_p=1/(p-1)+s_p/M$. For any one root, summing all depths, the $a$ option costs at most $C_p$: for a unit the only possible depth is $j=v_p\alpha$, and the digit counts are at most $M/p^l+1$. The $b$ option costs at most $C_p/p$ by independence and $\Pr(p\mid a)\le1/p$. The $a+1$ option costs at most $C_p/p$ by retaining $p\mid b$ and dropping the condition $p\mid a$ in the upper bound. Translation from $[1,M]$ to $[2,M+1]$ has the same digit counts. These estimates use the bounded digit sums on the required selected arguments. Hence the total excess of the selected units, averaged after conditioning, is at most
$$
 (1+o(1))\sum_{p\in S} n_p C_p(1+2/p)\log p\le(1/2+o(1))\theta .
$
 For $r$ additional independent uniform directions from $[1,M]$, a positive excess of the gcd at $(p,j)$ requires that each extra direction be a nonunit or fall into one of at most $n_p$ forbidden unit classes. Its conditional probability given the first three directions is at most $\min(1,(1+n_p)(1/p+1/M))^r$. Pointwise the gcd excess is bounded by the selected unit's raw excess times the indicator of this event. The per-prime estimate just proved therefore yields (10), including $r=0$.

The constant savings in (1)–(10) bound the error in replacing local orders or saturated Gauss increments by finite genuine integer readings. A uniform strict upper bound below $2T\theta$ for the relevant raw readings, with enough margin for that error, remains the separate arithmetic input needed to force infinitely many simple centers.

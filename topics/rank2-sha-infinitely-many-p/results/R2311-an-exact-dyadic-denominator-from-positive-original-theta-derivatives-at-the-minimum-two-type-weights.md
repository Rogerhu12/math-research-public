# R2311 — An exact dyadic denominator from positive original theta derivatives at the minimum two-type weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-exact-dyadic-denominator-from-positive-original-theta-derivatives-at-the-minimum-two-type-weights.md)。以下保留全部证明正文。

# An exact dyadic denominator from positive original theta derivatives at the minimum two-type weights

Let $C=s_{225}$ be the original rational degree-$90$ theta section, with additive Néron derivatives $u_k=C^{(k)}(0)$. Fix an integer $D>0$ clearing their Hurwitz denominators, as in the [two-type positive-weight comparison](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md). Take $X$ sufficiently large to exceed its fixed prime exclusions and the primes dividing $D$. Write $\chi=\chi_{-3}$. For integers $a$ in $X<a\le2X$, $(a,6)=1$, and any integer $j\ge0$ put
$$
      k_a=(a-\chi(a))a^j,\qquad
      w_a=\frac{1-\chi(a)}2\,\frac{a^j-1}{a-1},\qquad
      l_a=2j+2+w_a .
$$
All $k_a$ are positive multiples of six. Define the single positive rational number
$$
       Y_{X,j}=\sum_{\substack{X<a\le2X\\(a,6)=1}}
                        (D u_{k_a})^2
                   \left(\frac{(a-1)!}{a}\right)^{2l_a}.                  \tag{1}
$$
Every term uses just one original full derivative. The reference is used to prove its valuation at an inert prime and is absent from (1).

At a retained prime $p$, ordinary or inert, let $t_p=v_p(F_p'(0))$ for the original bounded unit-reference ratio in its principal generator; take $t_p=\infty$ when the derivative vanishes. The common two-type order theorem identifies $t_p<\infty$ with finiteness of the whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$.

**Theorem.** The full reduced denominator of (1) is a square. Write $V_{X,j}$ for its positive square root. Then, with no removal of primes from the output,
$$
       V_{X,j}=\prod_{X<p\le2X}p^{(j+1-t_p)_+},\qquad
       \frac{V_{X,j}}{V_{X,j-1}}=\prod_{\substack{X<p\le2X\\t_p\le j}}p
                               \quad(j\ge0),                             \tag{2}
$$
where $V_{X,-1}=1$. In particular the whole dyadic band has no finite usual primary group exactly when $Y_{X,j}$ is an integer for every $j\ge0$. The task of forcing infinitely many such primes is equivalent to finding unbounded $X$ with some nonintegral (1). At depth $j$ the test needs $O(X)$ derivatives of weight at most $(2X+1)(2X)^j$. The selected index at each prime is exactly the least positive principal weight of $p$-valuation at least $j$. This avoids asking one common weight to have the required depths at all primes of the band.

There is also a signed version: replace $(D u_{k_a})^2$ by $D u_{k_a}$ and the exponent $2l_a$ by $l_a$. Its full reduced denominator is $V_{X,j}$ itself. The positive version retains the squares of the physical theta values, the quantities occurring in the primitive central-value comparison.

## The inert factorial at the minimum principal weight

Set $e_p=p-\chi(p)$, $k=e_pp^j$ and $h=j+1$. The genuine ratio $q_k$ of the target and reference derivatives has the same valuation as $F_p(T)$ at an argument with $v_p T=h$. At a split prime the separated Euler multiplier is $1+O(p^k)$ and is a unit. At an inert prime this interpolation is exact. The constant term vanishes. If $t_p<h$ the linear term is the unique term of valuation $h+t_p$. If $t_p\ge h$, all terms have valuation at least $2h$. Consequently
$$
                          (2h-v_p q_k)_+=(h-t_p)_+.                      \tag{3}
$$
This includes arbitrary ties among nonlinear terms and $t_p=\infty$. The split reference has unit derivative at every positive principal weight.

For the inert reference let $e=p+1$, and make the common scalar-five coordinate dilation in the [carry-free mixed moment formula](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md); outside fixed exclusions this does not change derivative valuations. For the resulting reference $V$ with $V(0)=1$, write $b_i=[z^i]\exp(-\beta z^e/p)V(z)$ with the true local unit $\beta$. The coefficient formula on the branch of index zero gives
$$
 [z^{es}]V=(\beta/p)^s\,T(s)/s!,\qquad
 T(s)=\sum_{i\ge0}(s)_i(p/\beta)^i b_{ei},
$$
where $(s)_i$ is the falling factorial. Here $T(s)\equiv1\bmod p$ for every nonnegative integer $s$. Indeed the corrected sigma bound is $v_p(b_{ei})\ge-\lfloor ei/(5(p-1))\rfloor$. For $i\ge1$ we have $i-\lfloor ei/(5(p-1))\rfloor\ge1$ at all sufficiently large inert primes. The constant term equals one. This is the zero-index specialization of the [upper-neighbor calculation](../notes/2026-12-12-genuine-adjacent-denominators-their-exact-primewise-slopes-and-a-common-two-window-test.md).

Thus for $s=p^j$ the full reference derivative has valuation
$$
 v_p((e p^j)!)-p^j-v_p((p^j)!)=\frac{p^j-1}{p-1}.                    \tag{4}
$$
In Legendre's formula $e p^j=p^{j+1}+p^j$ has digit sum two, and $p^j$ has digit sum one. Equations (3) and (4) show at either type that the full original derivative $D u_{k_p}$ has valuation $w_p+v_p q_{k_p}$, where $w_p$ denotes $w_a$ at $a=p$. The additional inert exponent in (1) is the entire actual reference cost, including the case $j=0$.

## Complete denominator and coefficient size

At every composite $a\ge6$, $a\mid(a-1)!$. For a composite with two different factors bigger than one one may use the two proper factors in the factorial; for $a=b^2$ with $b\ge3$ use the distinct factors $b,2b$. Thus each such term of (1) is an integer. When $a=p$ is prime its term has no possible denominator prime other than $p$. At that prime its denominator exponent is exactly twice $(j+1-t_p)_+$ by (3)–(4). All other terms are integral there. A positive exponent survives unchanged in the sum. This proves (2), also for the signed form. Finally $p\nmid e_p$ implies that every positive $k$ with $e_p\mid k$ and $v_p k\ge j$ is at least $e_p p^j$, giving the asserted minimum.

The factorial in (1) can be replaced by a smaller common integer independent of all the derivative values. For example put $L_y=\operatorname{lcm}(1,\ldots,\lfloor y\rfloor)$ and
$$
                         W_X=L_X L_{\sqrt{2X}} .
$$
Use $W_X/a$ in (1) in place of $(a-1)!/a$. At a prime of the band $W_X$ is a unit. For a composite in the band each proper prime-power factor is at most $X$, while for a pure prime power $a=p^b$ with $b\ge2$ one has $p^{b-1}\le X$ and $p\le\sqrt{2X}$. Thus every composite in the band divides $W_X$. The full denominator is unchanged. The prime number theorem gives $\log W_X=(1+o(1))X$.

One can reduce this archimedean cost further while retaining an integer interval sum. Fix $2\le z\le\sqrt{2X}$, retain just $a$ with $\gcd(a,6\lfloor z\rfloor!)=1$, and replace $W_X$ by
$$
                         W_{X,z}=L_{2X/z} L_{\sqrt{2X}} .
$$
Every prime of the band is still present. For a composite $a$ with more than one prime factor, the complement of any maximal prime-power factor is greater than $z$, so that factor is at most $2X/z$. For $a=p^b$ the factor $p^{b-1}$ is at most $2X/z$ and the missing $p$ is at most $\sqrt{2X}$. Thus the previous argument applies. For instance $z=\log X$ gives $\log W_{X,z}=O(X/\log X)$. At fixed $j\ge1$, $l_a=O_j(1+X^{j-1})$, so the positive contribution of this common scalar to a summand's logarithmic height is at most $O_j((1+X^{j-1})X/\log X)$. The corresponding cost at $j=0$ is $O(X/\log X)$. This bounds the auxiliary multiplier; the size of the actual $u_{k_a}$ remains.

## The period and row factors in the preceding translation test

For clarity, before the parameter reduction leading to (1), the raw comparison in the [common translation ideal](../notes/2026-12-12-the-common-translation-ideal-of-the-genuine-bernoulli-table-and-its-exact-local-periods.md) uses the following phases. At a split principal weight the unquotiented target satisfies $u_k=\Omega^{-k}M'_p(0)k\log(1+p)+O(p^{2+2v_pk})$. The Euler unit differs from one by $O(p^k)$ and $k\ge1+v_p k$. The Teichmüller part of $\Omega^{-(p-1)}$ is the lift of $a_p$: its reduction is the ratio of the reference derivatives at $2(p-1)$ and $p-1$, by comparison with the same nonzero reference mass, and the positive Hasse recurrence gives $a_p$ with this orientation. Hence substituting $k=6dn$ into the principal part $c_p\xi_p^{k/(p-1)}/(pk)$ and multiplying by the row index $n$ gives $c_p\xi_p^{dn/m_p}/(6dp)$ when $m_p=(p-1)/6$ divides $dn$. The ratio $q_k$ cancels the common period before the two-type trace is applied. Its corresponding row scalar is $c_p^*/(Hdp)$ without a Teichmüller phase. In particular a row $d=p^j$ permits arbitrary local precision while $p^j\equiv1\bmod m_po_p$ can be imposed on a subsequence. The bound for $\operatorname{ord}_p(a_p)$ in the period theorem specializes the [existing Hasse order count](../notes/2026-12-12-the-irreducible-projective-jet-locus-its-affine-cone-and-algebraic-independence-at-polynomial-weights.md).

The exact exponent in (2) isolates the true first coefficient at every prime of the band. The polynomial index bound and the small common multiplier control the cost of isolating those primes. A nonintegrality result on unbounded bands, or equivalently a nontrivial product in the second formula of (2) on unbounded bands, is still needed.

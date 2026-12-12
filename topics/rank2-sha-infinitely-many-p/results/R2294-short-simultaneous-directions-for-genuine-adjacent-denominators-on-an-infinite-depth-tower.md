# R2294 — Short simultaneous directions for genuine adjacent denominators on an infinite depth tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-short-simultaneous-directions-for-genuine-adjacent-denominators-on-an-infinite-depth-tower.md)。以下保留全部证明正文。

# Short simultaneous directions for genuine adjacent denominators on an infinite depth tower

Fix the six-divisible $H$ and the genuine nonzero rational weights $q_{Hk}=c_{Hk}/v_{Hk}$ of the [adjacent denominator theorem](../notes/2026-12-12-genuine-adjacent-denominators-their-exact-primewise-slopes-and-a-common-two-window-test.md). Use its retained primes, excluding the fixed primes dividing $H$ or its two full moments. Put
$$
 D_k=\operatorname{den}\left(\frac{q_{H(k+1)}}{q_{Hk}}\right),\quad
 e'_p=\frac{p-\chi_{-3}(p)}{\gcd(p-\chi_{-3}(p),H)},\quad
 d_p=\operatorname{ord}_0 F_p,\quad b_p=v_p(q_{p-\chi_{-3}(p)}).
$$
Here $F_p$ is the original bounded principal angular ratio with a unit reference. At the retained primes the [two-type order theorem](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md) gives
$$
 1\le d_p\le b_p\le p/2+O(p/\log p)<p-1 .
$$
The order is one precisely when the whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is finite.

Let $S$ be any finite nonempty set of retained primes, $P=\prod_{p\in S}p$, and let $L$ be any positive multiple of all $e'_p$ for $p\in S$. Put $L_j=LP^j$ for $j\ge0$. For finitely many positive integer directions $\mathcal A$, form the true integer
$$
 J_{\mathcal A,j}=\gcd_{a\in\mathcal A}D_{aL_j}.
$$
Write $\mu_{p,j}=\min_{a\ge1}v_p D_{aL_j}$. This section's minimum and the effective upper bound on $b_p$ use actual theta weights. A hit at $(p,j)$ means that $v_p J_{\mathcal A,j}=\mu_{p,j}$.

**Theorem.** There is one integer $1\le a\le P$ hitting every $(p,j)$ for all $j\ge0$. For $m=\max S$ and fixed $r\ge2$, there is a tuple
$$
       \mathcal A=(1,a_1,\ldots,a_r),\qquad 1\le a_i\le m^2 ,
$$
for which the total weight of all missed pairs on the entire infinite tower satisfies
$$
 \sum_{p\in S}\log p\,\#\{j\ge0:(p,j)\text{ is missed}\}
 \ \le\ E_r(S):=\sum_{p\in S}
  \left[\left(\frac1p+\frac1{m^2}\right)(1+b_p-d_p)\right]^r\log p .       \tag{1}
$$
The same bound holds in expectation when the $a_i$ are chosen independently and uniformly from the indicated interval. Uniformly for growing sets with $\vartheta(S)=\sum_{p\in S}\log p\to\infty$ and fixed $r$, one has $E_r(S)\le(2^{-r}+o_r(1))\vartheta(S)$. Thus the elementary arithmetic cost in the number of directions is independent of the number of depths. Repetition within a tuple is harmless.

There is also a polynomial-size exact alternative. For every fixed $\epsilon>0$ and all sufficiently large $m$, at most $1+\lceil(1+\epsilon)\log_2 m\rceil$ directions at most $m^2$ suffice to hit every pair over $S$ and every depth simultaneously.

## The contribution of one zero

In the native additive variable set $f_p(z)=F_p(\exp(z\log u_p)-1)$ with $v_p(\log u_p)=1$. On the closed unit disk over the unramified marking take the restricted function $g(X)=f_p(HLX)$. Since $e'_p\mid L$, every lower weight in $D_{aL_j}$ is principal. Its upper neighbor has unit ratio by the adjacent denominator theorem. The separate connected Euler multiplier at an ordinary prime is a unit. Consequently for every positive $a$ and every $j$
$$
                          v_p D_{aL_j}=v_p g(P^j a).                         \tag{2}
$$
On the initial disk the reduction of $g$ divided by its Gauss content has degree at most $b_p$. Indeed $t(X)=\exp(HL\log u_p\,X)-1$, after division by $t(1)$, is integral restricted with reduction $X$: every Taylor term beyond the linear one has strictly larger valuation than $v_p(HL\log u_p)$ for the retained odd primes. Substitution into the first-face formula for $F_p$ therefore gives its same nonzero reduction polynomial. The Weierstrass polynomial of $g$ has degree at most $b_p$ and zero has multiplicity $d_p$. Over an algebraically closed complete extension write its remaining roots in the closed unit disk as $\alpha$, counted with multiplicity. There are at most $b_p-d_p$ of them. The analytic unit in the preparation has constant valuation everywhere on the closed unit disk.

Write $\omega=P/p$. On the radius $v_p X\ge j$, the Gauss valuation of $g$ equals the constant from the unit and the polynomial normalization, plus $jd_p+\sum_\alpha\min(j,v_p\alpha)$. This formula follows from multiplicativity of the Gauss norm applied to the linear factors. At the sample $X=p^j\omega^j a$ with $p\nmid a$, a factor contributes strictly more exactly when
$$
          v_p\alpha=j,\qquad \overline{\omega^j a}=\overline{\alpha/p^j}.
$$
A root can spoil one unit residue at one depth at most. Roots with nonintegral valuation and roots whose normalized residue is outside $\mathbf F_p^\times$ spoil none. Let $B_{p,j}\subset\mathbf F_p^\times$ collect the forbidden residues for $a$, and put $h_{p,j}=|B_{p,j}|$. Then
$$
                \sum_{j\ge0}h_{p,j}\le b_p-d_p.                             \tag{3}
$$
For each depth there is a permitted unit since $b_p<p-1$. At such a unit the minimum in the definition of $\mu_{p,j}$ equals the Gauss valuation. All evaluations, including at nonunits, are at least this valuation. The union of all forbidden unit residues also has size at most $b_p-d_p$, so choosing one permitted residue at each prime and applying CRT proves the first assertion. In particular $\mu_{p,j+1}-\mu_{p,j}\ge d_p$ at every depth, and equality holds for all sufficiently large $j$ at a fixed prime.

## Counting all failures with the same short tuple

At a layer with $h=h_{p,j}=0$ the direction $1$ hits. Otherwise, for a miss each of the $r$ independent directions must be divisible by $p$ or in one of $h$ specified unit classes. A class in $[1,m^2]$ has probability at most $1/p+1/m^2$. Hence the miss probability is at most $[(1+h)(1/p+1/m^2)]^r$. For positive integers $x,y$ and $r\ge2$,
$$
          (1+x)^r+(1+y)^r\le(1+x+y)^r .
$$
For $r=2$ the difference is $2xy-1>0$, and the inequality for larger $r$ follows from the monotonicity of the $\ell^r$ norms of a two-entry vector. Summing over the nonempty layers and applying (3) proves (1). The asymptotic follows by first separating finitely many small primes and using $p/m^2\le1/m$ on the remainder.

For the exact logarithmic alternative, the probability of a miss at one or more depths of a fixed prime is at most the probability that every random direction misses the all-depth unit classes. The latter is bounded by $[(1+b_p-d_p)(1/p+1/m^2)]^r$. For any chosen $\eta>0$ this base is at most $1/2+\eta$ outside a fixed finite set, for all large $m$. Choose $\eta$ so small that $m(1/2+\eta)^{(1+\epsilon)\log_2 m}\to0$. For each of the fixed smaller primes the base has limit at most $(1+b_p-d_p)/p<1$, so their total failure probability tends to zero as well. A successful tuple exists.

## An upper bound on false simple-center readings

Write
$$
      z_{p,j}(\mathcal A)=v_p(J_{\mathcal A,j+1}/J_{\mathcal A,j}),
             \qquad u_{p,j}=\mu_{p,j+1}-\mu_{p,j}.
$$
These are integers. If $z_{p,j}\le1$ and $u_{p,j}\ge2$, the shallow layer $(p,j)$ must be missed. Indeed the deep evaluation is at least $\mu_{p,j+1}$. If $u_{p,j}=1$ but $z_{p,j}\ge2$, the deep layer must be missed. Thus for every tuple the two possible directional errors can be charged individually to incident missed layers, with at most two charges to any layer. Since $u_{p,j}\ge d_p$, (1) gives for every $T\ge1$, for the same tuple,
$$
 \frac1T\sum_{j<T}\sum_{\substack{p\in S\\ z_{p,j}(\mathcal A)\le1}}\log p
 \ \le\ \sum_{\substack{p\in S\\d_p=1}}\log p+\frac{E_r(S)}{T}.             \tag{4}
$$
The expectation over all short tuples satisfies (4) as a deterministic finite average with the same right side. For the tuple in (1), or in that expectation, the absolute discrepancy between the average of the low readings on the left and the corresponding average using $u_{p,j}=1$ is at most $2E_r(S)/T$. The one-sided version (4) has the smaller error because a false low at a multiple center can only use a shallow miss.

For the single prescribed direction $1$, the number of depths where the observed slope is at most one at a multiple center is at most $b_p-d_p$, again by (3). Thus at least $b_p-1$ distinct such readings at a single retained prime certify its simple center, even with no search for directions. At a simple center all sufficiently large depths have slope exactly one. More generally for any tuple containing $1$ all sufficiently large depths at a fixed prime attain the true slope.

In particular a weighted fraction $\delta$ of low readings in the finite average over tuples and the first $T$ depths would give a lower weighted fraction $\delta-(2^{-r}+o_r(1))/T$ of finite usual primary groups on growing target sets. The required positive lower bound for those genuine low readings remains open. The error estimate controls which observed low readings can be artifacts of evaluating at a noncentral zero. It supplies no lower bound for their frequency.

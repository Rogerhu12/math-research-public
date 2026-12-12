# Almost full quotient heights even at the linear height scale

Let $E/\mathbf Q$ be non-CM, $p$ an actual sufficiently large exceptional prime, $H=h(j(E))$, $F=K\mathbf Q(E[2])$. For any fixed $1/4<u\le1/3$ take the [short-minimum family](R2119-many-even-minima-and-long-free-theta-depths-in-the-actual-negative-genus.md) with $r=2m$, $p^u<m\le2p^u$. As usual, a free label $(a,a,b)$ or $(a,b,a)$ has row $a$ and column $b$. Write
$$
                   c_v(i)=\log^+|W_i|_v^{-1}
$$
at **all** places including infinity, with standard absolute values and local degree weights $d_v$. Write $R_{a,b}=W_{(a,a,b)}/W_{(a,b,a)}$.

**Theorem (proved).** There is $\eta=\eta(u)>0$ such that, outside $O_u(p^{u-\eta})$ profiles in this family of size $p^{u+o(1)}$, the following hold simultaneously.

1. For every free $i$ and every $j$ differing from $i$ in both row and column,
$$
  \begin{aligned}
       h(W_i),\ h(W_i/W_j)&=2H+O_u(Hp^{-\eta}),\\
       \sum_v d_v\min(c_v(i),c_v(j))&\ll_u p^{1-\eta}.
  \end{aligned}                                                     \tag{1}
$$
2. At each place $v$ one can choose a single row or a single column $B_v$ of four free marks such that
$$
              \sum_v d_v\sum_{i\notin B_v} c_v(i)\ll_u p^{1-\eta}. \tag{2}
$$
3. Over rational primes $q>7$, $q\ne p$, not splitting completely in $F$, one has
$$
              \sum_q\sum_{v\mid q}d_v\sum_{a\ne b}
                              |\log |R_{a,b}|_v|\ll_u p^{1-\eta}. \tag{3}
$$

There is no extra lower bound on $H$ and no assumption on the number of true poles. The quotient in (1) deliberately uses marks differing in both indices. A swap within one cell does not meet that condition.

## 1. Power saving in the local sums

By [the incidence theorem](R2119-power-saving-in-supersingular-incidences-for-short-binary-minima.md), the number of profile-prime pairs supporting either of its two conditions is $O_u(p^{1+u-\delta})$. Outside $O_u(p^{u-\delta/2})$ profiles the number of incident primes per profile is at most $p^{1-\delta/2}$. Each has cost $O(\log p)$ by [the common valuation theorem](R2119-a-linear-common-mass-bound-for-free-marks-with-different-repeated-and-singleton-labels.md) and [the supersingular multiplicity bound](R2119-a-uniform-logarithmic-mass-bound-for-all-nonsplit-product-primes.md). This controls the supersingular contributions to (1) and (3). In (1) the finite primes outside the incidence theorem cost only $O(\log p)$: there is no ordinary contribution, the primes $3,5,7$ cost this much by the common valuation theorem, and $2,p$ by [the degree-prime estimate](R2119-linear-finite-common-mass-including-two-and-the-original-coefficient-prime.md). At infinity [the archimedean estimate](R2119-an-archimedean-common-bound-from-short-periods-and-integral-projectors.md) gives $O(p^{1-u/2}+\log p)$. This proves the common estimate of (1) with a positive saving.

For (3) there is no contribution from true poles or indecomposable special fibres, by the unit assertion and the trivial stabilizer of a free mark. At every remaining ordinary prime contributing to (3), [the exact ordinary formula](R2119-exact-ordinary-swapped-valuation-away-from-complete-splitting.md) supplies a primitively represented integer $L\le2p$ with $q\mid L/2$ and bounds each absolute valuation times $\log q$ by $16\log p$. The number of positive represented integers in this range is $O(\sqrt p)$. Indeed the form is integrally isometric to $M$, and in a reduced basis the square completion bounds the second coordinate by $O(\sqrt r)$ and the number of first coordinates per second by $O(\sqrt{p/r})$. Hence there are at most $O(\sqrt p\log p)$ such primes, sufficient for (3).

## 2. Heights without a restriction on the archimedean share

We may further discard the profiles with $\min(n,l_1,l_2)<p^{u/2}$ in the period notation. This discards at most $p^{u/2+o(1)}$ since the integral entries $X=2n+1,Y=2l_1,Z=2l_2$ satisfy $XY+XZ+YZ=2p$, and for fixed $X$ the factorization $(X+Y)(X+Z)=2p+X^2$ gives the divisor bound, with its permutations.

Write $H_\infty=\log^+|j(E)|$ and $H_{\rm fin}=H-H_\infty$. By (3)–(5) of [the pairwise height theorem](R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks.md), $h(W_i),h(W_i/W_j)\le2H+O(\log p)$, and each $W_i$ contributes at least $(2-O(1/r))H_{\rm fin}$ to its height at the poles. If $H_\infty\le p^{1-u/8}$, discarding infinity loses only $O(Hp^{-u/8})$ since $H\gg p$ by [the all-height lower bound](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md).

Otherwise let $Q$ be the elliptic nome, $L=p^{-1}\log|Q|^{-1}\gg p^{-u/8}$. By the leading coefficient and tail estimates at the end of [the horizontal height proof](R2119-uniform-small-height-of-every-horizontal-elliptic-parameter.md), the leading orbit dominates at each embedding: $\min(n,l_1,l_2)L$ dominates $1+L+1/L+\log p$. In the normalization of [the individual masses](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md) this gives
$$
          \log|W_i|\ge2H_\infty-
                 O(H_\infty/r+1+L+L^{-1}+\log p).
$$
Indeed the long quadratic cost is $O((p/r)L)$ and the elliptic coefficient loses $O(1+L+L^{-1}+\log p)$ in logarithm. This proves the lower bound for $h(W_i)$ in both cases. Finally the exact local maximum identity gives
$$
 h(W_i/W_j)=h([1:W_i:W_j])-\sum_v d_v\min(c_v(i),c_v(j)).
$$
Use $h([1:W_i:W_j])\ge h(W_i)$ and the common bound. Decrease $\eta>0$ if necessary in all assertions.

## 3. Keeping one row or column

At each place let $t_v$ be the maximum of $\min(c_v(i),c_v(j))$ over all pairs differing in both indices. Then $\sum_vd_v t_v\ll_u p^{1-\eta}$ by (1). The cells with $c_v(i)>t_v$ intersect pairwise in a row or column. If two distinct cells occur in one row, every other cell must be in this row, since the two columns differ. The same holds for two different rows in a column. A single cell or an empty set permits an arbitrary containing row or column. The discarded cost is at most $12t_v$ at each place, proving (2).

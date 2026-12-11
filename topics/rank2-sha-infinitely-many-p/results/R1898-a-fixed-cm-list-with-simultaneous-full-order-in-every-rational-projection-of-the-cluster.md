# R1898 — A fixed CM list with simultaneous full order in every rational projection of the cluster

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-fixed-cm-list-with-simultaneous-full-order-in-every-rational-projection-of-the-cluster.md)。以下保留全部证明正文。

# A fixed CM list with simultaneous full order in every rational projection of the cluster

Use either the [ordered clusters](../notes/2026-12-11-simultaneous-large-class-numbers-in-an-ordered-cluster-with-a-common-rough-divisor.md) or the [absolute twelve clusters](../notes/2026-12-11-the-integral-tensor-of-frobenius-pairs-its-full-prime-power-bound-and-an-absolute-twelve.md), with fixed length $m$ and $w=d_w n-1$ for each member. Keep $E:y^2=x^3+225$, the fixed marked parametrization $Y$ clearing the cuspidal differences and the rational value
$$
               f_w(y)=[d_w](Y(y)+\operatorname{Fr}_wY(y))
                            \in E(\mathbf F_w)[n]
$$
on the geometric supersingular set of level $N=24300$.

Fix any positive integer $J$. There exist a **fixed finite list** of characteristic-zero CM points of one order in $\mathbf Q(\sqrt{-71})$, a constant $\beta>0$ and unboundedly many of the same tuples with the following property. Choose any one place above each $w$ in the fixed ring class field. One can select the same $J$ members $y_i$ of the list for all $w$ in the tuple, so that
$$
 \boxed{\quad
 \operatorname{ord}\left(\sum_{i=1}^J c_i f_w(y_i\bmod w)\right)=n
 \quad\text{for every } w,\quad
       0<\max_i|c_i|\le n^\beta,\quad c_i\in\mathbf Z .\quad}       \tag{1}
$$
In particular every individual point and every pairwise difference generates at **all** primes of $n$ simultaneously. The list length can be $J+O_{m,\delta}(1)$, where $p\mid n$ implies $p\ge n^\delta$. Even the selected indices can be kept fixed along a subsequence if the places are chosen in advance. In the original sieve intervals the extra exclusions cost a power saving in the interval parameter.

For any fixed $j$ and $\epsilon>0$, by taking $J$ large, for each $w$ at least a fraction $1-\epsilon$ of all geometric marked sources simultaneously have the following property for **every other $q$ of the tuple**: among their $q$-neighbors there are $j$ targets satisfying (1). Thus the very same source can serve all the residual projections. In this last statement the source set is the full graph.

## 1. Many points independent under any reflection

Put $F=\mathbf Q(\sqrt{-71})$, split at $2,3,5$. All the primes $w$ under consideration are inert in $F$ for sufficiently large sieve intervals. Indeed the small-prime prescriptions in the two constructions include $( {-w}/71)=1$ once $z\ge71$, so $(-71/w)=(w/71)=-1$. In particular fixed Heegner points of conductor prime to $w$ reduce to marked supersingular points. At any chosen place the rational Frobenius is a reflection on the ring class field.

We record why $E(F^{\rm ab})_{\rm tors}$ is finite. For all sufficiently large primes the residual action over $F$ is absolutely irreducible with nonabelian image by the Cartan and interchange calculation of [the simultaneous test](../notes/2026-12-11-bounded-orders-on-simultaneous-prime-tuples-and-exact-differences-in-ring-class-fields.md). Thus none of those primes occurs. For any one remaining prime $l$, the image over the compositum with the elliptic CM field contains an open subgroup of its $l$-adic Cartan by CM reciprocity. Explicitly, principal generators congruent to one at the fixed Hecke conductor give the principal congruence subgroup at $l$, up to finite index on restriction. Commuting with an interchange gives a Cartan element $a/\bar a$ with neither geometric eigenvalue one, by choosing a nonscalar $a$ sufficiently close to one. Its difference from the identity is invertible over $\mathbf Q_l$, so the fixed subgroup on $l$-power torsion is finite. This proves the assertion.

For any desired list size $L$, choose a fixed prime $s$ greater than $2^{L+3}$, the old class number, $71$, and $\deg(Y)\cdot\#E(F^{\rm ab})_{\rm tors}$. At conductor $s^2$ the class group $G$ has $s$-part cyclic of order $s$ by the order class sequence. Choose its generator $\tau$ and a Heegner point $x$ on $X_0(N)$ with this order and fixed orientation. Put $P=Y(x)$. The $s$ points $\tau^i x$ are distinct by the CM orbit description. If $\tau$ fixed $P$ modulo torsion their images would all lie in the single torsion translate set of size at most $\#E(F^{\rm ab})_{\rm tors}$, contradicting the degree bound. In the complexified rational point space of this fixed field there is therefore a character $\chi$ of $G$ with $\chi(\tau)=\zeta$ primitive of order $s$ and nonzero $\chi$-component of $P$.

Use the list $y_i=\tau^{2^i}x$, $1\le i\le L$. For each reflection $c$ of the generalized dihedral group, $cP=-g_c P$ for some $g_c\in G$ by CM conjugation and the negative Fricke eigenvalue. Cusp clearing ensures equality, and equality modulo torsion would suffice. The projection of $(1+c)Y(y_i)$ to the chosen component, in units of the component of $P$, is
$$
                         \zeta^{2^i}-\chi(g_c)\zeta^{-2^i}.
$$
Write $\chi(g_c)=\xi\zeta^b$ with $\xi$ of order prime to $s$. The two exponent lists have an overlap only for $2^i+2^j=b\bmod s$. There is at most one unordered pair, allowing a repeated index, by the size of $s$ and uniqueness of binary expansion. Removing one index suffices to avoid all overlaps. Fewer than $s$ distinct powers of $\zeta$ are linearly independent over $\mathbf Q(\xi)$, by cyclotomic disjointness and the unique full relation. Thus for each reflection at most one deletion makes the projected points independent over $\mathbf Q$ modulo torsion. For any tuple of the $m$ reflections remove at most $m$ indices. All lists and all such choices are finite and fixed.

## 2. Simultaneous small-coefficient exclusions

Write the sieve parameter as $X$ and choose $0<\delta_0<\delta$ so small that throughout the intervals, for large $X$,
$$
                 w\ll X(\log X)^2,\qquad
                 p\mid n\ \Longrightarrow\ (w+1)/p\le X^{1-\delta_0}.
$$
Fix an integer $r$ so large that $(1-\delta_0)(1+2/r)<1$. Take $L$ larger than $J+m+m\lceil1/\delta\rceil(r-1)$, increasing it to at least $r+m$. Fix one of the finitely many independent lists after deletions at one reflection and write its points as $P_i=(1+c)Y(y_i)$. Allow coefficients bounded by $X^\gamma$ for a small $\gamma>0$.

We exclude every $w$ for which at some chosen place and some $p\mid n$ there exist $r$ linearly independent integer rows of these coefficients, each giving zero on projection to the order-$p$ part of $E(\mathbf F_w)$. The latter group is cyclic, $p\parallel w+1$, and $p\nmid d_w$ by roughness. Thus this is the same zero test as for $f_w$. For a fixed array of rows the corresponding $r$ points have reductions in a subgroup of size at most $X^{1-\delta_0}$. By the box pigeonhole principle a nontrivial integer combination with coefficients $O_r(X^{(1-\delta_0)/r})$ reduces to the identity. It is a nontorsion point in characteristic zero by row independence.

There are $O(X^{\gamma rL})$ possible arrays and $O_r(X^{1-\delta_0})$ choices of the last combination. Each point so formed has canonical height
$$
                     O(X^{2\gamma+2(1-\delta_0)/r})
$$
by the quadratic height pairing on the fixed list. The number of rational primes of good reduction where this point reduces to zero at any prime of the fixed field is at most a constant times one plus this height. Indeed use the denominator ideal of its $x$-coordinate and the bounded difference of naive and canonical heights with the usual factor two. Thus the total exclusion, already allowing all $p$ without a further factor, is
$$
           O\!\left(X^{(1-\delta_0)(1+2/r)+\gamma(rL+2)}\right).
$$
Take $\gamma$ making the exponent strictly smaller than one. The finite list of slopes, reflections and deletions costs a fixed factor, and for each slope an excluded output excludes at most one input. This preserves the sieve lower bound.

On a remaining tuple, for any $w,p$ the rational span of all the short rows giving zero has dimension at most $r-1$. Choose at most $r-1$ pivot coordinates on which this span projects injectively and remove them. Union these deletions over the $m$ primes $w$ and at most $\lceil1/\delta\rceil$ factors of $n$. Any nonzero short row supported on the surviving indices has nonzero projection everywhere. The order is exactly $n$ by squarefreeness, proving (1) with $\beta=\gamma/2$ for all large intervals. This use of pivots controls all combinations in the box, including those depending on the tuple.

## 3. Common sources

After excluding finitely many primes the fixed list has distinct reductions by separatedness. Partition the selected targets into $j$ parts of almost equal size. For any part of size $H$, the fraction of sources missing it is at most
$$
                     \frac{4q V}{(q+1)^2H}\ll_N 1/H
$$
by the graph estimate in the ordered cluster calculation, with $V$ the number of geometric marked vertices, and the fixed ratio bound understood. Sum over parts and over the other cluster members and take $J$ sufficiently large. Each covered source sees a target from each part. This proves the common-source assertion. It does not authorize restricting the complete logarithm sum to these targets.

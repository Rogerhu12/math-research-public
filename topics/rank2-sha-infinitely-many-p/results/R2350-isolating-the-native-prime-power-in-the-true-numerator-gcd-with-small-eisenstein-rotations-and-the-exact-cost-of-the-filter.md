# R2350 — Isolating the native prime power in the true numerator gcd with small Eisenstein rotations and the exact cost of the filter

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-isolating-the-native-prime-power-in-the-true-numerator-gcd-with-small-eisenstein-rotations-and-the-exact-cost-of-the-filter.md)。以下保留全部证明正文。

# Isolating the native prime power in the true numerator gcd with small Eisenstein rotations and the exact cost of the filter

Let $q_n=u_{225,n}/u_{5625,n}$ be the original physical ratio on positive six-divisible weights, in lowest terms. Use the fixed retained primes, the true numerator gcd $G(L)$, $e_t=t-\chi_{-3}(t)$, $b_t=e_t/6$ and the first native minimum $\nu_{p,1}$ of [the proper-overlap calculation](../notes/2026-12-12-a-power-saving-for-the-proper-tame-overlap-of-the-original-numerator-gcd-and-a-logarithmic-gap-before-its-saturated-exterior-primes.md). In particular
$$
 G(L)=\gcd_{a\ge1,\ q_{6La}\ {\rm defined}}|\operatorname{num}q_{6La}|_{\rm ret},
 \qquad v_tG(L)=v_tG\big(\gcd(L,b_t)t^{v_t L}\big).
$$
The last equality is a property of the actual moments on all tame branches.

Write $\mathcal O=\mathbf Z[\omega]$ for the Eisenstein integers, $\omega=(-1+\sqrt{-3})/2$. An element is primitive if its two integer coordinates are coprime. For $Y\ge2$ use all nonzero primitive elements $\mathcal A_Y$ of norm at most $Y$, and put
$$
 U_n(\alpha)=(\alpha^n-\bar\alpha^n)/\sqrt{-3}\in\mathbf Z,\qquad
 D(L)=\gcd_{\alpha\in\mathcal A_Y}|U_{6L}(\alpha)|_{\rm ret}.
$$
Zero entries impose no condition. Large $Y$ contains a nontorsion angle. For a function $J$ with positive integer values and $J(g)\mid J(L)$ for $g\mid L$, define
$$
 \mathcal P_M J=J(M)/\mathop{\rm lcm}_{g\mid M,\ g<M}J(g).
$$
The dictionary $Y$ is fixed while taking this quotient. For $B\ge1$ let $H_B(L)=\gcd(G(L),D(L)^B)$.

**Theorem.** There is an absolute constant $C$ such that one may take
$$
 Y=\exp\left(C\frac{\log P\,\log\log\log P}{\log\log P}\right).
$$
For each sign there are $\gg P/\log^2P$ primes $P<p\le2P$ of that type for which, with $M=e_p/6$, simultaneously for every integer $B\ge1$,
$$
 \mathcal P_M(D^B)=p^B,\qquad
 \mathcal P_M H_B=p^{\min(B,\nu_{p,1})}.
 \tag{1}
$$
Thus the ratio of the two integers in (1) is precisely $p^{(B-\nu_{p,1})_+}$. In particular it equals $p$ at $B=2$ exactly when the true first-layer minimum is one. Such a prime has a unit native first derivative and hence finite usual $p$-primary group by the native criterion. The rotation-only reading already contributes a factor $p$ for each unit of $B$, even when the true data are omitted. Equation (1) does not prove the existence of infinitely many first-layer units.

## Small angular generators in three different ranges

We give the count, including its dependence on the size of the dictionary. For $T$ between $P/10$ and $3P\log P$, put $j=\lfloor(\log\log P)/(8\log\log\log P)\rfloor$. Take rational split primes $s$ in the interval $[T^a,T^b]$, with
$$
 a=1/j-1/(2j^2),\qquad b=1/j-1/(3j^2).
$$
Choose one prime generator over each $s$. Form products of $j$ such generators over distinct rational primes, times a primitive element $\eta$ of norm at most $T/\prod s$. This last upper bound is between $T^{1/(3j)}$ and $T^{1/(2j)}$, so all the primes in the product are larger than the entire norm of $\eta$. All factors belong to $\mathcal A_Y$ for the stated choice of $C$. Their product $\gamma$ is primitive: no chosen rational prime occurs at both places, the cofactor is primitive and the norm ranges separate the two parts. Unique ideal factorization recovers the unordered large primes. Identifying $\gamma$ with $-\gamma$ changes the count by at most two. The resulting angles $\gamma/\bar\gamma$ are distinct over the number field, since equal angles give rational proportionality of primitive lattice vectors.

There are $\gg Z$ primitive nonzero elements of norm at most $Z$, uniformly for large $Z$, by the lattice disk count with Möbius inversion. The prime number theorem in the two fixed reduced classes modulo three with its classical error term and partial summation give $\sum_{T^a\le s\le T^b,\ s\equiv1\bmod3}1/s\gg1/j$ uniformly here. Indeed the main term is $\tfrac12\log(b/a)\asymp1/j$, while the fixed-modulus prime number theorem error at $T^a$ is smaller than any power of $1/j$. In expanding the $j$th power of this sum, terms with a repeated prime account for $o(1)$ of the mass, by the union bound over pairs and $\sum s^{-2}\le T^{-a}\sum s^{-1}$. Summing the primitive cofactor count gives at least
$$
 c T\,(c_1/j)^j/j!\ \ge\ T\,(\log P)^{-1/3}
 \tag{2}
$$
distinct angles for all sufficiently large $P$. The constants are absolute. The last inequality uses $2j\log j=(1/4+o(1))\log\log P$. Every angle in (2) is a product of dictionary angles.

For primitive representatives of norm at most $T$, the integer
$(\gamma\bar\eta-\bar\gamma\eta)/\sqrt{-3}$ has absolute value at most $2T/\sqrt3$. If the two angles agree modulo $t^a$ in the unramified norm-one torus and both elements are units, this integer is divisible by $t^a$. Thus a norm window $2T/\sqrt3<t^a$ gives an injective reduction of the angles. In each use below all chosen small factors have norm less than the residue characteristic, which ensures the products are units even when $T$ exceeds that characteristic.

* Taking $T=p/8$ shows that the subgroup generated by all dictionary angles in the norm-one group of order $e_p$ has index $O((\log P)^{1/3})$.
* Put $T=P(\log P)^{2/3}$. At every prime $t>cP\log P$ for fixed $c>0$, this window is injective modulo $t$ and contains more than $2P+1$ products. The reduced dictionary therefore generates a subgroup of order larger than $e_p$.
* The same window is injective modulo $p^2$. The norm-one group modulo $p^2$ has at most $e_p$ roots of $X^{e_p}=1$. Indeed a root reduces to the group of order $e_p$ in the residue algebra, and reduction on these roots is injective because $(p,e_p)=1$. Consequently some dictionary angle has $v_p(U_{e_p})=1$. All have valuation at least one.

## The two primitive quotients

For any retained $t$ the rotation readings also satisfy
$$
 v_tD(L)=v_tD\big(\gcd(L,b_t)t^{v_tL}\big).
 \tag{3}
$$
If some member is not a local unit, primitivity forces a split prime with exactly one component a nonunit; its reading is a unit at $t$ for every $L$. Otherwise each angle has order dividing $e_t$ on reduction. Its sixth power has order dividing $b_t$. If this order does not divide $L$ the reading is a unit. If it divides $L$, and the angle is nontorsion, the valuation depends only on the valuation at that first order and $v_t L$, by lifting the exponent in the unramified local ring at odd $t$. The zero readings from torsion angles impose no condition. Taking minima proves (3), which also holds for $\gcd(G,D^B)$ by the true numerator identity.

Take the primes supplied by the proper-overlap calculation. Their $M$ has no prime factor below $P^\delta$ for an absolute $\delta>0$. Each $t\mid M$ has $\gcd(M,b_t)t^{v_tM}<M$. Every external $t\ne p$ with $M\mid b_t$ exceeds $cP\log P$. For either function in (1), (3) and the numerator identity remove every $t$ whose displayed local divisor of $M$ is proper. At every remaining external prime, the second angular count gives a dictionary angle of order not dividing $6M$, so $D(M)$ is a unit. This removes the remaining external primes even when they divide every true numerator.

At $p$, write $I$ for the index of the subgroup generated by the dictionary in the cyclic norm-one group. The first angular count and roughness give $(I,M)=1$. The order $6M/I$ of this subgroup does not divide $6g$ for any proper divisor $g\mid M$: for any prime dividing $M/g$ its valuation in $6M/I$ is unchanged. Hence $D(g)$ is a $p$-unit at every proper divisor. The third angular count gives $v_pD(M)=1$, while $v_pG(M)=\nu_{p,1}$. This proves both identities. In particular for $B=2$ the two possible results distinguish a first-layer unit from all higher first-layer valuations. A nonunit first derivative can still be nonzero in characteristic zero.

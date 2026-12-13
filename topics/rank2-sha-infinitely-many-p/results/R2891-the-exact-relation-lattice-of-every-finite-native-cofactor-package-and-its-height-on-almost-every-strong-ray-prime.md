# R2891 — The exact relation lattice of every finite native cofactor package and its height on almost every strong ray prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-relation-lattice-of-every-finite-native-cofactor-package-and-its-height-on-almost-every-strong-ray-prime.md)。以下保留全部证明正文。

# The exact relation lattice of every finite native cofactor package and its height on almost every strong ray prime

Use the actual $Q_n,G_n$ for $E_{225}$ with $M=720$ and put $g=\mu*\mu$. Fix any finite set $\mathcal C$ of positive integers. For a vector $(b_m)_{m\in\mathcal C}$ of arbitrary integers form
$$
 \mathcal D=\{d:d\mid m\text{ for some }m\in\mathcal C,\ d\equiv1\bmod M\},
 \qquad e_d=\sum_{m\in\mathcal C,\ d\mid m}g(m/d)b_m .
$$
There is no relative primality condition among the cofactors in $\mathcal C$. Put $\beta=(2+\sqrt3)/6$. For every fixed $B>0$, outside $O_{B,\mathcal C}(X/\log^B X)$ strong primes $q$ of $[X,2X]$,
$$
 h\left(\prod_{m\in\mathcal C}G_{qm}^{b_m}\right)
               \gg_{\mathcal C} q(\log q)^{\beta-1}
                                  \sum_{d\in\mathcal D}|e_d|                 \tag{1}
$$
simultaneously for every integral vector $b$. Moreover $e_d=0$ for all $d$ makes the product exactly one for every strong $q$ coprime to all the cofactors. Thus the displayed integer equations give **all** multiplicative relations including possible torsion on this package for almost every $q$.

In particular, given any $L(X)\to\infty$, there is a function $C(X)\to\infty$ such that at relative density one of the strong primes every nonidentity product from the rows $G_{qm}$, $1\le m\le C(q)$, has height at least $q(\log q)^{\beta-1}/L(q)$. This is an existence assertion for a slowly growing range; the result does not specify its rate.

## Reduction to the supported indices

The original definition makes $Q_n=1$ when $n\not\equiv1\bmod M$. Separate the $q$-divisors in $G_{qm}$ using $g(q)=-2$. For strong $q$ coprime to the cofactors this gives the identity
$$
  \prod_{m\in\mathcal C}G_{qm}^{b_m}
    =\prod_{d\in\mathcal D} H_{d,q}^{e_d},\qquad
                    H_{d,q}=Q_{dq}^{2}/Q_d^4 .                           \tag{2}
$$
Each $H_{d,q}$ has the actual native reading $Z_q^{12a^*(d)}$ modulo the marked place by the [two local differences](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). It suffices to prove the uniform lower height for the independent variables $H_{d,q}$ in (2).

## Which multiples can share a prime band

Order the distinct elements of $\mathcal D$ increasingly. For a target $d_i$ take the fixed norm $A\in\{48,144\}$ and the old second-slot class $y$ from the [exact angular valuation construction](../notes/2026-12-12-the-exact-logarithmic-power-in-the-mean-height-of-the-original-angular-values-on-every-exterior-progression.md). Search at $P=d_iq$ for split primes $l$ with generator class $y$ and
$$
                         d_iq=Al+n,\qquad 0<n<\eta X .
$$
Choose the fixed positive $\eta$ small enough for all the large-prime shell estimates and for the bands belonging to different $d_i$ to be disjoint. For example the right endpoints $d_iq/A$ of the bands differ by at least $X/A$. All $l$ in use are of order $X$, so only a first power can occur in any of the norm shells $d_jq$. Also $Q_{d_j}$ is an $l$-unit.

If the second-slot norm on row $j$ is $hl$, only finitely many $h$ are possible, bounded in terms of $\mathcal D,A$. For every pair $(j,h)$ with $d_i h\ne A d_j$, use its own fixed inert prime $p\nmid 30 A h d_i d_j(d_i h-A d_j)$ and prescribe
$$
                       h l\equiv d_j q-p\pmod{p^2}.
$$
The prospective complementary norm then has an inert prime to exact odd exponent whenever positive. The main complementary integer $n$ remains a unit at $p$, since $hn\equiv(d_i h-A d_j)q\bmod p$. This is the [private-column sieve](../notes/2026-12-12-private-exterior-primes-of-the-full-native-multiples-and-a-height-bound-uniform-in-all-product-exponents.md) for every unaligned shell. Because $d_i$ is prime to $A$, a remaining aligned shell exists only when $d_i\mid d_j$. Writing $a=d_j/d_i$, its second-slot norm is $Aa l$ and the first-slot norm is $an$. For $j=i$ this gives exactly the old target $T_y(n)$. In particular all entries at smaller row indices are zero.

Enlarge the finite modulus for the search to ensure that $n$ is coprime to every $d_j$. At a prime dividing $d_i$, choose a unit class for $l$, giving a unit $n$ there. At any other prime dividing a $d_j$, exclude the one residue of $l$ making $n=0$ as well as zero. Such primes are outside $2,3,5$. Together with the preceding inert choices and the old marking these constraints have compatible unit lifts. Their effect on the first-slot character expansion is a restriction on its norm.

## The aligned valuations share one positive amplitude

For an aligned row and an $l$ in this construction, summing the full valuation means summing over the elements of norm $Aa$ in the second slot after removing the marked generator at $l$. Each is $s t$ up to associates, with $Ns=A$ as in the typical height theorem and $Nt=a$. Indeed $(A,a)=1$ and the ideal of norm $A$ is unique. If no such $t$ exists the aligned valuation is zero. For each of the finitely many $t$ the first-slot weight is $x\mapsto w(x,s t y)$, evaluated on norm $an$. The first slot is prime to all the old primes. Changing $t$ at the old primes changes the function but preserves its angular transformation types.

More precisely, for $s=12$ the $\sqrt{-3}$-valuation two in the second slot permits just the old $F_2$ component. For $s=4\sqrt{-3}$ the $F_2$ component is absent. These conditions are unaffected by $t$ prime to $720$. By the old angular transformation law, every first-slot character remaining after expansion has relative character $\chi/\chi^c$ equal to the same order-six $\phi$ or its inverse as on the target. Restrictions on the norm multiply characters by norm characters and preserve this assertion. Thus each aligned valuation, including the fixed factor two from (2), is a finite linear combination of $r_\chi(an)$ of these types. On $(a,n)=1$ these are $r_\chi(a)r_\chi(n)$, where the former factor is fixed. One may expand the original old weight first, and impose the extra norm slice on $n$ afterwards; this avoids imposing any new coprimality condition on $a$ in $r_\chi(a)$.

Retain the actual subset $n=br$ used in the lower-bound model of [the typical height theorem](../notes/2026-12-12-the-typical-logarithmic-height-and-simultaneously-primitive-exterior-valuations-of-the-original-angular-product.md). Here $b\le(d_iX)^{1/3}$ is squarefree, supported on split primes with $\phi(\mathfrak v)\ne-1$, and is coprime to the fixed auxiliary modulus and all $d_j$. The large prime $r$ is larger than $\sqrt{d_iX}$ and is in a compatible ray class making $T_y(br)\ne0$. For every relevant character the value $r_\chi(br)$ is
$$
                B(b)=\prod_{v\mid b}|1+\phi(\mathfrak v)|
$$
times an element of a fixed finite set. Indeed the phase at each prime of $b$ is a bounded-order root of unity, with orders dividing a common fixed integer. Products of those phases remain in the same finite group. The two-term trace at the single prime $r$ takes finitely many values. Therefore the entire row vector
$$
              B(b)^{-1}\big(v_{\mathfrak l}(H_{d_j,q})\big)_j
$$
belongs to a fixed finite set independent of $q,l$. Its entries before position $i$ vanish and its entry at $i$ is bounded away from zero.

For precision, the lower sieve and Parseval comparison may be run with the nonnegative weight $|T_y(n)|$ restricted to just this subset of integers. The model lower bound in the typical theorem only used this subset, counting each $br$ once by the unique large prime factor. The restricted function is still bounded by a fixed multiple of the divisor function, so the same second-moment error estimate applies. The small fixed upper cutoff $\eta X$ is obtained by decreasing the fixed interval for $br/X$ in that proof. The prime-index assumption there affects the lower sieve only if a prime divides both $P$ and $b$; this cannot occur here, since $(b,d_i)=1$ and $q>b$. At the fixed exterior primes all target norm slices are units. The required enlargements and their compatibility with nonzero even projection are exactly the ones verified in the private-column sieve. Thus, outside $O_{B,\mathcal D}(X/\log^B X)$ strong $q$, the available primes in the $i$th band have
$$
                       \sum_l B(b)\log l\gg_{\mathcal D}X(\log X)^{\beta-1}.
$$
This estimate uses finitely many prescribed expansions and residue slices, all with fixed moduli.

## Uniformity in the exponent vector

In each band retain one normalized vector occurring with at least a fixed fraction of the preceding total weight. The choice may depend on $q$. The resulting matrix is triangular, with nonzero diagonal, and belongs to a fixed finite set of matrices. Consequently its action has a uniform positive lower bound on the real $\ell^1$ unit sphere. The bands are disjoint. Summing the absolute valuations of the product in (2), with logarithmic prime weights and the factor $1/2$ for norm-one height, proves (1) for all $e$ at once. This argument allows divisibility chains and other overlaps among the original cofactors.

Finally apply the fixed-package theorem with $\mathcal C=\{1,\ldots,j\}$ for each $j$. Choose increasing dyadic thresholds beyond which its lower-bound constant is at least $1/\inf_{x\ge X}L(x)$ and its relative exceptional proportion on every later dyadic interval is at most $1/j$. On the consecutive threshold ranges take $C(q)=j$. The exceptional set then has relative density zero on the strong ray and any nonzero integral image vector has $\ell^1$ norm at least one. This proves the growing-range assertion. It forces any construction of small nontrivial global lifts at positive-density strong primes to use cofactors escaping this range. It does not establish nonvanishing of the native residue itself.

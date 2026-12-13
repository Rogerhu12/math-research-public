# R2823 — Independent genuine mixed angular values on every squarefree subset even with zero self readings at arbitrary study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-independent-genuine-mixed-angular-values-on-every-squarefree-subset-even-with-zero-self-readings-at-arbitrary-study-primes.md)。以下保留全部证明正文。

# Independent genuine mixed angular values on every squarefree subset even with zero self readings at arbitrary study primes

Let $K=\mathbf Q(\sqrt{-3})$ and use the full norm-one products $Q_n\in K^\times$ of [the complete global sequence](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). There is a fixed nonzero integer $D_*$ from [the primitive exterior valuation](../notes/2026-12-12-one-fixed-primitive-exterior-valuation-within-a-power-saving-distance-of-almost-every-original-prime-index.md). The following construction allows any prescribed sequence of sufficiently large study primes $t_j\nmid D_*$, including sequences of distinct primes, and any depths $h_j\ge1$.

Write $m_j=t_j^{h_j}$. For every $j$ prescribe independently an arbitrary value $H_{j,S}\in\mathbf Z/m_j$ for each nonempty subset $S\subset\{1,\ldots,j-1\}$. There are fine marked prime rows $q_j>\prod_{i<j}q_i$, strictly increasing, such that, with $n_S=\prod_{i\in S}q_i$,
$$
 \boxed{\qquad
        v_{t_j}(q_j-1)=h_j,\qquad
        \ell_{q_j}(Q_{q_j})=0,\qquad
        \ell_{q_j}(Q_{n_S})=H_{j,S}\quad
                      (\emptyset\ne S\subset\{1,\ldots,j-1\}).\qquad}      \tag{1}
$$
The CM multiplier of the original curve $E_{225}$ at row $j$ can be prescribed to be $-1\bmod m_j$ and its genuine compact pairing to be zero there. In particular all the single-letter values can be zero and all the two-letter and higher mixed values can be units at infinitely many distinct study primes, while every indicated original diagonal is zero. Here the higher values are first Fourier coefficients of **products of distinct genuine good Hecke operators** on the original angular form of that row. Formula (1) does not refer to angular forms chosen arbitrarily in the modular space.

Independently of their reductions, all $2^k-1$ global elements $Q_{n_S}$ with $\emptyset\ne S\subset\{1,\ldots,k\}$ have a triangular exterior valuation matrix with diagonal $D_*$ for every $k$. Hence their classes are independent with a split unit minor modulo every power of every prime not dividing $D_*$. Each selected row admits at least two distinct choices for its diagonal prime column, so that any one later study characteristic can be avoided.

## A valuation close to a fixed multiple of a moving index

We need the primitive exterior valuation argument at composite indices, since an independence statement just at prime indices does not give (1). Fix finitely many distinct positive integers $b$ congruent to one modulo the old modulus $720$, allowing $b=1$. For all but $O_{b,A_0}(X/\log^{A_0}X)$ fine primes $q\in[X,2X]$, for each such $b$ there are many split rational primes
$$
                  bq-O_b(X^{1-\delta})<\ell_b<bq
$$
with an oriented valuation $v_{\mathfrak l_b}(Q_{bq})=D_*$. Here $0<\delta<1/5$ is fixed, and the exceptional bound can have arbitrarily large fixed $A_0$. Constants may depend on the entire fixed list. For distinct $b$ these bands are disjoint for sufficiently large $X$. We record the details of the change of index.

The local construction in the primitive exterior valuation theorem uses a fixed active pair $(a_0,\beta_0)$ with $A=Na_0\in\{48,144\}$, $N\beta_0=721-A$. For any integer $n$ in a length-$H$ block at scale $bX$, $H\asymp_b X^{1-\delta}$, it seeks $n=\ell+A r$, where $\ell$ lies in the separated preceding length-$H$ block, has a generator congruent to $\beta_0$ at the old modulus, and $r$ is prime completely split in the old ray field. When such a representation occurs and $n\equiv1\bmod720$, $\ell>n/2$ gives $D_*=72w(a_0,\beta_0)$ as the **entire** oriented valuation. Only the second-slot norm $\ell$ contributes. The first-slot norm is $Ar$, with the same two old unit orbits counted in that theorem. Primality of $n$ is unused in this local calculation.

In the proof by the short-variable [Kane approximation](https://cseweb.ucsd.edu/~dakane/chebGold.pdf), the Parseval bound for the difference between the actual and the model convolution sums over **all** integers $n$ in the block. The model lower bound is uniform for $n\equiv1\bmod720$ as well. In fact the class of $\ell$ modulo the fixed old $A D_0$ is prescribed by $n-A$ as before and is an admissible unit class for the same local norm calculation. At a small sieving prime $v\nmid A D_0$ the condition $v\nmid (n-\ell)/A$ excludes one unit class if $v\nmid n$. If $v\mid n$ it excludes none, since $\ell$ is a large prime in the preceding block. The local density is therefore at least the one used in the prime-index proof. In the lower sieve, a modulus containing such a $v\mid n$ has empty excluded progression; all other progressions are exactly the ones with the [short interval distribution bound](https://arxiv.org/pdf/1405.5486) already used there. Omitting these local factors preserves the dimension-one upper sieve bounds and the uniform lower estimate. Thus, outside $O_{A_0}(H/\log^{A_0}X)$ exceptional integers per block, there are $\gg_b H/(\log X)^2$ witnesses. Apply this to $n=bq$, partitioning the relevant dyadic range into such blocks (enlarging the endpoints if necessary). Each exceptional integer excludes at most one $q$ for fixed $b$. Summation and the finite union prove the assertion. It may be intersected with any fixed positive-density Chebotarev condition on $q$.

## The simultaneous exterior minor and specialization

Suppose the previous rows have been chosen. Use for $b$ **every** product of a subset of the previous row primes, including the empty product. These integers are distinct and congruent to one on the old modulus. Take $q$ arbitrarily large in the successful set for this list. The new columns near $bq$ exceed all the previous indices. In the increasing order of the multipliers $b$, each such column also exceeds all preceding new indices $b'q$ with $b'<b$. An element $Q_n$ has zero valuation at every prime of norm greater than $n$, by its defining product with $0<Nb'<n$. Hence the new block extends the old matrix triangularly with the same diagonal $D_*$. Discarding any finite collection of columns in advance does not affect the construction. One may retain two distinct diagonal witnesses for every member of every block. The successive scales can be chosen large enough that all the disjointness and ordering statements hold, without an effective growth bound for $q_j$.

Now impose the prescribed readings while choosing this next $q=q_j$. Put $t=t_j$ and $m=m_j$. In the [genuine compact specialization](../notes/2026-12-12-independent-specialization-of-the-original-diagonal-and-all-high-rank-starred-exterior-directions-at-every-tame-depth.md) take the finite base containing the fixed old field, $m t$-torsion and the marked Heisenberg field at $m$. It is unramified at all the earlier exterior columns except possibly those on the fixed old support or above this $t$. The former were avoided throughout and for each row of the matrix a witness away from $t$ can be selected. At a place over each selected column all the valuations are unchanged by extension to this base. Thus the triangular unit minor shows that an $m$th power relation on the earlier $Q_{n_S}$ over this field has all exponents divisible by $m$. Kummer duality supplies the full independent group $\operatorname{Hom}((\mathbf Z/m)^{2^{j-1}-1},\mu_m)$ for their radicals over that base.

Prescribe the same true Frobenius actions as in the specialization theorem, taking compact coordinate zero, torsion scalar $-1\bmod m$ and determinant of exact depth $h_j$ at one. The allowed lift with scalar $-1+m\bmod mt$ has this determinant, and the involutory lift at depth $m$ gives compact coordinate zero. The full Kummer group just obtained translates the radical ratios arbitrarily without changing that base action. With a common marking at this row the degree-one Frobenius ratios are precisely the desired additive readings. The original self symbol vanishes by the compact formula there with zero coordinate, independently of the unknown original coefficient $c(t)$. Conversion from the starred symbol is by a unit since the scalar is $-1$ and $t$ is large; the identity $Q_q^2\equiv Z_q^{12}$ gives the assertion for the unstarred complete product. Chebotarev supplies a fixed positive-density set of marked primes at this step. Intersect it with the density-one choice for the new block of the exterior minor. This proves (1) by induction and permits arbitrarily large choices after every finite prefix.

## Projection of mixed moments that include the current row

For $S\subset\{1,\ldots,j-1\}$, put $H_{j,\emptyset}=0$. Since $n_S<q_j$, the $n_S$ coefficient of the true $F_{q_j}$ is exactly $\ell_{q_j}(Q_{n_S})$. The operators at its distinct prime factors act as ordinary good Hecke operators. Therefore their product has first coefficient $H_{j,S}$ (also for the empty product). The [multilevel branch theorem](../notes/2026-12-12-a-multilevel-branch-discriminant-and-one-bounded-hecke-array-for-the-genuine-diagonals-at-several-moving-conductors.md) can realize these products by common bounded arrays.

At a complete index that **includes** the present prime, the second-difference formula in the complete global sequence instead gives
$$
        \ell_{q_j}(Q_{q_j n_S})-2\ell_{q_j}(Q_{n_S})
                  =a^*(n_S)d_j,\qquad d_j=\ell_{q_j}(Q_{q_j}).
$$
It follows by taking the logarithm of its squared product identity and cancelling $2$, a unit at $t_j$. Likewise the actual local Frobenius operator $\Theta_j$ followed by the good operators for $S$ has first coefficient $d_j a^*(n_S)$ by the old trace and the vanishing of $a_{n_S}(W_{q_j}F_{q_j})$ for $n_S<q_j$. Thus the construction gives a complete family where every genuine self-return difference is zero and every specified nonempty exterior mixed coefficient has its independently assigned value. It does not rule out other relations at a common native prime or establish that its original derivative is nonzero for infinitely many study primes.

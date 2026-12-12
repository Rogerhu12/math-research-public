# R2413 — One rational integer moment at a split prime for the entire usual primary at arbitrary depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-rational-integer-moment-at-a-split-prime-for-the-entire-usual-primary-at-arbitrary-depth.md)。以下保留全部证明正文。

# One rational integer moment at a split prime for the entire usual primary at arbitrary depth

Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the fixed integer quaternionic eigenfunction of [the cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md), and use the full conductor-$q$ ring class group at a good split prime. Its order is $M=(q-1)/3$. Before testing any divisors of $M$ choose a cyclic generator and write $a_i$ for the actual integer values in that order. Define the rational integers
$$
                   B_j(q)=\sum_{i=0}^{M-1}\binom ij a_i.
$$
There is no field norm or choice of a prime above a study prime in this definition. The $a_i$ are bounded independently of $q$.

For an original prime $r$ put
$$
 c=c_r=2+\operatorname{corank}_{\mathbf Z_r}\Sha(E/\mathbf Q)[r^\infty],
 \qquad t=t_r=\log_r|\Sha(E/\mathbf Q)[r^\infty]/\mathrm{div}|.
$$
Thus $c$ is the usual Selmer corank. The rank two of the fixed curve is used here. Write $s$ for the residual Selmer dimension.

**Theorem.** For any finite set of sufficiently large $r$ and exponents $a=a_r\ge1$ there is a positive-density set of single primes $q$ with $r^a\mid M$ for all the chosen $r$, on which the following simultaneous assertions hold. For each $r$ put
$$
 L=a-\lfloor\log_r(2c)\rfloor,\qquad \lambda=ct+1 .
$$
Whenever $L>2c\lambda+2t$,
$$
 \begin{split}
 B_1(q)&\equiv0\pmod{r^a},\\
 v_r(B_c(q))&=t,\\
 v_r(B_i(q))&\ge L-(i-1)t \qquad(2\le i<c).
 \end{split}                                                     \tag{1}
$$
In particular at high depth the **same integer** $B_2(q)$ has valuation $t_r$ at each chosen prime with finite primary, and valuation at least $a_r-\lfloor\log_r(2c_r)\rfloor-t_r$ at every chosen prime with infinite primary. These estimates are uniform in the choice of cyclic generator. The depth threshold is stated in terms of the unknown original invariants; the construction below imposes conditions for each finite depth without assuming any of the original primary groups finite.

## An exact square comparison in the integral group algebra

Write $A$ for the push of the integral toric sum to the angular quotient $G=C_{r^a}$, and $Z$ for the projection of the actual Eisenstein–Kronecker marking in [the split ray pencil](../notes/2026-12-10-the-full-split-ray-pencil-and-the-integral-galois-lattice-of-a-single-marked-value.md) to the same quotient. Orient the maps compatibly, allowing inversion. Use the involution $\iota$ inverting group elements and fixing coefficients. For a nontrivial character $\chi$ of $G$, both ideals over $q$ ramify, and the marking gives $L_K(\bar\psi_E\chi,1)/\Omega_E$ up to the fixed normalization. For $\chi^{-1}$ conjugating ideals changes this to $L_K(\psi_E\chi,1)/\Omega_E$. The imprimitive omission of $q$ makes no change here. The old omitted primes are at the fixed CM conductor. At the trivial character the two sides below vanish by the original central zero. The unaveraged split Waldspurger formula thus gives
$$
                      A A^\iota = q\,C\, Z Z^\iota                 \tag{2}
$$
with one fixed nonzero algebraic $C$, an $r$-unit for all sufficiently large $r$. Indeed the fixed CM period squared and the base complex volume differ by a fixed algebraic factor, and only the factor $1/q$ remains in the unaveraged toric formula. Alternatively evaluate once on a nonzero character to see algebraicity. The character check proves an equality of elements by Fourier inversion over characteristic zero. Both sides belong to the integral group ring after a common local coefficient extension by integrality of the actual marking. Thus we may use (2) even in nonsaturated augmentation quotients. A translation of either marking cancels in its product with its involution.

We need the symmetry of the integer sum itself. The rational quaternion normalizer of the embedded $K$ has an element $j$ inducing conjugation. On the fixed local torus-invariant line at each old nonsplit place the normalizer acts by a sign, since its square is central and the invariant space has dimension one by local toric multiplicity one and compactness modulo center. At infinity the transfer is trivial. At good places away from $q$ the local normalizer can be taken integral up to a torus multiplier, since the spherical lattice realizes the maximal quadratic order (at a split place use the coordinate exchange). At $q$ write $n=\left(\begin{smallmatrix}1&1/q\\0&1\end{smallmatrix}\right)$ and $w$ for coordinate exchange. Then
$$
         w n=\operatorname{diag}(q,1/q)\, n
              \begin{pmatrix}-1&0\\q&1\end{pmatrix}.
$$
The last matrix is integral invertible. Moving $j$ through the toric argument by left rational invariance therefore sends every label to its inverse times one fixed class, multiplying the function by the product of the old signs. This gives $A^\iota=\epsilon[g]A$ with $g\in G$ and a sign $\epsilon$ independent of $q$ and $r$. The sign is positive: specialize once at a short regular auxiliary with even valuation below $r-1$ in the cardinality formula. Reduction of the first nonzero term under inversion multiplies it by $(-1)^w=1$, while translation has constant coefficient one. This forces $\epsilon=1$. In particular $A(1)=0$ and $B_1(q)=0\bmod r^a$ by comparison of linear coefficients. Conversely (2) now gives $A^2$ as a group-unit translate of $q C Z Z^\iota$.

## The integral marked determinant at the chosen primes

We specify the primes needed from [the marked moment calculation](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md). For each $r$ require residual Frobenius $-1$ on $E[r]$, the old and study places split in the auxiliary angular field of order $r^a$, and the first angular obstruction invertible on both the entire residual Selmer space and the reduction of the free compact Selmer space. The latter subspace has dimension $c$: the free Tate module of the discrete group reduces injectively onto the socle of its divisible part. Both $s$ and $c$ are even by parity and the alternating pairing on the reduced finite quotient. Choose a basis adapted to this subspace, and prescribe consecutive nonsingular two-by-two alternating blocks.

These conditions can be imposed simultaneously. In the [joint Frobenius argument](../notes/2026-12-12-the-joint-prime-distribution-of-the-actual-minimal-toric-orders-on-one-auxiliary-conductor.md) use roots of unity and radicals through the full depths $r^a$, also taking the required old generators for all the other study primes. The simultaneous residual scalar $-1$ with cyclotomic action one lifts to an order-two element over that subgroup in the composite with the radicals: the radical kernel has odd order. It fixes each radical since its ratio on that radical belongs to the fixed odd-order roots of unity. One may take the base element in the full prime-power division fields as the scalar $-1$, by CM open image outside a fixed set. The evaluations of residual Selmer cocycles still surject after adjoining the radicals, by the same opposite scalar actions on evaluations and Kummer quotients. Correcting these evaluations and using commutators prescribes the alternating matrices simultaneously while preserving the splitting. The local computation of the first obstruction at order $r$ uses the reductions of the angular characters. The full unit ratio logarithm at depth $a$ reduces to a generator at depth one. Chebotarev proves positive density.

For clarity, only the angular quotient of the marked determinant calculation is needed. With these splitting conditions the cofactor argument of that calculation applies on this quotient: at the study primes the finite and singular rows are base changes by splitting, the two added places have no residual invariants, and all old conditions are unchanged. Thus $Z$ equals an integral multiplier times the determinant of the ordinary compact Selmer matrix, up to group-ring units or inversion. The determinant's augmentation has $c$ zero Smith slots and remaining nonunit lengths totaling $t$. Its residual first block on the kernel and dual kernel is invertible by the prescribed angular form, including after restriction to the two compact reductions. Indeed over $K$ the two signs are identified by $J$ and the angular form pairs the signs by the same alternating matrix, as in the split pencil. Over a split coefficient prime the two components give transposes. The full two-direction nonsingularity imposed in the marked calculation served to work in every slope at once.

Here one may check the unit multiplier directly. At an order-$r$ character the determinant has valuation $s$: after eliminating the unit block, the remaining $s$ by $s$ constant matrix is divisible by $r$ and its first-order specialization modulo the square of $1-\zeta_r$ is invertible after dividing by $1-\zeta_r$. This works for both inverse characters. By [the prime converse](../notes/2026-12-12-a-rank-zero-converse-produces-single-prime-toric-periods-of-exact-selmer-order-without-a-prior-successful-direction.md), the two toric valuations are $s$. Applying (2) forces the integral multiplier to be a unit at both specializations, hence in the local group algebra. Consequently in the truncated coordinate $T=[1]-1$ modulo $(r^L,T^{2c+1})$, the marked determinant satisfies
$$
     [T^i]Z=0\ (i<c),\qquad v_r([T^c]Z)=t                         \tag{3}
$$
under the stated depth bound. This is the constant Smith and linear free-block computation of the marked moment calculation. The truncation is legitimate because $v_r\binom{r^a}{i}\ge a-\lfloor\log_r(2c)\rfloor$ through that degree. It also means that the coefficients of $A$ are the actual full-group integers $B_i(q)$ modulo $r^L$. Changing the generator acts by a unit linear coefficient and preserves the determinant calculation.

## Recovering the unsquared integer moments

By (2), symmetry and (3), the square of the actual integral polynomial $A(T)=\sum_i B_i(q)T^i$ has all coefficients below $2c$ divisible by $r^L$, and coefficient $2c$ of valuation $2t$. We give the precision argument since a square congruence alone at degree four can lose half the depth.

Assign weight $\lambda=ct+1$ to $T$ and let $b$ be the minimum of $v_r(B_i)+i\lambda$. It is at most $t+c\lambda$ by the coefficient at $2c$. If the smallest minimizing index were $i<c$, the coefficient at $2i$ of the square would have valuation exactly $2v_r(B_i)$ by uniqueness at the first minimum. This contradicts $L>2t+2c\lambda$. An index above $c$ cannot minimize since $\lambda>t$. Thus $B_c$ has valuation at most $t$, and all lower coefficients have valuation at least $ct+1$. In particular the cross terms with a lower coefficient at $2c$ vanish to order strictly above $2t$ because $c\ge2$. Hence $v_r(B_c)=t$.

Write $A=R+T^c H$ with $\deg R<c$ and $v_r(H(0))=t$. Put $v$ equal to the minimum coefficient valuation of $R$, allowing infinity. The terms of $A^2$ in degrees $c$ through $2c-1$ give
$$
               2 H R=0\bmod (T^c,r^{\min(L,2v)}).
$$
Inversion of $H$ modulo $T^c$ costs at most $ct$ in valuation by the geometric expansion about its constant term. Therefore $v\ge\min(L,2v)-ct$. Since $v>ct$, we have $2v\ge L$. Now $H R=0\bmod(T^c,r^L)$, and the terms of degrees zero and one in $R$ vanish modulo $r^L$. Inverting just through degree $i-2$ costs at most $(i-1)t$. This proves (1). The fixed integer moment at a common conductor now detects the entire primary at variable precision, but an upper bound ruling out high divisibility for infinitely many different original primes remains open.

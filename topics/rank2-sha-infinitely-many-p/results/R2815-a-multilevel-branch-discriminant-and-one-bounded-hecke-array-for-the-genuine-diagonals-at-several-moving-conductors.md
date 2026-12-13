# R2815 — A multilevel branch discriminant and one bounded Hecke array for the genuine diagonals at several moving conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-multilevel-branch-discriminant-and-one-bounded-hecke-array-for-the-genuine-diagonals-at-several-moving-conductors.md)。以下保留全部证明正文。

# A multilevel branch discriminant and one bounded Hecke array for the genuine diagonals at several moving conductors

Fix the old level $N$ and distinct sufficiently large fine primes $q_1,\ldots,q_k$. Write $Q=\prod_iq_i$, and work in weight two on $\Gamma_1(N)\cap\Gamma_0(Q)$. For a coefficient prime $t$ away from $2NQ\prod_i(q_i+1)$ let $\Lambda_Q$ be the $\mathbf Z_t$ good Hecke order enlarged by the old diamonds. As in the [one-prime discriminant theorem](../notes/2026-12-12-a-discriminant-of-the-tame-degeneracy-branches-removes-all-long-shells-from-the-original-self-reading.md), take $N'$ to be a fixed old multiple sufficient to deplete the primes dividing $N$ from all primitive constituents, and put $I=[\mathrm{SL}_2(\mathbf Z):\Gamma_1(N')]$. The full order $\Lambda_Q$ is spanned as a $\mathbf Z_t$-module by the pure $T_n$ with
$$
       (n,NQ)=1,\qquad
       n\le B_Q=\left\lceil\frac I6
                      \prod_{i=1}^k\frac{q_i(q_i+1)}{q_i-1}\right\rceil. \tag{1}
$$
We take sufficiently large $t$ for the integral old-level setup. In particular the bound is $O_N(Q)$ for two or three moving primes, with none of the tested indices divisible by any of them.

Let $D_i=(q_i+1)^2-a_i^2$, $a_i=a_{q_i}(E_{2025})$. Let $F_i$ be the genuine angular form at $q_i$, embedded by the identity old degeneracy at every other $q_j$. Let $L$ be any product of retained prime powers dividing $\gcd_i(q_i-1)$, and $d_i=\ell_{q_i}(Q_{q_i})$ its true reading at each such primary precision. There is **one** integer array $z_n$ on (1), with $|z_n|\le L/2$, giving on every row $i$ simultaneously
$$
       \left(\sum_n z_n T_n\right)F_i
            = C\left(\prod_{j\ne i}D_j\right)d_i
                    \big((q_i+1)q_i V_{q_i}f^*-a_i f^*\big) .             \tag{2}
$$
This is an equality of entire forms at every indicated primary precision. The nonzero integer $C$ is fixed by the old level. In particular a calibrated family with $a_i\equiv-1\bmod L$ has all scalar factors at the first coefficient equal to the same $C3^{k-1}$ modulo $L$. The array gives all original readings there using the same linear combination of actual off-level shells. On general rows the factors in (2) are retained.

## Simultaneous removal of all ramified indices

For each $i$, define $\Theta_i$ by the usual Frobenius trace on every primitive packet at $q_i$: it acts by $a_{q_i}(f)$ if old there and $(q_i+1)b_i(f)$ if new there, $b_i=\pm1$. On every degeneracy use the same scalar. These operators belong to $\Lambda_Q$ by Chebotarev approximation in the $t$-adic constituent representations, since $t\nmid Q$. All old characters take value one at the $q_i$, and the local new representations are unramified twists of Steinberg.

First the pure $T_n$ at all indices coprime to $NQ$ span $\Lambda_Q$. For the dual lattice argument, deplete each normalized primitive representative at all primes of $NQ$ by its Euler polynomial in $V_v$, at a common level $\Gamma_1(N')\cap\Gamma_0(Q^2)$. A functional integral on all pure good operators gives an integral expansion of their corresponding linear combination. At $t$ this form and its old diamond translates are integral by good reduction and the $q$-expansion principle. Hence the functional is integral also on all $\langle d\rangle T_n$, which span the enlarged order by the Hecke relations. The characteristic-zero statement on rational rank follows by uniqueness of the Fourier expansion. This is the same lattice argument as for one prime.

If (1) failed, choose an integral functional $\lambda$ nonzero modulo $t$ on $\Lambda_Q$ but zero modulo $t$ on all the displayed operators. Hence some $\lambda(T_m)$ with $(m,NQ)=1$ is a unit. Now use only the old-prime depletions, followed for each $i$ at which the primitive $f$ is old by the further factor
$$
                  1-\frac{q_i a_{q_i}(f)}{q_i+1} V_{q_i}.
$$
There is no such modification at an index where the primitive form is already new. The resulting common level is $\Gamma_1(N')\cap\Gamma_0(Q)$. Let $G$ be the linear combination specified by $\lambda$ on the embedded packets. At an index $n=s\prod_iq_i^{j_i}$, $(s,NQ)=1$, its coefficient is
$$
             \lambda\left(T_s\prod_i R_{i,j_i}(\Theta_i)\right),
$$
where $R_{i,j}$ is the one-prime Euler polynomial of the one-prime theorem with parameter $q_i$. Explicitly $R_{i,j}=H_j-q_i XH_{j-1}/(q_i+1)$ with $H_{-1}=0,H_0=1,H_j=XH_{j-1}-q_iH_{j-2}$. This works by multiplicativity across different level primes, including on packets new at several of them. All coefficients are integral, and those with an old prime divisor are zero. All coefficients through $B_Q$ at indices prime to $Q$ vanish in the residue field. A coefficient at $m$ coprime to $Q$ remains a unit.

## Alternating differences on the projective-line branches

Use $x=\exp(2\pi iz)$. The translates of $G|W_Q$ to the fixed old group are indexed by $\prod_i\mathbf P^1(\mathbf F_{q_i})$. The old group acts coordinatewise by its projective actions, with translation acting by a cycle of length $q_i$ on the finite labels and fixing the infinite label in each coordinate. On an all-finite label, writing $u\bmod Q$ for the corresponding Chinese remainder class, the translate is
$$
                         Q^{-1}G((z+u)/Q).
$$
Indeed take $QA-(N')^2C'=1$ and the matrix with rows $(QA,N')$ and $(QN'C',Q)$. This is a Fricke matrix with old residue $\operatorname{diag}(1,Q)$. Take representatives $u\equiv0\bmod N'$. For an all-finite label choose an old matrix congruent to the identity modulo $N'$ and with bottom row $(1,u)$ at every $q_i$. As in the one-prime proof, left multiplication by the Fricke matrix followed by the inverse of the matrix with rows $(1,u),(0,Q)$ gives an integral matrix in the level subgroup. The general labels are the projective bottom rows, independently at every prime by the Chinese remainder theorem. A branch with infinite $i$-coordinate has width dividing $Q/q_i$ at infinity: translation by $Q/q_i$ fixes its label in every coordinate. Therefore its expansion cannot contain $x^{m/Q}$ when $(m,Q)=1$. These expansions are integral over a finite extension at $t$ by the good-reduction integral slash action on full level, since $t\nmid N'Q$.

In each coordinate choose an ordered pair of distinct projective labels. For the resulting product of pairs take the alternating sum $A$ of the $2^k$ translates indexed by its vertices, with the usual product of coordinate signs. Form the product of these $A$ over **all** the ordered pairs in all coordinates, of total cardinality
$$
                         H=\prod_i q_i(q_i+1).
$$
The old group permutes the ordered tuples, preserving their vertex conventions. The product is thus an integral-at-$t$ holomorphic modular form on the fixed old group of weight $2H$.

Every factor is nonzero modulo the residue prime. At exponent $m/Q$, where $a_m(G)$ is a unit, only all-finite vertices contribute. In a coordinate with one infinite label this leaves just the root of unity from the other label, up to sign. In a coordinate with two finite labels the multiplier is a difference of two distinct $q_i$th roots of unity. More precisely the additive character on the CRT class factors across $i$, with the frequency $m$ multiplied by the inverse of $Q/q_i$ in $\mathbf F_{q_i}$. All these frequencies are nonzero and the residue characteristic is prime to $Q$. Multiplying the local factors and $a_m(G)/Q$ gives a nonzero coefficient. The full product is nonzero as a series in the residue field.

For an ordered tuple with both labels finite at each coordinate the same factorization at **any** frequency $n$ makes the alternating coefficient vanish whenever $(n,Q)>1$. The remaining coefficients vanish through $B_Q$ by assumption. Its order in $x$ is therefore at least $(B_Q+1)/Q$. There are $\prod_iq_i(q_i-1)$ such tuples. All other factors have nonnegative order. Consequently the reduction of the product has order at least
$$
             (B_Q+1)\prod_i(q_i-1)>\frac{2HI}{12}.
$$
This contradicts [Sturm's theorem](https://doi.org/10.1007/BFb0072985) in the full weight on the fixed old group. The argument proves the integral spanning statement, not only separation of residual eigenpackets.

## The common projector and mixed Frobenius tests

Let $P$ be the fixed polynomial acting on the old level by $C$ times the idempotent for all the old $K$-CM packets, as in [the integral trace theorem](../notes/2026-12-12-one-integral-good-hecke-correspondence-for-the-native-frobenius-trace-and-a-quadratically-bounded-shell-formula-without-denominators.md). At each retained study prime the single operator
$$
                P\prod_i\big((q_i+1)^2-\Theta_i^2\big)                   \tag{3}
$$
vanishes on every packet new at even one of the $q_i$. On packets old at all of them it is $C\prod_iD_i$ times the old $K$-CM idempotent. Restrict to the subspace of the embedded row $i$. All its packets new at $q_i$ are killed, and on its fully old $K$-CM spectrum all factors for $j\ne i$ act by $D_j$. The [single-row integral trace formula](../notes/2026-12-12-the-exact-integral-hecke-denominator-of-the-original-cm-projector-at-every-large-divisor-of-the-tame-level-minus-one.md) then gives exactly the right side of (2), without dividing by any $D_i$. Apply (1) to (3) and center the coefficients modulo $L$ by CRT. The array so obtained is independent of the row. The equations concern genuine degree-one carriers of the original forms, with the other conductor variables introduced by old degeneracy.

The same pool represents each mixed operator $\Theta_i\Theta_j$ for $i\ne j$, with a common array on every row. At the first coefficient on $F_l$ for $l\notin\{i,j\}$, that operator gives $a_{q_iq_j}(F_l)$ by the two good Hecke actions. On $F_i$ its value is
$$
              d_i a_{q_j}(f^*)-(q_i+1)a_{q_j}(W_{q_i}F_i).
$$
This follows from $\Theta_i F_i=d_i f^*-(q_i+1)W_{q_i}F_i$ and the good action of $\Theta_j$ there. For $q_j<q_i$ the second term is zero by the Fricke support. Exchanging $i,j$ gives the value on $F_j$. These evaluations specify exactly which mixed first coefficient returns to a single original diagonal and which still contains the Fricke correction. Different rows have different angular forms, so the common array alone imposes no equality between their diagonal values or their orders.

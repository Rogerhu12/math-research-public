# R2739 — One nonreal cubic auxiliary turns the original self-pairings into fully ramified quadratic angular moments

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-nonreal-cubic-auxiliary-turns-the-original-self-pairings-into-fully-ramified-quadratic-angular-moments.md)。以下保留全部证明正文。

# One nonreal cubic auxiliary turns the original self-pairings into fully ramified quadratic angular moments

Let $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$. Use the finite complex table $R_N(j)$ on the invertible slopes of a squarefree product of split primes, with its original CM marking and conventions from [the squarefree shell projection](../notes/2026-12-11-the-exact-projection-of-the-integer-table-at-every-squarefree-shell-and-eighty-nine-in-every-progression.md). Choose a single positive integer $D$ clearing the denominators of all values of this finite table and a multiple of its previous clearing factor. Put
$$
 E_N(j)=D\operatorname{Tr}_{K/\mathbf Q} R_N(j),\qquad
 O_N(j)=D\operatorname{Tr}_{K/\mathbf Q}(\lambda R_N(j)),\qquad
 Z_N=\prod_j j^{O_N(j)} .
$$
This last convention raises the [original product](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md) to a fixed power. Exclude the primes dividing the power and the fixed old data.

Let $t>3$ be a sufficiently large study prime, $h\ge1$, $m=t^h$, and $R=\mathbf Z/m$. Fix distinct good split primes $q_i$ with $m\mid q_i-1$ and use marked additive indices $\ell_i:\mathbf F_{q_i}^\times\to R$. Write $N=\prod_iq_i$, $L_v=a_v(B)-\delta_v-\bar\delta_v$, where $B=E_{2025}$ and $\delta_v$ is the oriented old cubic multiplier. Define
$$
       d_i=\Big(\prod_{k\ne i}L_{q_k}\Big)\ell_i(Z_{q_i}).
                                                               \tag{1}
$$
For any $(u_i)\in R^d$ one may choose a positive-density set of split primes $s\nmid N$ with $m\mid s-1$, $\delta_s\ne1$, $\psi_A(\mathfrak s)=1\bmod m$ for $A=E_{225}$, and the following property. Regard $E_{sN}$ as an integral group-ring element on all angular quotients of order $m$, summing equal labels. Forget its $s$ coordinate. With $T_i$ the retained generators minus one and $I=(T_i)$, its quadratic term is exactly
$$
   \boxed{\quad
     \operatorname{pr}_N E_{sN}\equiv
      \frac{\delta_s-\bar\delta_s}{\lambda}
          \Big(\sum_i u_iT_i\Big)\Big(\sum_i d_iT_i\Big)
                                           \pmod{m,I^3} .\quad}    \tag{2}
$$
The first factor can be specified even after prescribing, for the high-rank rows below, the values of all their global starred representatives at the same $s$. The second factor reads each row at its own prime. Six fully ramified quadratic moments on three primes read a single specified entry of (1).

## Choice of the auxiliary and the quadratic identity

Let $\rho_s$ denote the translation on the retained rows in formula (6) of the squarefree shell projection. Prescribe $\ell_i(\rho_s)=u_i$ for each $i$. Indeed this translation comes from the rational torus element $\pi_s/\bar\pi_s$; on the split label at $q_i$ it acts by one component or its inverse according to the fixed polarization. Either residue map from $(\mathcal O_K/q_i)^\times$ onto $\mathbf F_{q_i}^\times$ is surjective since it is the ratio of the two independent split components. The old unit ambiguity has order dividing six. Choose an old ray class giving a chosen nontrivial $\delta_s$. For a primary generator the multiplier $\psi_A(\mathfrak s)$ is this generator times a sixth root determined by its old ray. Thus one can prescribe $\psi_A(\mathfrak s)\equiv1\bmod m$ as well. The Chinese remainder theorem, followed by the prime ideal theorem in the resulting ray class of $K$, gives a positive-density set of marked degree-one primes. Its underlying rational primes have positive density with the existential marking. Their norms satisfy $s\equiv1\bmod m$. Since $\alpha_{B,s}=\delta_s\alpha_{A,s}$, these conditions give $L_s=0\bmod m$.

Write $\mathcal R_N=\sum R_N(j)[j]$ with each symbol mapped to the product of the marked cyclic quotients. Formula (6) of the squarefree shell projection gives
$$
 \operatorname{pr}_N\mathcal R_{sN}
       =\big(a_s(B)-\bar\delta_s[\rho_s]-\delta_s[\rho_s]^{-1}\big)
                                                           \mathcal R_N .
                                                               \tag{3}
$$
In this formula one can first work over $K$ and then reduce the integral table $D\mathcal R$ at $m$. Its augmentation is zero on every nonempty support. The factor in (3) has zero constant modulo $m$ and linear term $(\delta_s-\bar\delta_s)\sum_i u_i T_i$. For a fixed $i$, forget all other primes of $N$ in succession. The constants of their factors are $L_{q_k}$; the augmentation of the nonempty retained table is always zero. Hence the coefficient of $T_i$ in $D\operatorname{Tr}(\lambda\mathcal R_N)$ is exactly (1). Taking $D\operatorname{Tr}$ of (3) gives (2), since $(\delta_s-\bar\delta_s)/\lambda$ is $1$ or $-1$. All coefficient extractions are defined modulo $m$: the linear and quadratic coefficients of $(1+T)^m-1$ are divisible by $m$ since $t$ is odd.

## Full conductor and the self-pairing

For a direction $v=(v_0,v_1,\ldots,v_d)\in R^{d+1}$, including the new coordinate at $s$, form the genuine integral moment modulo $m$
$$
 {\cal H}(v)=\frac12\sum_j E_{sN}(j)
              \left(v_0\ell_s(j_s)+\sum_i v_i\ell_i(j_i)\right)^2 .
                                                               \tag{4}
$$
All entries of $v$ being units means that its associated order-$m$ character is primitive at every prime of $sN$. The moment is computed on the actual pushforward of the table to that cyclic direction. It is a polynomial of degree at most two in $v_0$. Because the linear term of $\operatorname{pr}_N E_{sN}$ is zero, the substitution $T_i=(1+T)^{v_i}-1$ in (2) shows that
$$
 {\cal H}(0,v')=\frac{\delta_s-\bar\delta_s}{\lambda}
                         \Big(\sum u_iv_i\Big)\Big(\sum d_iv_i\Big).
                                                               \tag{5}
$$
Indeed the binomial coefficient in degree two is half the square minus half the first moment, whose sum vanishes here. For any fixed $v'$ we have
$$
              {\cal H}(0,v')=3{\cal H}(1,v')-3{\cal H}(2,v')
                                             +{\cal H}(3,v').      \tag{6}
$$
In particular take $N=q_1q_2$, $u=(0,1)$. Subtract (6) for $v'=(1,-1)$ from (6) for $v'=(1,1)$. The difference is
$$
        2\,\frac{\delta_s-\bar\delta_s}{\lambda}\,
                           L_{q_2}\ell_1(Z_{q_1}) .                \tag{7}
$$
All six moments have full conductor. If $L_{q_2}$ is a unit, (7) recovers the full original self-pairing at $q_1$ modulo $m$. If the star exponent at $q_1$ is a unit too, it recovers the self-pairing for the original starred product after the known rescaling.

For $h=1$ one can use actual values at the six primitive characters. Put $\varpi=\zeta_t-1$ and $P(v)=\sum_j E_{sN}(j)\zeta_t^{v\cdot\ell(j)}$. Direct expansion gives
$$
 \frac{P(v)+P(-v)}{2\varpi^2}\equiv{\cal H}(v)\pmod\varpi ,
$$
since the mass is zero and the average of the two expansions has quadratic coefficient $(v\cdot\ell(j))^2/2$. Thus at depth one the six real parts of primitive periods suffice in (7). At general depth (4) uses the integral cyclic table, retaining every digit modulo $m$.

## Prescribing exterior values at this same auxiliary

For the moving primes and the starred independent rows of [the exterior rank theorem](../notes/2026-12-12-near-linear-exterior-kummer-rank-on-the-original-star-eligible-prime-rows-for-almost-all-moving-study-primes.md) take $h=1$. At this same $s$ one can prescribe, independently of $(u_i)$, all $\ell_s(U_{q_i})$ for $U_{q_i}=W_{q_i}^{a_{q_i}(A)-2}$. The rows can be used together or in any subcollection inside (2).

Indeed the ray field used to prescribe the old multiplier, the torsion scalar and the $q_i$-components is unramified at every oriented prime column of the exterior unit minor. By construction the column primes have different norm residues modulo $720$ from all the strong row primes, and they exceed the old primes and differ from $t$. Include $\mu_t$ in this abelian ray field if necessary. Over this field the same exterior valuations give a minor invertible modulo $t$. Kummer duality therefore gives the full fiber of independent radical ratios, just as in [the simultaneous specialization](../notes/2026-12-12-independent-specialization-of-the-original-diagonal-and-all-high-rank-starred-exterior-directions-at-every-tame-depth.md). Our chosen ray action fixes $K$ and $\mu_t$; it fixes the latter because its degree-one prime norm is one modulo $t$. Every lift fixes all radicands. Multiplying a lift by the relative Kummer group gives arbitrary ratios without changing the ray action. Chebotarev realizes them as the indicated logarithms at the same marking, after choosing the common index there.

In particular one may set the vector of these exterior logarithms equal to $(u_i)$. Equation (2) then multiplies that vector by the actual linear form of self-pairings. It identifies a precise portion of a three-prime table whose nonvanishing would give a nonzero self-pairing. Arbitrarily many independent exterior logarithms can still coexist with the zero quadratic on the right if all the self-pairings vanish.

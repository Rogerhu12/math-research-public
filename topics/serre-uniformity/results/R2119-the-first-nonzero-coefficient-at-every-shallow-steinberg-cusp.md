# The first nonzero coefficient at nonresonant inert cusps and the joint-sign cost at arbitrary shallow poles

**Status.** Proved for the actual finite systems of the normalized curve and its indicated quadratic twists. All bounds are curve dependent.

Use [the signed Steinberg component theorem](R2119-steinberg-branches-and-the-squarefree-shallow-pole-product-window.md), [the joint-sign cusp estimate](R2119-summing-all-joint-sign-fibres-at-the-steinberg-cusps.md), and [the resonant-cusp calculation](R2119-resonant-inert-shallow-poles-in-the-genuine-first-exit-window.md). The following two assertions are independent of any assertion about the tangent space of arbitrary projective ray maps.

## A piecewise bound for the actual genuine first-exit index

Use $p,h,P,N,T,K,e_0$ from the resonant-cusp theorem. Take $D$ to consist of any split shallow poles. Choose disjoint sets $R,J$ of inert shallow poles with $v_p(q+1)>h$ on $R$ and $v_p(q+1)=h$ on $J$. Write $L=N\prod_{q\in D}q\prod_{q\in T\setminus D}q^2$ and $I=[{\rm SL}_2(\mathbf Z):\Gamma_0(L)]$. Let $s$ be the least index where the two actual finite systems of $E_0,E_0^\chi$, with Steinberg signs on $D$ and zero $U_q$ on $T\setminus D$, differ modulo $p^{h+1}$. It is the least good inert prime of trace valuation $h$ or deeper inert pole with $v_p(q+1)=h$, by multiplicativity and the fixed determinant. Then
$$
 2^{e_0+|D|}\prod_{q\in R}(q+1)
 \sum_{B\subseteq J}\left(\prod_{q\in B}q\right)
                       \min\bigl(\{s\}\cup B\bigr)\ \le\ I/6.          \tag{1}
$$
In particular some member of $\{s\}\cup J$ is at most
$$
 \left\lfloor\frac{I}{6\cdot 2^{e_0+|D|}\prod_{q\in R\cup J}(q+1)}\right\rfloor .
$$
A shallow pole in $J$ occurring in this last alternative has a genuine Tate Frobenius trace of valuation exactly $h$. The prime $s$ in (1) itself is coprime to the level. If a small pole in $J$ is permitted, the last displayed cutoff need not bound $s$.

## The joint-sign sum with a factor from every cusp

Retain the notation $H,A,\kappa_U,M(a)$ of the joint-sign theorem. Now take **any disjoint** $D,Z\subseteq T$, with no splitting or congruence-depth restriction. At $D$ keep the actual signed Steinberg systems, and at $T\setminus D$ use exponent-two level and zero $U_q$ at the standard cusp. With the same $L$ and $I$ as above, every $a_0\in A$ satisfies
$$
 2^{e_0}\prod_{q\in Z}(q+1)
 \sum_{U\subseteq D}\bigl(2M(a_0\kappa_U)-1\bigr)\ \le\ I/6 .       \tag{2}
$$
Thus a prime of $Z$ contributes only $q$ to the effective index $I/\prod_{q\in Z}(q+1)$. Taking $D$ to contain all completely split shallow primes and $Z=T\setminus D$ gives the explicit consequence
$$
 2\mathcal N-1\ \le\
 \left\lfloor\frac{I(N)}{6\cdot2^{e_0}}
 \prod_{\substack{q\in T\\q\ {\rm split\ completely\ in}\ H}}\frac{q+1}{2}
 \prod_{\substack{q\in T\\q\ {\rm not\ split\ completely\ in}\ H}}q
 \right\rfloor.
$$
Here $a_0=c$ is simultaneous complex conjugation. Other choices of $D$ allow the additional joint fibres in (2) to contribute.

## Local Fourier factors and precision

For either assertion, take the characteristic-zero integral lifts at the level with exponent one also at the primes of $R\cup J$ or $Z$, respectively. At every such $q$, the lift $g_\eta$ for a true twist has exact $U_q=\beta_{q,\eta}=\epsilon_q\eta(q)$ and $W_q=-\beta_{q,\eta}$ on its whole span. At level exponent two use $(1-\beta_{q,\eta}V_q)g_\eta$. Let $\gamma$ represent any of the intermediate cusps and let $W_Q$ account for the extremal zero cusps and the desired base exact factors, as in the resonant-cusp theorem. In the period-one variable of $(F|W_Q)|\gamma$, each local factor at an exponent-two prime acts on the coefficient of $g_\eta$ at $n$ by the following multiplier. A separate common base sign, or the base sign character $\eta(\kappa_U)$ at $D$, is accounted for outside the table.

| Local cusp at $q$ | $q\nmid n$ | $q\mid n$ | Number of these cusps |
|---|---:|---:|---:|
| infinity | $1$ | $0$ | $1$ |
| intermediate | $1+q^{-1}\zeta_q^{ne_q}$ | $1+q^{-1}$ | $q-1$ |
| zero | $q^{-1}$ | $q^{-1}-q$ | $1$ |

Here $e_q$ is a unit modulo $q$ determined by the cusp. For the last row, [formula (2) in the resonant-cusp theorem](R2119-resonant-inert-shallow-poles-in-the-genuine-first-exit-window.md) gives $q^{-1}g_\eta-q\beta_{q,\eta}V_qg_\eta$, and for $q\mid n$ the eigenvalue equation gives $[q^n]\beta_{q,\eta}V_qg_\eta=[q^n]g_\eta$. The intermediate row is its formula (1), before reducing any coefficient. The multipliers combine by multiplication for different $q$: first apply the extremal $W_{q^2}$ to the old translates at those places, then the simultaneous Chinese-remainder calculation (1) to all remaining intermediate places. The former operators preserve the newvector signs at the latter places. Every entry in the table is independent of $\eta$. At $q\nmid n$ all entries are units: $q\equiv\pm1\bmod p$ for an original pole, and the nontrivial reduction of the primitive $q$th root of unity has order $q>2$.

For (1), put $a=v_\pi(p^h)$ and $b=v_\pi(p^{h+1})$. At infinity all two-system coefficient differences vanish modulo $p^h$, since good outer traces and the true inert omitted-pole traces do, the shared $D$ signs agree, and all remaining shallow primes are depleted. Some good trace has exact $p$-valuation $h$, so the minimum coefficient valuation is exactly $a<b$. Every coefficient difference visible modulo $\pi^b$ at the standard cusp is an ordinary rational integer of $p$-valuation $h$ modulo $p^{h+1}$, by the explicit Euler recursions in the original first-exit theorem. Thus its minimum-unit index after division and the first disagreement modulo $\pi^b$ are both $s$.

For any chosen cusp pattern let $B\subseteq J$ be the set of nonresonant primes where its local cusp is not infinity. At indices prime to $R\cup J$, the table multiplies the standard-cusp difference by units. At multiples of any $q\in R$ it vanishes modulo $\pi^b$; at multiples of $q\in J\setminus B$ it is zero. At every multiple of a prime of $B$ the table forces valuation at least $a$, since both $(q+1)/q$ and $q^{-1}-q$ have valuation $a$ there. Every coefficient before $\min(\{s\}\cup B)$ vanishes modulo $\pi^b$. If $s$ is the minimum, the index $s$ is prime to $R\cup J$ and remains of exact valuation $a$. Otherwise let the minimum be the pole $q_0\in B$. Its coefficient before applying the table is $\beta_{q_0,1}-\beta_{q_0,\chi}=2\epsilon_{q_0}$ modulo $\pi^b$, a unit; all other local factors are units there. Its resulting valuation is exactly $a$, proving that the normalized first unit index is $\min(\{s\}\cup B)$. The same argument works after extending the coefficient DVR by scaling $a,b$ with its ramification degree. Precisely $\prod_{q\in B}q$ choices give this $B$. Counting the $q+1$ unrestricted cusp choices on $R$ and the $2^{e_0+|D|}$ common exact divisors, and applying the weight-$2I$ normalized norm as in the resonant-cusp theorem, gives (1).

For (2) fix a joint projection at $a_0$, and use the exact-divisor base choices indexed by $U\subseteq D$. After $W_Q$ and $\gamma$ the character is $a=a_0\kappa_U$. The table multiplies each of its integral Fourier coefficients before reduction by scalars independent of $\eta$. Every coefficient of this transformed expansion nonzero modulo $\pi^b$ therefore still has sign vector $a$, after the same treatment of the good selected $p$ as in the joint-sign theorem. At any $q\in Z$ which divides such an index to odd exponent, the local coefficient of a twist before the common multiplier was $\beta_{q,\eta}^{\,v_q(n)}$ times the coefficient away from $q$; the true Tate trace at every assigned $s$ gives $s^{h_s}\mid q+1$ whenever $K_s$ is inert at $q$. The assignment proof of $n\ge2M(a)-1$ thus applies. For every $a$ a good prime outside the level yields a nonzero finite coefficient by [the joint-sign theorem](R2119-summing-all-joint-sign-fibres-at-the-steinberg-cusps.md). All the table multipliers there are units, so every indicated cusp has a nonzero finite coefficient and its minimum valuation is less than $b$. The first unit index after *individual* normalization of this cusp was consequently visible at the given precision and is at least $2M(a)-1$; no equality of valuations between joint fibres or cusps is required. With exactly the widths and upper triangular factorizations of the resonant-cusp theorem, each of the $\prod_{q\in Z}(q+1)$ cusp choices contributes at least this much normalized order to the full coset norm. Counting also the base choices and applying level-one Sturm proves (2).

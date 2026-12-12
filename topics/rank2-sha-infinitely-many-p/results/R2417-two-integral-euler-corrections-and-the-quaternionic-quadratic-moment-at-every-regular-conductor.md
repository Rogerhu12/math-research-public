# R2417 — Two integral Euler corrections and the quaternionic quadratic moment at every regular conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-integral-euler-corrections-and-the-quaternionic-quadratic-moment-at-every-regular-conductor.md)。以下保留全部证明正文。

# Two integral Euler corrections and the quaternionic quadratic moment at every regular conductor

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the same integer class values, and $B_i(q)$ from [the common integer moment](../notes/2026-12-12-one-rational-integer-moment-at-a-split-prime-for-the-entire-usual-primary-at-arbitrary-depth.md). For a sufficiently large study prime $r$ write $c$ for the corank of the usual discrete Selmer group and $t$ for the $r$-length of the usual Tate–Shafarevich group modulo its maximal divisible subgroup. We use $t$ only for the length of its $r$-primary part. Let $q$ be **any** regular auxiliary, so $q$ is good and split, $6r\mid q-1$, $r\nmid\#E(\mathbf F_q)$. Take $a\ge1$ with $r^a\mid q-1$. No splitting condition at $r$ or condition on the obstruction at $q$ is imposed.

**Theorem.** If $c>2$, then
$$
 v_r(B_2(q))\ge\lceil a/2\rceil,\qquad
 a>(2c+2)t\ \Longrightarrow\ v_r(B_2(q))\ge a-t .                \tag{1}
$$
In particular when the reduced primary group is zero the entire $r$-power in $q-1$ divides the second integer moment in this case. If $c=2$ and $a>2t$, then $v_r(B_2(q))\ge t$ with equality precisely when the first angular obstruction at $q$ is nondegenerate on the original rational point plane. For every $c$ the condition $2v_r(B_2(q))<a$ implies finiteness of the original entire usual $r$-primary group. These statements concern the same full rational integer at all regular prime divisors of $q-1$.

## The comparison for two primes in the full integral algebra

Use an additional regular prime $\ell\ne q$ with $r^b\mid\ell-1$ for a depth $b$ to be chosen. Let $G=G_q\times G_\ell$ be the product of cyclic angular groups of orders $r^a,r^b$, respectively. In the group algebra write $A$ for the integral quaternionic class sum at conductor $q\ell$ and $Z$ for the genuine marked CM sum omitting both pairs of Euler factors, projected to $G$. Write $\iota$ for inversion of labels only. Use a common extension of local coefficient integers at $r$. Then
$$
                          A^2=U Z Z^\iota                         \tag{2}
$$
for a unit $U$ of this full integral group algebra.

On characters ramified at both primes the comparison of the common integer moment gives $A A^\iota=C q\ell Z Z^\iota$, since the global unit index three occurs only once. Also $A^\iota=[g]A$ by the same rational normalizer proof, using the displayed split matrix there at each prime. We must correct the comparison on the imprimitive characters. For $v=q,\ell$ let $x$ be the class of one of the primes over $v$ in the other cyclic coordinate. With $\alpha+\bar\alpha=a_v$ and $\alpha\bar\alpha=v$ the two local projection factors are
$$
     P_v=a_v-x-x^{-1},\qquad
     Q_v=(1-\alpha x/v)(1-\bar\alpha x^{-1}/v).
$$
The first is the conductor trace on the quaternionic side. The second is the pair of omitted Euler factors on the CM side, up to inverting $x$, immaterial in $Q_v Q_v^\iota$. Both are units since their augmentations reduce to nonzero scalars by regularity. Define
$$
        W_v=\frac{P_v^2}{v Q_v Q_v^\iota},\qquad
        e_v=|G_v|^{-1}\sum_{\gamma\in G_v}[\gamma].
$$
The identity
$$
                      P_v^2\equiv v Q_v Q_v^\iota\bmod(v-1)
$$
holds already in the integral Laurent algebra localized at $v$. Indeed set $v=1$ and use $\alpha\bar\alpha=1$ in the product, or multiply the two factors $1-a_v x/v+x^2/v$ and $1-a_v x^{-1}/v+x^{-2}/v$. Thus $1+e_v(W_v-1)$ belongs to the integral group algebra because $|G_v|\mid v-1$. It is a unit: its augmentation is that of $W_v$, and the group is an $r$-group. The product of these two corrections times $C q\ell[g]^{-1}$ gives $U$. On a character trivial at exactly one prime this is the exact ratio of the two projected formulas. At the common trivial character both sides vanish. Fourier inversion in characteristic zero proves (2) integrally, without discarding the imprimitive coordinates.

## Integral vanishing and the finite case

The determinant divisibility in [the unramified local row](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md) applies also to these angular groups, with both primes in the initial set. Indeed at all added places the two residual Frobenius eigenvalues avoid one and the local complexes are acyclic by reduction. At the study places the compositum is unramified of $r$-power local degree; the same normal integral basis and log-trace proof there gives a free singular row, compatible with the two quotient maps. The global CM cofactor formula is for abelian ray quotients and the projections used here are such quotients. Thus $Z$ is the determinant of the usual square Selmer complex times an integral multiplier. For unitness one can append one further disjoint successful split pencil as in that proof; all removed Eulers are units. For (2) below we only need integrality of this multiplier. The same argument applies to the single angular group at $q$.

In the augmentation variables the determinant has no terms of total degree below $c$ in any truncated algebra respecting the group relations. Its degree-$c$ coefficients have valuation at least $t$ by constant Smith reduction. These facts apply to $Z^\iota$ as well. At the single prime use the truncated ring modulo $r^a$ through degree four, legitimate for $r>5$. The coefficient of degree four of $A^2$ is $B_2(q)^2$ there since $A(1)=0$ and $B_1(q)=0\bmod r^a$. The one-prime identity in the common integer moment therefore gives the first bound in (1) for $c>2$. If $c=2$ the marked quadratic coefficient is the product of the nonzero constant Smith entries, the determinant on the two compact point classes, and a unit. The reduction of that two-by-two block is the actual first angular obstruction restricted to those classes up to invertible identifications, by the two-step specialization of the compact complex. Over $K$ the two signs are coupled by $J$ and an ordinary split coefficient changes the block at most to its transpose, as in the [marked determinant computation](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md). Inversion preserves the leading quadratic coefficient. Comparing squares through degree four proves the finite assertion.

## A high-depth auxiliary recovers the lost precision

Assume $c>2$, hence $c\ge4$ by parity, and $a>(2c+2)t$. Take $\ell$ from the common integer moment theorem at arbitrarily large depth $b$, so that after projection to $G_\ell$ the period has degree-$c$ coefficient of valuation $t$ and all lower terms zero modulo $r^a$. Take $b$ also large enough that $b-\lfloor\log_r(2c)\rfloor\ge a$. We may therefore work in
$$
             \mathcal R=(O'/r^a)[X,Y]/(X^3,Y^{2c+1}),
       \qquad X=[1_q]-1,\quad Y=[1_\ell]-1 .
$$
Indeed only the first two degrees are required of the $q$ label. This avoids any loss from a large $c$ at the original prime. Write $A=A_0(Y)+X A_1(Y)+X^2 A_2(Y)$ there. At $X=0$ the conductor trace is by a unit. Consequently $A_0=Y^c H$ with $v_r(H(0))=t$. At $Y=0$ the corresponding trace gives $A_1(0)=0$ and $A_2(0)$ equal to $B_2(q)$ times an augmentation unit, since the constant and linear terms at $q$ vanish.

The right side of (2) has no terms of total degree below $2c$ and all terms of total degree $2c$ have valuation at least $2t$. Its coefficient of $X$ shows
$$
            2 H A_1=0\bmod (r^a,Y^{c-1}).
$$
Since $A_1(0)=0$, inversion of $H$ through successive degrees gives
$$
             v_r([Y^i]A_1)\ge a-i t\qquad(1\le i\le c-2).
$$
At degree $X Y^{2c-1}$ the same formula for the product, now with valuation at least $2t$, implies $v_r([Y^{c-1}]A_1)\ge t$, because every lower contribution has valuation at least $a-(c-2)t>2t$.

Now $[Y^c]A_1^2$ vanishes modulo $r^a$. The indices $1,c-1$ together contribute valuation at least $(a-t)+t$, and the pairs with both indices between $2$ and $c-2$ contribute at least $2a-ct\ge a$. On the other hand $X^2Y^c$ has degree $c+2<2c$. Thus (2) at this coefficient gives $2H(0) A_2(0)=0\bmod r^a$, proving $v_r(B_2(q))\ge a-t$. This completes (1).

For example one may take the product of $r^{\lceil v_r(q-1)/2\rceil}$ over all sufficiently large regular divisors $r$ with infinite original primary. It divides a single $B_2(q)$ at every good split $q$. At high individual depths the exponent can be increased as in (1). This gives a simultaneous rational divisibility constraint. It does not by itself give a reverse bound on these integers.

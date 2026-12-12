# R2587 — A centered residue of one original Hermite square recovers the exact quadratic central value

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-centered-residue-of-one-original-hermite-square-recovers-the-exact-quadratic-central-value.md)。以下保留全部证明正文。

# A centered residue of one original Hermite square recovers the exact quadratic central value

Let $A:y^2=x^3+225$, $C=s_{225}$ be its physical theta section and $u_j=C^{(j)}(0)$ in the additive Néron coordinate. Let $q\equiv1\bmod12$ be a sufficiently large prime, $s=(q-1)/2$, and write
$$
 b_q=d\sqrt q\, L(A^{(q)},1)/\Omega_A^+\in\mathbf Z
$$
with the fixed positive denominator multiplier of [the half-index unit theorem](../notes/2026-12-12-one-half-index-hermite-unit-is-equivalent-to-the-nonzero-quadratic-twist-central-value.md). There is a fixed finite Galois number field $M$, with explicitly specified fixed algebraic constants $k,\lambda\in M^\times$, such that at a place $\mathfrak Q\mid q$ inducing the chosen ordinary embedding, and with arithmetic Frobenius $\tau$ at $\mathfrak Q$, one has
$$
 \boxed{\qquad |b_q|
 =\left|\operatorname{cent}_q\left(
            k\,\frac{\tau(\lambda)}{\lambda}\,u_s^2\bmod\mathfrak Q
                                \right)\right|.\qquad}                     \tag{1}
$$
The residue belongs to the prime field, and $\operatorname{cent}_q$ denotes its unique rational integer representative in $(-q/2,q/2)$. This recovers the absolute integer itself, including zero. The only moving multiplier in the reduction is selected from a fixed finite list by Frobenius. We also give a formula modulo $q^h$ at every depth which uses weights at most $(2h-1)s$ and contains no $q$-adic period.

Combined with [the simultaneous half-index formula](../notes/2026-12-12-one-quadratically-visible-half-index-reads-both-principal-slopes-up-to-a-growing-prime-bound.md), the *same individual integer derivative* $D u_s$ now recovers the exact small quadratic central value and all the indicated truncated principal slopes at the foreign primes of both types. Only the fixed integral multiplier $D$ is needed to pass between the two conventions for the derivative.

## The two Katz specializations, with their relative constant

Put $K=\mathbf Q(\sqrt{-3})$, let $\phi$ be the type $(1,0)$ Hecke character of $A$ for the chosen embedding, $f=90$ the fixed rational conductor generator, $\Omega_A\mathcal O_K$ the period lattice for the given rational differential, and $\Omega=\Omega_A/f$. Let $q=\mathfrak q\bar{\mathfrak q}$ with $\mathfrak q$ the connected prime. Write $\alpha_q=\bar\phi(\mathfrak q)=q/\phi(\mathfrak q)$, the unit root at this embedding. Denote by $\mathcal A$ the primitive good-model Katz functional on the avatars in this calculation and by $\Omega_q$ its ordinary period. All fixed old denominators are units at the primes under consideration.

For a positive six-divisible weight $j$ set $\psi_j=\phi(\phi/\bar\phi)^j$. Use the algebraic diagonal normalization
$$
 H_A(j)=6j!(2\pi/\sqrt3)^j\,
        \frac{\Omega^{-(2j+1)}}{N(f)^j}
                  L_K(\phi^{2j+1},j+1),\qquad
 E_j=(1-\psi_j(\mathfrak q)/q)(1-\psi_j^{-1}(\bar{\mathfrak q})).
$$
The [ordinary diagonal formula (5)](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md) gives
$$
       \mathcal A(\widehat\psi_j)/\Omega_q
           =\frac{\Omega_q^{2j}N(f)^j}6 E_j H_A(j).                    \tag{2}
$$
Both subtracted terms in $E_j$ have valuation $j$.

Let $\theta=\chi_q\circ N$ be the pullback of the quadratic Dirichlet character of conductor $q$. The finite-character specialization in the *same* normalization is
$$
 \mathcal A(\widehat\phi\,\theta)/\Omega_q
     =\epsilon_q\,\frac{b_q\,\Omega_A^+}{d\,\Omega\,\alpha_q},
             \qquad \epsilon_q\in\{1,-1\}.                             \tag{3}
$$
Indeed at $(k,l)=(1,0)$ neither ramified local component has an omitted Euler factor. Removing the norm pullback of the first component leaves $\phi$; its connected Gauss multiplier is $\phi(\mathfrak q)/q$ times the primitive quadratic Gauss sum. The latter is $\epsilon_q\sqrt q$, and the primitive complex value at zero is $L(A^{(q)},1)$. This is [Bannai and Kobayashi, Theorem 3.11 and the Dirichlet twist computation following (41)](https://arxiv.org/pdf/math/0610163). Changing the primitive additive-character convention changes only the allowed quadratic sign here. In particular (2) and (3) have a specified relative factor $1/6$ from the diagonal normalization.

## The Hasse factor and an integral projector

Let $a=a_q(A)$ and choose any rational integer $H$ congruent modulo $q$ to the nonzero Hasse invariant for the fixed differential. One may use $H=a$, since the trace is congruent to the Hasse invariant; equivalently the coefficient of $x^{q-1}$ in $(x^3+225)^s$ has this residue by summing the quadratic character over $\mathbf F_q$. In the convention of the Katz formula,
$$
                    \Omega_q^{q-1}\equiv H^{-1}\pmod q.                \tag{4}
$$
In fact the formal isomorphism from the multiplicative formal group to $\widehat A$ pulls back the invariant differential to $\Omega_q\,dT/(1+T)$. This is the inverse of the isomorphism in [Bannai and Kobayashi, Section 3.1](https://arxiv.org/pdf/math/0610163). On reduction, Cartier fixes $dT/(1+T)$ and sends the elliptic differential to the Hasse invariant times itself (the model and differential are rational over $\mathbf F_q$). Its inverse Frobenius semilinearity on coefficients gives $\overline{\Omega_q}^{1/q}=H\overline{\Omega_q}$, proving (4).

For $h\ge1$ define the odd polynomial over $\mathbf Z[1/2]$
$$
 P_h(X)=X\sum_{j=0}^{h-1}\binom{-1/2}{j}(X^2-1)^j
        =\sum_{\substack{1\le r\le2h-1\\r\ {\rm odd}}}d_{hr}X^r .
$$
If $x$ reduces to a sign, then $P_h(x)$ is that sign modulo $q^h$. The binomial series for $(1+(x^2-1))^{-1/2}$ has $q$-integral coefficients at every odd prime and selects the square root congruent to one.

On the group on which the bounded Katz measure is integrated, put $\xi=\widehat\phi/\widehat{\bar\phi}$. The reduction of $\xi^s$ is $\theta$, viewed as a sign. This can also be checked on ideals prime to the conductor: reducing $\phi/\bar\phi$ and taking the quadratic character gives the character of $\phi\bar\phi=N$. The avatars take values in $\mathbf Z_q^\times$ since $q$ splits. Set $W=\Omega_q^{q-1}N(f)^s$ and $W_0=H^{-1}$. The conductor generator is rational, so $N(f)^s=f^{q-1}\equiv1\bmod q$. It follows that $W_0/W$ is a principal unit. Consequently
$$
              P_h((W_0/W)\xi^s)\equiv\theta\pmod {q^h}
$$
pointwise. Integrate against the $\widehat\phi$-twisted measure divided by $\Omega_q$, which is still integral outside the fixed exceptions. Substitution of (2) and (3) gives the promised formula at all depths:
$$
 \epsilon_q b_q\equiv
 \frac{d\Omega}{6\Omega_A^+}\alpha_q
   \sum_{r\ {\rm odd}}d_{hr}H^{-r}E_{rs}H_A(rs) \pmod{q^h}.            \tag{5}
$$
This argument permits any lift of $H\bmod q$ even when $h>1$ because the replacement was made *inside* the polynomial before integration. The Euler factors may be omitted when $h\le s$. For instance at $h=2$ the two diagonal terms have coefficients $3/(2H)$ and $-1/(2H^3)$. The unit $\alpha_q$ is determined to this precision by $a-q/a\bmod q^2$ as the unit root of $X^2-aX+q$.

## Centering and the fixed algebraic multipliers

At $h=1$, the factor $\alpha_q/H$ equals one modulo $q$ since $a=\alpha_q+\phi(\mathfrak q)$ and $v_{\mathfrak q}\phi(\mathfrak q)=1$. For the physical section itself write
$$
 H_A(j)=a_0 b_0^{\,j/6}\,u_j^2\qquad(6\mid j).
$$
This is the [absolute Hermite square formula](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md), absorbing the fixed Lie-coordinate dilation in $b_0$. There is no root choice in $a_0,b_0$: one may take
$$
 b_0=\frac{H_A(12)u_6^2}{H_A(6)u_{12}^2},\qquad
 a_0=\frac{H_A(6)}{b_0u_6^2}.
$$
The [nonvanishing of positive six-divisible original derivatives](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md) is only needed here at weights six and twelve. Choose $\lambda^{12}=b_0$, put $k=d\Omega a_0/(6\Omega_A^+)$ and take any finite Galois field $M/\mathbf Q$ containing these constants and $K$. Both constants are algebraic: this holds for the absolute square normalization and $\Omega_A^+/\Omega_A$ belongs to $K^\times$. At every unramified nonexceptional place of $M$ above $q$,
$$
 b_0^{s/6}=\lambda^{q-1}\equiv\tau(\lambda)/\lambda\pmod{\mathfrak Q}.
$$
Changing the twelfth root has no effect because $q\equiv1\bmod12$. This proves the congruence inside (1) and shows its right side belongs to the prime field.

For the fixed weight-two form of $A$, the conductor-aspect subconvexity bound for primitive quadratic twists gives $L(A^{(q)},1)\ll_A q^{1/2-\delta}$ for some $\delta>0$, in the arithmetic normalization. For example apply [Blomer and Harcos, Theorem 1](https://www.renyi.hu/~gharcos/hybridbounds.pdf) at the center, with fixed level and weight. Hence $|b_q|\ll q^{1-\delta}<q/2$ for large $q$. Taking the centered representative and its absolute value proves (1). Alternatively (5) with $h=2$ and the elementary modular-symbol bound $|b_q|\ll q\log q$ recover the same integer from the two derivatives $u_s,u_{3s}$.

In particular the two-anchor comparison at the primes of the simultaneous half-index theorem can use (1) as the definition of the actual small integer, without a separate evaluation of a twisted $L$-function. Formula (1) uses the residue at the moving prime $q$. It does not bound from above the foreign-prime divisor of $D u_s/(I_0(s)L(s))$ that occurs in the ordinary nonvanishing problem.

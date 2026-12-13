# R3191 — One projective number from two fixed algebraic weight-one forms has the exact original primary degree as its ramification order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-projective-number-from-two-fixed-algebraic-weight-one-forms-has-the-exact-original-primary-degree-as-its-ramification-order.md)。以下保留全部证明正文。

# One projective number from two fixed algebraic weight-one forms has the exact original primary degree as its ramification order

Let $F_B$ and $F_C$ be the two fixed old weight-one forms, respectively the Artin and Eisenstein toric pullbacks, at their common old CM source $P$ for $A=E_{225}$. Use the split strong-ray primes, the old-width multiplier $M$, and the ordinary differential measures of [the fixed old form comparison](../notes/2026-12-13-the-original-ordinary-wild-derivative-is-the-weight-derivative-of-the-same-fixed-old-artin-cm-form-that-reads-the-tame-spectrum.md). Both forms, $P$ and its old level can be defined over one fixed number field. Choose a nonzero algebraic invariant differential $\omega_0$ there and omit its finitely many primes of nonunit reduction. We construct a projective number using these two fixed classical forms and algebraic CM isogenies. At conductor $p^3$ its valuation gives the entire original unary Weierstrass degree $m=\lambda_p$, by the integer
$$
                     p^2 v_p(R_{p,3}(x))
                                   =m+\left\lceil m/(p-1)\right\rceil.  \tag{1}
$$
It holds for every individual wild label $x\in\Gamma_2$, where $\Gamma_j$ is the quotient of $1+p\mathbf Z_p$ of order $p^j$. In particular the left side of (1) is two exactly when the original unary derivative is a unit.

## Two classical form evaluations at the same isogenies

For $a\ge2$ and a unit $v\bmod p^a$, let $E_a(v)$ denote evaluation at $(P,\omega_0)$ after the weight-one translation $z\mapsto z+M v/p^a$. Use the original fixed old marking, lifting the numerator to respect it. This is an algebraic correspondence on a common finite level. For an explicit normalization, in the complex period coordinate the inclusion
$$
     p^a(\mathbf Zz+\mathbf Z)\subset
                          \mathbf Z(z+Mv/p^a)+\mathbf Z
$$
gives a degree-$p^{2a}$ isogeny with cyclic kernel, since $Mv$ is prime to $p$. On its target take the unique invariant differential whose pullback is $p^a\omega_0$. This gives the determinant-one translation normalization, as seen from the analytic differential $dz$ on both uniformizing lattices. The CM points, old levels, isogenies and these differentials are algebraic. The translation can equivalently be evaluated in the ordinary marked chart with connected generator compatible with the fixed expansion cusp. Define
$$
 H_{F,a}(x)=\sum_{t\in\mu_{p-1}} E_a(t x)F,\qquad
 B_{F,a}(x)=H_{F,a}(x)
     -\frac1p\sum_{u\in\ker(\Gamma_{a-1}\to\Gamma_{a-2})}H_{F,a}(ux).
                                                                         \tag{2}
$$
Here $t$ means its residue modulo $p^a$. In particular (2) is just a finite linear combination of algebraic classical evaluations. Put
$$
                          R_{p,a}(x)=B_{F_B,a}(x)/B_{F_C,a}(x).
$$
The denominator is a $p$-adic unit in the chosen integral frame. The ratio eliminates the choice of $\omega_0$ altogether.

## The true finite Fourier calculation

Let $\mathcal M_F(T)$ be the genuine rational-index measure of $F$ with tame-trivial input and generator $\gamma=1+p$. Thus the full-width Fourier index is $n$, and at a primitive finite character the transform is evaluation of the $\chi(n)$ twist on the same old ordinary CM source. This uses the integral ordinary differential construction in the fixed old form comparison. The bounded series $\mathcal M_{F_C}$ is a unit. The first unit coefficient of $\mathcal M_{F_B}$ has index $m$: on the two-weight Artin diagonal it differs from $J_B(T,T)$ by a group-like old width factor, and the [true reference factorization](../notes/2026-12-13-the-unit-eisenstein-factor-removes-the-entire-opposite-weight-and-gives-the-same-valuation-for-every-primitive-cm-point-logarithm.md) and [full degree comparison](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) identify that degree with $\lambda_p$.

Change temporarily from $\omega_0$ to the ordinary Igusa frame. This multiplies every value in both rows by the same scalar unit, since both forms have weight one, and the translations are pulled back to the common source. For $\chi$ of exact order $p^{a-1}$ the Fourier coefficient $\sum_{x\in\Gamma_{a-1}}\chi(x)^{-1}H_{F,a}(x)$ in this frame is precisely
$$
 G_{\chi,0}\mathcal M_F(\chi(\gamma)-1),\qquad
             G_{\chi,0}=\sum_{v\in(\mathbf Z/p^a)^\times}
                                       \chi(v)^{-1}\zeta_{p^a}^v .
$$
Indeed termwise at the old width, translation contributes $\zeta_{p^a}^{nv}$ to the index $n$. The primitive Gauss identity kills $p\mid n$, including any constant term. The equality of modular forms extends from the cusp to the specified marked CM point. The earlier comparison established the primitive horizontal quotient and the measure; formula (2) further removes all smaller character strata before taking a single absolute field valuation.

Set $L$ equal to the completed unramified coefficient base at $p$, put $\sigma(\zeta_{p^a})=\zeta_{p^a}^\gamma$ and
$$
                       S_a^0(x)=\sum_{t\in\mu_{p-1}}\zeta_{p^a}^{t x}.
$$
In the Igusa frame one has the full integral primitive expression
$$
                       B_{F,a}(x)=\mathcal M_F(\sigma-1)S_a^0(x).        \tag{3}
$$
To verify it, (2) kills every smaller-order Fourier coefficient. In the preceding Gauss transform one can then sum over all $\chi$ by setting the imprimitive Gauss sums at modulus $p^a$ equal to zero. Write the Mellin value as the integral of $\chi(y)$ for the bounded measure on $\Gamma$. Orthogonality identifies the principal-unit part of $v$ with $x y$ and cancels the Fourier inversion denominator. This gives (3); the spectrum lies in the wild field $L(\mu_{p^a})^{\mu_{p-1}}$. In particular $S_a^0(x)$ is a unit, reducing to $p-1$.

The integral ramification computation for [the ordinary logarithm on one wild label](../notes/2026-12-13-one-absolute-field-valuation-of-a-conductor-p-cubed-ordinary-heegner-logarithm-gives-the-entire-original-unary-degree.md) has the following tame-trivial version:
$$
 e_a v_p\big((\sigma-1)^j S_a^0(x)\big)=pj+[-j]_{p-1}
                  \qquad(0\le j<e_{a-1}),\qquad e_i=\varphi(p^i).
$$
Indeed at additive degree $pj+s$ the same successive Lucas digit differences now give $\sum_{t\in\mathbf F_p^\times}t^{\sum j_i}\binom{t}{s}$ for the digits $j_i$ of $j$. The first nonzero term occurs at $s=[-j]_{p-1}$ with coefficient $-1/s!$. All powers $\ge e_{a-1}$ of $\sigma-1$ act into $p\mathcal O_{L(\mu_{p^a})}$ because $\Phi_{p^{a-1}}(\sigma)$ kills the primitive additive roots. The exponents strictly increase. Thus the reference row in (3) has valuation zero, and whenever $m<e_{a-1}$,
$$
             p^{a-1}v_p(R_{p,a}(x))=
               \frac{pm+[-m]_{p-1}}{p-1}
                           =m+\left\lceil m/(p-1)\right\rceil .
$$
For $m\ge e_{a-1}$ the quotient has valuation at least one. At $a=3$ the [second-orbit endpoint theorem](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md) ensures the strict inequality $m<e_2$. This proves (1). Both the classical input forms and their algebraic differential conventions are fixed as $p$ varies; the algebraic CM isogenies in (2) vary with $p$. A cross-prime bound forcing ramification order two infinitely often is still needed.

# R3111 — The tame Gauss descent of the one-level Heegner differential and the exact fractional valuation of its original CM logarithm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-tame-gauss-descent-of-the-one-level-heegner-differential-and-the-exact-fractional-valuation-of-its-original-cm-logarithm.md)。以下保留全部证明正文。

# The tame Gauss descent of the one-level Heegner differential and the exact fractional valuation of its original CM logarithm

Let $p=\pi\bar\pi$ be a sufficiently large ordinary prime on the strong old ray. At the unramified inverse weight of the original curve $A=E_{225}$, take the single-conductor form and Heegner divisor of [the tame-level Euler formula](../notes/2026-12-13-one-tame-level-cm-divisor-with-a-unit-euler-factor-realizes-the-nonzero-inverse-weight-value-and-its-exact-valuation.md). The newform is
$$
              f=\theta\big((\beta)\mapsto
                        \Omega^{-1}((\beta))\beta\,\omega_p(\bar\beta)\big)
$$
with its old conductor and sole new level $p$. Its coefficients at the chosen place belong to an unramified coefficient field. Use the standard $\Gamma_1$ arithmetic curve with a point generator, and call $\omega_f$ the Hecke differential whose expansion at the multiplicative Tate marking $\zeta_p$ has first coefficient one. In these conventions a diamond $[u]$ on the new generator acts on its evaluation by $\omega_p(u)$. Old coefficients and markings are included in a fixed unramified extension. Write $S_p$ for the old logarithm sum in this differential, including its old weights but before the Euler factor.

The following differential on the same eigenline descends to the unramified base:
$$
       \eta_f=\tau_p\omega_f,\qquad
       \tau_p=\sum_{a\in\mathbf F_p^\times}\omega_p(a)^{-1}\zeta_p^a ,
                  \qquad v_p(\tau_p)=1/(p-1).                           \tag{1}
$$
In this descended differential the nonzero original logarithm sum has exact valuation
$$
                 v_p(S_p)+\frac1{p-1}
              =v_p\big(J_B((1+p)^{-1}-1,0)\big)+\frac1{p-1}.            \tag{2}
$$
It equals $1+1/(p-1)$ exactly when the original integral linear coefficient $[X]J_B(X,0)$ is a unit; otherwise it is at least $2+1/(p-1)$. This identifies the tame inertia contribution separately from the integral valuation in the original Hecke normalization.

## Inertia on the cusp and the differential

The Fourier normalization refers to one specified generator at the multiplicative Tate cusp. For inertia $\sigma_u$ with $\sigma_u\zeta_p=\zeta_p^u$, evaluate the conjugate differential at the original generator. The coefficientwise conjugate of the expansion at $\zeta_p^{u^{-1}}$ is $\omega_p(u)^{-1}f(Q)\,dQ/Q$, since inertia fixes the unramified coefficients. The expansion principle in characteristic zero therefore gives
$$
                     \sigma_u\omega_f=\omega_p(u)^{-1}\omega_f.
$$
Elements fixing $\zeta_p$ fix the normalized differential. This argument can be made on the modular curve and then on the quotient, since the quotient map is defined over the base and its pullback on differentials is injective. In contrast, the connected generator on the CM curve transforms under tame inertia through the direct cyclotomic action in the chosen Igusa trivialization, up to the unramified frame. These two transformations explain why evaluation in the moving Hecke differential originally gave the unramified scalar in the tame-level identity.

Substituting $a\mapsto u^{-1}a$ in (1) gives $\sigma_u\tau_p=\omega_p(u)\tau_p$. To compute its valuation, let $t=\zeta_p-1$. The constant term in $\sum_a\omega_p(a)^{-1}(1+t)^a$ is zero. The coefficient of $t$ reduces modulo $p$ to $\sum_{a=1}^{p-1}1=-1\bmod p$. All further terms are integral multiples of $t^2$. Thus $\tau_p$ is a uniformizer of the tame cyclotomic extension and the two inertia characters cancel in $\eta_f$. Also, replacing the primitive root in the definition of $\tau_p$ scales it by a tame unit, leaving (2) unchanged. The old factors $\langle d_r\rangle^{1/2}$ are unramified algebraic units. Linearity of the abelian logarithm in its differential and the old unit Euler formula give (2).

## A Néron lower bound on the holomorphic quotient

For the integral comparison take the holomorphic CM quotient over $K$ with character $\xi$ as in (1) of the tame-level Euler formula, together with its coefficient conjugates fixing $K$. Equivalently compose the modular map over $K$ with the isogeny projection to this factor and normalize its differential by specifying the modular pullback as above. This quotient has good reduction at $\pi$. In fact its finite twisting character relative to a fixed good CM character is unramified at $\pi$, since only the conjugate prime occurs in the new conductor. The same is true of every coefficient conjugate fixing $K$. The description as a finite-character twist of powers of the good CM elliptic curve now gives unramified prime-to-$p$ Tate module at $\pi$. Apply the good-reduction criterion. Good reduction is invariant under isogeny, and this argument does not require integral idempotents on the entire modular Jacobian.

On this quotient take a generator $\eta_{\mathrm{int}}$ of the intersection of the descended eigenline with its lattice of Néron invariant differentials over the unramified base. Then
$$
                  \eta_{\mathrm{int}}=u\,p^{e_p}\eta_f,
                          \qquad u\text{ a unit},\quad e_p\ge0.          \tag{3}
$$
Indeed its good Néron model is an abelian scheme and commutes with the tame base extension adjoining $\zeta_p$. At the multiplicative cusp over this extension the Tate parameter $Q$ gives the smooth cusp neighborhood on the normalized multiplicative component: the chosen generator is the distinguished section of $\mu_p$ on the Tate family. A fine old cover may replace $Q$ by a fixed prime-to-$p$ root, changing the leading differential coefficient by a unit. The modular map to the abelian scheme extends on the smooth cusp neighborhood by the Néron property. Thus pullback of any integral invariant differential has integral expansion there. The leading coefficient for $\eta_f$ is $\tau_p$, with valuation strictly between zero and one. A negative integer $e_p$ is therefore impossible. This proves (3) on the specified good-reduction quotient, without identifying differential lattices on other reduction models.

The valuation in the primitive Néron eigenline for this modular map is consequently $v_p(S_p)+1/(p-1)+e_p$. The integer $e_p$ remains to be determined. The exact Hecke-normalized criterion (2) and the fractional correction (1) do not depend on such a determination. The same statements apply after removing the old cubic factor for the reference curve.

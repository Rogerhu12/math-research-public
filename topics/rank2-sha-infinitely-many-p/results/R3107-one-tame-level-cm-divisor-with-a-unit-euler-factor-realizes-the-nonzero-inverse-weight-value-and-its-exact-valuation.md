# R3107 — One tame-level CM divisor with a unit Euler factor realizes the nonzero inverse-weight value and its exact valuation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-tame-level-cm-divisor-with-a-unit-euler-factor-realizes-the-nonzero-inverse-weight-value-and-its-exact-valuation.md)。以下保留全部证明正文。

# One tame-level CM divisor with a unit Euler factor realizes the nonzero inverse-weight value and its exact valuation

Keep $\psi_B\Omega=\psi_A$, $\psi_B\Omega^{-1}=\psi_C$, $A=E_{225}$, $B=E_{2025}$, $C=E_{25}$, and an ordinary prime $p=\pi\bar\pi$ of the strong old ray. Put $\gamma=1+p$. For a finite wild character $\chi$ set $z_\chi=\gamma^{-1}\chi(\gamma)-1$ and write $p^b$ for the conductor of $\omega_p\chi$, including $b=1$ if $\chi=1$. Then only one prime of $K$ over $p$ is needed in the inducing conductor. Take the primitive weight-two form
$$
 f_\chi=\theta(\xi_\chi),\qquad
       \xi_\chi((\beta))=\Omega^{-1}((\beta))\,
                      \beta\,(\omega_p\chi)(\bar\beta).                 \tag{1}
$$
The conductor at the conjugate prime is exactly $p^b$ and the connected prime is unramified. Choose the weight-two differential on its modular abelian quotient by the Hecke normalization $f_\chi(Q)\,dQ/Q$ at the standard cusp. Write $\ell_\chi(D_r)$ for its abelian logarithm on the CM point of the $r$th original old isogeny with the transported multiplicative generator of order $p^b$, minus the expansion cusp. There is the exact formula
$$
 J_B(z_\chi,0)=(1-1/\bar\pi)
          \sum_r c_r \langle d_r\rangle^{1/2}\chi(d_r)^{-1/2}
                                                    \ell_\chi(D_r).     \tag{2}
$$
The same formula without the cubic factor in (1) and with the reference old test holds for $J_C(z_\chi,0)$. In particular for $\chi=1$ only the level $N p$ for a fixed old level $N$ occurs. The Euler factor displayed in (2) is a unit, and the value is nonzero by [the inverse-weight nonvanishing theorem](../notes/2026-12-13-the-actual-ordinary-point-quotient-is-nonzero-at-every-inverse-weight-wild-character-by-a-holomorphic-rank-one-cm-point.md). This supplies a tame-level point-logarithm test for the valuation of the original linear term with no auxiliary ramified character.

## The single Euler root and its effect on the primitive

After conjugating the $p$-unit ideal index, the genuine two-weight series on this edge has coefficients $\xi_\chi((\beta))/\mathrm N\beta$. Formula (1) is well-defined because $\epsilon(\omega_p\chi)(\bar\epsilon)=1$ for every global unit $\epsilon$. Its only local Euler root at $p$ is
$$
             \alpha_\pi=\xi_\chi((\pi))
                            =\pi\,(\omega_p\chi)(\bar\pi),
$$
using the strong old ray. Thus the input is the cusp-normalized ordinary primitive of the $p$-deletion $(1-\alpha_\pi V_p)f_\chi$. It is given on the Tate expansion by deleting all nonunit indices and dividing the remaining coefficients by their index. This primitive is rigid on the marked ordinary component by the unit-index measure construction.

Let $L_f$ be the cusp-normalized abelian logarithm of the undepleted quotient, pulled back by the Abel–Jacobi map. It is a Coleman primitive of the undepleted differential since the quotient has potentially good reduction. On the canonical ordinary component, the normalized isogeny $V_p$ acts on weight-zero functions by pullback. Its expansion substitutes $Q^p$ for $Q$. Consequently the Coleman primitive of the deleted differential with zero cusp value is
$$
                 L_f-(\alpha_\pi/p)\,V_p L_f.                           \tag{3}
$$
Indeed differentiation at the Tate cusp brings down the factor $p$, both primitives have the same algebraic differential on the connected component, and their zero cusp constants agree. The uniqueness argument on the ordinary Igusa component is the one in [the two-ramified-prime formula](../notes/2026-12-13-one-negative-ideal-weight-gives-actual-cm-point-logarithms-on-primitive-weight-two-quotients-and-a-depth-independent-two-digit-test.md). This reasoning uses the undepleted object as a Coleman logarithm, so no global rigid-primitive hypothesis on the undepleted eigenform is needed.

At the actual CM marking the quotient in $V_p$ changes the Igusa trivialization by $1/\bar\pi$. In detail the quotient sends the connected copy of $\mu_{p^\infty}$ to its quotient by $\mu_p$, identified back using $[p]$. On identifying the underlying CM quotient with the original curve, its map is $[\pi]$. The resulting marking is therefore the old marking composed with $[\pi/p]$. The prime-to-$p$ level is unchanged under this identification on the strong ray. The weight-zero logarithm transforms under change of generator by its finite diamond character $\omega_p\chi$. This follows from the transformation of its differential, with the integration constant fixed by the cusp; any change between cuspidal base points is torsion. Thus the contribution of the second term of (3) at every old marking has relative factor
$$
        \frac{\alpha_\pi}{p}\,(\omega_p\chi)(1/\bar\pi)
                              =\frac{1}{\bar\pi}.                       \tag{4}
$$
The finite diamond of the actual generator cancels the finite character in the newform root. This calculation commutes with each old prime-to-$p$ isogeny. Inserting the old degree calibration on the inverse-weight edge proves (2). The reference has the same root and diamond since $\Omega((\pi))=1$.

## Original valuation in the Hecke differential

Put $b_p=[X]J_B(X,0)$. At $\chi=1$ let $S_p$ denote the tame-level logarithm sum on the right of (2) before its Euler factor. Then
$$
              \frac{1-1/\bar\pi}{\gamma^{-1}-1}\,S_p
                                           \equiv b_p\pmod{p}.          \tag{5}
$$
Indeed $J_B(0,0)=0$ and $v_p(\gamma^{-1}-1)=1$, so the terms of order two or higher contribute zero after this division and reduction. The numerator in (5) is a unit: otherwise $\bar\pi\equiv1\bmod\pi$, forcing $\operatorname{Tr}(\pi)=1$ at sufficiently large $p$ by the Hasse bound, contrary to the fixed old ray. Thus $v_p(S_p)=1$ exactly when $b_p$ is a unit; otherwise $v_p(S_p)\ge2$. This is the same valuation at every auxiliary wild logarithm in [the exact Eisenstein comparison](../notes/2026-12-13-the-unit-eisenstein-factor-removes-the-entire-opposite-weight-and-gives-the-same-valuation-for-every-primitive-cm-point-logarithm.md). No change to a Néron differential on an abstract splitting isogeny is made in (5). Finding valuation one for infinitely many of these tame-level sums would imply the desired finiteness for infinitely many study primes.

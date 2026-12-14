# R4368 — A Rankin–Cohen return of genuine rank-zero elliptic curves puts both original cubic weights in the same primitive Hecke block

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-rankin-cohen-return-of-genuine-rank-zero-elliptic-curves-puts-both-original-cubic-weights-in-the-same-primitive-hecke-block.md)。以下保留全部证明正文。

# A Rankin–Cohen return of genuine rank-zero elliptic curves puts both original cubic weights in the same primitive Hecke block

Retain the primes $p\equiv2\bmod9$ that are noncubes at both $19$ and $37$. They have density $2/27$ among rational primes. Set $m=(p+1)/3$, so $m\equiv1\bmod3$ and $m$ is even. Write $D$ for the conductor-$27$ Fermat character, $\kappa_p$ for the cubic Kummer character in the [eight-twist theorem](../notes/2026-12-14-eight-cubic-twist-selmer-groups-vanish-at-the-varying-inert-prime-and-the-same-physical-fermat-angle-has-a-unit-constant.md), and $\nu,\eta=\bar\nu$ for the two old colors at $q=19$ or $37$, with $\eta$ the reference. Fix the *single* good-level system
$$
                    g=\theta(D^{2m}),\qquad k_g=2m+1 .
$$
At weight two take $h_\alpha=\theta(D\alpha\bar\kappa_p)$, for $\alpha=\nu,\eta$. Both are normalized forms of actual Fermat curves $F_{q^a p}$ whose full usual $p$-Selmer groups vanish and whose primitive normalized central values are units.

Let $N$ be the common fixed old level used in the [integral primitive trace](../notes/2026-12-14-the-primitive-depth-two-rankin-trace-of-the-actual-rubin-high-angle-and-its-unit-companion-has-a-single-integral-outer-norm-shell.md), enlarged at the same fixed primes if necessary; write $E_N$ for its weight-one Eisenstein kernel at infinity. Put $j=m-1$ and define
$$
  H_\alpha^{[1]}=\operatorname{pr}_{g,\mathrm{block}}\,
    \operatorname{Tr}^{\mathrm{norm}}_{N/27}
    \left(p^{2m}\operatorname{Tr}_{Np^2/N}
                 [h_\alpha(z),E_N(p^2z)]_j\right).                         \tag{1}
$$
Here the $p$-trace is unaveraged, and the block projection is integral. Then $H_\eta^{[1]}$ generates the entire primitive Fourier lattice of this block as a module over $T=O[T_p]$. Writing $H_\nu^{[1]}=P^{[1]}_q(T_p) H_\eta^{[1]}$, one has $P^{[1]}_q(T_p)\in O[T_p^2]$ and
$$
         v_p(P^{[1]}_q(0))= v_p\mathcal R_q(\rho^{-m}).                   \tag{2}
$$
The [other primitive pair on this same block](../notes/2026-12-14-the-specified-rank-zero-rankin-row-generates-the-entire-cubic-hecke-block-and-the-original-row-is-an-integral-even-hecke-operator-on-it.md) reads $v_p\mathcal R_q(\rho^{-2m})$. In particular both primitive reference lattices agree integrally on the entire block. On every branch, the weight-two reference $h_\eta$ in (1) has nonzero central Rankin pairing, with the exact spectral denominator for the coefficient of (1) given by the derivative of the full monic Hecke polynomial as in the other primitive pair.

## The second high central factor has a known first digit

The primitive tensor product of $g$ with $h_\alpha$ has, at its center $s=m+1$, the two factors
$$
  L(\bar D^{2m-1}\alpha\bar\kappa_p,m),\qquad
  L(D^{2m+1}\alpha\bar\kappa_p,m+1).
$$
Indeed multiply $D^{2m}$ by the inducing character and by its conjugate. The second multiplication has a norm factor, and then conjugating its ideals gives the first displayed value. The first value is the actual native higher value at the lower cubic weight. The second is another true higher value; it is nonzero for both old colors. With the primitive old CM period and horizontal slope $c_0$ of the [absolute shell scale](../notes/2026-12-14-the-first-nonzero-reference-digit-is-the-full-cubic-hecke-congruence-length-minus-one-integral-adjoint-cm-jet.md), it satisfies
$$
      v_p\left(\frac{p^{m+1} c_0^m}{\Omega}
                           L(D^{2m+1}\alpha\bar\kappa_p,m+1)\right)=2/3.   \tag{3}
$$

To see this, conjugate the ideals to $\bar D^{2m+1}\bar\alpha\kappa_p$. Take Taylor order $m$ and angular label $l=2m$ in the [first-orbit angular formula, equation (4)](../notes/2026-12-14-every-negative-rubin-weight-on-one-inert-cm-orbit-and-the-first-wrapped-carry-in-its-genuine-high-toric-derivatives.md). These indices are genuinely different: the Taylor weight is $k=m+1$. Since $m\equiv1\bmod3$, they have $l-k=m-1\equiv0\bmod3$. The old finite character is the correct one. Indeed on arbitrary lattice generators $\epsilon^{2l}\theta_p^l=\bar\kappa_p^{\,2}=\kappa_p$ and $\bar\epsilon^{2m+1}\epsilon^{4m}=\epsilon$, using $2m-1\equiv1\bmod6$. These are precisely the old unit weight and the moving angle in the real lattice sum. The coefficient after division by $t_*^{2m}$ reduces to
$$
            (-1)^m {2m-1\choose m}\,D_{\bar\alpha}((m-1)/3).
$$
The binomial is a unit. The last coefficient is a unit for both colors by the eight-twist theorem: its zeroth-derivative physical $m$-angle has exact valuation $m/(p+1)$ there. The integral linearizing coordinate has $v_p(t_*)=1/(p+1)$, so the displayed nonzero residue proves physical valuation $2m/(p+1)=2/3$. The divided archimedean lattice derivative and the crystalline change of transverse coordinate give the individual normalization $p^{m+1}c_0^m/\Omega$. Their proof is independent of the choice of angular label. The old passive Euler roots at the center reduce to one of finitely many fixed numbers of the form $\zeta/\lambda$ or $\zeta/\bar\lambda$, $|\zeta|=1$, because the residual twist in this slot is cubic. Thus removal or addition of the passive fixed prime does not change the valuation outside a fixed finite set. The active prime and $3$ are ramified in the two factors. These verifications give (3).

In particular the two necessary absolute powers in the product add exactly to an integer. The other factor has valuation
$$
  v_p\left(\frac{p^m c_0^{m-1}}{\Omega}
                         L(\bar D^{2m-1}\alpha\bar\kappa_p,m)\right)
             =1/3+v_p(\mathcal R_{\alpha,\eta}(\rho^{-m})),
$$
with the ratio equal to one on the reference. Multiplying and removing one power of $p$ gives
$$
 v_p\left(\frac{p^{2m}c_0^{2m-1}}{\Omega^2}
             L(\bar D^{2m-1}\alpha\bar\kappa_p,m)
             L(D^{2m+1}\alpha\bar\kappa_p,m+1)\right)
                 =v_p(\mathcal R_{\alpha,\eta}(\rho^{-m})).                \tag{4}
$$

## The central bracket and the scale of its integral trace

Use $\vartheta=(2\pi i)^{-1}d/dz$ and
$$
 [h,E]_j=\sum_{a=0}^j(-1)^a
             {m\choose j-a}{m-1\choose a}\,
             \vartheta^a h\,\vartheta^{j-a}E .
$$
This has weight $2m+1$. For a newform $f$ in the stated block the unnormalized Petersson integral at the common high level gives
$$
 \langle f,[h,E_{Np^2}]_j\rangle
      =(-1)^j\frac{\Gamma(2m)}{(4\pi)^{2m}}
                   D_{f,h}(m+1),\qquad
 D_{f,h}(s)=\sum_{n\ge1}\overline{a_n(f)}a_n(h)n^{-s}                 \tag{5}
$$
by continuation. Here $f$ is pulled up from its actual minimal level. For the constants, replace the derivatives in the bracket by weight-raising Maass derivatives. The lower terms cancel by bracket equivariance, or by the binomial formula for the derivatives. Integration by parts against a holomorphic cusp form transfers the $j-a$ derivatives on $E$ to $h$ with sign $(-1)^{j-a}$. This gives $(-1)^j\binom{2m-1}{j}$ times the pairing of $\delta_2^jh$ against the weight-one Eisenstein series. Unfold the latter in its convergent family and continue to the holomorphic specialization. The resulting coefficient at the center, besides $(4\pi)^{-2m}$, is
$$
  \sum_{b=0}^j(-1)^b {j\choose b}
  \frac{\Gamma(m+1)}{\Gamma(m+1-b)}\,\Gamma(2m-b)
       =\frac{\Gamma(2m)}{\binom{2m-1}{j}}.
$$
The equality is the terminating Vandermonde identity. This proves (5). In particular it uses the central argument $m+1$ and the same *archimedean* prefactor as an ordinary weight difference one unfolding at the higher weight $2m$.

The weight-one Eisenstein identity from the primitive trace is
$E_{Np^2}=(pE_N(p^2z)+E_N(pz))/(p+1)$. Bilinear covariance of the bracket shows that its second term traces to zero already at $Np$, because $h$ is $p^2$-new and the other form has level $Np$. Thus (1) multiplies (5) by $p^{2m}(p+1)/p$, up to the common normalized old trace. At $g$ the reciprocal $p$-Euler correction in $D$ is $p/(p+1)$, as the two nebentypes multiply to $\epsilon_K$, the $p$-component of $h$ is ramified and $g$ is unramified. The fixed old comparisons to $L(\epsilon_K,1)$ and to the primitive factors are the same central Satake calculation, with only $p$-units from omitted old factors. Dividing (5) by the Petersson norm of $g$ now uses exactly its self-pairing in the absolute shell scale at weight $2m$. Formula (4) and the equality $c_{2m}=d_{2m}$ in the [primitive reference theorem](../notes/2026-12-14-the-two-cubic-hecke-congruence-lengths-equal-their-integral-adjoint-cm-values-and-every-specified-rank-zero-reference-is-primitive.md) give
$$
             v_p(\ell_g(H_\alpha^{[1]}))
                      =v_p(\mathcal R_{\alpha,\eta}(\rho^{-m})).             \tag{6}
$$

For integrality on the entire block, use the full $p^2+p$ coset trace. The finite Schwartz data are exactly those of the primitive trace, with the cubic residue character of $h$ and the second lattice variable scaled by $p$. For each fixed old summand of coefficient $d$, the archimedean polynomial is now
$$
 x\,J(Nx,dNy),\quad
 J(A,B)=\sum_{a=0}^j(-1)^a{m\choose j-a}{m-1\choose a} A^a B^{j-a}.
$$
This follows termwise by applying the bracket to the binary theta series. The polynomial is harmonic for $Nx+dNy$, as the adjacent-coefficient ratio in absolute value is $(j-a+1)^2/(a(a+1))$. Thus the cuspidal weight and the finite Schwartz trace use the same Weil action. On the outer shell $(x,y)=(X/p,Y/p)$ the archimedean denominator is $p^{2j+1}$ and the finite trace contributes $p^{-1}$. The inner shell is $p^{-1}$-integral. Hence $p^{2m}$ clears the full row. On $NX+dNY=p^2n$ with $NX\,NY$ a $p$-unit, its reduced polynomial is
$$
 X J(NX,dNY)\equiv
       (-1)^j {2m-1\choose j}X(NX)^j\bmod p.
$$
This reduction is for the true summed trace, with its old and cubic residue weights; the integral row (1) retains both shells.

Finally apply the integral Fourier duality on $T$. The reference in (6) is a unit under the primitive CM functional, so its full coordinate in $T^\vee$ generates the entire lattice. The quotient defining $P^{[1]}_q$ is even because both $h_\alpha$ are induced from $K$ and the involution $f_x\mapsto f_x\otimes\epsilon_K=f_{-x}$ preserves the full Rankin Dirichlet series. This proves (1)–(2) and the assertion for all other branches. The two actual readings in this common block still require an arithmetic relation on their original numerators to force the desired valuation below four at infinitely many study primes.

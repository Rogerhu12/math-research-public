# R3826 — The positive-color Fermat Rankin product generates the whole integral Steinberg space and calibrates the opposite color on every native newform

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-positive-color-fermat-rankin-product-generates-the-whole-integral-steinberg-space-and-calibrates-the-opposite-color-on-every-native-newform.md)。以下保留全部证明正文。

# The positive-color Fermat Rankin product generates the whole integral Steinberg space and calibrates the opposite color on every native newform

*Intermediate result. The positive cubic color provides a primitive integral calibration at every sufficiently large clean inert prime.*

Let $q=19$ or $37$ and let $p$ be sufficiently large, clean and inert for that label. Keep the original $\nu=\nu_q$, $K=\mathbf Q(\sqrt{-3})$, the quadratic character $\epsilon$, and put $f_\pm=\theta_K(D\nu^{\pm1})$. Thus $f_+$ is the modular form of the fixed rank-two curve $F_q$ itself and $f_-$ is the fixed rank-zero companion. Use $N=3q^2$, $M=27q^2$, $W=\theta_K(1)$ and the same
$$
 W^\#=\frac{V_9(V_{q^2}-q^{-1}V_q)W}{1-q^{-1}}
$$
in both series. Define the four actual rational weight-three forms at level $Np$ by the normalized tame traces
$$
 H_\pm={\rm Tr}_{Mp/Np}^{\rm av}(f_\pm V_pW^\#),\qquad
 K_\pm={\rm Tr}_{Mp/Np}^{\rm av}((V_pf_\pm)W^\#).
$$
The sign here changes the fixed old cubic character, independently of the two Steinberg roots of $U$.

Let $S$ be the complete integral Fourier lattice of the marked Artin system $e$, with its actual Hecke order $\mathbb T=A[U]/(U^2+p)$, $A=\mathbf Z_p[x]$, $x^2=d$, $\operatorname{Tr}x=0$, $k=v_p(d)\ge1$. Then
$$
             \mathbb T eK_+=S,\qquad \mathbb T eH_+=US.                 \tag{1}
$$
In particular **every** characteristic-zero $p$-new eigensystem $g$ in this native block, at either Steinberg root, satisfies
$$
 L(1/2,\widetilde\pi_g\times\pi_{f_+})\ne0,\qquad
 v_p\!\left(\frac{\langle H_+,g\rangle}{\langle g,g\rangle}\right)
             =-\tfrac12 k.                                             \tag{2}
$$
The valuation is of the rationally defined Fourier projection at the marked embedding. The negative exponent includes the codifferent of the integral order.

There is one $t\in pA$ such that
$$
                         eK_-=t\,eK_+,\qquad eH_-=t\,eH_+ .             \tag{3}
$$
In the unramified coefficient ring $O=\mathbf Z_{p^2}$ choose a fixed compact matrix unit between the two open cubic tests as in the proof. Then the actual one-ended negative coordinate $a\in A_O$ relative to the transported positive endpoint satisfies
$$
                      t=c_Q\,a\sigma(a),\qquad c_Q\in\mathbf Q_{>0}^\times ,
                                                                         \tag{4}
$$
where $c_Q$ depends on that fixed tame matrix unit and is a $p$-unit for sufficiently large $p$. With normalized eigenforms and the same infinity section, the value $t(g)$ is the genuine ratio
$$
 t(g)=\frac{L^{(3q)}(1/2,\widetilde\pi_g\times\pi_{f_-})}
             {L^{(3q)}(1/2,\widetilde\pi_g\times\pi_{f_+})}.             \tag{5}
$$
The superscript removes the two stated rational primes only. Thus (1) supplies a characteristic-zero nonvanishing denominator at the **specified residual system**, and a primitive integral denominator simultaneously on the entire space before passing to individual embeddings.

## A genuine old character on the same compact type

In the integral Frobenius norm computation the original shell of degree $n$ has factor $a\,s_-(a)$ on $Na+pNb=n$, where $s_\pm(a)=D((a))\nu^{\pm1}((a))/a$. The other factors, including the original $1/36$, come from the common weight-one theta and its two old dilations. Replacing $s_-$ by $s_+$ **in this shell** gives exactly the $f_+$ Fourier coefficients in the product, with the same normalized theta factors and the same tame trace. In particular this replaces the two $q$-unit characters but leaves the specified prime over $q$ in the Borel mask unchanged. The $3$-component is identical because $\nu$ is trivial at $3$. At $q$ the norm unit calculation is unchanged with the opposite ordered cubic character: one gets $\operatorname{vol}(C)(e_{C,s_+}-e_{B_0,s_+})/(1-q^{-1})$ on the same diagonal subgroup and oriented Borel. In the common minimal principal type each such difference is an orthogonal rank-one projector on its specified open line. These assertions also apply to the source transpose used on the delta. Thus equations (2), (3), and (6) of the [original norm computation](../notes/2026-12-14-the-actual-divided-fermat-rankin-numerator-is-an-integral-frobenius-norm-in-the-complete-steinberg-order.md) hold at each color with identical shell, trace, and cup constants, apart from the two explicitly chosen character masks.

Write $P_\pm$ for the true **source** projectors, namely the transposed masks, $M_\pm$ for the corresponding $e$-primary marked crystalline modules, and $r_\pm=eP_\pm\delta_{e_2}$ for the actual endpoints in the complementary CM line at the base elliptic curve. Write $\overline M_\pm$ for the opposite types and $J=U^{-1}\Phi$. The shell comparison gives with the same unit $c$ for both colors
$$
 a_1(T eH_\pm)=c\,\langle r_\pm,T U J r_\pm\rangle .
                                                                         \tag{6}
$$
Indeed the finite old volumes, normalized $3$ trace, fixed CM basis/cup and value of $\Phi(e_2)$ have not changed. At good indices this is the actual theta coefficient; it extends to the characteristic-zero good algebra and the full integral order as in the norm theorem. Both $M_\pm$ are free of rank one over $\mathbb T_O$. One may either use the original Hodge argument at the two opposite old tests, or transport between the two lines in the fixed finite type by the matrix unit below.

## The reference detects the socle

Reduced cup identifies the dual of $M_+/UM_+$ with $U\overline M_+/p\overline M_+$. Both are the regular module or its dual for $A_O/pA_O=\mathbf F_{p^2}[x]/(x^2)$. In the opposite Hodge module the actual primitive first CM transfer $v_1$ at this test reduces to a nonzero eigenvector. The [two-transfer theorem](../notes/2026-12-14-the-two-actual-cm-transfers-have-an-unavoidable-first-divided-difference-and-both-original-off-diagonal-fermat-periods-are-divisible-by-p-squared.md) gives the common line $w|_Y$ before the old matrix unit; the [two-color period comparison](../notes/2026-12-14-the-first-coordinate-of-the-crystalline-fermat-gram-vector-detects-the-inverse-rubin-value-by-a-divided-cm-period.md) transports it to the indicated $P_+$ test and proves $P_+(v_1)$ is a unit. In particular $\bar v_1$ is killed by $x$, since good operators generate the dual-number action there and $x$ has zero residual eigenvalue. It spans the socle. The positive endpoint evaluation by reduced cup is exactly this positive-color reference up to a unit. This follows in the identical old frame from its toric character, the open-line projector, and the reciprocal character on the dual Hodge argument. Thus $\bar r_+$ pairs nontrivially with the socle, not just with an unspecified section. As $x^*=x$, an element of $x(M_+/UM_+)$ pairs to zero with that socle. Hence $r_+$ generates $M_+$ by Nakayama.

Take $r_+$ itself for a generator. Since $J$ is a semilinear isomorphism and the two crystalline modules are perfect cup-duals, the functional $T\mapsto c\langle r_+,T Jr_+\rangle$ generates the full integral Fourier dual. Equation (6) is its multiple by $U$. The identity $UK_+=H_+$ holds: at $p$ the positive and negative fixed weight-two CM forms both have $a_p=0$ and the same unramified determinant, and the coefficient recursion for $(V_p f_\pm)W^\#$ gives $U((V_p f_\pm)W^\#)=f_\pm V_pW^\#$ since the inert norm counts of $W$ have vanishing odd powers. Equivalently use $U W^\#=V_pW^\#$ and extract $f_\pm$ from within $U$. The normalized tame trace commutes with $U$. Since multiplication by $U$ is injective on $S$, equation (1) follows over $O$, and hence over $\mathbf Z_p$ by faithful flatness and the rational Fourier expansions.

At an individual marked embedding the full Fourier lattice is the trace codifferent $(4xU)^{-1}\mathbb T$, with its embedding coordinates equal to the true coefficients on normalized eigenlines, as computed in [the complex and integral spectral comparison](../notes/2026-12-14-the-true-fermat-steinberg-spectral-measure-its-nearly-linear-central-support-and-the-denominator-outside-the-marked-primes.md). Therefore its $U$ multiple generated by $eH_+$ has component $1/(4x)$ times a unit, proving the valuation in (2) at each actual embedding. The [unfolding for the same infinity section](../notes/2026-12-14-the-original-weight-three-rankin-period-against-a-cyclic-reference-with-an-exact-single-study-prime-denominator.md), equation (7) and the subsequent old-prime computation, is valid on changing the old cubic label in $f$: both fixed forms have zero coefficients of positive $3,q$-powers, the same determinant, the same normalized leading coefficient, and $a_{p^{2j}}=(-p)^j$. At $q$ this is specifically the direct infinity-section unfolding: its compact support is $BK_0(q^2)$, the two normalized Whittaker functions are evaluated on the diagonal with $W_{f_\pm,q}(1)=1$, and only unit diagonal indices remain. No Weyl or Gauss transform is made on either $f_\pm$ at $q$. Hence no phase from ordering the two cubic characters occurs in the deleted Dirichlet series, even if their unramified parameters are paired differently. The test $g$, old and archimedean volumes, and fixed $W^\#$ are common. The $p$ factor is $p^{-1}$ times the full central local factor. Thus the actual unfolded periods are a common nonzero factor times the respective $L^{(3q)}$ in (5). This proves the asserted nonvanishing, also with the deleted factors reinstated.

## The ratio in the integral fixed order

In the common finite $q$-type choose a compact right translate $g_0$ such that
$$
 Q=P_- R(g_0)P_+
$$
is nonzero from the positive source line to the negative one, inserting the central idempotent of the common irreducible finite type if acting on the full cover. Such a translate exists by irreducibility. Here the common $3$ projector can be left implicit. These are the actual two source lines with their transpose conventions. The matrix unit is over $K$ and fixed before $p$ varies. Hermitian adjunction on the finite group algebra is $Q^*=(\sigma Q)^t$, where $t$ is bilinear transpose and $\sigma$ acts as complex conjugation on the old coefficients at these inert primes. Within the chosen type,
$$
        Q^*Q=c_QP_+,\qquad QQ^*=c_QP_-,\qquad c_Q>0 .
$$
The two products act by the same squared norm on the respective lines. The scalar belongs to $K$ by the matrix identities and is fixed by conjugation since it is real, hence is rational. It is a unit outside fixed primes. Thus $Q$ is an integral isomorphism of the two marked modules and commutes with the good operators, $U$, and the determinant sign. Moreover $JQ=(\sigma Q)J$.

There is a unique $a\in\mathbb T_O$ with $r_-=a Qr_+$. The determinant involution fixes $r_\pm$ and commutes with $Q$ since $q$ splits. It induces $\iota$ on the Hecke order, hence $a=\iota(a)\in A_O$. This uses the actual compact sign in [the one-ended purity theorem](../notes/2026-12-14-the-one-ended-fermat-gram-vector-lies-in-the-fixed-quadratic-order-and-any-nonzero-first-quotient-forces-finite-usual-sha.md). By (6), the bilinear adjoint on $A$ is identity, and
$$
 Q^t(\sigma Q)=c_Q\,\sigma P_+
$$
on the opposite marked type. Moving $a$ and $Q$ through the cup therefore gives $eH_-=c_Q a\sigma(a)eH_+$, without different denominators or a branch-dependent choice of period. By injectivity of $U$ the same holds on $eK_+$. The scalar is $\sigma$-invariant, thus belongs to $A$. The original containment $eH_-\in pUS$ now implies $t\in pA$ by (1) and $\mathbb T=A\oplus UA$. This proves (3)–(5), including possible zero components of the numerator.

For example a single short split $T_\ell$ generating $A$ in the [simultaneous Hecke-generator theorem](../notes/2026-12-14-short-simultaneous-split-hecke-generators-bound-the-true-fermat-discriminants-and-force-a-large-real-coefficient-field-in-each-clean-block.md) gives the full integral basis $eK_+,T_\ell eK_+,eH_+,T_\ell eH_+$. When both labels are clean the same short $\ell$ can be used for both with their respective positive forms. In this basis $t\notin p^2 A$ implies finiteness of the entire usual primary of $F_q$ by the purity theorem. The nonvanishing denominator (2) alone does not imply this for the numerator. In the residual tensor $\operatorname{Ind}\nu\otimes\operatorname{Ind}(D\nu)$ the two CM summands have original cubic labels $0,2$, both of rank zero, after removing the common cyclotomic twist. In the opposite tensor the rank-two cubic label $1$ does occur. Thus the new central nonvanishing assertion concerns genuine characteristic-zero twists of the rank-two modular form, and the original usual-primary implication still requires information on $t$.

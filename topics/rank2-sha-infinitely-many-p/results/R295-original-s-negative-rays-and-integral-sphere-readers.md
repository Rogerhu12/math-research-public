

# R295：原S的负算术射线、球面范数与整径向读数

承[原惰性极与Cartier卷](R295-original-s-inert-marked-poles-and-cartier-readers.md)§49，保持原固定E17、参考E1和usual全Sha。以下只登记有完整论证的比较或非零性；原无穷p的导数非零尚未得到。

## 50. 负算术射线的原Kato比较、真实周期斜率及整几何迹

**状态：本节列明的比较、斜率或非零性已证明；尚未给出无穷p的原导数非零或所需独立估值上界。**

Let the fixed primes, original curves and period comparison be those of R303 and of the conductor-$p$ opposite torus. Use $p\ge11$ inert, with the fixed congruence conditions of the faithful nonvanishing theorem when its four fixed ingredients are invoked, $d=p+1,\ Q=p^2$. Write $q_{\rm ac}$ for the R303 topological character with $v_p(q_{\rm ac}-1)=1$. Put
$$
 a=Q^r,\qquad m=a-1,\qquad \vartheta=[\psi_1\bmod p],
 \qquad \Theta_j=[\psi_j/\bar\psi_j\bmod p],\quad j=1,17 .
$$
All bracketed reductions are multiplicative Teichmüller lifts on ideals away from the indicated conductors. Keep the chosen embedding throughout. Write $\rho=\psi_{17}/\psi_1,\ \eta=\psi_1/\bar\psi_1,\ \chi=A_0^c/A_0,\ \Lambda=\Theta_j\bar\psi_j/\psi_j$. The last character is independent of $j$, has exact finite conductor $p$, and its $p$-adic avatar is $\langle\eta\rangle^{-1}$. We have $24\mid m$ on the specified ray. The formula $\Lambda^a=\Lambda\eta^{-m}$ uses $\Theta_1^a=\Theta_1$. The point corresponding to the original Rubin specialization here is $T_a=q_{\rm ac}^{-a}-1$, with $v_p(T_a)=2r+1$.

### 50.1. 原负射线的正权Kato实现

Take the Hecke character in arithmetic ideal notation
$$
 \lambda_{j,a}=\psi_j^{2a-1}\Theta_j^{-1}.
$$
It has positive holomorphic exponent $2a-1$, while
$$
 \bar\lambda_{j,a}N^{1-a}
 =\bar\psi_j^{2a-1}N^{1-a}\Theta_j=\psi_j\Lambda^a .
$$
Thus $L(\bar\lambda_{j,a},a)=L(\psi_j\Lambda^a,1)$. Conjugating ideals equates the $L$-functions of $\lambda$ and $\bar\lambda$ in this formula. The $p$-conductor is exactly $p$. At fixed tame units the finite character has the original conductor: the finite factor is a power with exponent $2a-3\equiv-1\bmod6$ of the original sextic unit character. In particular the primitive conductors differ only at 17 between the two curves.

Kato §15.8 associates to $\lambda$ a rank-one CM representation of character $\lambda^{-1}$. Form its CM elliptic-unit cyclotomic class as in (15.12.1), keeping the finite character $\Theta_j^{-1}$ **inside the inducing Hecke character**. Formula (15.16.1) and Theorem 12.5(1) at modular weight $2a$ and critical integer $a$ read its central value after Tate twisting by $a$. On the rank-one source the representation is precisely $\lambda_{j,a}^{-1}N^a=\psi_j\Lambda^a$. On the common full ray tower $K(p^\infty F)$, $F=34\sqrt{-3}$, the map is tensoring the original Kummer class by the CM Betti generator $b_j^{\otimes(2a-1)}$, the basis of the finite $\Theta_j$ line, and the cyclotomic tensor of exponent $a-1$. It is the same tensor whether one first takes the CM cyclotomic class and the Tate specialization, or makes this specialization directly from the complete ray group algebra. The $-1$ in (15.16.1) and the final $a$ give exactly the indicated $a-1$. Coefficient Frobenius on the unramified coefficient field conjugates $K$ and takes $\Theta_j$ to $\Theta_j^{-1}$. It acts on the scalar and rank-one CM factors, and fixes the underlying $\mathbf Z_p(1)$ Kummer vector and its Galois arguments. The resulting character is $\bar\psi_j\Lambda^{-a}$, exactly the source $T_j^{-1}(1)$ at $T_a$ in the R303 evaluation convention. Its comparison with the original class uses this base change followed by localization and exponential, with the same operations on both curves. The Galois variable is never conjugated in taking coefficient Frobenius.

Here are the period and integral comparisons. Descend over the same $K(pF)$ and fix the same modulus for the canonical CM pair in §15.8, or pull both primitive-modulus pairs to this pair. The only additional tame isogeny for that pullback is supported at 17. Its $p$-degree is a unit. The $p$-part of the CM-pair lattice relative to the maximal order is identical for both curves and is taken with the same tensor exponent. More explicitly, $\Theta_{17}/\Theta_1=\rho^2$ and
$$
                   \lambda_{17,a}/\lambda_{1,a}
                         =\rho^{2a-3}=\rho^{-1}.
$$
Factor the finite Artin line in the numerator as the common $\Theta_1$ and the fixed $\rho^2$ line. The finite Artin period, including the tame ramification at $p$ of $\Theta_1$, now cancels before taking valuations. The extra finite line is obtained from $K(17^{1/6})$, using a fixed eigenvector which is a power of $17^{1/6}$: its de Rham comparison at $p$ is a unit since $17^{1/6}\in\mathcal O_{K_p}^\times$. The compatible Néron and primitive Betti generators for the elliptic factors differ by $\theta^{\pm(2a-1)}$, $\theta=17^{1/6}$, again a unit. This also follows directly by tensoring the integral isomorphism R303 (9) over this same field and then taking the two finite-character descent lines. Their projections have prime-to-$p$ denominators: $[K(pF):K]$ divides a fixed $2,3$-power times $p^2-1$. One uses the two defining comparison diagrams of Kato Lemma 15.11 and the proved (15.16.1). Their arbitrary intermediate scalar cancels as in R303 §4. The two archimedean/Tate and factorial normalizations are identical, even when the common factorial has large $p$-valuation. Smoothing by $(5)$ gives $25+5$ since $\Lambda((5))=1$. At $p$ both $L$-factors are already ramified. At 17 taking the common modulus deletes from the reference the factor $1+1/17$, independent of $a$, while the target is already primitive. This list has no $a$-dependent $p$-nonunit after taking the ratio.

Consequently, for a nonzero reference the algebraic relative value satisfies
$$
 v_p\!\left({L(\psi_{17}\Lambda^a,1)\over L(\psi_1\Lambda^a,1)}\right)
       = v_p\mathcal A_p(T_a)=2v_pJ_p(-a/d).
\tag{1}
$$
For algebraicity one can first divide the two complex values by their Kato CM periods and the same Tate factors. The periods have ratio algebraic by the preceding comparisons and have unit valuation in the chosen embedding. The second equality extends R303 (25) by continuity from positive integers $k$ to $\mathbf Z_p$, putting $k=-a/d$. The needed nonvanishing for all sufficiently large $r$ can also be checked independently by ordinary auxiliary interpolation at 7: $m=a-1$ is a multiple of six, $\Lambda^a=\Lambda\eta^{-m}$, and the initial $L(\psi_j\Lambda,1)$ is nonzero on the fixed ray for each $j$. Use the conjugate CM type as in the preceding opposite-torus theorem and Strassmann on the closed parameter disk. For the reference the minus-one Cartier calculation already proves initial nonzero; for the target the faithful weight-25 calculation gives it.

### 50.2. 实际有限周期比与原中央阶

Use in both numerator and denominator the same plus induction
$\pi_m=\mathrm{AI}(A_0^c\psi_1^m)$ of modular weight $a$. For each $j$ project to the actual tame toric character of $\mu^j_m=\psi_j\psi_1^m/A_0$ and take the reverse torus $\mu^{j,*}_{m,p}=\mu^j_m\Lambda\eta^{-m}$. One can choose fixed tame test prescriptions for these plus periods. At any nonsplit bad place $\eta^m=1$ as an entire local character: six kills the finite unit factor, and the ratio of the chosen inert or ramified principal prime generator to its conjugate is a sixth root of unity. Hence the local plus induction is isomorphic to the minus induction there by conjugating its inducing character. For the target the previously established finite minus Hom on the split algebra therefore suffices. At 2 the two elliptic characters of $j=17,1$ coincide locally since 17 is a sixth power in $\mathbf Q_2$ (a square in $1+8\mathbf Z_2$ and cubing on this pro-2 group is invertible). At 3 and 17 the induction is principal since the unramified inducing character is Galois-invariant locally; any compatible smooth character of the nonsplit torus occurs by its transitive action on the projective line. A translate of a newvector has nonzero toric projection since its translates generate the local representation. Compact projectors and translations can be kept fixed in unitary normalization because the local types at these nonsplit places are independent of $m$. These plus test vectors are allowed to be chosen afresh. No assertion is made here about an arbitrary previously chosen minus vector working without adjustment on the plus branch.

Write $h^{j,+}_m$ for the resulting projected holomorphic vector in algebraic normalization. With the actual inverse Frobenius marked $A_*$, the $d$ physical lines and their transported differentials as before, put
$$
 P_{j,r}=\sum_C\xi_C^{-1}h^{j,+}_{a-1}(Q_C,(\varphi_C^*)^{-1}\omega_*).
$$
For a unitary central character $\omega_{\pi_m}$ and rational torus reflection $w$ inducing complex conjugation, use the contragredient test $\tilde v(x)=\omega_{\pi_m}^{-1}(\det x)v(xw)$ for the full translated vector $v$, including its $p$-neighbor. Left rational invariance and $ww=1$ show $P_{\mu^{-1}}(\tilde v)=P_\mu(v)$ by $t\mapsto \bar t$ in the entire period. This works for any chosen neighbor and does not assume that its line is fixed by $w$. The resulting CST two-vector identity is a literal square. At $p$ the normalized pairing of the compact projector at this translated spherical vector has the same nonzero factor in both ratios: the center coefficient is one, all distinct neighbors have pair coefficient $-1/p$ since the spherical adjacency eigenvalue is zero, and the nontrivial angular projection has norm ratio $1/p$. Equivalently shifting the base neighbor by a torus unit multiplies the period by a root of unity. The Galois normalization of $\xi$ and its holomorphic archimedean angle are those of the original opposite-torus reader. The toric/Petersson constants at infinity, the common adjoint factor of $\pi_m$ and the full Néron transport $(\sqrt{\Im\tau_*}\Omega_* /(2\pi i\sqrt p))^a$ are exactly common. All other good spherical local pairings cancel; the finitely many fixed nonsplit bad pairings are nonzero constants independent of $r$ by the choices just made. This gives, after genuine algebraic normalization or taking the quotient first,
$$
 \left({P_{17,r}\over P_{1,r}}\right)^2
 =C_p\,{L(\psi_{17}\chi\Lambda,1)\over L(\psi_1\chi\Lambda,1)}
             {L(\psi_{17}\Lambda^a,1)\over L(\psi_1\Lambda^a,1)}
\tag{2}
$$
with $C_p\ne0$ independent of $r$. Both fixed factors are nonzero on the simultaneous fixed progression: apply the same rank-zero auxiliary construction of the opposite-torus proof to $\psi_1\chi$ and $\psi_{17}\chi$. Algebraicity of the combined first factor follows by (2) at any one large nonvanishing $r$ using (1) and the algebraic neighbor values, so no valuation is assigned separately to a transcendental normalization. Writing $e=\mathrm{ord}_0J_p$, equations (1) and (2) give for all large $r$
$$
               v_p(P_{17,r}/P_{1,r})=2r\,e+c_p .
\tag{3}
$$
Here the additive constant is fixed for the given $p$. This measures the original central order, including orders whose derivative is nonzero but not a first-layer unit. A bound of $2r+O_p(1)$ for an unbounded sequence of $r$ at infinitely many of the specified primes would suffice for usual full Sha by R303. Neither the nonvanishing in each large weight nor that at weight 25 gives that upper bound.

### 50.3. 整几何迹与真实权零微分

After finite unramified base change containing the residue fields and $\mu_d$, the full marked lines over one root are cyclic totally tamely ramified of degree $d$. In its completed ring of integers choose a uniformizer $w$ transforming as $\sigma w=\xi(\sigma)w$. It exists integrally, for the character projector on any uniformizer induces the identity on its nonzero leading class in $\mathfrak m/\mathfrak m^2$. Then $b=w^d$ is in the base field with $v_p(b)=1$. In the original marked residue disk take any integral parameter $t$ vanishing at $A$ and equal to a uniformizer at $Q_{C_0}$, and any Néron frame $E$. Its value $t_0$ satisfies an Eisenstein polynomial of degree $d$; hence $\mathcal O_L=\mathcal O_{F_v}[t_0]$. The two units $w/t_0$ and $w/(\varphi_{C_0}^*E(Q_{C_0})/\omega_*)$ therefore lift to integral polynomials in $t$ having unit constant terms. Multiply $t$ and $E$ respectively by these lifts. The resulting new parameter $x$ and frame $E'$ satisfy simultaneously
$$
 x(Q_C)=\xi_Cw,\qquad \varphi_C^*E'(Q_C)/\omega_*=\xi_Cw
$$
at every labeled neighbor by equivariance, with base root $\xi_{C_0}=1$. This change preserves the center and is invertible on the integral formal disk. For an integral form $h$ of weight $a=Q^r$, write $h/E'^a=\sum_{i\ge0}b_i x^i$ there. Because $a\equiv1\bmod d$ one now has the exact trace
$$
        {1\over d w^a}\sum_C \xi_C^{-1}h(Q_C,(\varphi_C^*)^{-1}\omega_*)
                   =\sum_{i\ge0}b_{di} b^i.                     \tag{4}
$$
In particular both periods of (3) use **one** adapted parameter and frame. Finite fixed denominators in the tame choices may be removed before the integral assertion. Formula (4) gives all $p$-adic digits for each $r$; it does not assert interchange of an ordinary q-expansion limit with this Supersingular trace.

The formal q limit can itself be identified precisely. In the normalized plus theta newvector let $\lambda_0=A_0^c$. At a prime-to-$p$ ideal $\mathfrak b$, $\psi_1(\mathfrak b)^{a-1}$ tends to $\vartheta(\mathfrak b)/\psi_1(\mathfrak b)$; at $p$-divisible ideals the high positive powers tend to zero. The coefficientwise weight-zero limit is consequently
$$
           \sum_{p\nmid\mathfrak b}
                {\lambda_0(\mathfrak b)\vartheta(\mathfrak b)\over\psi_1(\mathfrak b)}
                            q^{N\mathfrak b}.
$$
Its derivative $q\,d/dq$ is precisely the weight-two cuspidal CM theta series $\theta(\lambda_0\vartheta\bar\psi_1)$ with the original tame omissions. The local inducing finite character at $p$ is fundamental of level two and regular, so induction has conductor exponent two, and its theta series already has zero coefficients at $p$-divisible indices. For old translates use the corresponding pullback of the weight-two differential and the chain rule, with the finite determinant normalization retained at the limit; individual constant Fourier terms are fixed by the normalized cuspidal primitive. The natural geometric primitive, when evaluated by Coleman integration, is an abelian logarithm on the modular Jacobian quotient of that weight-two system. It is not a nonzero global linear combination of logarithms of rational algebraic functions on the proper curve: vanishing residues would make the corresponding linear combination of divisors zero; the divisor map from rational functions modulo constants is injective and remains so after tensoring with the characteristic-zero coefficient field. Hence their differential would be identically zero. At weight zero the first weight derivative of the q-series additionally inserts $\log_p\langle\psi_1(\mathfrak b)\rangle$; this observation supplies neither a finite algebraic-unit logarithm nor an equality with (4). No fixed-radius evaluation theorem at these conductor-$p$ neighbors is used.

Sources: K. Kato, Astérisque 295 (2004), §15.8, Lemma 15.11, (15.12.1), (15.16.1) and Theorem 12.5(1), https://archive.numdam.org/item/AST_2004__295__117_0.pdf . Cai–Shu–Tian, Algebra & Number Theory 8 (2014), (2-1) and Theorems 1.8–1.9, https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf . Andreatta–Iovita, Comment. Math. Helv. 99 (2024), §4.2, Definition 4.24 and §5, https://ems.press/content/serial-article-files/48931?nt=1 ; the classical-weight inert construction there permits conductor $p^n$ for $n\ge2$. R303 provides the integral Rubin module, the original source identity, its order and the usual-full-Sha implication.
